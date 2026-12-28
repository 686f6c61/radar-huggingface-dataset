# Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16

## Resumen

`edama-petit-0.1-31b-a3b-DFlash2-BF16` es un modelo **drafter** (borrador) para decodificación especulativa, creado por el usuario Bizuayeu de forma independiente y no oficial. Acompaña al modelo objetivo `edama-petit-0.1-31b-a3b` de Third Intelligence, un modelo de razonamiento en japones e ingles con 31 mil millones de parametros totales y 3 mil millones activos (MoE). El drafter propone hasta 7 tokens por bloque que el modelo objetivo verifica uno a uno, de modo que la respuesta contiene exactamente los mismos tokens que sin drafter: solo cambia la velocidad.

El drafter tiene 494 millones de parametros en BF16 (989 MB), usa la arquitectura `DFlash2DraftModel` de 5 capas y lee los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo. Es relevante porque acelera la inferencia de un MoE de 31B sin tocar la calidad de las respuestas (ganancia medida de 1,37x en tok/s agregada, hasta 1,61x en matematicas), aunque aun no existe ninguna version publicada de TensorFold que lo ejecute y solo se ha medido en Linux sobre una NVIDIA GB10.

Ambos modelos se distribuyen bajo licencia Apache-2.0. El drafter es especifico de este objetivo y no funciona con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (drafter para decodificacion especulativa); 5 capas, 32 cabezas, hidden size 2.688, ventana deslizante de 2.048 |
| Parametros totales | 494 M (494.438.144 segun metadatos del Hub), en BF16 (989 MB) |
| Parametros activos | No procede (no es MoE; el modelo objetivo si es MoE 31B-A3B) |
| Longitud de contexto | Ventana deslizante de 2.048 tokens en el drafter; el contexto total lo determina el modelo objetivo (no disponible) |
| Tipos de cuantizacion | Solo BF16 en esta revision |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter implementa la arquitectura `DFlash2DraftModel`: 5 capas transformer con 32 cabezas de atencion, dimension oculta de 2.688 y atencion de ventana deslizante de 2.048 tokens. Propone bloques de 8 posiciones (7 tokens de borrador) leyendo los estados ocultos de las capas 20, 27, 34, 43 y 49 del modelo objetivo. No incluye embedding ni cabeza de salida propios: reutiliza los de `edama-petit-0.1-31b-a3b`. La forma sigue el diseno del drafter DFlash2 de leventct para Nemotron Cascade 3, pero los pesos se entrenaron desde cero para este objetivo concreto y solo funcionan con el.

El entrenamiento uso 47.093 respuestas generadas por el propio `edama-petit` en NVFP4 con decodificacion greedy, equivalentes a 49 millones de tokens: chat (19.970), japones (8.063), codigo (6.783), ciencia (6.536) y matematicas (5.741), con un 64 % de las respuestas en modo thinking. Los prompts proceden exclusivamente de filas con licencia CC BY 4.0 de `nvidia/Nemotron-Post-Training-Dataset-v2`, descartando las respuestas finales del dataset. Se realizaron cinco ejecuciones consecutivas en una GB10 con NVIDIA Model Optimizer; la ultima consta de 1.402 pasos de 32 respuestas y se selecciono por su puntuacion sobre respuestas no vistas. La revision actual (2026-12-26) anade dos ejecuciones y 9.449 respuestas respecto a la primera subida del 2026-12-25.

## Capacidades

- Aceleracion de la decodificacion del modelo objetivo mediante borradores de hasta 7 tokens verificados por `edama-petit-0.1-31b-a3b`.
- Garantia de fidelidad: la respuesta final tiene los mismos tokens que sin drafter; solo cambia la velocidad.
- Acierto de borradores estimado en 3,54 tokens por bloque de media (2,78 en chat) en evaluacion offline sobre 362 respuestas fuera de entrenamiento; 2,58 tokens por ronda en ejecucion servida (1,77 en chat).
- Cobertura de dominios de razonamiento: matematicas, japones, codigo, ciencia y chat.
- Funciona con respuestas con thinking activado y desactivado (64 % del entrenamiento con thinking).
- No aporta capacidades nuevas: hereda las del modelo base (generacion de texto, razonamiento y tool calling segun la model card del base, no detallado aqui).
- Compatible unicamente con el modelo objetivo `edama-petit-0.1-31b-a3b` (target medido: `edama-petit-0.1-31b-a3b-nvfp4` @ `0a91ae15d656`).

## Casos de uso

- Despliegue de `edama-petit-0.1-31b-a3b` en produccion con baja latencia: al integrar el drafter en TensorFold se obtiene hasta 1,61x de velocidad en tareas de matematicas sin alterar el texto generado, lo que permite servir mas peticiones con el mismo hardware.
- Razonamiento matematico en streaming interactivo: con thinking activado y desactivado, el drafter acelera la generacion a 95,1 tok/s frente a 59,0 tok/s sin borradores, ideal para asistentes que muestran la cadena de razonamiento en tiempo real.
- Generacion de codigo en pipelines de CI/CD: las tareas de codigo ganan 1,41x (82,6 frente a 58,7 tok/s), reduciendo el tiempo de generacion de pruebas o parches automaticos con el modelo objetivo.
- Chat conversacional en japones e ingles: el drafter mantiene la calidad de las respuestas del modelo base y acelera el turno de generacion (1,49x en japones, 1,13x en chat abierto), util en asistentes multilingues.
- Evaluacion e investigacion de decodificacion especulativa: sirve como estudio de caso reproducible de un drafter entrenado desde cero con datos sinteticos del propio modelo objetivo y NVIDIA Model Optimizer.
- Servicio de preguntas cientificas o tecnicas: ganancia de 1,27x en tareas de ciencia (74,8 frente a 58,9 tok/s) para backend de consultas con baja concurrencia.
- Experimentacion en un equipo con una sola NVIDIA GB10 (128 GB): permite medir el efecto del drafter con `prompt copies` y comparar configuraciones antes de adoptarlo.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA GB10 (128 GB), objetivo `edama-petit-0.1-31b-a3b-nvfp4`, un solo stream, decodificacion greedy, hasta 512 tokens nuevos, sobre 60 prompts fuera de entrenamiento con thinking activado y desactivado:

| Dominio | Sin borradores (tok/s) | Prompt copies (tok/s) | Drafter + prompt copies (tok/s) | Mejora frente a sin borradores |
|---|---|---|---|---|
| Matematicas | 59,0 | 61,6 | 95,1 | 1,61x |
| Japones | 58,8 | 60,7 | 87,7 | 1,49x |
| Codigo | 58,7 | 59,2 | 82,6 | 1,41x |
| Ciencia | 58,9 | 60,0 | 74,8 | 1,27x |
| Chat | 59,0 | 60,1 | 66,5 | 1,13x |
| Todos | 58,9 | 60,3 | 80,6 | 1,37x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el modelo no modifica la calidad del modelo objetivo.

## Requisitos de hardware

- VRAM del drafter: 989 MB en BF16 (494 M de parametros), mas los pesos del modelo objetivo `edama-petit-0.1-31b-a3b` (31B-A3B) en NVFP4 o BF16 segun la variante desplegada.
- Hardware medido: una NVIDIA GB10 con 128 GB de memoria, Linux, un stream.
- Windows con tarjeta NVIDIA: se espera que funcione cuando TensorFold incluya el cambio, no probado.
- Mac: no soportado; TensorFold no tiene ruta Metal para DFlash2 en esta familia.
- Despliegue: requiere una version de TensorFold con soporte DFlash2 para edama-petit (PR en preparacion, issue #11130); no hay engine publicado que lo ejecute todavia. No consta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 58,9 tok/s sin drafter y 80,6 tok/s con drafter en el agregado de los 60 prompts; la peor respuesta de chat del test fue un 6 % mas lenta que sin borradores y una respuesta de pocos tokens tarda hasta unos 70 ms mas.
- Concurrencia: con 4 u 8 streams simultaneos la ganancia es 1,00x.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16 | Drafter DFlash2 para edama-petit 31B-A3B | 494 M (BF16) | Ventana deslizante 2.048 | 1,37x agregado, hasta 1,61x en matematicas (GB10) | Apache-2.0 | Hub; sin engine publicado aun |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter DFlash2 para Nemotron Cascade 3 30B-A3B | no disponible | no disponible | no disponible | no disponible | Hub |
| third-intelligence/edama-petit-0.1-31b-a3b | Modelo objetivo (MoE) | 31B totales, 3B activos | no disponible | Base sin drafter: 58,9 tok/s (GB10, NVFP4) | Apache-2.0 | Hub |

No se dispone de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del objetivo: solo funciona con `edama-petit-0.1-31b-a3b`; no es portable a otros modelos.
- Soporte incompleto: ninguna version publicada de TensorFold ejecuta el drafter con edama; solo se ha medido en una rama de desarrollo.
- Entrenado y evaluado con decodificacion greedy; no se ha medido la velocidad con muestreo (sampling).
- Ganancia nula en concurrencia (1,00x con 4 u 8 streams) y potencialmente negativa en chat abierto o respuestas muy cortas (hasta un 6 % mas lento o unos 70 ms adicionales).
- No mejora la calidad, la seguridad ni reduce sesgos o alucinaciones del modelo base; hereda sus limitaciones (ver la model card de `edama-petit-0.1-31b-a3b`).
- Solo japones e ingles.
- Sin soporte en Mac (falta ruta Metal en TensorFold).
- Licencia Apache-2.0; los prompts de entrenamiento proceden de Nemotron-Post-Training-Dataset-v2 (CC BY 4.0) y su card advierte que un modelo entrenado con ellos podria estar sujeto a las licencias de Qwen y DeepSeek (los ficheros enlazados son Apache-2.0 y MIT).
- Es un proyecto comunitario independiente, no una publicacion oficial de Third Intelligence; con 46 descargas y 0 likes, el soporte y mantenimiento son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Bizuayeu/edama-petit-0.1-31b-a3b-DFlash2-BF16
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- TensorFold (repositorio): https://github.com/ashhart/TensorFold
- TensorFold issue #11130: https://github.com/ashhart/TensorFold/issues/11130
- Drafter de referencia (leventct): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Dataset de prompts: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
