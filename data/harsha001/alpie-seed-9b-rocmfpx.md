# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen

Alpie-Seed-9B-ROCmFPX es una cuantización en formato GGUF del modelo vision-language Alpie Seed 9B, desarrollado por 169Pi AI y publicado en Hugging Face por el usuario Harsha001. El modelo original es un VLM de 9B parámetros derivado de Qwen3.5-9B mediante post-entrenamiento con SFT y GRPO, orientado a razonamiento, programación y comprensión de imágenes en inglés y diez idiomas de la India (hindi, bengalí, maratí, guyaratí, telugu, malabar, panyabí, canarés, oriya y tamil).

La particularidad de esta ficha es que no se trata de una cuantización estándar de llama.cpp, sino de una adaptación al formato ROCmFPX, un fork experimental de llama.cpp con tipos de pesos de baja precisión diseñados específicamente para GPUs AMD (Vulkan y HIP/ROCm), con foco en hardware Strix Halo. Se ofrecen dos archivos: una cuantización de 8 bits (9,3 GB) y otra de 6 bits (7,4 GB), más un codificador visual en F16 (0,9 GB) necesario para el procesamiento de imágenes.

El modelo base tiene 8.953.803.512 parámetros totales y una ventana de contexto de 32.768 tokens según el comando de despliegue incluido en la model card. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Es relevante ahora porque representa un caso de cuantización optimizada para hardware AMD de consumo, un nicho con menos herramientas maduras que el ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida con gated DeltaNet (SSM) y atención, según las proyecciones mencionadas en la model card (attn_gate, ssm_out, ssm_alpha, ssm_beta); derivada de Qwen3.5-9B |
| Parametros totales | 8.953.803.512 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (según el comando de ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | ROCmFPX Q8_0 (8 bits, 9,3 GB) y ROCmFPX Q6_0 (6 bits, 7,4 GB); codificador visual en F16 (0,9 GB) |
| Idiomas soportados | Inglés, hindi, bengalí, maratí, guyaratí, telugu, malabar, panyabí, canarés, oriya y tamil |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base 169Pi/Alpie_seed se construye sobre Qwen3.5-9B, un modelo de lenguaje con arquitectura híbrida que combina mecanismos de atención con capas gated DeltaNet (un tipo de modelo de espacio de estados, SSM). La model card menciona explícitamente las proyecciones `attn_gate`, `ssm_out`, `ssm_alpha` y `ssm_beta`, lo que confirma la presencia de componentes SSM junto con atención clásica. El post-entrenamiento se realizó mediante SFT (supervised fine-tuning) y GRPO (Group Relative Policy Optimization, una variante de RLHF), orientado a razonamiento, programación y comprensión de imágenes. El modelo incorpora un codificador visual separado (mmproj) en formato F16 para el procesamiento de imágenes.

La innovación técnica destacable de esta ficha concreta es el proceso de cuantización ROCmFPX. Se convirtió el BF16 safetensors original a GGUF BF16 con el script `convert_hf_to_gguf.py` del fork, se generó una importance matrix (imatrix) sobre texto de calibración general en fragmentos de 512 tokens, y se cuantizó con `llama-quantize --imatrix` activando `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Esta variable de entorno aplica un escalado por potencias de dos a cada matriz de pesos antes de cuantizar, almacenando el inverso como tensor `.scale` que se multiplica de vuelta tras la multiplicación de matrices. Esto corrige la pérdida de precisión en bloques de pesos pequeños que sufría el formato ROCmFPX al usar escalas de 8 bits con paso fijo. La corrección del 7 de noviembre de 2026 (`abdbcde56`) extendió este escalado a las proyecciones gated DeltaNet, reduciendo el KL de divergencia de 0,0024 a 0,00039 en 8 bits y de 0,0064 a 0,0025 en 6 bits. Los tensores de embedding y salida usan tipos estándar de llama.cpp (Q8_0 en el archivo de 8 bits, Q6_K en el de 6 bits).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento: el modelo piensa antes de responder (etiquetas think), según la model card.
- Comprensión de imágenes (image-text-to-text): el codificador visual F16 permite describir y analizar imágenes; se validó con una figurita de zorro y un casco de bicicleta.
- Programación: el post-entrenamiento incluye tareas de código.
- Razonamiento matemático y de múltiples pasos, potenciado por GRPO.
- Soporte multilingüe en inglés y diez idiomas de la India.
- Conversación multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Asistente de visión para hardware AMD de consumo: en una GPU Strix Halo o Radeon RX 7900, el archivo de 6 bits (7,4 GB) permite ejecutar un VLM de 9B con comprensión de imágenes en local, útil para prototipado y despliegue en entornos sin NVIDIA.
- Atención al cliente multilingüe en la India: el modelo cubre inglés y diez idiomas indios, por lo que puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens en servicios de soporte regional.
- Descripción y análisis de imágenes en flujos de accesibilidad: el codificador visual F16 permite generar descripciones de imágenes para usuarios con discapacidad visual, con el archivo de 8 bits para máxima fidelidad.
- Generación de código asistida en local: el modelo está post-entrenado para programación y puede integrarse en editores o pipelines de desarrollo que requieran privacidad de datos y ejecución en hardware AMD.
- Razonamiento matemático y resolución de problemas paso a paso: el modo de pensamiento y el entrenamiento con GRPO lo hacen adecuado para tutoría o verificación de cálculos en entornos educativos.
- Experimentación en cuantización de baja precisión: investigadores que estudien formatos GGUF alternativos pueden usar estos archivos como referencia para medir deriva KL y comparar con cuantizaciones estándar de llama.cpp.
- Evaluación de hardware ROCm/Vulkan: el repositorio sirve como banco de pruebas para medir rendimiento de llama.cpp en GPUs AMD con tipos de pesos ROCmFPX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` frente a un GGUF BF16, sobre 40 fragmentos de 512 tokens de Wikipedia en inglés (wikitext-2):

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Alpie-Seed-9B-Q8_0_ROCMFPX.gguf | 9,3 GB | 0,00039 | 99,5% |
| Alpie-Seed-9B-Q6_K_ROCMFPX.gguf | 7,4 GB | 0,0025 | 97,7% |
| mmproj-Alpie-Seed-9B-F16.gguf | 0,9 GB | no disponible | no disponible |
| Stock Q8_0 (llama.cpp) | 9,6 GB | 0,00042 | 99,2% |
| Stock Q6_K (llama.cpp) | 7,4 GB | 0,0045 | 97,8% |
| Stock Q4_K_M (llama.cpp) | 5,7 GB | 0,0185 | 94,4% |

El archivo de 8 bits ROCmFPX es ligeramente más fiel que un Q8_0 estándar y 0,3 GB más pequeño. El de 6 bits tiene aproximadamente un 45% menos de deriva que un Q6_K estándar al mismo tamaño. No hay archivo de 4 bits ROCmFPX porque la mejor receta probada (6,6 GB, KL 0,0153) resultó mayor que un Q4_K_M estándar con solo una pequeña mejora de deriva.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB para el archivo de 8 bits (9,3 GB de pesos más overhead), unos 8 GB para el de 6 bits (7,4 GB), y 0,9 GB adicionales para el codificador visual F16 si se procesan imágenes.
- GPU recomendadas: el formato está diseñado para GPUs AMD con ROCm/HIP o Vulkan, con foco en Strix Halo (gfx1151) y Radeon RX 7900 (gfx1100). No se mencionan requisitos para NVIDIA.
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos 10-12 GB de VRAM para el archivo de 8 bits, o 8-10 GB para el de 6 bits.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp (compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`). No funciona con llama.cpp estándar, LM Studio, Ollama ni otras builds de ROCmFPX. El comando de ejemplo usa `llama-server` con `-ngl 999 -c 32768 --jinja` y el flag `--mmproj` para el codificador visual.
- Latencia y throughput: no disponibles; la model card indica explícitamente que los archivos no han sido probados todavía en hardware AMD y solicita a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Alpie-Seed-9B-ROCmFPX (esta ficha) | 9B | 32.768 tokens | Apache 2.0 | GGUF ROCmFPX, solo fork AMD |
| 169Pi/Alpie_seed (original BF16) | 9B | 32.768 tokens (según comando de ejemplo) | Apache 2.0 | Safetensors BF16, disponible en Hugging Face |
| 169Pi/Alpie_Seed_GGUF (cuantizaciones oficiales) | 9B | 32.768 tokens (según comando de ejemplo) | Apache 2.0 | GGUF 2, 3 y 4 bits en llama.cpp estándar; también en Ollama |
| Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | Safetensors, disponible en Hugging Face |

La diferencia clave frente a las cuantizaciones oficiales de 169Pi es el soporte de hardware: los archivos oficiales funcionan en llama.cpp estándar y Ollama, mientras que los ROCmFPX requieren el fork y están optimizados para AMD. Frente al modelo base Qwen3.5-9B, Alpie Seed añade post-entrenamiento para visión, razonamiento y diez idiomas indios.

## Limitaciones y advertencias

- Los archivos no han sido probados en hardware AMD todavía; el autor solicita reportes de velocidad y calidad en la pestaña Community.
- Requieren el fork ROCmFPX de llama.cpp compilado a partir del 7 de noviembre de 2026 o posterior; builds anteriores no están probadas y llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX no cargarán estos archivos.
- Las métricas de fidelidad (KL) se midieron solo sobre texto general en inglés (wikitext-2), no sobre razonamiento, programación ni idiomas indios, por lo que la deriva en esas tareas no está cuantificada.
- No hay archivo de 4 bits ROCmFPX; para 4 bits hay que usar las cuantizaciones oficiales de 169Pi.
- Aviso del 13 de diciembre de 2026: los archivos del repositorio se eliminarán en una o dos semanas para dejar espacio a modelos más nuevos; el README permanecerá como documentación.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fork tienen sus propias condiciones; el fork ROCmFPX es un proyecto de terceros no oficial.
- El modelo no es una release oficial de Alpie Seed; todo el crédito del modelo corresponde a 169Pi AI.
- El modo de pensamiento implica que el modelo genera un bloque de razonamiento antes de responder, lo que aumenta la latencia y el consumo de tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- Cuantizaciones oficiales GGUF: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Modelo en Ollama: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- Commit de la corrección gated DeltaNet: https://github.com/HarshaVardhan3002/ROCmFPX/commit/abdbcde56
- Modelo relacionado mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
