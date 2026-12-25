# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2

## Resumen

edama-petit-0.1-31b-a3b-DFlash2 es un borrador (drafter) de decodificacion especulativa de tipo DFlash2 construido por el usuario Bizuayeu para el modelo de razonamiento japones e ingles edama-petit-0.1-31b-a3b de Third Intelligence. Su funcion no es generar respuestas finales, sino proponer bloques de hasta 7 tokens que el modelo objetivo verifica uno a uno, de modo que la salida es identica en tokens a la inferencia sin borrador y solo cambia la velocidad.

El modelo es pequeno: 494 millones de parametros en BF16 (989 MB), con 5 capas, 32 cabezas y una ventana deslizante de 2048 posiciones, y lee las salidas de las capas 20, 27, 34, 43 y 49 del objetivo. La ganancia medida en una GB10 con edama-petit en NVFP4 es de 1,30x de media (76,5 tok/s frente a 59,0 tok/s), con picos de 1,45x en japones y solo 1,12x en chat abierto.

Es relevante ahora porque demuestra que un drafter comunitario entrenado desde cero puede acelerar modelos MoE de razonamiento en japones e ingles sin tocar los pesos del modelo base, aunque todavia no existe una version publicada de TensorFold que lo ejecute y su utilidad practica queda condicionada a la fusion del cambio pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas, 32 cabezas, hidden size 2688, ventana deslizante 2048; bloque de 8 posiciones con 7 borradores |
| Parametros totales | 494.438.144 en BF16 (989 MB); no incluye embedding ni head de salida, que son los del modelo objetivo |
| Parametros activos | no aplica (drafter denso, no MoE) |
| Longitud de contexto | ventana deslizante de 2048 posiciones; lee las salidas de las capas 20, 27, 34, 43 y 49 del objetivo |
| Tipos de cuantizacion | no disponible (export en BF16) |
| Idiomas soportados | ja, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Modelo objetivo: `edama-petit-0.1-31b-a3b-nvfp4` en la revision `0a91ae15d656` (medido). Entrenado sobre los hidden states de los pesos BF16 en la revision `acb8d1a0f250`. Funciona solo con ese objetivo.

## Arquitectura y entrenamiento

La arquitectura sigue la forma del drafter DFlash2 de leventct para Nemotron Cascade 3 (un `DFlash2DraftModel`), pero los pesos se entrenaron desde cero en este proyecto. Toma los hidden states de cinco capas concretas del modelo base (20, 27, 34, 43 y 49) y predice bloques de 8 posiciones, de las que las 7 primeras son borradores que el modelo objetivo verifica.

El entrenamiento uso 37.644 respuestas, 40 millones de tokens en total, escritas por el propio edama-petit en NVFP4 con decodificacion greedy: chat (13.885), japones (7.142), codigo (5.826), ciencia (5.794) y matematicas (4.997). El 62 % de las muestras se genero con el modo thinking activado. Los prompts provienen de las filas marcadas como CC BY 4.0 de `nvidia/Nemotron-Post-Training-Dataset-v2`; no se usaron las respuestas finales del dataset. Se hicieron tres runs consecutivos en una GB10 con NVIDIA Model Optimizer, el ultimo de 1.137 pasos de 32 respuestas cada uno, y se conservo el export con mejor puntuacion en respuestas held-out (que fue el ultimo).

## Capacidades

- Decodificacion especulativa para edama-petit-0.1-31b-a3b: propone hasta 7 tokens por bloque que el objetivo verifica, de modo que la secuencia de salida es identica a la de inferencia sin borrador.
- Funciona tanto con el modo thinking activado como desactivado (los datos de entrenamiento son 62 % con thinking).
- Copias de prompt (prompt copies): combinacion con la funcion propia de TensorFold que reutiliza texto ya presente en el contexto.
- No es un modelo de proposito general: no razona, no responde preguntas ni ofrece tool calling; solo predice tokens del objetivo.
- Solo es compatible con el objetivo concreto `edama-petit-0.1-31b-a3b`; no es transferible a otros modelos.

## Casos de uso

- Aceleracion de inferencia en japones para despliegues en produccion: en el test medido con thinking on y off, la tasa pasa de 59,0 a 85,4 tok/s (1,45x) en una GB10 con un unico stream, lo que hace viable mantener la misma latencia con hardware inferior.
- Generacion de codigo asistida: el drafter aporta 1,36x en codigo (58,8 -> 80,1 tok/s), util en editores o bots que generan bloques de codigo largos.
- Razonamiento matematico paso a paso: 1,43x en matematicas (59,0 -> 84,4 tok/s), aplicable a asistentes que resuelven problemas con trazas largas de reasoning.
- Servicios de chat conversacional de baja concurrencia: aunque el chat abierto gana menos (1,12x), sigue siendo una mejora en escenarios de un solo usuario o pocos streams.
- Evaluacion interna y generacion de datasets en japones: el drafter permite acelerar la generacion masiva de respuestas con edama-petit manteniendo exactamente la misma salida que sin drafter.
- Experimentacion en investigacion sobre speculative decoding: es un caso de referencia de un drafter comunitario entrenado desde cero sobre hidden states de un MoE de 31B, util para estudiar tasas de aceptacion y compromisos con el numero de streams.
- No es aplicable todavia a entornos con concurrencia moderada: con 4 u 8 streams simultaneos la ganancia es 1,00x, por lo que el caso de uso se limita a un stream.

## Benchmarks y rendimiento

Medido en una NVIDIA GB10 (128 GB), con `edama-petit-0.1-31b-a3b-nvfp4`, un stream, greedy, hasta 512 tokens nuevos, 40 prompts no usados en entrenamiento, cada uno con thinking on y off, cuatro arranques de servidor por brazo y brazos en ambos ordenes. Todas las respuestas contienen los mismos tokens en todos los brazos.

| tok/s, thinking on y off | sin borradores | copias de prompt | este drafter + copias de prompt | frente a sin borradores |
|---|---|---|---|---|
| Japones | 59,0 | 60,5 | 85,4 | 1,45x |
| Matematicas | 59,0 | 60,8 | 84,4 | 1,43x |
| Codigo | 58,8 | 60,2 | 80,1 | 1,36x |
| Ciencia | 58,9 | 59,6 | 69,2 | 1,17x |
| Chat | 59,1 | 60,9 | 66,1 | 1,12x |
| Media | 59,0 | 60,4 | 76,5 | 1,30x |

Precision de los borradores:

| Metrica | Valor |
|---|---|
| Tokens aceptados por bloque (estimacion offline, 284 respuestas held-out, incluyendo el token del objetivo) | 3,38 de media; 2,59 en chat |
| Tokens aceptados por ronda en las ejecuciones servidas | 2,40 de media; 1,73 en chat |
| Rendimiento con 4 streams simultaneos | 1,00x |
| Rendimiento con 8 streams simultaneos | 1,00x |

En chat abierto la ganancia es la menor porque el siguiente token es mas dificil de predecir: la respuesta de chat mas lenta del test corrio un 4 % mas lenta que sin borradores, y una respuesta de pocos tokens puede tardar hasta unos 70 ms mas.

## Requisitos de hardware

- El drafter ocupa 989 MB en BF16; el requisito principal es el del modelo objetivo edama-petit-0.1-31b-a3b en NVFP4.
- Hardware medido: NVIDIA GB10 con 128 GB de memoria, un stream, greedy.
- GPU de consumidor: no hay mediciones publicadas; el autor indica que en Windows con tarjeta NVIDIA se espera que funcione cuando TensorFold integre el cambio, pero no se ha probado.
- Mac: no soportado todavia, TensorFold no tiene ruta Metal para DFlash2 con esta familia.
- Motores de despliegue: unicamente medido en una rama de desarrollo de TensorFold (pull request en preparacion, seguimiento en la issue #11130 de ashhart/TensorFold). No hay una release publicada que ejecute este drafter con edama.
- vLLM, llama.cpp, Ollama, TGI y similares: no disponible para este drafter en la informacion proporcionada.
- Latencia y throughput: 76,5 tok/s de media (59,0 tok/s sin borrador) en el escenario medido; con 4 u 8 streams no hay ganancia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-DFlash2 (este) | Drafter DFlash2 para edama-petit | 494 M en BF16 | 2048 posiciones | 1,30x en GB10 (1,45x japones, 1,12x chat) | Apache-2.0 | Requiere rama de TensorFold; sin release |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter DFlash2 para Nemotron Cascade 3 30B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| third-intelligence/edama-petit-0.1-31b-a3b | Modelo objetivo MoE 31B-A3B, razonamiento ja/en | 31B totales, ~3B activos (segun el nombre) | no disponible | 59,0 tok/s en GB10 NVFP4 sin drafter | Apache-2.0 | Hugging Face |

Solo se dispone de datos comparativos completos para el modelo objetivo; para el drafter de Nemotron no se han publicado cifras en la informacion disponible.

## Limitaciones y advertencias

- No hay ningun motor publico que ejecute este drafter con edama; las cifras provienen de una rama de desarrollo de TensorFold y el pull request esta pendiente.
- Entrenado y medido solo con decodificacion greedy; no se ha medido la velocidad con un stream muestreado (sampling).
- En chat abierto la ganancia es marginal (1,12x) y el peor caso del test fue un 4 % mas lento que sin borradores; respuestas muy cortas pueden tardar hasta ~70 ms mas.
- Sin ganancia con concurrencia: 1,00x con 4 y con 8 streams simultaneos, por lo que no sirve para despliegues de alto throughput.
- No mejora ni empeora la calidad o seguridad de las respuestas de edama; hereda las limitaciones del modelo base, que deben consultarse en su model card.
- Compatible unicamente con `edama-petit-0.1-31b-a3b`; no es reutilizable como drafter generico.
- Solo soporta japones e ingles, al igual que el objetivo.
- No probado en Windows ni en Mac; en Mac no hay ruta Metal para DFlash2 en esta familia.
- Es un trabajo comunitario independiente y no una release oficial de Third Intelligence.
- Licencia Apache-2.0, pero los prompts de entrenamiento provienen de Nemotron-Post-Training-Dataset-v2 (CC BY 4.0); la model card de ese dataset advierte de que un modelo entrenado con el podria quedar sujeto a las licencias de Qwen y DeepSeek, aunque los archivos enlazados son Apache-2.0 y MIT.
- Descargas y likes en el Hub: 0 en el momento de la consulta (24 de diciembre de 2026); sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2
- Modelo base edama-petit-0.1-31b-a3b: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Issue de seguimiento: https://github.com/ashhart/TensorFold/issues/11130
- Referencia de arquitectura (drafter de Nemotron Cascade 3): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Herramienta de entrenamiento NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
