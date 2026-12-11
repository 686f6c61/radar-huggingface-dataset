# HMkumbo/blood-donation-gemma4-e4b-dpo-v3-gguf

## Resumen

blood-donation-gemma4-e4b-dpo-v3-gguf es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B, publicado por el usuario HMkumbo en Hugging Face. El modelo se ha entrenado con la técnica DPO (Direct Preference Optimization) y posteriormente se ha convertido al formato GGUF mediante Unsloth, lo que permite su ejecución en llama.cpp y herramientas compatibles. El nombre del repositorio sugiere un enfoque en el dominio de donación de sangre, aunque la model card no detalla el dataset de entrenamiento ni el objetivo concreto del ajuste.

El modelo se presenta como un vision-language model (VLM), ya que incluye un archivo de proyección multimodal (mmproj) además de los pesos principales. Con 7.518.069.290 parámetros totales (aproximadamente 7.5 mil millones), se sitúa en la categoría de modelos medianos, adecuado para despliegue en hardware de consumo mediante cuantización. La información pública disponible es muy limitada: no se especifican licencia, idiomas soportados, benchmarks ni detalles del proceso de entrenamiento.

La relevancia de este modelo radica en su formato GGUF listo para usar con llama.cpp y su naturaleza multimodal, lo que facilita su integración en aplicaciones locales. Sin embargo, la ausencia de documentación técnica detallada y de resultados de evaluación hace que su adopción en producción requiera una validación adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en Gemma 4 E4B, transformer multimodal) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, BF16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors como origen) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 E4B, un modelo transformer de aproximadamente 7.5 mil millones de parámetros. El modelo ha sido ajustado mediante DPO (Direct Preference Optimization), una técnica de alineación que optimiza las respuestas del modelo a partir de pares de preferencias, y posteriormente fusionado con LoRA (se indica "lora_merged" en los nombres de archivo). La conversión a GGUF se realizó con Unsloth, que acelera el proceso de entrenamiento y conversión.

El modelo incluye un componente multimodal: el archivo `gemma4_E4B_lora_merged16.BF16-mmproj.gguf` corresponde al proyector de visión, lo que permite el procesamiento de imágenes junto con texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron otras técnicas de alineación adicionales. El nombre del repositorio sugiere un ajuste orientado al dominio de donación de sangre, pero no se detalla el corpus utilizado.

## Capacidades

- Generación de texto conversacional, con ajuste DPO para alinear respuestas.
- Procesamiento multimodal: soporte de visión mediante el proyector mmproj, lo que permite entrada de imágenes.
- Compatibilidad con llama.cpp y llama-cpp, incluyendo `llama-cli` y `llama-mtmd-cli` para uso multimodal.
- Soporte de plantillas de chat mediante `--jinja`.
- Capacidades multilingües: no especificadas en la información disponible.
- Tool calling / function calling: no especificado en la información disponible.
- Razonamiento multi-paso y agentes: no especificado en la información disponible.
- Modo thinking: no especificado en la información disponible.

## Casos de uso

- Asistente conversacional especializado en donación de sangre: el ajuste DPO sugiere una orientación a respuestas alineadas con preferencias humanas en este dominio, útil para responder preguntas frecuentes de donantes.
- Procesamiento de imágenes en contexto sanitario: gracias al proyector multimodal, podría analizar formularios, carteles o imágenes relacionadas con campañas de donación.
- Despliegue local en estaciones de trabajo: al estar en formato GGUF con cuantización Q4_K_M, puede ejecutarse en equipos sin GPU dedicada de alta gama mediante llama.cpp.
- Integración en aplicaciones de escritorio o móviles: el formato GGUF y el tamaño de 6.3 GB del repositorio facilitan su empaquetado en herramientas locales.
- Prototipado rápido de asistentes multimodales: la disponibilidad de `llama-mtmd-cli` permite probar interacciones texto-imagen sin infraestructura compleja.
- Investigación sobre alineación DPO en dominios específicos: el modelo sirve como caso de estudio de ajuste fino con preferencias en un ámbito concreto, aunque requiere validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M, un modelo de ~7.5B parámetros requiere aproximadamente 5-6 GB de VRAM o memoria RAM unificada; en BF16, en torno a 15 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 (para BF16 o mayor throughput).
- Cabe en GPU de consumo: sí, en modelos con al menos 8 GB de VRAM usando Q4_K_M; para BF16 se recomienda 16 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-mtmd-cli), Ollama (previa conversión o importación), y cualquier runtime compatible con GGUF. No se indica soporte nativo para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Multimodal |
|---|---|---|---|---|---|
| blood-donation-gemma4-e4b-dpo-v3-gguf | 7.5B | no disponible | no disponible | GGUF | Sí (mmproj) |
| Gemma 2 9B (Google) | 9B | 8K | Gemma License | safetensors, GGUF | No |
| Llama 3.1 8B (Meta) | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | No |
| Qwen2.5-VL 7B (Alibaba) | 7B | 128K | Apache 2.0 | safetensors, GGUF | Sí |

La comparativa se basa en características generales de modelos de tamaño similar; no se dispone de datos de rendimiento específicos para el modelo evaluado.

## Limitaciones y advertencias

- Ausencia de licencia explícita: no se especifica la licencia, lo que impide determinar las restricciones de uso comercial.
- Falta de documentación sobre el dataset de entrenamiento: no se puede evaluar el sesgo ni la calidad de los datos utilizados.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar información incorrecta, especialmente en un dominio sensible como la donación de sangre.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que se desconoce su rendimiento en castellano u otras lenguas.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de aplicaciones con entradas largas.
- Modelo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.
- El ajuste DPO y el enfoque en donación de sangre no están respaldados por una evaluación publicada; se recomienda validación empírica antes de usarlo en producción.
- La naturaleza multimodal depende del archivo mmproj; sin él, el modelo funciona solo como LLM de texto.

## Enlaces

- Hugging Face: https://huggingface.co/HMkumbo/blood-donation-gemma4-e4b-dpo-v3-gguf
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime): https://github.com/ggerganov/llama.cpp
