# Harsha001/Hy4-flash-ROCmFPX

## Resumen

Hy4-flash-ROCmFPX es una cuantización en formato GGUF del modelo Hy4-flash de Tencent, publicada por el usuario Harsha001 y optimizada específicamente para máquinas AMD Strix Halo con 64, 96 o 128 GB de memoria unificada. El modelo base es un transformer de tipo MoE (mixture of experts) con 218.938.417.140 parámetros totales, orientado a agentes de código y tool calling, y de modalidad exclusivamente textual.

La relevancia de esta publicación radica en que adapta un modelo de gran tamaño a hardware de consumo mediante formatos de cuantización propietarios de baja precisión (ROCmIQ2_XXS, ROCmIQ1_S) y un mecanismo de tabla Engram que permanece en SSD y se lee por filas, reduciendo drásticamente la memoria necesaria. Existen dos builds: uno de 2 bits para máquinas de 64/96 GB (45,33 GB en memoria) y otro Q4_0 para máquinas de 128 GB (80,4 GiB en memoria).

La cuantización está calibrada con una importance matrix generada a partir de texto agéntico (ejecuciones de agentes de código, tool calls, function calling, tareas de shell y bases de datos), por lo que está afinada para trabajo agéntico y de programación, no para generación de prosa. El modelo se distribuye bajo licencia tencent-hy-license y requiere un fork específico de llama.cpp (ROCmFPX) con soporte para la arquitectura `hy_v4_flash`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `hy_v4_flash`), con tabla Engram de búsqueda por filas |
| Parámetros totales | 218.938.417.140 (~218,9 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 16.384 tokens en el build de 64/96 GB; hasta 65.536 tokens en el build de 128 GB (configurable con `-c`) |
| Tipos de cuantización | ROCmIQ2_XXS (2,06 bit), ROCmIQ1_S (1,56 bit, build de 32 GB retirado), Q4_0_ROCMFP4_FAST, Q8_0_ROCMFPX, Q4_0 (tabla Engram) |
| Idiomas soportados | no disponible (la importance matrix está calibrada en inglés primero) |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | GGUF dividido en partes (split GGUF, máximo 45 GB por parte) |

## Arquitectura y entrenamiento

El modelo base Hy4-flash de Tencent emplea una arquitectura de mezcla de expertos (MoE) con 512 expertos por capa, según se desprende de la documentación de las cuantizaciones (el build de 32 GB conserva 328 de 512 expertos por capa, el 80,4 % del peso de enrutamiento). Incluye una tabla Engram de búsqueda que se consulta por filas (una fila por token) y que, en estos builds, permanece en SSD sin ocupar memoria de GPU. La arquitectura se identifica como `hy_v4_flash` en el fork de llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La cuantización sí documenta su proceso: importance matrix generada con texto agéntico (ejecuciones de agentes de código, tool calls, function calling, tareas de shell y bases de datos) renderizado con la plantilla de chat del propio modelo, incluyendo esquemas de herramientas. Se aplican escalas de tensor ROCmFPX y el token embedding se mantiene en Q8_0. Los formatos ROCmIQ2_XXS y ROCmIQ1_S son cuantizaciones de libro de códigos con escala por tensor, decodificadas sin las grandes rejillas de búsqueda de los tipos IQ estándar, pensadas para GPU AMD (Vulkan). Los archivos usan la configuración actualizada de Tencent del 26 de noviembre de 2026 (la búsqueda Engram ya no se redondea a través de fp8; nueva plantilla de chat; los pesos son los mismos).

## Capacidades

- Generación de texto en modalidad exclusivamente textual (sin visión ni audio).
- Razonamiento con modo de pensamiento configurable mediante `reasoning_effort`: `"high"` (pensamiento, por defecto) o `"no_think"`.
- Soporte de tool calling y function calling, con esquemas de herramientas en la plantilla de chat.
- Capacidades agénticas: ejecuciones de agentes de código, tareas de shell y bases de datos, razonamiento multi-paso.
- Generación de código y tareas de programación (la importance matrix está calibrada para ello).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat Jinja (`--jinja`).
- Capacidades multilingües: no disponible (calibración en inglés primero).

## Casos de uso

- Agentes de código en local: el modelo puede ejecutar bucles agénticos con tool calling sobre una máquina Strix Halo de 64 GB, usando el build IQ2_XXS con contexto de 16.384 tokens y el modo `no_think` para reducir latencia en tareas de edición de código.
- Asistente de shell y automatización de sistemas: gracias a su calibración con tareas de shell y bases de datos, puede generar y encadenar comandos con function calling en pipelines de administración de sistemas.
- Integración en pipelines de CI/CD: el soporte de tool calling y plantilla Jinja permite invocarlo desde `llama-server` como endpoint compatible con APIs de chat para revisión de código o generación de parches.
- Atención al cliente técnica multi-turno: con 16.384 tokens de contexto en el build de 64 GB y 65.536 en el de 128 GB, puede mantener conversaciones largas con historial extenso, aunque su calibración no está orientada a prosa.
- Prototipado de agentes en hardware de consumo: permite probar flujos agénticos multi-paso en una máquina de 64 GB sin GPU de datacenter, con la tabla Engram en SSD NVMe.
- Evaluación de cuantizaciones de baja precisión: los builds publicados (con métricas de KL divergence, coincidencia de top token y perplejidad) sirven como referencia para estudiar el impacto de cuantizaciones de 2 bits en modelos MoE grandes.
- Despliegue en máquinas de 128 GB con mayor fidelidad: el build Q4_0_STRIXFAST permite contexto de 65.536 tokens y mayor calidad (menor divergencia respecto a Q8_0) en tareas agénticas exigentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de calidad de las cuantizaciones frente al Q8_0 del mismo modelo, evaluadas en chats agénticos retenidos (solo tokens del asistente):

| Build | KL divergence | Mismo top token | Perplejidad |
|---|---|---|---|
| `IQ2_XXS_ROCMIQ` (64 GB) | 0,10291 | 94,50 % | 1,7852 |
| `IQ1_S_ROCMIQ-E328` (32 GB, retirado) | 0,18494 | 92,02 % | 1,7495 |
| `IQ1_S_ROCMIQ-E360` (no subido, comparación) | 0,18969 | 91,25 % | 1,8034 |

El propio autor advierte que el Q8_0 está cerca del modelo BF16 original pero no es idéntico, ya que Hy4-flash es sensible al redondeo, y que el build de 32 GB (que descarta expertos) es claramente más débil que el de 64 GB.

## Requisitos de hardware

- VRAM/memoria necesaria: 45,33 GB para el build `IQ2_XXS_ROCMIQ` (máquinas de 64 o 96 GB); 80,4 GiB para `Q4_0_STRIXFAST` (máquinas de 128 GB). La tabla Engram (33 GiB en Q4_0) permanece en SSD y no cuenta contra la memoria.
- GPU recomendadas: AMD Strix Halo (memoria unificada de 64, 96 o 128 GB) con Vulkan o ROCm/HIP. Los tipos ROCmIQ están diseñados para GPU (Vulkan); también funcionan en CPU, pero lentamente.
- GPU de consumo: no cabe en GPUs consumer discretas convencionales (RTX 4090, etc.) por el tamaño del modelo; está pensado para APUs Strix Halo con memoria unificada.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (rama `main`), compilado con `-DGGML_VULKAN=ON` o ROCm/HIP; servidor mediante `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Parámetros de ejecución recomendados: `-ngl 99 -lm dio -lzm on -ot "per_layer_token_embd=CPU"`; no usar `-lm mmap` en builds anteriores al commit `1901e9d51` (puede colgar el driver de GPU en GPUs integradas). Empezar con contexto pequeño (`-c 8192` a `-c 16384`) y aumentar si la memoria lo permite. Los archivos deben estar en un NVMe rápido.
- Latencia y throughput: no disponible para este modelo (la model card menciona ~21 tokens/s para otro modelo distinto, DeepSeek-V4.1-Flash-1214, en 128 GB Strix Halo, no para Hy4-flash).

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría. La información proporcionada solo menciona, como referencia del ecosistema Strix Halo, el modelo DeepSeek-V4.1-Flash-1214 (128 GB, ~21 tokens/s medidos por la comunidad, con visión y MTP), pero no se ofrecen parámetros, contexto ni licencia de ese modelo para comparar.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash-ROCmFPX (esta ficha) | 218,9 mil millones (MoE) | 16.384 / 65.536 tokens según build | tencent-hy-license | Hugging Face (GGUF, fork ROCmFPX de llama.cpp) |
| DeepSeek-V4.1-Flash-1214 (Strix Halo, 128 GB) | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos específicos.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo de lenguaje, existe riesgo, y la cuantización de 2 bits puede degradar la fidelidad (KL divergence de 0,10291 frente a Q8_0).
- Limitaciones de contexto e idioma: contexto máximo de 16.384 tokens en el build de 64/96 GB (65.536 en el de 128 GB); la importance matrix está calibrada en inglés primero, por lo que el rendimiento en otros idiomas puede ser inferior.
- Restricciones de licencia: licencia `tencent-hy-license` (other); deben revisarse los términos del archivo LICENSE antes de cualquier uso comercial.
- Caveats para producción: requiere un fork específico de llama.cpp (ROCmFPX) con soporte para la arquitectura `hy_v4_flash`; no usar `-lm mmap` en builds anteriores al commit `1901e9d51`; mantener `-lm dio -lzm on` y los archivos en NVMe; el build de 32 GB fue retirado y el de 64 GB es claramente superior a las variantes que descartan expertos; los tipos ROCmIQ son lentos en CPU; el modelo es sensible al redondeo (el propio Q8_0 difiere del BF16 original); la cuantización está afinada para trabajo agéntico y de código, no para prosa; el repositorio ocupa 391,9 GB en total.
- Modalidad: solo texto; sin visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Hy4-flash-ROCmFPX
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Modelo mencionado en la model card (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face
