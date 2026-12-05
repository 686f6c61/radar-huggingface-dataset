# f3nc3r/GLiDE-0.4B-entry-classifier-GGUF

## Resumen

GLiDE-0.4B-entry-classifier-GGUF es la versión cuantizada en formato GGUF del clasificador `f3nc3r/GLiDE-0.4B-entry-classifier`, un modelo de decisión derivado de `fastino/GLiDE-0.4B`. No es un modelo generativo: es un clasificador de entrada multitarea pensado para la fase "System One" (rápida y barata) de la pipeline de curación de datasets Kothar. Resuelve cuatro tareas simultáneas sobre un texto de entrada: clasificación de dominio en 15 clases, clasificación de formato en 22 clases, una puntuación calibrada de calidad de respuesta en el rango 0-99 y detección de rechazo (refusal).

El modelo parte de una arquitectura `modern-bert` con 395.042.816 parámetros totales (aproximadamente 0,4B) y 171 tensores, incluyendo una cabeza de lectura (`readout`) congelada de 255 vías. Esta versión GGUF ha sido convertida a BF16 y cuantizada con una herramienta derivada de llama.cpp (`fencerJP/llama.cpp-glide`) aplicando una matriz de importancia de activaciones obtenida por forward hooks de PyTorch sobre 113 tensores y 128 prompts de `val_dev`.

Su relevancia práctica radica en que permite ejecutar una etapa de clasificación y filtrado de alta frecuencia con un coste computacional mínimo, actuando como Tier 1 en una cascada junto al modelo mayor `GLiDE-9B-entry-classifier`. El repositorio ofrece diez niveles de cuantización desde IQ2_XXS (147,94 MiB) hasta BF16 (755,30 MiB), lo que facilita el despliegue en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modern-bert (171 tensores, cabeza `readout` congelada de 255 vías) |
| Parametros totales | 395.042.816 (aproximadamente 0,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XS, IQ3_S, IQ4_XS, Q4_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license_name: fastino-community, license: other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es `modern-bert`, un transformer encoder con 171 tensores y una cabeza de clasificación `readout` de 255 vías que permanece congelada. El modelo está diseñado como clasificador multitarea, no como generador: produce etiquetas de dominio (15 clases), formato (22 clases), una puntuación de calidad calibrada en el rango 0-99 y una señal de detección de rechazo. La versión GGUF se generó convirtiendo primero a BF16 y aplicando después cuantización con matriz de importancia (imatrix) calculada mediante forward hooks de PyTorch sobre 113 tensores y 128 prompts de `val_dev`, lo que preserva mejor la precisión en las capas más sensibles.

El entrenamiento se realizó sobre 209.303 registros deduplicados y auditados contra fuga de datos, complementados con trayectorias SFT de ciberseguridad y programación de Kothar / Manus. Las fuentes incluyen WebOrganizer/Corpus-200B, nvidia/Nemotron-Post-Training-Dataset-v2, glaiveai/glaive-function-calling-v2, nvidia/HelpSteer2, nvidia/HelpSteer3, ToxicityPrompts/wildguard-train, Human-CentricAI/chatbot-arena-llm-refusal, LibrAI/do-not-answer y bench-llm/or-bench. El conjunto jailbreakbench/JBB-Behaviors se mantuvo estrictamente fuera del entrenamiento, reservado en `test_hidden`. Los prompts finales se obtuvieron mediante evolución RRSI, y las taxonomías completas, esquemas de clases y umbrales de cascada se documentan en `TAXONOMY_PROMPTS_DATA.txt`.

## Capacidades

- Clasificación de dominio en 15 clases sobre texto de entrada.
- Clasificación de formato en 22 clases.
- Puntuación calibrada de calidad de respuesta en escala 0-99.
- Detección de rechazo (refusal detection).
- Clasificación de texto orientada a curación y filtrado de datasets.
- Extracción de features (tag `feature-extraction` en el repositorio).
- Integración como etapa Tier 1 rápida en una cascada con el modelo GLiDE-9B.
- Servicio mediante el endpoint `/v1/systemone` de `llama.cpp-glide`, compatible con endpoints estándar.
- No soporta generación de texto libre, tool calling generativo ni razonamiento multi-paso: su función es clasificar, no conversar.

## Casos de uso

- Curación de datasets a gran escala: el modelo etiqueta cada registro con dominio, formato y calidad en una sola pasada, lo que permite filtrar y organizar corpus de cientos de miles de ejemplos con un coste mínimo por registro.
- Detección de rechazos en corpus de instrucciones: identifica respuestas de tipo refusal para separarlas de respuestas útiles antes del entrenamiento o la evaluación, usando la cabeza específica de refusal detection.
- Filtrado de toxicidad y contenido no deseado: combinado con las etiquetas de calidad y dominio, permite descartar entradas problemáticas en pipelines de preprocesamiento.
- Etapa Tier 1 de una cascada de clasificación: al ser un modelo de 0,4B, procesa el volumen bruto de entradas y solo deriva los casos ambiguos al GLiDE-9B, reduciendo el coste total de inferencia.
- Enrutamiento de consultas en producción: la clasificación de dominio y formato permite dirigir cada petición al modelo o pipeline especializado correspondiente dentro de un sistema mayor.
- Evaluación de calidad de respuestas generadas: la puntuación 0-99 sirve como señal automática para comparar candidatos, filtrar salidas de baja calidad o priorizar revisiones humanas.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ2 e IQ3 (147-192 MiB) permiten ejecutar el clasificador en CPU o en GPUs de gama baja dentro de servicios de ingesta continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 150 MiB (IQ2_XXS) hasta aproximadamente 755 MiB (BF16), según el archivo de cuantización elegido.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con memoria compartida. Para despliegues de alto throughput, A100 o H100 no son necesarias pero permiten mayor paralelismo.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluidas las de gama de entrada.
- Opciones de despliegue: `llama.cpp-glide` (fork específico con endpoint `/v1/systemone`), servidores compatibles con GGUF y, potencialmente, cualquier runtime que soporte el formato GGUF y la arquitectura modern-bert.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-entry-classifier-GGUF (este) | 395M | no disponible | Clasificación multitarea (dominio, formato, calidad, refusal) | fastino-community | GGUF, 10 cuantizaciones |
| f3nc3r/GLiDE-0.4B-entry-classifier | 395M | no disponible | Igual, pesos originales | fastino-community | Pesos sin cuantizar |
| f3nc3r/GLiDE-9B-entry-classifier-GGUF | aproximadamente 9B | no disponible | Igual, etapa Tier 2 de la cascada | fastino-community | GGUF |
| fastino/GLiDE-0.4B | 395M | no disponible | Modelo base del que deriva | fastino-community | Pesos originales |

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto libre ni mantiene conversaciones.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla antes de usarlo con entradas largas.
- Los idiomas soportados no están especificados; el entrenamiento se basa en datasets mayoritariamente en inglés, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas o mal calibradas en dominios alejados de la distribución de entrenamiento.
- Las cuantizaciones agresivas (IQ2_XXS, IQ2_XS) pueden degradar la precisión de las puntuaciones calibradas 0-99; para producción sensible conviene Q6_K o Q8_0.
- La licencia `fastino-community` es de tipo "other": es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial o redistribución.
- El modelo depende de un fork específico de llama.cpp (`fencerJP/llama.cpp-glide`) para el endpoint `/v1/systemone`; la compatibilidad con runtimes estándar puede ser parcial.
- Los umbrales de cascada y esquemas de clases están en `TAXONOMY_PROMPTS_DATA.txt`; usarlo sin respetar esos esquemas puede producir etiquetas inconsistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier-GGUF
- Modelo base (pesos originales): https://huggingface.co/f3nc3r/GLiDE-0.4B-entry-classifier
- Modelo del que deriva: https://huggingface.co/fastino/GLiDE-0.4B
- Modelo mayor de la cascada: https://huggingface.co/f3nc3r/GLiDE-9B-entry-classifier-GGUF
- Fork de llama.cpp utilizado: https://github.com/fencerJP/llama.cpp-glide
- Licencia: https://huggingface.co/fastino/GLiDE-0.4B/blob/main/LICENSE
- Taxonomías y prompts: `TAXONOMY_PROMPTS_DATA.txt` (incluido en el repositorio)
- Dataset WebOrganizer/Corpus-200B: https://huggingface.co/datasets/WebOrganizer/Corpus-200B
- Dataset nvidia/Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset nvidia/HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset nvidia/HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset ToxicityPrompts/wildguard-train: https://huggingface.co/datasets/ToxicityPrompts/wildguard-train
- Dataset Human-CentricAI/chatbot-arena-llm-refusal: https://huggingface.co/datasets/Human-CentricAI/chatbot-arena-llm-refusal
- Dataset LibrAI/do-not-answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset bench-llm/or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset jailbreakbench/JBB-Behaviors (held out): https://huggingface.co/datasets/jailbreakbench/JBB-Behaviors
