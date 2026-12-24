# asf0/flint-v1.1-GSQ-W4A16

## Resumen

flint-v1.1-GSQ-W4A16 es una cuantización de precisión mixta del modelo RecursiveSI/flint-v1.1, publicada por el usuario asf0. Se trata de un transformer híbrido con arquitectura MoE (mezcla de expertos) de 49 capas, con 256 expertos enrutados y 1 experto compartido por capa, que combina atención deslizante (sliding-window) con atención completa sin RoPE y sumideros de atención aprendidos (learned attention sinks). El problema que resuelve es el coste de memoria del checkpoint original en BF16 (~80 GB), que esta versión reduce a 22 GB (22,40 GiB de VRAM en vLLM estándar), permitiendo ejecutarlo en una única GPU de 24 GB.

La cuantización emplea el formato estándar compressed-tensors (pack-quantized, uint4b8 simétrico y uint8b128), compatible con vLLM upstream sin kernels personalizados, incluyendo NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada. El modelo conserva la aceptación de decodificación especulativa Flint-DFlash2 (2,69 tokens/paso) y obtiene 192/250 (76,8%) en GSM8K emparejado frente a los 200/250 (80,0%) del checkpoint flint-FP8-BF16, diferencia no significativa (p = 0,268).

Es relevante porque demuestra que una cuantización W4A16 con calibración por capas y ajuste KL extremo a extremo puede reducir el peso a menos de un tercio del original manteniendo un rendimiento muy cercano, tanto en calidad como en velocidad de inferencia especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (atención deslizante + atención completa sin RoPE con learned attention sinks), 49 capas |
| Parametros totales | no disponible (el recuento no está verificado; repo de 23,4 GB) |
| Parametros activos | no disponible (256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantizacion | W4A16-g32 (dense y expertos MoE), W8A16-g128 (15% superior de proyecciones densas), BF16 sin tocar en embeddings, lm_head, attention sinks y routers |
| Idiomas soportados | no disponible en la información proporcionada (la calibración incluyó texto en inglés, código Python y Wikipedia en francés y español) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors; compressed-tensors pack-quantized (`uint4b8` simétrico + `uint8b128`) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con 49 capas que alterna capas de atención deslizante (sliding-window) con capas de atención completa sin codificación posicional rotacional (no-RoPE) equipadas con sumideros de atención aprendidos (`softmax_offset`). La capa MLP sigue un diseño MoE con 256 expertos enrutados y 1 experto compartido por capa, lo que implica una memorización de pesos muy superior a la de un modelo denso equivalente, mientras que los routers (`mlp.gate`) permanecen en BF16 para no degradar el enrutamiento.

La cuantización se ejecuta en tres fases. Primero, todas las capas lineales densas (qkv_proj, o_proj, MLP denso de las capas 0-1 y MLP del experto compartido) se calibran con 150 pasos de Gradient-Steered Quantization (GSQ) con estimador directo (straight-through), W4A16 con grupo de 32, sobre 64 secuencias de 1024 tokens de dominios variados (WikiText-103, código Python, GSM8K, Wikipedia en francés y español). Todos los expertos enrutados (47 × 256 expertos, proyecciones gate/up/down) se calibran con GPTQ de orden de activación por experto, usando Hessianas de entrada exactas por Cholesky, a W4A16-g32.

Segundo, se aplica una promoción guiada por sensibilidad (RCO): el 15% superior del presupuesto de bytes extra (56 proyecciones lineales densas) se promociona a W8A16-g128 respetando los límites de los módulos fusionados de vLLM. Tercero, con las rejillas enteras congeladas, se ajustan durante 160 pasos todas las escalas por grupo y los pesos RMSNorm frente a logprobs top-64 de un profesor BF16 almacenados en caché (256 secuencias de 1024 tokens), restaurando la instantánea de menor KL de validación. No se documentan datos de entrenamiento del modelo base, como número de tokens o uso de RLHF/DPO, en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo de pensamiento desactivable (el autor indica "thinking off" en las evaluaciones; el parser de razonamiento `glm45` está verificado).
- Llamada a funciones y herramientas: soporte verificado de tool calling con parser `glm45`.
- Resolución de problemas matemáticos (GSM8K emparejado).
- Escritura y manipulación de código (formato de calibración incluye Python; no se reportan benchmarks de código).
- Inferencia de tipo conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con decodificación especulativa mediante el modelo borrador incoai/Flint-DFlash2 (2,69 tokens/paso).
- Multilingüismo: no disponible como listado explícito; la calibración incluye inglés, francés y español.

## Casos de uso

- Atención al cliente automatizada: gracias a su ventana de 262.144 tokens y al soporte de tool calling verificado, el modelo puede mantener conversaciones multi-turno con historial extenso e invocar APIs de consulta de pedidos o base de conocimientos en una sola GPU de 24 GB.
- Generación de código asistida en pipelines de CI/CD: su integración con tool calling y con parser de razonamiento `glm45` permite construir agentes que editen ficheros, ejecuten pruebas y razonen sobre fallos, con 22 GB de VRAM en vLLM estándar.
- Sistemas de razonamiento matemático y tutoría: la puntuación de 192/250 en GSM8K emparejado (76,8%) permite usarlo como motor de resolución de problemas paso a paso con modo de pensamiento.
- Despliegue en GPU de consumo y equipos de escritorio: el peso de 22 GB cabe en una RTX 4090 o en una GPU AMD Strix Halo con 80% de utilización de memoria; medido en Strix Halo Radeon 8060S alcanza 82,35 tok/s en decodificación (modo normal) y 105,5 tok/s con DFlash2.
- Servidor de inferencia con decodificación especulativa: añadiendo `--speculative-config` con incoai/Flint-DFlash2 y 3 tokens especulativos se obtiene 2,69 tokens/paso en NVIDIA/ROCm y 2,66 a concurrencia 4 en Strix Halo, reduciendo el coste por token en producción.
- Procesamiento de documentos largos: prefill verificado de 4.197 tokens y KV cache int8 de 74,04 GiB para 4,32 millones de tokens (16,48× de la ventana de 262k) permiten indexar y resumir corpus extensos en memoria unificada.
- Agentes autónomos multi-paso: la combinación de tool calling, parser de razonamiento y contexto largo permite orquestar tareas que requieren varias llamadas a herramientas con seguimiento de estado.

## Benchmarks y rendimiento

| Checkpoint | Disco | VRAM (vLLM estándar) | DFlash2 tok/paso (c=1 / c=4) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|
| flint-FP8-BF16 (v1.0, expertos FP8 / densas BF16) | 39 GB | 41,80 GiB | 2,69 / 2,75 | 200/250 (80,0%) |
| flint-v1.1-GSQ-W4A16 | 22 GB | 22,40 GiB | 2,69 / 2,66 | 192/250 (76,8%) |

- GSM8K emparejado (n=250, DFlash2 con 3 tokens especulativos): 192/250 (76,8%) frente a 200/250 (80,0%), con 24 casos solo-FP8 y 16 solo-GSQ; prueba de McNemar exacta bilateral p = 0,268.
- Alineación DFlash2 (incoai/Flint-DFlash2, SPEC_TOKENS=3): 2,69 tok/paso (c=1); tasas de aceptación por posición [74,2%, 55,0%, 40,0%] frente a [72,9%, 55,1%, 41,3%] de flint-FP8-BF16.
- Pruebas de servicio extremo a extremo: texto, prefill largo (4.197 tokens), tool calling `glm45` y parser de razonamiento `glm45`, todas en estado PASS.
- AMD Strix Halo (Radeon 8060S, imagen `ghcr.io/asf0/strix-vllm:latest`, `STRIX_ENABLE=moe_w4a16_decode`): decodificación 82,35 tok/s (profundidad 2048), +55,9% frente a 52,83 tok/s del stock y +33,1% frente a 61,89 del FP8-BF16; prefill 3.098 tok/s (+105% frente a 1.511); con DFlash2 105,5 tok/s (c=1) y 217,5 tok/s (c=4); memoria 23,47 GiB de pesos (incluyendo DFlash2) y 74,04 GiB de KV int8.

## Requisitos de hardware

- VRAM de inferencia: 22,40 GiB en vLLM estándar para los pesos, según la propia model card; se recomienda una GPU de 24 GB o superior para margen de KV cache.
- GPU recomendadas: NVIDIA con 24 GB o más (el autor no especifica modelos concretos), AMD ROCm y GPUs de memoria unificada; verificado en AMD Strix Halo Radeon 8060S.
- GPU de consumo: sí, cabe en una GPU de 24 GB como la RTX 4090 según la model card (sin valores de rendimiento concretos publicados para esa tarjeta).
- Opciones de despliegue: `vllm serve` upstream (formato compressed-tensors compatible sin kernels personalizados), NVIDIA Marlin, AMD ROCm, memoria unificada; imagen `ghcr.io/asf0/strix-vllm:latest` en AMD Strix Halo. No se documenta despliegue con llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Strix Halo con `GPU_UTIL=0.80`, `--attention-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`: 82,35 tok/s en decodificación y 3.098 tok/s en prefill en modo normal; 105,5 / 217,5 tok/s con DFlash2 (c=1 / c=4). En NVIDIA/ROCm solo se documenta la tasa especulativa de 2,69 tok/paso, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización/formato | Rendimiento GSM8K (n=250) | Licencia | Disco |
|---|---|---|---|---|---|---|
| flint-v1.1-GSQ-W4A16 | no disponible (MoE 256+1 expertos, 49 capas) | 262.144 | compressed-tensors W4A16/W8A16 | 192/250 (76,8%) | Apache 2.0 | 22 GB |
| flint-FP8-BF16 | mismo base | no disponible | FP8 expertos / BF16 densas | 200/250 (80,0%) | Apache 2.0 (base) | 39 GB |
| RecursiveSI/flint-v1.1 (BF16) | ~80 GB de checkpoint | no disponible | BF16 | no disponible | Apache 2.0 | ~80 GB |

No se dispone de información sobre modelos alternativos de otros desarrolladores con arquitectura y tamaño comparables.

## Limitaciones y advertencias

- Riesgo de degradación por cuantización: se pierden 8 aciertos de 250 en GSM8K frente al checkpoint FP8-BF16, estadísticamente no significativa (p = 0,268) pero presente; áreas no evaluadas como código o razonamiento largo pueden mostrar deriva por la cuantización W4.
- Idiomas: el paquete de calibración solo documenta inglés, código, y Wikipedia en francés y español; no hay cobertura declarada de otros idiomas, por lo que el rendimiento fuera de esos dominios es incierto.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser cuantización de un modelo base, hereda los sesgos del mismo, que no se describen.
- Alucinación: no hay datos de evaluación de fidelidad o alucinación; el modelo puede producir contenido incorrecto, especialmente con modo de pensamiento desactivado, que es la configuración usada en las evaluaciones.
- Licencia: Apache 2.0 heredada del modelo base, sin restricciones comerciales adicionales documentadas; se requiere atribución a Recursive y a asf0.
- Compatibilidad de kernels: el formato está verificado en vLLM upstream y ROCm, pero no se documenta soporte en llama.cpp, Ollama o TGI, lo que limita las opciones de despliegue.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño total de parámetros ni la VRAM a partir del número del repositorio.
- Datos de rendimiento en NVIDIA limitados a la tasa especulativa de tokens por paso; no hay cifras de tokens por segundo para GPUs NVIDIA en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/flint-v1.1-GSQ-W4A16
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Modelo borrador de decodificación especulativa: https://huggingface.co/incoai/Flint-DFlash2
- Repositorio del entorno Strix Halo: https://github.com/asf0/libstrix
- Imagen del contenedor: ghcr.io/asf0/strix-vllm:latest
