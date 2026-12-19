# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-GGUF

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-GGUF es una conversión a formato GGUF de un modelo de lenguaje de 2,52 mil millones de parámetros derivado de la familia MiniCPM5, publicada por el usuario Lucasgitguy-co. Se trata de un fine-tune del modelo MiniCPM5-2B-Pi-Arete-f04bd1bc que, a su vez, ha sido modificado con la herramienta Oathburn (de Oathbreaker-AI) para eliminar aproximadamente la mitad de los rechazos residuales del modelo base, dando lugar a una variante etiquetada como abliterated y uncensored.

El interés de esta publicación es doble: por un lado, ofrece pesos cuantizados en Q4_K_M (1,56 GB) y Q8_0 (2,68 GB) listos para su uso en llama.cpp y Ollama, lo que facilita la inferencia local en hardware de consumo; por otro, documenta el proceso de conversión y cuantización realizado con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. El modelo está orientado a generación de texto conversacional en inglés y se distribuye bajo licencia Apache 2.0.

La ficha se limita a los datos disponibles en la información proporcionada: no hay resultados de benchmarks publicados para esta conversión GGUF, y los datos de entrenamiento, contexto y arquitectura del modelo base no están detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia MiniCPM5) |
| Parametros totales | 2.516.756.480 (2,52 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base MiniCPM5-2B en la documentación proporcionada. Se sabe que el modelo original es un fine-tune de MiniCPM5-2B-Pi-Arete-f04bd1bc, y que la variante oathburn se obtuvo aplicando la herramienta Oathburn (Oathbreaker-AI), que según la model card elimina aproximadamente la mitad de los rechazos residuales del modelo. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La conversión a GGUF se realizó desde el modelo en bf16 con el script `convert_hf_to_gguf.py` (commit `ad9d9e8`) y la cuantización con `llama-quantize` (Homebrew llama.cpp 1.2.0), sin matriz de importancia (importance matrix). El autor indica que solo probó el archivo Q4_K_M en `llama-cli` con dos prompts (una pregunta simple y un caso de lock picking), y que las métricas de rechazo y GSM8K mencionadas corresponden al modelo bf16, no a la conversión GGUF.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno según el pipeline `text-generation` y la etiqueta `conversational`.
- Modo de razonamiento (thinking): la plantilla de chat activa el razonamiento por defecto en llama.cpp; puede desactivarse con `--reasoning off` para obtener respuestas directas.
- Comportamiento menos restrictivo que el modelo base: la variante oathburn reduce los rechazos residuales, lo que permite respuestas a peticiones que el modelo original rechazaría.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo `language: en`.

## Casos de uso

- Inferencia local en equipos de consumo: con el archivo Q4_K_M de 1,56 GB, el modelo puede ejecutarse en GPU con 4-6 GB de VRAM o incluso en CPU mediante llama.cpp u Ollama, lo que lo hace adecuado para prototipos y pruebas en portátiles.
- Asistentes conversacionales sin filtros en entornos de investigación: la variante oathburn permite estudiar el comportamiento de modelos abliterated en tareas de red teaming, evaluación de sesgos y análisis de seguridad de LLM.
- Generación de texto en pipelines de CI/CD o scripts: la disponibilidad de binarios GGUF y la compatibilidad con `llama-cli` y Ollama facilitan la integración en herramientas de línea de comandos.
- Experimentación con cuantización: el repositorio incluye dos niveles de cuantización (Q4_K_M y Q8_0), útil para comparar calidad frente a tamaño en un modelo de 2,5 B de parámetros.
- Evaluación de fine-tunes comunitarios: sirve como caso de estudio de la cadena de conversión bf16 → GGUF y de la aplicación de técnicas de abliteration sobre modelos pequeños.
- Chat de propósito general en inglés: para preguntas y respuestas simples o conversaciones cortas donde no se requiera contexto largo ni capacidades avanzadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de rechazo y GSM8K para el modelo bf16 en la card principal, pero no se incluyen valores numéricos en la información proporcionada, y el autor aclara que esas cifras no corresponden a la conversión GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB para Q4_K_M (1,56 GB de pesos más overhead de contexto) y 3,5-4,5 GB para Q8_0 (2,68 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) para Q4_K_M; para Q8_0 se recomienda al menos 6 GB. También puede ejecutarse en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, tanto Q4_K_M como Q8_0 caben en GPUs de gama media con 6-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...`), y cualquier runtime compatible con GGUF (llama-cpp-python, LM Studio, etc.). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-GGUF (este) | 2,52 B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Variante abliterated, solo inglés |
| MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn | 2,52 B | no disponible | Apache 2.0 | bf16 (safetensors) | Modelo fuente de esta conversión |
| MiniCPM5-2B-Pi-Arete-f04bd1bc | 2,52 B | no disponible | no disponible | no disponible | Modelo base del fine-tune |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría (por ejemplo, otros modelos de 2-3 B en GGUF). La comparativa se limita a la relación de derivación entre los tres modelos de la cadena.

## Limitaciones y advertencias

- El modelo está entrenado y orientado únicamente al inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Al ser una variante abliterated/uncensored, puede generar contenido que otros modelos rechazarían; esto implica riesgos en producción si no se aplican filtros externos.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados para esta conversión GGUF.
- La model card no documenta la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- El autor solo probó el archivo Q4_K_M con dos prompts; no hay validación exhaustiva de la calidad de las cuantizaciones.
- La cuantización se realizó sin importance matrix, lo que puede degradar ligeramente la calidad frente a cuantizaciones con imatrix.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune intermedio deberían verificarse por separado si se requiere cumplimiento estricto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-GGUF
- Modelo fuente (oathburn): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn
- Modelo base del fine-tune: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Herramienta Oathburn (Oathbreaker-AI): https://github.com/Oathbreaker-AI/oathburn
