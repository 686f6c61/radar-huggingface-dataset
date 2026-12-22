# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen

Alpie-Seed-9B-ROCmFPX es una cuantización en formato GGUF del modelo Alpie Seed 9B de 169Pi AI, publicada por el usuario Harsha001 y orientada a GPUs AMD mediante el fork de llama.cpp denominado ROCmFPX (compatible con Vulkan y HIP/ROCm). El modelo base es un vision-language de aproximadamente 8,95 mil millones de parámetros, post-entrenado mediante SFT y GRPO a partir de Qwen3.5-9B, con capacidades de razonamiento, generación de código y comprensión de imágenes en inglés y diez idiomas de India.

El repositorio ofrece dos cuantizaciones: una de 8 bits (9,3 GB) y otra de 6 bits (7,4 GB), junto con un codificador visual en F16 (0,9 GB) necesario para el procesamiento de imágenes. La relevancia de esta ficha radica en que documenta una cuantización experimental para hardware AMD (Strix Halo, RX 7900), con métricas de divergencia KL frente a BF16 medidas con llama-perplexity, y con la advertencia explícita de que los archivos no han sido probados todavía en hardware AMD real.

Es importante señalar que el autor ha anunciado la eliminación de los archivos del repositorio en un plazo de una a dos semanas desde el 13 de diciembre de 2026, manteniendo el README como documentación. Para uso en producción se recomienda acudir a los archivos oficiales de 169Pi AI en formatos estándar de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con proyecciones gated DeltaNet (attention/SSM) y módulo de visión; derivada de Qwen3.5-9B |
| Parametros totales | 8.953.803.512 (~8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecución con `-c 32768`) |
| Tipos de cuantizacion | ROCmFPX Q8_0 (8 bits) y Q6_0_ROCMFPX (6 bits); codificador visual F16 |
| Idiomas soportados | en, hi, bn, mr, gu, te, ml, pa, kn, or, ta |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tipos propietarios ROCmFPX) + mmproj GGUF F16 para visión |

## Arquitectura y entrenamiento

El modelo base Alpie Seed 9B procede de 169Pi AI y está post-entrenado desde Qwen3.5-9B mediante SFT y GRPO (Group Relative Policy Optimization). La arquitectura incluye proyecciones gated DeltaNet, identificadas en la model card por los tensores `attn_gate`, `ssm_out`, `ssm_alpha` y `ssm_beta`, lo que indica un diseño híbrido entre atención y state space models. El pipeline declarado es image-text-to-text, con un codificador visual separado en F16.

La cuantización ROCmFPX almacena una escala por bloque de pesos como float de 8 bits con paso mínimo fijo, lo que penaliza bloques de pesos pequeños. Con la variable `LLAMA_ROCMFPX_TENSOR_SCALE=1`, el cuantizador multiplica cada matriz por una potencia de dos y guarda la inversa como `<name>.scale`, que el fork vuelve a aplicar tras el producto matricial. Un fallo corregido el 7 de noviembre de 2026 (commit `abdbcde56`) hacía que el cuantizador omitiera las proyecciones gated DeltaNet, dejándolas imprecisas incluso en 8 bits; tras la corrección, la divergencia KL frente a BF16 bajó de 0,0024 a 0,00039 en 8 bits y de 0,0064 a 0,0025 en 6 bits. El proceso de cuantización empleó una importance matrix generada sobre texto de calibración general en fragmentos de 512 tokens, con `--imatrix` y tipos estándar Q8_0/Q6_K para embeddings y matriz de salida.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (bloque de pensamiento antes de la respuesta; etiquetas think).
- Comprensión de imágenes: descripción y análisis de imágenes mediante el codificador visual `mmproj-Alpie-Seed-9B-F16.gguf`.
- Razonamiento multi-paso y resolución de problemas.
- Generación y asistencia de código.
- Capacidades multilingües en inglés y diez idiomas de India (hindi, bengalí, maratí, guyaratí, telugu, malayo, panyabí, canarés, oriya y tamil).
- Soporte de plantilla de chat Jinja (`--jinja`), compatible con endpoints conversacionales.
- No se documenta soporte explícito de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Atención al cliente en idiomas de India: el modelo cubre diez lenguas regionales además del inglés, lo que permite desplegar un único endpoint multilingüe con ventana de 32.768 tokens para conversaciones multi-turno con historial extenso.
- Asistente visual en local para hardware AMD: con el mmproj F16 y una GPU Strix Halo o RX 7900, el modelo puede describir imágenes y responder preguntas sobre ellas sin depender de servicios en la nube, usando el backend Vulkan o HIP de ROCmFPX.
- Análisis de documentos con imágenes en entornos con requisitos de privacidad: al ejecutarse íntegramente en local mediante llama-server, es adecuado para extraer información de capturas, diagramas o fotografías en sectores regulados.
- Generación de código asistida en estaciones de trabajo AMD: el modelo base está post-entrenado con SFT y GRPO para código y razonamiento, y puede servirse con llama-server exponiendo una API compatible con OpenAI.
- Evaluación de cuantizaciones de bajo bit en investigación: el repositorio publica métricas de divergencia KL y coincidencia de top token frente a BF16, lo que lo convierte en un caso de estudio reproducible para medir el impacto de tipos de peso propietarios.
- Prototipado de razonamiento con modo thinking: útil para tareas de matemáticas o lógica donde se requiere una cadena de razonamiento previa a la respuesta, activable o desactivable mediante la plantilla de chat.
- Despliegue en equipos con VRAM limitada: la variante de 6 bits (7,4 GB) más el mmproj (0,9 GB) cabe en GPUs de 12-16 GB, permitiendo inferencia multimodal en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a BF16, medidas con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en inglés:

| Archivo | Tamano | KL a BF16 | Mismo top token |
|---|---:|---:|---:|
| Alpie-Seed-9B-Q8_0_ROCMFPX.gguf | 9,3 GB | 0,00039 | 99,5% |
| Alpie-Seed-9B-Q6_K_ROCMFPX.gguf | 7,4 GB | 0,0025 | 97,7% |
| mmproj-Alpie-Seed-9B-F16.gguf | 0,9 GB | no aplica | no aplica |
| Q8_0 estándar (llama.cpp) | 9,6 GB | 0,00042 | 99,2% |
| Q6_K estándar (llama.cpp) | 7,4 GB | 0,0045 | 97,8% |
| Q4_K_M estándar (llama.cpp) | 5,7 GB | 0,0185 | 94,4% |

La medición se realizó expandiendo cada archivo a F16 en GPU (expansión exacta) y comparando con un GGUF BF16 convertido desde los pesos de 169Pi. El autor advierte que la métrica corresponde a texto general en inglés, no a razonamiento, código ni idiomas de India. También se realizaron comprobaciones cualitativas en CPU con decodificación greedy: respuesta correcta a una pregunta de chat tras el bloque de pensamiento y descripción correcta de dos imágenes (una figura de zorro y un casco de bicicleta) con el codificador visual.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB para el archivo de 8 bits y 7,4 GB para el de 6 bits, más 0,9 GB del codificador visual si se procesan imágenes; hay que sumar la caché KV para el contexto configurado (32.768 tokens en el ejemplo).
- GPU recomendadas: el repositorio está orientado a AMD, con compilación Vulkan genérica o HIP/ROCm dirigida a `gfx1151` (Strix Halo) y `gfx1100` (RX 7900).
- Cabe en GPU de consumo: sí, la variante de 6 bits más el mmproj encaja en GPUs AMD de 12-16 GB y en GPUs NVIDIA equivalentes si se usan archivos estándar de llama.cpp (los archivos ROCmFPX no cargan en llama.cpp estándar).
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior) con `llama-server`; los archivos estándar de 169Pi AI funcionan en llama.cpp, LM Studio y Ollama, y el modelo está publicado en Ollama como `169pi/alpie-seed`.
- Latencia y throughput: no disponibles; el autor indica que los archivos no se han probado aún en hardware AMD y solicita a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Alpie-Seed-9B-ROCmFPX (esta ficha) | ~8,95B | 32.768 tokens | Apache 2.0 | GGUF ROCmFPX (archivos con eliminación anunciada) | Cuantización experimental para AMD, con métricas KL publicadas |
| 169Pi/Alpie_Seed_GGUF | ~8,95B | 32.768 tokens (según ejemplo) | Apache 2.0 | GGUF estándar 2, 3 y 4 bits; también en Ollama | Release oficial del modelo base, compatible con llama.cpp estándar |
| Qwen3.5-9B | ~9B | no disponible | no disponible | no disponible | Modelo del que deriva Alpie Seed mediante SFT y GRPO |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Los archivos requieren el fork HV3002/ROCmFPX (build del 7 de noviembre de 2026 o posterior); llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX no los cargan.
- Los archivos no han sido probados en hardware AMD en el momento de publicar la model card; el rendimiento y la calidad reales en GPU AMD están sin verificar.
- El autor ha anunciado la eliminación de los archivos del repositorio en una o dos semanas desde el 13 de diciembre de 2026; el README permanecerá como documentación.
- No es un release oficial de Alpie Seed: todo el crédito del modelo corresponde a 169Pi AI, y la única modificación es la cuantización de pesos (tokenizer y plantilla de chat sin cambios).
- Las métricas de fidelidad KL se midieron solo sobre texto general en inglés (wikitext-2), no sobre razonamiento, código ni idiomas de India, por lo que la degradación en esas tareas es desconocida.
- No existe archivo de 4 bits en este repositorio: la mejor receta de 4 bits del autor (6,6 GB, KL 0,0153) resultó mayor que un Q4_K_M estándar con solo una ligera mejora de deriva, por lo que para 4 bits se recomiendan los archivos oficiales de 169Pi.
- El modelo piensa antes de responder por defecto; para respuestas directas hay que modificar la plantilla de chat.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B del que deriva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- Archivos GGUF oficiales: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Ollama: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Commit con la corrección de gated DeltaNet: https://github.com/HV3002/ROCmFPX/commit/abdbcde56
- Modelo relacionado del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
