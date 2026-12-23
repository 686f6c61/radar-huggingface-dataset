# arzaan789/lfm3-1.7b-instruct-data-analyst-merge

## Resumen

LFM3 1.7B Instruct + Data Analyst Merge es una fusión de pesos (model soup) de dos ajustes finos LoRA sobre el mismo modelo base, LiquidAI/LFM3-1.7B-Base. El autor, arzaan789, combina mediante interpolación lineal con alpha 0.5 los pesos de un fine-tune de tipo instruct y otro orientado a análisis de datos, sin entrenamiento adicional. El resultado es un modelo de generación de texto de 1,7 mil millones de parámetros orientado a ejecución local.

El modelo se distribuye en formato safetensors y también incluye una cuantización GGUF Q4_K_M, lo que facilita su despliegue con llama.cpp u Ollama en equipos con recursos limitados, incluidos Mac con Apple Silicon. Los ajustes originales se entrenaron con LoRA en un Apple M2 de 8 GB de memoria unificada usando datos sintéticos y generados por plantilla, por lo que se trata de un experimento piloto y no de un modelo ajustado para benchmarks.

Su relevancia radica en que ilustra el flujo completo de personalización de un modelo pequeño: fine-tuning con LoRA en hardware de consumo, fusión de adaptadores y publicación con cuantización lista para usar. No obstante, el autor no declara resultados de benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B-Base) |
| Parametros totales | 1,7 mil millones (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repositorio; safetensors en precisión completa |
| Idiomas soportados | no disponible |
| Licencia | LFM Open Licence v1.0 (campo license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM3-1.7B-Base, cuyos detalles arquitectónicos no se especifican en la información disponible. El modelo publicado no se ha entrenado desde cero: es una fusión por interpolación lineal de pesos con alpha 0.5 (model soup) entre dos fine-tunes de la misma serie, uno de tipo instruct y otro de análisis de datos.

Cada uno de esos fine-tunes se entrenó con LoRA sobre un Apple M2 con 8 GB de memoria unificada y posteriormente se fusionó en los pesos del modelo base. Los datos de entrenamiento son pequeños, sintéticos y generados por plantilla. La fusión se realizó en CPU y no hubo entrenamiento adicional tras la combinación. El repositorio incluye además una cuantización GGUF Q4_K_M producida con llama.cpp.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Orientación a tareas de análisis de datos, heredada del fine-tune Data Analyst.
- Ejecución local en equipos de consumo, con soporte para Apple Silicon.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Análisis exploratorio asistido: el modelo puede ayudar a interpretar esquemas de datos, redactar consultas SQL o explicar resultados tabulares, aprovechando el fine-tune Data Analyst fusionado.
- Asistente local de consultas sobre datos: al ejecutarse con Ollama o llama.cpp en un portátil, permite hacer preguntas en lenguaje natural sobre conjuntos de datos sin enviar información a servicios externos.
- Generación de documentación de pipelines de datos: puede redactar descripciones de transformaciones, columnas y métricas a partir de contexto proporcionado en el prompt.
- Prototipado de chatbots instruct en local: su formato conversacional y su tamaño de 1,7B lo hacen adecuado para pruebas de concepto en equipos con 8 GB de memoria unificada.
- Educación y experimentación con fine-tuning: sirve como ejemplo reproducible de entrenamiento LoRA en Apple Silicon y fusión de adaptadores.
- Automatización de informes breves: generación de resúmenes de métricas o informes sencillos en entornos con requisitos de privacidad.
- Evaluación de técnicas de model merging: útil como caso de estudio de model soup con alpha 0.5 sobre un modelo base pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se hacen afirmaciones sobre benchmarks y que los fine-tunes son pilotos entrenados con datos sintéticos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio es de 4,6 GB e incluye safetensors y GGUF. La cuantización Q4_K_M de un modelo de 1,7B suele ocupar alrededor de 1 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. El autor entrenó los fine-tunes en un Apple M2 con 8 GB de memoria unificada.
- GPU de consumo: el modelo está etiquetado para Apple Silicon y ejecución local; la compatibilidad con GPU concretas no se detalla.
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/lfm3-1.7b-instruct-data-analyst-merge`) y llama.cpp (`./llama-cli -m model-q4_k_m.gguf`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arzaan789/lfm3-1.7b-instruct-data-analyst-merge | 1,7B (no verificado) | no disponible | LFM Open Licence v1.0 | Hugging Face (safetensors y GGUF) |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | LFM Open Licence v1.0 | Hugging Face |
| Otros modelos de 1-2B de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenamiento con datos pequeños, sintéticos y generados por plantilla: el comportamiento puede ser poco generalizable y poco fiable en dominios reales.
- El autor declara que son fine-tunes piloto y no modelos ajustados para benchmarks; no hay garantías de calidad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento en castellano.
- Longitud de contexto no disponible; no se recomienda para tareas que requieran ventanas largas.
- Licencia LFM Open Licence v1.0: es una licencia "other" con condiciones específicas; es necesario revisar el archivo LICENSE del modelo base antes de cualquier uso comercial.
- Es una obra derivada de LiquidAI/LFM3-1.7B-Base; las restricciones del modelo base se heredan.
- Al ser una fusión de pesos sin entrenamiento adicional, puede combinar comportamientos de ambos fine-tunes de forma impredecible.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/arzaan789/lfm3-1.7b-instruct-data-analyst-merge
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
