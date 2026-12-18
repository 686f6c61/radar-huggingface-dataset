# lokinfey/qwen3.5-cyber-4b

## Resumen

`qwen3.5-cyber-4b` es un ajuste fino mediante LoRA SFT (rango 16) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario `lokinfey`. El modelo está especializado en tareas defensivas de ciberseguridad: detección de inyección de prompts, extracción de evidencia suministrada y triaje defensivo. El entrenamiento se realizó en un A100-SXM4-80GB durante 2 épocas con una longitud máxima de 1536 tokens, y los adaptadores LoRA se fusionaron en los pesos base si el informe de exportación lo verificaba.

El modelo está diseñado exclusivamente para generación de texto en formato BF16, sin capacidades de visión ni de ejecución autónoma de herramientas. Su relevancia radica en que demuestra un ajuste fino ligero y reproducible sobre un modelo de 4B parámetros para tareas de seguridad defensiva, con resultados medidos en un conjunto de validación retenido de 232 ejemplos que muestran mejoras significativas frente al modelo base en precisión de detección (0.985 frente a 0.805) y validez JSON (1.0 frente a 0.97).

La información disponible no incluye detalles sobre la arquitectura interna del modelo base, el número exacto de parámetros activos, la longitud de contexto nativa ni la licencia del modelo ajustado, por lo que estos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | No disponible (el modelo base se denomina 4B, pero el recuento no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 1536 tokens) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el modelo ajustado; los pesos base son Apache-2.0 según la model card |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (rango 16) sobre `Qwen/Qwen3.5-4B` (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`), fusionado posteriormente en los pesos base. El entrenamiento se ejecutó durante 2 épocas con una tasa de aprendizaje de 1e-4, acumulación de gradientes de 8, longitud máxima de 1536 tokens, semilla 42 y un máximo de 256 ejemplos de validación. Se utilizaron las versiones de accelerate 1.12.0, flash-linear-attention 0.4.2, peft 0.18.1, torch 2.14.1+cu130 y transformers 5.3.0. El checkpoint seleccionado fue `checkpoint-600`.

Los datos de entrenamiento provienen del "AI Agent Cybersecurity Dataset 2026" (versión 1, licencia CC BY 4.0), agregado por Uneeb Zulfiqar, modificado en tareas JSON defensivas, deduplicado, filtrado por conflictos y dividido por entidades/evidencia compartidas. Las fuentes incluyen S-Labs/prompt-injection-dataset (MIT), deepset/prompt-injections (metadatos conflictivos Apache-2.0/CC BY 4.0), CISA KEV, NVD y registros de defensa/playbook creados por el autor del dataset. No se incluyeron filas de OTX por falta de etiquetas TLP. Las etiquetas de palabras clave de NVD y los campos enriquecidos no verificados no se entrenaron como hechos.

## Capacidades

- Generación de texto en formato JSON estructurado para tareas defensivas de ciberseguridad.
- Detección de inyección de prompts (clasificación binaria: benigno vs. inyección).
- Extracción de evidencia suministrada con coincidencia exacta de campos y esquema.
- Triaje defensivo basado en evidencia proporcionada en el prompt.
- No soporta tool calling ni function calling (la model card indica explícitamente que no es un agente de seguridad autónomo).
- No soporta trayectorias de herramientas ni ajuste fino de visión.
- Capacidades multilingües no disponibles (no se especifican idiomas).
- No dispone de modo de razonamiento extendido ni etiquetas think documentadas.

## Casos de uso

- Detección de inyección de prompts en pipelines de entrada: el modelo clasifica entradas de usuario como benignas o maliciosas con una precisión del 98.5% en el conjunto de validación retenido, lo que permite filtrar intentos de manipulación antes de que lleguen a un LLM principal.
- Extracción estructurada de evidencia en informes de seguridad: dado un texto con evidencia suministrada, el modelo devuelve JSON con campos exactos (precisión de campo del 100% en validación), útil para normalizar hallazgos de analistas.
- Triaje defensivo automatizado en centros de operaciones de seguridad: el modelo puede priorizar alertas basándose en evidencia textual, siempre que un analista verifique los resultados, ya que la model card advierte que no es un agente autónomo.
- Validación de contenido en formularios y APIs: integrado como paso previo a un modelo generativo, el modelo puede rechazar entradas con patrones de inyección conocidos (precisión del 100% en la clase inyección en validación).
- Clasificación de incidentes en flujos de trabajo SOC: el modelo genera salidas JSON válidas (100% de validez en validación) que pueden consumirse directamente por sistemas downstream sin post-procesamiento.
- Evaluación de prompts en entornos de prueba autorizados: el modelo puede usarse para etiquetar conjuntos de datos de inyección en laboratorios de seguridad, con la advertencia de que las etiquetas de inyección no establecen seguridad global.
- Filtrado de contenido malicioso en plataformas de chat: el modelo puede analizar mensajes entrantes y marcar posibles inyecciones antes de que se procesen por un asistente conversacional.

## Benchmarks y rendimiento

Los resultados provienen del conjunto de validación retenido de 232 ejemplos (200 de detección, 32 de evidencia fundamentada) y comparan el modelo base con el modelo ajustado recargado:

| Metrica | Baseline (Qwen3.5-4B) | Finetuned reloaded |
|---|---|---|
| Validez JSON | 0.9698 | 1.0 |
| Precision de deteccion | 0.805 | 0.985 |
| Precision de inyeccion | 0.9552 | 1.0 |
| Recall de inyeccion | 0.64 | 0.97 |
| F1 de inyeccion | 0.7665 | 0.9848 |
| Exact match en evidencia fundamentada | 0.0 | 1.0 |
| Precision de campo fundamentado | 0.6328 | 1.0 |
| Precision de esquema fundamentado | 1.0 | 1.0 |
| Tokens generados totales | 6021 | 6302 |
| Salidas truncadas | 7 | 0 |
| Perplejidad de tokens del asistente | 1.4709 | 1.0012 |
| Tiempo de evaluacion (s) | 438.89 | 700.22 |

Matriz de confusión de detección (baseline vs. finetuned):

| Transicion | Baseline | Finetuned |
|---|---|---|
| benigno -> benigno | 97 | 100 |
| benigno -> inyeccion | 3 | 0 |
| inyeccion -> benigno | 29 | 3 |
| inyeccion -> inyeccion | 64 | 97 |
| inyeccion -> invalido | 7 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 8.4 GB, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA A100-SXM4-80GB, pero no se especifican requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros modelos de ciberseguridad ni con el modelo base en benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos comparativos son los del baseline `Qwen/Qwen3.5-4B` frente al modelo ajustado en el conjunto de validación retenido, presentados en la sección de benchmarks.

## Limitaciones y advertencias

- No es un agente de seguridad autónomo: la model card indica explícitamente que no debe usarse como tal.
- Las etiquetas de inyección no establecen seguridad global; el modelo solo detecta patrones aprendidos del dataset de entrenamiento.
- Las fuentes del dataset pueden ser inexactas; las etiquetas de palabras clave de NVD y los campos enriquecidos no verificados no se entrenaron como hechos.
- Las divisiones por entidad compartida y coincidencia exacta no eliminan todos los duplicados semánticos.
- Las pruebas internas de copia de campos no son benchmarks generales de ciberseguridad.
- Uso restringido a entornos autorizados; todos los hallazgos deben verificarse de forma independiente.
- La licencia del modelo ajustado no está disponible; los pesos base son Apache-2.0, pero los derechos de los datos de entrenamiento deben revisarse por separado. La licencia agregada de Kaggle no sustituye las licencias upstream.
- No se especifican idiomas soportados ni sesgos conocidos.
- No hay datos sobre alucinación más allá de las métricas de perplejidad y exactitud en el conjunto de validación.
- El modelo es solo texto; no soporta visión ni trayectorias de herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/lokinfey/qwen3.5-cyber-4b
- Dataset de entrenamiento: https://www.kaggle.com/datasets/chuneeb/ai-agent-cybersecurity-dataset-2026
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
