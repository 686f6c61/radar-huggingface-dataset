# junaidalam1177/qwen2.5-0.5b-urdu-bilingual-150

## Resumen

El modelo `junaidalam1177/qwen2.5-0.5b-urdu-bilingual-150` es un checkpoint de investigación derivado de Qwen2.5-0.5B, desarrollado por Hamza bin Abdul Hannan y Junaid Alam en el marco de un proyecto de asignatura (CS 417). El objetivo es disponer de un asistente conversacional bilingüe Urdu–Inglés de tamaño reducido (494 millones de parámetros) obtenido mediante continuación de preentrenamiento (CPT) sobre un corpus bilingüe y posterior ajuste supervisado en tokens de asistente con formato ChatML.

El modelo se distribuye como checkpoint experimental del paso 150 de una ejecución separada. El propio autor indica que el checkpoint final evaluado del proyecto es el checkpoint 125 (`qwen2.5-0.5b-urdu-chat-125`), por lo que este repositorio debe considerarse una variante de demostración. La relevancia principal es práctica y educativa: muestra el coste y las limitaciones de adaptar un modelo base pequeño y predominantemente angloparlante al urdu con recursos limitados y datos mayoritariamente sintéticos.

La arquitectura es la Qwen2 de 0,5B (decoder-only transformer) sin modificaciones estructurales, con pesos exportados en safetensors (FP32 y BF16). No se dispone de datos sobre longitud de contexto nativa ni sobre esquemas de cuantización publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), modelo base `Qwen/Qwen2.5-0.5B` |
| Parámetros totales | 494.032.768 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se documentan pesos FP32 y BF16) |
| Idiomas soportados | Urdu (ur), inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen, según la model card); campo de licencia en el Hub no disponible |
| Formato de pesos | safetensors (FP32 y BF16) |

Otros metadatos técnicos:

| Parámetro | Valor |
|---|---|
| Librería | transformers (versión indicada en la model card: 5.27.1) |
| Pipeline | text-generation |
| Plantilla de chat | ChatML |
| Tamaño del repositorio | 1.0 GB |
| Revisión del modelo base | `060db649` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (revisión `060db649`) y mantiene su arquitectura sin cambios estructurales. El procedimiento consta de dos fases. Primero, continuación de preentrenamiento sobre 14.999.552 tokens con una composición del 75 % de un corpus Urdu (Assignment 1) y el 25 % de FineWeb-Edu en inglés. Segundo, ajuste completo de todos los parámetros sobre tokens de asistente en formato ChatML, con optimizador AdamW, decaimiento coseno y semilla 42.

El checkpoint corresponde al paso 150 de una ejecución iniciada desde los pesos principales del CPT. Consumió 3.000 ejemplos de un conjunto de 6.000 ejemplos barajado (3.000 por idioma), con batch efectivo de 20, learning rate máximo de 1,5e-5 y límite de longitud de 768. La mayoría de los ejemplos son sintéticos, incluidas plantillas repetidas; entre las fuentes se citan Tatoeba, UQA, XL-Sum, Urdu News, Dolly y No Robots. Se exportan pesos autónomos en BF16 con el tokenizador y la plantilla de chat originales; la generación se detiene al final del turno de chat o al final del texto, con decodificación greedy, penalización de repetición de 1,1 y límite de 384 tokens por respuesta por defecto.

Hashes SHA-256 publicados: FP32 `cc8385603a5474cda78e73b6eda4b46fdc74ddf52ac0962a04fe5bd82347673d`; BF16 `7e0bbf615ef363f13b22cf091c50a1de85df84d4f4a9b7cd006ba6d388a65092`.

## Capacidades

- Generación de texto conversacional multi-turno en urdu e inglés mediante plantilla ChatML.
- Respuesta alineada con el idioma de la petición mediante instrucción de sistema explícita.
- Capacidad limitada de corrección y seguimiento de contexto (el autor advierte de que puede perder el hilo de las correcciones).
- Traducción Urdu–Inglés: el checkpoint falló los 8 ítems de traducción del conjunto de confirmación.
- Razonamiento y matemáticas: no disponible documentación específica; dominados por el tamaño reducido del modelo base.
- Tool calling / function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Visión, audio y modo de pensamiento: no soportados.
- Capacidad multilingüe: limitada a los dos idiomas del ajuste (ur, en).

## Casos de uso

- Demostración educativa de ajuste bilingüe: útil como referencia reproducible para asignaturas o tutoriales sobre continuación de preentrenamiento y SFT con pocos recursos, dado que se documentan datos, hiperparámetros, hashes y métricas de evaluación exploratorias.
- Evaluación de técnicas de adaptación de modelos pequeños a idiomas de bajos recursos: sirve como línea base para comparar con modelos mayores (Qwen2.5-1.5B, Llama 3.2 1B) en tareas urdu.
- Generación de respuestas en urdu en prototipos de bajo coste: puede desplegarse en entornos con muy poca VRAM (se ajusta en GPU de consumo) para pruebas internas de QA conversacional, siempre con revisión humana.
- Investigación sobre contaminación y plantillas repetidas en datos sintéticos: el autor señala la repetición de formatos y el uso mayoritario de ejemplos sintéticos, lo que convierte el checkpoint en un caso de estudio útil.
- Pruebas de infraestructura de despliegue: por su tamaño (≈1 GB en safetensors), sirve para validar pipelines con transformers, TGI o vLLM antes de escalar a modelos mayores.
- Traducción asistida en revisión humana: solo como borrador inicial, dado que el checkpoint falló todos los ítems de traducción del set de confirmación; no es apto para producción sin corrección humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor documenta únicamente evaluaciones exploratorias de su propio conjunto:

| Conjunto | Urdu | Inglés | Notas |
|---|---|---|---|
| Conjunto de desarrollo | 3/32 | 15/32 | Lideró el desarrollo entre variantes comparadas |
| Conjunto de confirmación | 1/32 | 17/32 | Falló los 8 ítems de traducción |
| Conjunto de diálogo previo | 11/24 | 24/24 | Escenarios |

El modelo no ha realizado el benchmark formal de 60 prompts (Stage 4). Las mediciones corresponden al checkpoint fuente antes de la exportación a BF16 y usaron evaluación binaria asistida por modelo y ciega en paneles exploratorios pequeños; el redondeo puede alterar las salidas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP32 (494M parámetros × 4 bytes ≈ 1,98 GB en FP32; en BF16 ≈ 0,99 GB) más memoria para el KV cache y activaciones; con contexto corto se puede ejecutar completo en GPU con 2–4 GB de VRAM.
- GPU recomendadas: cualquier GPU de consumo como RTX 3060, RTX 4060 o superiores; laptops con GPU integrada de 4 GB pueden ejecutarlo en cuantización int8/int4 (no documentada para este repo).
- Cabe en GPU de consumo: sí; también en CPU (lento pero funcional) mediante PyTorch.
- Opciones de despliegue: transformers (versión 5.27.1 según la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (`endpoints_compatible`). No se documenta GGUF, llama.cpp, Ollama ni vLLM, aunque el formato Qwen2 es compatible con ellos si se convierte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-urdu-bilingual-150 | 494M | No disponible | ur, en | Apache 2.0 (heredada) | Hub, safetensors FP32/BF16 |
| Qwen/Qwen2.5-0.5B (base) | 494M | No disponible en esta ficha | Multilingüe (incluye ur parcial) | Apache 2.0 | Hub, ampliamente soportado |
| qwen2.5-0.5b-urdu-chat-125 (hermano) | 494M | No disponible | ur, en | Apache 2.0 | Hub, checkpoint final evaluado |
| Qwen/Qwen2.5-1.5B | 1,5B | No disponible en esta ficha | Multilingüe | Apache 2.0 | Hub |

El checkpoint 150 destacó en el conjunto de desarrollo frente a otras variantes del proyecto, pero el autor indica que el checkpoint 125 es el modelo final evaluado. No hay datos comparativos publicados frente a Qwen2.5-1.5B ni frente a modelos específicos de urdu (como aquellos basados en Llama o Mistral adaptados a urdu).

## Limitaciones y advertencias

- Checkpoint experimental del paso 150, no el modelo final evaluado del proyecto (checkpoint 125).
- El autor advierte explícitamente de que puede repetir prompts, perder el seguimiento de correcciones, mistraducir texto e inventar hechos con confianza.
- Falló el 100 % (8/8) de los ítems de traducción del conjunto de confirmación.
- Rendimiento en urdu significativamente peor que en inglés (1/32 frente a 17/32 en confirmación).
- Datos de entrenamiento mayoritariamente sintéticos con plantillas repetidas, lo que limita la generalización.
- No ha pasado el benchmark formal de 60 prompts (Stage 4).
- Evaluación con paneles pequeños y clasificación binaria asistida por modelo, sin validación humana a gran escala.
- El redondeo a BF16 puede cambiar las salidas respecto a las mediciones realizadas sobre el checkpoint fuente.
- Licencia: la model card indica Apache 2.0 acompañando al modelo upstream (Alibaba Cloud, 2024), pero el campo de licencia del Hub no está disponible; los datos de entrenamiento no se distribuyen y deben revisarse los términos de las fuentes antes de redistribuir.
- No apto para producción sin supervisión humana, especialmente en tareas de traducción o generación de hechos.
- Riesgo de alucinación elevado por tamaño reducido (0,5B) y ajuste limitado (3.000 ejemplos en 150 pasos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junaidalam1177/qwen2.5-0.5b-urdu-bilingual-150
- Checkpoint final del proyecto (step 125): https://huggingface.co/junaidalam1177/qwen2.5-0.5b-urdu-chat-125
- Repositorio del proyecto e informe técnico: https://github.com/HamzaHannan001/urdu-qwen-bilingual
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
