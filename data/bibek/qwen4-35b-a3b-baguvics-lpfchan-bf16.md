# Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16

## Resumen

Qwen4-35B-A3B-Baguvics-LPFchan-BF16 es un checkpoint comunitario publicado por el usuario Bibek que fusiona el modelo base Qwen/Qwen4-35B-A3B con dos adaptadores LoRA orientados a corregir la consistencia lingüística: Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA y LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. El objetivo declarado es reducir la aparición de caracteres chinos no intencionados y los cambios de idioma en respuestas en coreano, manteniendo las capacidades multilingües del modelo original.

El modelo conserva la arquitectura Mixture of Experts (MoE) del Qwen4-35B-A3B, con pesos almacenados en BF16 y una ventana de contexto multimodal (pipeline image-text-to-text). La fusión aplica los adaptadores directamente sobre los pesos, de modo que no es necesario cargar LoRA por separado en tiempo de inferencia. Los metadatos del Hub indican 56.823.261.843 parámetros totales en el repositorio, con un tamaño de 113,7 GB y 33 archivos de pesos.

Es relevante porque ejemplifica el patrón de correcciones comunitarias sobre modelos MoE grandes para aplicaciones en idiomas distintos del inglés y del chino, un problema recurrente cuando se despliegan modelos asiáticos en producción en coreano, japonés u otros idiomas con influencia léxica china.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas de atención lineal y atención completa intercaladas |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint almacenado en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | multilingüe (etiqueta `multilingual`); evaluación interna en coreano e inglés; idiomas concretos no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos de pesos, 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 40 capas de lenguaje en las que cada cuarta capa utiliza atención completa y las tres restantes atención lineal, patrón que se repite diez veces. Esto da lugar a 150 matrices de atención lineal y 40 matrices de atención completa. Sobre esa base se fusionan dos adaptadores LoRA: Baguvics actualiza 190 matrices de proyección (rank 16) en las capas de atención, y LPFchan actualiza la cabeza de salida (output head) con un adaptador de rank 37. En total, 191 matrices resultan modificadas y 1.275 tensores permanecen idénticos byte a byte respecto al modelo original.

La fusión se realizó sumando cada actualización LoRA en FP32 sobre el peso base y redondeando una sola vez a BF16, con escala 1.0 para ambos adaptadores. No se documenta un entrenamiento adicional del modelo fusionado ni datos de preentrenamiento, RLHF o DPO específicos de este checkpoint; las innovaciones técnicas se limitan al procedimiento de merge y a la verificación de integridad de los pesos (checksums SHA256 de los 33 archivos).

## Capacidades

- Generación de texto multilingüe, con especial énfasis en consistencia del coreano y del inglés.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base.
- Modo de razonamiento con etiquetas think, activable y desactivable (la evaluación interna se realizó en ambos modos).
- Comprensión y generación de chino (el modelo no elimina el chino; solo reduce su aparición no intencionada en respuestas en coreano).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio u otras modalidades: no disponible (solo se confirma image-text-to-text).

## Casos de uso

- Atención al cliente en coreano: el checkpoint está diseñado para evitar mezclas de caracteres chinos en respuestas en coreano, lo que reduce correcciones manuales y errores de percepción en chats de soporte multi-turno.
- Asistentes de documentación técnica en inglés y coreano: la evaluación interna con 1.200 respuestas en inglés y 1.600 en coreano sin mezcla no intencionada lo hace adecuado para generación de documentación bilingüe.
- Procesamiento de consultas agrícolas o de dominio especializado en coreano: el autor probó 200 prompts agrícolas en coreano; el modelo maneja terminología con hanja cuando es contextualmente apropiada.
- Pipelines de generación con imagen y texto: al heredar el pipeline image-text-to-text del Qwen4-35B-A3B, puede usarse para descripción de imágenes o extracción de información visual con salida en coreano o inglés.
- Despliegue en entornos con soporte de transformers y Qwen4 MoE: al estar los adaptadores fusionados, se carga como un único checkpoint sin necesidad de gestionar LoRA en producción.
- Evaluación comparativa de correcciones comunitarias: sirve como referencia para medir el impacto de merges LoRA sobre consistencia lingüística en modelos MoE grandes.
- Aplicaciones con modo de razonamiento: el soporte de etiquetas think permite activar o desactivar el razonamiento según el coste de latencia aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta una evaluación interna de consistencia lingüística:

| Idioma | Thinking | Generaciones | Respuestas con caracteres Han | Mezcla de chino no intencionada |
|---|---|---:|---:|---:|
| Coreano | Off | 800 | 0 | 0 |
| Coreano | On | 800 | 2 | 0 |
| Inglés | Off | 600 | 0 | 0 |
| Inglés | On | 600 | 0 | 0 |
| **Total** | | **2.800** | **2** | **0** |

Los dos casos con caracteres Han corresponden a la misma consulta en coreano bajo dos semillas distintas y se clasificaron como hanja contextualmente apropiada (el carácter 株 para aclarar el término coreano 주). No se reportan métricas de retención de capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible en la información proporcionada; con 56,8 mil millones de parámetros en BF16, el peso completo ocupa aproximadamente 113,7 GB, por lo que la inferencia en BF16 requiere GPUs de gran memoria o sharding.
- GPU recomendadas: no disponible; por tamaño, el despliegue en BF16 encaja en configuraciones multi-GPU (A100 80GB, H100 80GB) o en GPUs con suficiente memoria agregada.
- Compatibilidad con GPU de consumo: no confirmada; el checkpoint en BF16 no cabe en una RTX 4090 (24 GB) sin cuantización, y no se documentan versiones cuantizadas.
- Opciones de despliegue: transformers con soporte de Qwen4 MoE; el autor indica que se siga la guía de carga del modelo upstream. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Baguvics-LPFchan-BF16 | 56,8B totales (activos no disponibles) | no disponible | Apache 2.0 | Merge comunitario con corrección de consistencia lingüística |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | Modelo base original; sin corrección de mezcla de idiomas |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | adaptador LoRA | no disponible | no disponible | Adaptador sobre atención; requiere carga separada |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador LoRA | no disponible | no disponible | Adaptador sobre output head; requiere carga separada |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue comprendiendo y generando chino; pueden aparecer hanja, nombres propios, citas o texto en chino solicitado explícitamente.
- Los resultados de consistencia provienen de un conjunto de pruebas interno; en otros prompts pueden darse cambios de idioma no intencionados y repeticiones.
- La cabeza de salida se almacena en BF16, mientras que en las pruebas se calculó la proyección final en FP32; los resultados pueden variar según el motor de inferencia, la precisión, la plantilla de chat y los ajustes de decodificación.
- No se ha evaluado la retención de capacidades generales tras el merge; solo se midió consistencia lingüística.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Requiere un runtime con soporte de Qwen4 MoE y revisar el código incluido antes de habilitar ejecución remota; existen notas sobre elección de tokenizador de referencia o de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bibek/Qwen4-35B-A3B-Baguvics-LPFchan-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modificaciones: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/blob/main/MODIFICATIONS.md
- Checksums: https://huggingface.co/Bibek/Qwen4-35B-A3B-Korean-Language-Fix-BF16/blob/main/SHA256SUMS
