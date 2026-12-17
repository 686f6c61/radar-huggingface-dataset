# decisionmodels/REAX-1.3

## Resumen

REAX 1.3 es un modelo de decisión publicado por decisionmodels, un laboratorio descentralizado que opera en la subred 92 de Bittensor, donde distintos mineros entrenan modelos de decisión en competición abierta. El modelo no es un generador de texto al uso: recibe un estado y un conjunto de preguntas tipadas (por ejemplo, elecciones con criterios) y devuelve una distribución de probabilidad sobre cada opción, expuesta mediante una interfaz compatible con Jev.

Técnicamente, REAX 1.3 combina dos partes que se ejecutan en paralelo sobre una única GPU: la parte G, basada en la línea Gemma (fine-tune del minero uid 18, CharlieBT/gx31-decider, mezclado con PelaAI/KnowLine-31B-Gen1), y la parte Q, basada en la línea Qwen (fine-tune del minero uid 83, gurujustin/sn92-gen-p5, mezclado con vllm-sr/d3-ultra). Cada parte emite probabilidades por opción y el motor las promedia 50/50. El repositorio ocupa 114,8 GB y se distribuye bajo licencia Apache 2.0, solo en inglés.

Su relevancia radica en que empaqueta en un único despliegue de inferencia (una RTX PRO 6000 Blackwell de 96 GB, con pesos en FP8) un sistema de decisión estructurada con salida probabilística, orientado a pipelines donde se necesita elegir entre opciones tipadas en lugar de generar texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dual de modelos transformer (parte G, línea Gemma; parte Q, línea Qwen) con fusión por promedio 50/50 de probabilidades por opción |
| Parametros totales | No disponible de forma agregada; las partes se describen como modelos de 31B (G) y 27B (Q) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Limite practico de 32.000 tokens de entrada; las peticiones superiores se rechazan como no soportadas, nunca se truncan |
| Tipos de cuantizacion | FP8 (block-128) para ambas partes en el motor de referencia; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 114,8 GB, con directorios part-g/ y part-q/) |

## Arquitectura y entrenamiento

REAX 1.3 es un ensamblaje de dos modelos de decisión que corren en paralelo sobre la misma GPU. La parte G procede de un fine-tune de la línea Gemma entrenado por el minero uid 18 (CharlieBT/gx31-decider, derivado de tattrongvu/Jeffan-31b-1710) y mezclado con PelaAI/KnowLine-31B-Gen1 (Gemma-4-31B). La parte Q procede de un fine-tune de la línea Qwen3.5-27B entrenado por el minero uid 83 (gurujustin/sn92-gen-p5, vía baselabs/mammoth-1) y mezclado con vllm-sr/d3-ultra (27B, línea Qwen). Cada parte produce una probabilidad para cada opción de cada petición y el motor promedia ambas probabilidades 50/50, devolviendo todas las opciones suministradas.

El entrenamiento se enmarca en la competición abierta de mineros de la subred 92 de Bittensor: los mineros entrenan modelos de decisión y los lanzamientos de REAX se construyen sobre los mejores. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación destacable es el propio formato de salida: probabilidades sobre opciones tipadas (choice con criterios) a través de una interfaz compatible con Jev, servida por el modo `reax13` del REAX Engine (MIT), que reutiliza el kit Decision Index.

## Capacidades

- Decisión estructurada: devuelve probabilidades sobre opciones tipadas (por ejemplo, preguntas de tipo `choice` con criterios definidos) en lugar de texto libre.
- Interfaz HTTP compatible con Jev: endpoint `POST /v1/systemone` y comprobación de salud `GET /healthz`.
- Evaluación mediante el kit Decision Index: ejecución con `python -m decision_index run --engine reax13_engine:Reax13Engine`.
- Fusión de dos perspectivas: cada petición se envía a ambas partes y sus probabilidades por opción se promedian 50/50.
- Gestión de peticiones largas: admite entradas de hasta 32.000 tokens (proxy de tamaño) y rechaza explícitamente las superiores.
- Soporte multilingüe: limitado a inglés.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el ejemplo oficial de la model card muestra un estado ("A parcel arrived late.") y una pregunta de tipo `choice` con criterios ("delivery" frente a "billing"); el modelo devuelve probabilidades por opción que permiten enrutar automáticamente con umbral de confianza configurable.
- Clasificación con criterios tipados en pipelines de negocio: cualquier flujo donde las categorías estén predefinidas y se necesite una distribución de probabilidad en lugar de una etiqueta dura, aprovechando la interfaz Jev-compatible.
- Sistemas de decisión con abstención: al recibir probabilidades por opción, un orquestador puede derivar a revisión humana cuando la opción máxima no supera un umbral, algo que un generador de texto no ofrece de forma nativa.
- Evaluación de modelos de decisión: el kit Decision Index permite ejecutar suites de evaluación sobre el motor `reax13`, útil para investigadores que comparan políticas de decisión en entornos reproducibles.
- Enrutamiento multi-etiqueta en backoffice: preguntas con varias opciones y criterios (por ejemplo, asignación de equipo, prioridad o categoría) resueltas en una sola llamada al endpoint `/v1/systemone`.
- Investigación en aprendizaje por competición descentralizada: el modelo sirve como referencia reproducible de la subred 92 de Bittensor, con créditos y avisos de los mineros en ATTRIBUTION.md, NOTICE y `licenses/`.

## Benchmarks y rendimiento

Mediciones propias del autor (internas, no puntuaciones oficiales de leaderboard):

| Medida | Resultado | Base |
|---|---|---|
| Public Decision Index 0.3, suite pública completa, índice nativo | 73,71 | Ejecución reax13-public-0.3-20261103 (resultados en decisionmodels/REAX-1.3-decision-index), 140.178 peticiones puntuables respondidas, scorer oficial, motor FP8. Contando como rechazada la única petición por encima del límite de 32.000 tokens del motor publicado: 73,70 |
| Latencia mediana / media / p80 | 207 / 655 / 741 ms | Motor publicado, muestra uniforme de 1.000 llamadas de la suite pública, una RTX PRO 6000, una petición a la vez |

Comparación en ítems públicos no usados en la selección de la receta (medición propia, no oficial, no comparable con el 73,71 anterior). Índice nativo con el scorer publicado de Decision Index 0.3 sobre 3.478 de 3.513 ítems públicos de Hugging Face Decision Index que respondieron los ocho modelos (dos sorteos de semilla fija de 1.000 y 2.513 ítems, 41 de 43 benchmarks; el segundo sorteo se añadió tras conocer un resultado parcial favorable a REAX frente a KnowLine y d3-ultra). Ajustes por defecto; los IC del 95 % reflejan solo el muestreo de ítems.

| Modelo | Índice | IC 95 % | REAX 1.3 menos este modelo (IC 95 %) | Cómo se ejecutó |
|---|---|---|---|---|
| REAX 1.3 | 69,5 | [67,4; 71,4] | | Ejecutado por nosotros, FP8 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni las filas restantes de la comparativa de ocho modelos.

## Requisitos de hardware

- VRAM: ambas partes cargadas en FP8 (block-128) sobre una única GPU; memoria reservada pico de aproximadamente 88,5 GiB.
- GPU de referencia: una NVIDIA RTX PRO 6000 Blackwell de 96 GB (driver con CUDA 13 / SM120).
- Cabe en GPU de consumo: no; el requisito de 96 GB de VRAM excede las RTX 4090 (24 GB) y similares.
- Almacenamiento y RAM: al menos 400 GB de disco libre y 64 GiB de RAM (128 GiB recomendados durante la carga de los pesos FP8); los pesos descargados ocupan unos 115 GB.
- Despliegue: REAX Engine en modo `reax13` (MIT), directorio `reax13/` en el commit `ff8f595f149abdd50ea914455eadc74cf97a277f`, con Docker y NVIDIA Container Toolkit; el repositorio incluye la carpeta `engine/` con los mismos archivos byte a byte. También se puede puntuar con el kit Decision Index (`python -m decision_index run --engine reax13_engine:Reax13Engine`). No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 207 ms, media 655 ms, p80 741 ms en una muestra uniforme de 1.000 llamadas con una petición a la vez en una RTX PRO 6000. Las peticiones largas con múltiples preguntas pueden tardar varios minutos; se recomienda un timeout de cliente de al menos 1.800 s. La primera respuesta tras carga y warmup tarda unos minutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| REAX 1.3 | Dual: ~31B (G) + ~27B (Q) | 32.000 tokens de entrada (límite del motor) | Decision Index 0.3: 73,71 (medición propia); 69,5 en subconjunto de 3.478 ítems | Apache 2.0 | Hugging Face (decisionmodels/REAX-1.3) |
| PelaAI/KnowLine-31B-Gen1 | 31B (Gemma-4-31B) | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |
| vllm-sr/d3-ultra | 27B (línea Qwen) | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |
| CharlieBT/gx31-decider | No disponible (línea Gemma) | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face |

Los tres modelos de la tabla son los componentes upstream citados en la model card; no se dispone de sus puntuaciones ni licencias en la información proporcionada. La comparativa completa de ocho modelos del autor solo incluye la fila de REAX 1.3 en los datos disponibles.

## Limitaciones y advertencias

- Solo inglés: el modelo declara únicamente el idioma `en`; no hay soporte multilingüe documentado.
- Límite de contexto: las peticiones por encima de 32.000 tokens de entrada se rechazan como no soportadas, nunca se truncan; planificar los pipelines para no superar ese umbral.
- Latencia variable: la mediana es de 207 ms, pero las peticiones largas con múltiples preguntas pueden tardar varios minutos; configurar timeouts de cliente de al menos 1.800 s.
- Requisito de hardware muy específico: una RTX PRO 6000 Blackwell de 96 GB; no hay ruta documentada para GPU de consumo ni para cuantizaciones distintas de FP8.
- Interfaz, no generación: "Jev-compatible" describe solo la interfaz de petición/respuesta; no implica respaldo ni salidas idénticas a otros sistemas Jev.
- Mediciones internas: los resultados de Decision Index son propios del autor, no puntuaciones oficiales de leaderboard; la comparativa de ocho modelos no es comparable con el 73,71 y el segundo sorteo de ítems se añadió tras conocer un resultado parcial favorable.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al tratarse de una fusión de fine-tunes de modelos Gemma y Qwen, hereda los sesgos de sus modelos base, no cuantificados aquí.
- Licencia: Apache 2.0 permite uso comercial, pero los créditos y avisos de los mineros y contribuyentes upstream están en ATTRIBUTION.md, NOTICE y `licenses/`, y deben revisarse antes de producción.
- Estado del repositorio: 0 descargas y 12 likes en el momento de la consulta; el ecosistema de soporte (motor, kit) está fijado a commits concretos, lo que exige reproducir exactamente esas revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/decisionmodels/REAX-1.3
- Resultados de evaluación: https://huggingface.co/decisionmodels/REAX-1.3-decision-index
- Motor de inferencia (REAX Engine): https://github.com/reaxlabs/reax-engine
- Kit Decision Index: https://github.com/apolinario/decision-index
- Parte G (minero uid 18): https://huggingface.co/CharlieBT/gx31-decider
- Parte Q (minero uid 83): https://huggingface.co/gurujustin/sn92-gen-p5
- Modelo upstream de la parte G: https://huggingface.co/tattrongvu/Jeffan-31b-1710
- Mezcla de la parte G: https://huggingface.co/PelaAI/KnowLine-31B-Gen1
- Modelo intermedio de la parte Q: https://huggingface.co/baselabs/mammoth-1
- Mezcla de la parte Q: https://huggingface.co/vllm-sr/d3-ultra
