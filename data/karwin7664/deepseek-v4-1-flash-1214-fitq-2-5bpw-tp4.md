# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4 es un checkpoint cuantizado del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización con trellis que el autor describe como portable entre distintas arquitecturas de hardware. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de DeepSeek, y esta variante ha sido convertida con un presupuesto objetivo de 4 GPU de 64 GiB (256 GiB totales) y KV cache en bf16.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware más modesto que el requerido por los pesos originales. El checkpoint cuantizado ocupa 232,41 GB a 2,50 bits por peso (bpw) y está pensado para contextos de hasta 128k tokens. Es importante señalar que el repositorio excluye las tablas Engram del modelo base (unos 203 GB de tablas de lookup n-gram en fp8), por lo que la inferencia real requiere descargar también los shards 47 y 48 del repositorio original.

El modelo se publica bajo licencia MIT, heredada del modelo base, y la librería de ejecución es `fitq`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y de nicho, orientada a usuarios con hardware específico (4×64 GiB) interesados en formatos de cuantización portables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura interna no especificados en la model card) |
| Parametros totales | no disponible (el tamaño del checkpoint cuantizado es de 232,41 GB a 2,50 bpw, pero no se indica el número de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k tokens (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,50 bpw efectivos; KV cache en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.fitq` (formato propietario FITQ 1.0; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 en la información proporcionada. La model card del checkpoint cuantizado indica que el pipeline es image-text-to-text, lo que confirma que se trata de un modelo multimodal capaz de procesar imágenes y texto. El checkpoint es una derivación cuantizada del modelo original, no un modelo entrenado desde cero.

El proceso de conversión se realizó en "EPYC2 FITQ Model Factory" usando un fork público de FITQ para Volta (wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq, Apache-2.0). La cuantización se llevó a cabo con el modo `--quality fast` y un presupuesto de VRAM de 4×64 GiB (256 GiB totales) con KV en bf16. El autor indica que la calibración y captura de activaciones se realizó aplicando las tablas Engram originales sin pérdida, aunque dichas tablas no se incluyen en el repositorio. La verificación de integridad (`fitq verify PASS`) confirma la validez del checkpoint con un SHA-256 publicado en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline conversational).
- Procesamiento de imágenes y texto (image-text-to-text), lo que permite tareas de visión-lenguaje.
- Razonamiento y generación de código: capacidades inferidas del modelo base DeepSeek, aunque no se detallan explícitamente en la model card.
- Soporte de contexto largo: hasta 128k tokens según el objetivo de conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128k tokens, lo que permite mantener historiales largos de interacción e incorporar imágenes enviadas por el usuario (capturas, documentos, fotos de productos) para resolver consultas. Es adecuado porque combina visión y texto en un mismo pipeline.
- **Análisis de documentos con imágenes**: procesamiento de facturas, formularios o capturas de pantalla junto con texto asociado, aprovechando la ventana de 128k tokens para incluir múltiples páginas o documentos en una misma sesión.
- **Asistentes de código con contexto visual**: generación y revisión de código a partir de diagramas de arquitectura, capturas de errores o interfaces de usuario, integrando la información visual en el razonamiento del modelo.
- **Generación de descripciones y metadatos**: etiquetado automático de imágenes con descripciones detalladas y metadatos estructurados, útil en catálogos de productos o gestión de activos digitales.
- **Investigación y prototipado en hardware limitado**: el formato FITQ 1.0 permite ejecutar el modelo en configuraciones de 4×64 GiB (por ejemplo, 4×A100 80GB o 4×RTX 4090 con cuantización adicional), lo que facilita la experimentación con modelos multimodales grandes sin acceso a clústeres de mayor escala.
- **Despliegue portable entre arquitecturas**: al ser un formato hardware-neutral, el mismo checkpoint `.fitq` puede ejecutarse en CUDA (sm_70 a sm_120) y Apple Metal sin reconversión, lo que simplifica la portabilidad entre entornos de desarrollo y producción.
- **Evaluación de cuantización**: como checkpoint de referencia para estudiar el impacto de la cuantización trellis a 2,5 bpw en tareas multimodales, comparando con el modelo base en fp8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: 4×64 GiB (256 GiB totales) según el presupuesto objetivo de conversión, con KV cache en bf16. El checkpoint cuantizado ocupa 232,41 GB en disco.
- **GPU recomendadas**: configuraciones de 4 GPU con 64 GiB o más por unidad. El autor menciona compatibilidad con CUDA sm_70+ (Volta V100), sm_80+ (Ampere A100), sm_86 (RTX 30), sm_89 (RTX 40), sm_90 (Hopper H100), sm_100 (Blackwell) y sm_120 (RTX 50), además de Apple Metal.
- **¿Cabe en consumer GPU?**: no en una sola GPU consumer; requiere al menos 4 GPU de 64 GiB. No cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) de forma individual.
- **Opciones de despliegue**: librería `fitq` (formato `.fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible. El autor indica que el formato es portable entre runtimes CUDA y Metal.
- **Latencia y throughput**: no disponibles.
- **Nota importante**: el repositorio no incluye las tablas Engram (~203 GB en fp8), que deben descargarse por separado del modelo base (shards 47 y 48). Esto incrementa el requisito de almacenamiento total a aproximadamente 435 GB.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con modelos de la misma categoría, ya que no se han proporcionado benchmarks ni especificaciones detalladas del modelo base. A continuación se indica lo que se conoce:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4 | no disponible | 128k | MIT | `.fitq` (2,5 bpw) | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | safetensors (fp8) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos (mismo tamaño o misma tarea) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- **Dependencia de tablas externas**: el checkpoint no es autocontenido; requiere descargar los shards 47 y 48 del modelo base (~203 GB en fp8) para las tablas Engram. Sin ellos, la inferencia no es funcional.
- **Formato propietario**: el formato `.fitq` no es estándar (no es safetensors ni GGUF) y requiere la librería `fitq` y sus runtimes compatibles. La adopción en herramientas habituales (vLLM, llama.cpp, Ollama) no está documentada.
- **Madurez del proyecto**: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; se trata de una publicación reciente y de nicho sin validación comunitaria.
- **Riesgo de alucinación**: no se dispone de datos específicos sobre el comportamiento del modelo cuantizado en tareas de generación; la cuantización a 2,5 bpw puede degradar la calidad respecto al modelo base, aunque el autor indica que la calibración fue sin pérdida.
- **Sesgos conocidos**: no disponibles en la información proporcionada.
- **Limitaciones de idioma**: los idiomas soportados no están disponibles; no se puede confirmar el rendimiento en castellano.
- **Restricciones de licencia**: licencia MIT, que permite uso comercial con atribución; no obstante, se recomienda revisar los términos completos del modelo base y del formato FITQ (Apache-2.0 para el fork de Volta).
- **Requisitos de hardware elevados**: 4×64 GiB de VRAM más ~435 GB de almacenamiento total (checkpoint + tablas Engram), lo que limita su despliegue a entornos con infraestructura específica.
- **Contexto**: el objetivo de conversión es 128k tokens, pero no se especifica si el modelo base soporta contextos mayores o si la cuantización afecta a la ventana efectiva.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Archivo de verificación: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-2.5bpw-tp4/blob/main/LICENSE
