# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16

## Resumen

`edama-petit-0.1-31b-a3b-DFlash2-BF16` es un modelo borrador (drafter) de decodificacion especulativa de tipo DFlash2, desarrollado por el usuario Bizuayeu como complemento independiente del modelo de razonamiento japones e ingles `edama-petit-0.1-31b-a3b` de Third Intelligence. No es un modelo generativo autonomo: su funcion es proponer hasta 7 tokens por paso que el modelo objetivo verifica, de modo que la salida final es identica a la que produciria el modelo base sin borrador, pero con menor latencia.

Cuenta con 494 millones de parametros en BF16 (989 MB) y una arquitectura `DFlash2DraftModel` de 5 capas, 32 cabezas de atencion, dimension oculta de 2.688 y ventana deslizante de 2.048 tokens. Lee los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo. Su relevancia actual es practica: es una pieza de infraestructura de inferencia que acelera el modelo base en torno a un 30 % de media (hasta 1,45x en japones) en un unico flujo con decodificacion voraz, aunque todavia no existe un motor publicado que lo soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (drafter de decodificacion especulativa): 5 capas, 32 cabezas, hidden size 2.688, ventana deslizante 2.048 |
| Parametros totales | 494.438.144 (~494 M) en BF16; 989 MB. No incluye el embedding ni la cabeza de salida (son los de edama) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como contexto autonomo; ventana deslizante de 2.048 y lectura de estados ocultos del objetivo |
| Tipos de cuantizacion | no disponible (distribucion en BF16; el modelo objetivo medido usa NVFP4) |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 que propone bloques de 8 posiciones (7 tokens de borrador) que el modelo objetivo valida token a token. No es un transformer autoregresivo independiente: consume los estados ocultos de cinco capas intermedias del objetivo (20, 27, 34, 43 y 49) para condicionar sus propuestas. Funciona exclusivamente con el objetivo `edama-petit-0.1-31b-a3b` (medido sobre la variante NVFP4 en el commit `0a91ae15d656`; entrenado sobre los estados ocultos de los pesos BF16 en el commit `acb8d1a0f250`). La forma sigue el drafter DFlash2 de leventct para Nemotron Cascade 3, pero los pesos se entrenaron desde cero.

El entrenamiento uso 37.644 respuestas generadas por el propio edama-petit (NVFP4, decodificacion voraz), equivalentes a 40 millones de tokens: 13.885 de chat, 7.142 de japones, 5.826 de codigo, 5.794 de ciencia y 4.997 de matematicas, con un 62 % con modo thinking activado. Los prompts provienen de `nvidia/Nemotron-Post-Training-Dataset-v2` (solo filas marcadas CC BY 4.0); no se usaron las respuestas finales del dataset, sino que edama genero respuestas nuevas. Se realizaron tres ejecuciones consecutivas en una GB10 con NVIDIA Model Optimizer; la ultima consto de 1.137 pasos de 32 respuestas y fue la exportacion conservada por mejor puntuacion en respuestas retenidas.

## Capacidades

- Generacion de borradores especulativos de hasta 7 tokens por bloque para el modelo objetivo edama-petit-0.1-31b-a3b.
- Aceleracion de inferencia sin alterar la salida: las respuestas tienen exactamente los mismos tokens que sin drafter.
- Soporte de modo thinking del modelo objetivo (entrenado con un 62 % de respuestas con thinking activado).
- Cobertura de dominios: chat, japones, codigo, ciencia y matematicas.
- Integracion con la tecnica de "prompt copies" de TensorFold (redaccion a partir de texto ya presente en el contexto).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues fuera de japones e ingles.

## Casos de uso

- Aceleracion de servidores de inferencia en japones: desplegado junto a edama-petit-0.1-31b-a3b-nvfp4 en un unico flujo, eleva el rendimiento de 59,0 a 85,4 tok/s (1,45x) en tareas de japones, con salida identica al modelo base.
- Reduccion de latencia en generacion de codigo: en tareas de codigo mejora de 58,8 a 80,1 tok/s (1,36x), util en asistentes de programacion donde la latencia por token es critica.
- Razonamiento matematico interactivo: con modo thinking activado o desactivado, alcanza 84,4 tok/s frente a 59,0 sin borrador (1,43x), adecuado para herramientas de resolucion de problemas paso a paso.
- Evaluacion y benchmarking de pipelines de decodificacion especulativa: sirve como caso de estudio reproducible de un drafter DFlash2 con metricas publicadas (40 prompts retenidos, cuatro arranques de servidor por brazo).
- Investigacion sobre borradores comunitarios: permite estudiar el compromiso entre tasa de aceptacion de borradores (2,40 tokens por ronda en servicio, 1,73 en chat) y ganancia neta de velocidad.
- Integracion futura en TensorFold: una vez se fusione el cambio pendiente (issue #11130), podra activarse en despliegues Linux con GPU GB10 para cargas de un solo flujo.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA GB10 (128 GB), con `edama-petit-0.1-31b-a3b-nvfp4`, un flujo, decodificacion voraz y hasta 512 tokens nuevos. 40 prompts no usados en entrenamiento, con thinking activado y desactivado, cuatro arranques de servidor por brazo y brazos en ambos ordenes.

| tok/s (thinking on y off juntos) | sin borradores | prompt copies | este drafter + prompt copies | frente a sin borradores |
|---|---|---|---|---|
| Japones | 59,0 | 60,5 | 85,4 | 1,45x |
| Matematicas | 59,0 | 60,8 | 84,4 | 1,43x |
| Codigo | 58,8 | 60,2 | 80,1 | 1,36x |
| Ciencia | 58,9 | 59,6 | 69,2 | 1,17x |
| Chat | 59,1 | 60,9 | 66,1 | 1,12x |
| Total | 59,0 | 60,4 | 76,5 | 1,30x |

Precision de los borradores: estimacion offline sobre 284 respuestas retenidas, un bloque acierta 3,38 tokens de media (2,59 en chat), contando el que anade el objetivo. En las ejecuciones servidas, una ronda aporto 2,40 tokens (1,73 en chat), porque el servidor redacta menos donde los borradores rara vez aciertan.

## Requisitos de hardware

- VRAM del drafter: 989 MB en BF16 (494 M de parametros); se suma a la memoria del modelo objetivo edama-petit-0.1-31b-a3b.
- GPU medidas: NVIDIA GB10 con 128 GB, ejecutando el objetivo en NVFP4.
- GPU recomendadas: no disponible; solo se ha medido en GB10. En Windows con tarjeta NVIDIA se espera que funcione cuando TensorFold incluya el cambio, pero no se ha probado. En Mac no funciona: TensorFold no tiene ruta Metal para DFlash2 con esta familia.
- Motor de despliegue: TensorFold (rama de desarrollo; PR en preparacion, issue #11130). No hay motores publicados que lo soporten todavia.
- Latencia y throughput: 76,5 tok/s de media con un flujo (frente a 59,0 sin borrador). Con 4 u 8 flujos simultaneos no hay ganancia (1,00x en ambos). La respuesta de chat mas lenta del test fue un 4 % mas lenta que sin borradores; una respuesta de pocos tokens tarda hasta unos 70 ms mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-DFlash2-BF16 (este) | 494 M (drafter) | ventana 2.048, lee capas 20/27/34/43/49 | +30 % tok/s de media sobre el objetivo | Apache-2.0 | Hugging Face; sin motor publicado aun |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face; referencia de forma arquitectonica |
| third-intelligence/edama-petit-0.1-31b-a3b | 31B (A3B, MoE) | no disponible | 59,0 tok/s sin borrador en GB10 | Apache-2.0 | Hugging Face; modelo objetivo |

## Limitaciones y advertencias

- Solo funciona con el objetivo `edama-petit-0.1-31b-a3b`; no es transferible a otros modelos.
- No hay ningun motor publicado que lo ejecute con edama todavia; las mediciones provienen de una rama de desarrollo de TensorFold.
- Entrenado y medido con decodificacion voraz; no se ha medido la velocidad con muestreo (sampling).
- Sin ganancia con 4 u 8 flujos simultaneos (1,00x), por lo que no aporta en despliegues de alta concurrencia.
- En chat abierto la ganancia es minima (1,12x) y puede haber penalizacion de hasta un 4 % en respuestas lentas o de pocos tokens (hasta ~70 ms extra).
- No mejora ni hace mas segura la salida de edama: hereda todas las limitaciones del modelo base.
- Idiomas limitados a japones e ingles.
- Sin soporte en Mac (falta ruta Metal en TensorFold); en Windows no esta probado.
- Los prompts de entrenamiento provienen de Nemotron-Post-Training-Dataset-v2 (CC BY 4.0), cuya model card advierte de posibles obligaciones bajo licencias de Qwen y DeepSeek; los archivos enlazados son Apache-2.0 y MIT.
- Riesgo de alucinacion y sesgos: no evaluados de forma independiente para este drafter; se remite a la model card del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Issue de seguimiento: https://github.com/ashhart/TensorFold/issues/11130
- Drafter de referencia: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
