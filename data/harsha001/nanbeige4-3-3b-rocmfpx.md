# Harsha001/Nanbeige4.3-3B-ROCmFPX

## Resumen

Nanbeige4.3-3B-ROCmFPX es una cuantización en formato ROCmFPX GGUF del modelo Nanbeige/Nanbeige4.3-3B, un modelo pequeño orientado a agentes, uso de herramientas (tool calling), programación y tareas de oficina. La cuantización la publica el usuario Harsha001 (no es una release oficial de Nanbeige) y está pensada para GPUs AMD mediante el fork de llama.cpp ROCmFPX, que añade formatos de pesos específicos para Vulkan y HIP/ROCm.

El modelo base cuenta con aproximadamente 4.170 millones de parámetros según los metadatos del Hub, soporta inglés y chino, y está publicado bajo licencia Apache-2.0. La versión cuantizada ofrece dos ficheros: una variante de 8 bits (4,32 GB) recomendada por ser la más fiel al original y una de 6 bits (3,43 GB) que ahorra 0,9 GB.

La relevancia de esta ficha radica en que documenta una cuantización experimental para hardware AMD (Strix Halo, RX 7900) que aún no ha sido probada en GPU por el autor; todas las métricas publicadas provienen de ejecuciones en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; detalles no especificados en la información) |
| Parámetros totales | 4.169.800.859 (metadatos Hub) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | hasta 512K tokens en el modelo original; 32.768 tokens en el ejemplo de ejecución |
| Tipos de cuantización | ROCmFPX 8-bit (`Q8_0_ROCMFPX`) y ROCmFPX 6-bit (`Q6_0_ROCMFPX`) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (ROCmFPX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Nanbeige4.3-3B en la documentación proporcionada: no se especifica si es un transformer denso, híbrido o de otro tipo, ni datos sobre el número de tokens de entrenamiento, composición del dataset o si se aplicó RLHF o DPO.

Lo que sí se documenta es el proceso de cuantización: conversión a GGUF BF16 con `convert_hf_to_gguf.py` del fork ROCmFPX, generación de una importance matrix a partir de texto general de calibración más conversaciones de agente, y cuantización con `llama-quantize` usando escalas de tensor ROCmFPX (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) y un token embedding de tipo estándar. Una innovación destacable del formato ROCmFPX es que mantiene las activaciones en precisión completa, mientras que los formatos estándar las redondean a 8 bits; esto explica parte de la ventaja medida en CPU, aunque el autor advierte que en GPU la diferencia podría variar.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento (thinking): el modelo piensa antes de responder; se puede desactivar mediante `chat_template_kwargs` con `enable_thinking: false`.
- Soporte de tool calling / function calling, habilitado mediante la plantilla de chat propia del modelo (`--jinja` en llama-server).
- Orientado a flujos de agente y razonamiento multi-paso.
- Programación: el autor verificó la generación de una función de Fibonacci correcta en una prueba corta.
- Cálculo: el autor verificó la resolución correcta de un cálculo temporal.
- Contexto extenso (hasta 512K tokens en el modelo original, con mayor consumo de memoria).

## Casos de uso

- Agentes de automatización de oficina: el modelo está diseñado explícitamente para "office work" y tool calling, por lo que puede orquestar llamadas a APIs y herramientas en flujos de trabajo administrativos.
- Asistentes de programación locales: con soporte de tool calling y generación de código verificada, puede integrarse en editores o pipelines de desarrollo sobre hardware AMD.
- Despliegue en hardware AMD (Strix Halo, RX 7900): el formato ROCmFPX está pensado para GPUs AMD vía Vulkan o HIP/ROCm, lo que permite ejecutar el modelo en equipos donde llama.cpp estándar no aprovecha los formatos específicos.
- Chat conversacional multi-turno: el modelo base soporta hasta 512K tokens de contexto, adecuado para conversaciones largas o análisis de documentos extensos (con el consiguiente consumo de memoria).
- Razonamiento con modo thinking para tareas que requieren pasos intermedios: útil en resolución de problemas matemáticos o lógicos donde el modelo debe "pensar" antes de responder.
- Experimentación e investigación en cuantización: los ficheros publicados incluyen métricas de fidelidad (same top, KLD) frente al modelo BF16, lo que los convierte en material útil para estudiar el impacto de formatos de cuantización en GPUs AMD.
- Procesamiento bilingüe inglés-chino: aplicaciones de traducción o atención al cliente en mercados que requieran ambos idiomas.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización medidas en CPU frente al modelo BF16 original (40 chunks de 512 tokens, dos textos: conversaciones de agente con tool calls y WikiText-2):

| Formato | Tamaño | Agente: same top | Agente: KLD | Wiki: same top | Wiki: KLD |
|---|---:|---:|---:|---:|---:|
| ROCmFPX 8-bit (este repo) | 4,32 GB | 97,2% | 0,015 | 95,2% | 0,013 |
| Q8_0 estándar | 4,43 GB | 95,9% | 0,049 | 95,3% | 0,023 |
| ROCmFPX 6-bit (este repo) | 3,43 GB | 93,9% | 0,072 | 93,5% | 0,029 |
| Q6_K estándar | 3,42 GB | 90,6% | 0,184 | 89,7% | 0,062 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica que no hay versión 4-bit ROCmFPX porque sus variantes 4-bit (2,6 a 3,1 GB) coincidían con el original en solo el 82%-88% de tokens, frente al 85%-87% de `Q4_K_M` estándar (2,57 GB).

## Requisitos de hardware

- VRAM estimada: 4,32 GB para el fichero de 8 bits y 3,43 GB para el de 6 bits (tamaño de los pesos; hay que añadir el consumo del contexto y las activaciones).
- GPU recomendadas: el formato está orientado a AMD (Vulkan y HIP/ROCm); el ejemplo de compilación menciona `gfx1151` (Strix Halo) y `gfx1100` (RX 7900). No se han probado en GPU según el autor.
- Compatibilidad con GPU de consumo: los tamaños de 3,4-4,3 GB caben en GPUs de consumo con 8 GB o más de VRAM, aunque no hay pruebas publicadas en GPU.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (build `main` del 16 de diciembre de 2026 o posterior, commit `2016dcf9a`). llama.cpp estándar, LM Studio y Ollama no pueden cargar estos ficheros.
- Latencia y throughput: no disponibles (no se han medido en GPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ROCmFPX (este repo) | ~4,17B | hasta 512K | Apache-2.0 | GGUF ROCmFPX | Cuantización para AMD, no probada en GPU |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | hasta 512K | Apache-2.0 | safetensors/BF16 | Modelo original; referencia de calidad |
| Cuantizaciones GGUF estándar del mismo modelo (Q8_0, Q6_K, Q4_K_M) | ~4,17B | hasta 512K | Apache-2.0 | GGUF estándar | Compatibles con llama.cpp, LM Studio y Ollama; métricas de fidelidad inferiores según el autor |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No probado en GPU AMD: todas las métricas y pruebas provienen de CPU; el rendimiento real en GPU puede diferir.
- Requiere una build específica del fork HV3002/ROCmFPX (commit `2016dcf9a` o posterior). Builds anteriores cargan mal la segunda pasada de capas y producen salida incorrecta.
- Incompatible con llama.cpp estándar, LM Studio y Ollama.
- El fichero de 6 bits se llama `Q6_K` por conveniencia de listado en Hugging Face, pero sus pesos son del tipo `Q6_0_ROCMFPX`, no `Q6_K` estándar.
- No es una release oficial de Nanbeige; el crédito del modelo corresponde a sus autores.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- El contexto de hasta 512K tokens requiere memoria adicional significativa.
- El modo thinking está activado por defecto; debe desactivarse explícitamente si no se desea.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Nanbeige4.3-3B-ROCmFPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
