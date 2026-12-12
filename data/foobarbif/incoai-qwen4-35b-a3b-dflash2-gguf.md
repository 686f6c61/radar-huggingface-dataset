# foobarbif/incoai-Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

IncoAI Qwen4-35B-A3B DFlash2 GGUF es un modelo borrador (draft model) especializado en decodificación especulativa por difusión de bloques, convertido a formato GGUF para su uso con llama.cpp. Lo desarrolla el usuario foobarbif a partir del modelo original incoai/Qwen4-35B-A3B-DFlash2, que es un ajuste fino de contexto largo del DFlash-2 de Inco AI / z-lab, diseñado para acelerar la inferencia del modelo base Qwen/Qwen4-35B-A3B (Apache-2.0). No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de decodificación sin alterar la salida final.

La relevancia de esta ficha radica en que se trata de la primera conversión GGUF de este borrador, con paridad bit-exacta demostrada frente a la versión Q8_0 en decodificación greedy, y con compatibilidad declarada para todos los backends de llama.cpp (CUDA, Metal, ROCm, Vulkan). El repositorio pesa 1,8 GB e incluye cuatro cuantizaciones (Q4_K_M, Q6_K, Q8_0 y BF16).

El dato de parámetros totales en safetensors (395.158.784) corresponde al borrador, no al modelo objetivo de 35B. El modelo objetivo Qwen4-35B-A3B es un MoE de 256 expertos con arquitectura de atención con indexador (qwen4exp), y el borrador hereda metadatos de contexto de 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de difusión de bloques (block-diffusion) para decodificación especulativa sobre transformer MoE |
| Parametros totales | 395.158.784 (borrador); el modelo objetivo Qwen4-35B-A3B es de 35B |
| Parametros activos | no disponible (el objetivo es A3B, ~3B activos; el borrador no es MoE) |
| Longitud de contexto | 1.048.576 tokens (metadatos del borrador); operativo según configuración de llama.cpp (hasta 262.144 en los benchmarks) |
| Tipos de cuantizacion | Q4_K_M (229,2 MiB), Q6_K (319,9 MiB), Q8_0 (411,2 MiB), BF16 (764,4 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (81 tensores, exportado con llama.cpp commit 218c576) |

## Arquitectura y entrenamiento

El borrador emplea difusión de bloques con block_size = 8 y mask_token_id = 248077, generando propuestas de tokens que el modelo objetivo valida en paralelo. Se exportó desde incoai/Qwen4-35B-A3B-DFlash2 mediante llama.cpp mainline, con un parche de dos líneas en qwen4exp.py (super(type(self), self).set_vocab()) incluido en el directorio patches/. El modelo base Qwen4-35B-A3B es un MoE de 256 expertos con atención de indexador top_k configurable (256 en los benchmarks).

El entrenamiento del borrador original (Inco AI / z-lab) consistió en un ajuste fino de contexto largo sobre DFlash-2, orientado a mantener tasas de aceptación altas en ventanas de contexto muy largas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada. La innovación destacable es la decodificación especulativa por difusión de bloques con verificación de hasta 3-7 tokens por paso, y la recomendación de limitar --spec-draft-n-max a 3 o 4 en GPUs limitadas por ancho de banda para no activar demasiados expertos enrutados por paso.

## Capacidades

- Aceleración de decodificación especulativa: propone tokens candidatos para el modelo objetivo Qwen4-35B-A3B, con paridad bit-exacta en greedy (temp=0) verificada mediante SHA-256 en cuatro dominios.
- Soporte de contexto largo: mantiene aceptación de borrador del 44,7% a 31,5K tokens y 37,7% a 134,1K tokens en las pruebas publicadas.
- Compatibilidad multi-backend: funciona en CUDA (NVIDIA), Metal (Apple Silicon), ROCm (AMD) y Vulkan (Intel Arc) a través de llama.cpp.
- Compatibilidad con cualquier GGUF del modelo objetivo: unsloth, ggml-org, bartowski, ISTA-DASLab o foobarbif/Qwen4-35B-A3B-B70-GGUF.
- Integración con llama-server mediante --spec-type draft-dflash2 y --override-kv qwen4exp.attention.indexer.top_k=int:256.
- No soporta tool calling, agentes ni generación autónoma por sí mismo: hereda esas capacidades del modelo objetivo, no del borrador.

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: desplegar el borrador junto al GGUF Q4_K_M del modelo objetivo para obtener una mejora media del 5,1% en throughput en cargas cortas y del 7,1% a 31,5K de contexto, sin cambios en la salida.
- Servicio de código asistido de baja latencia: en tareas de generación de código (512 tokens) el borrador alcanza 82,2 tok/s frente a 77,2 tok/s del borrador RadixArk, con paridad bit-exacta, adecuado para autocompletado en IDE.
- Razonamiento matemático interactivo: con 122,8 tok/s y 72,6% de aceptación en Q8_0, es útil en pipelines de resolución de problemas donde la latencia de decodificación es crítica.
- Despliegue en GPUs de consumo: el Q4_K_M de 229 MiB cabe holgadamente en GPUs de 24 GB (RTX 3090/4090, Arc Pro B60) junto al modelo objetivo cuantizado, permitiendo contexto largo con -ctk q8_0 -ctv q8_0.
- Evaluación de contexto largo (RAG y análisis documental): con 3 needles factuales a 31,5K y 134,1K tokens y aceptación mantenida, sirve para prototipar recuperación aumentada sobre documentos extensos.
- Investigación en decodificación especulativa: el repositorio incluye benchmarks head-to-head reproducibles (llama.cpp b13077, parámetros exactos) que permiten comparar estrategias de borrador en distintos backends.
- Despliegue en Apple Silicon para desarrollo local: compatible con Metal, permite probar el pipeline de decodificación especulativa en portátiles sin GPU dedicada.

## Benchmarks y rendimiento

Medidos en llama.cpp b13077 con --spec-type draft-dflash2 --spec-draft-n-max 3, contexto 262.144, flash attention activada, modelo objetivo Qwen4-35B-A3B-B70-Pro.gguf en 1× Arc Pro B70 de 32 GB, greedy temp=0:

| Carga de trabajo | RadixArk Q4_K_M (229 MiB) | Inco AI Q4_K_M (229 MiB) | Inco AI Q8_0 (411 MiB) | Paridad greedy |
|---|---:|---:|---:|---|
| Código (512 tok) | 77,2 tok/s (33,6% acc) | 82,2 tok/s (+6,5%) (35,2%) | 80,8 tok/s (35,2%) | 100% bit-exacta |
| Matemáticas (512 tok) | 119,3 tok/s (71,3% acc) | 122,8 tok/s (+2,9%) (70,7%) | 122,8 tok/s (72,6%) | 100% bit-exacta |
| Explicación (512 tok) | 73,5 tok/s (30,3% acc) | 78,7 tok/s (+7,1%) (32,6%) | 79,3 tok/s (+7,9%) (33,3%) | 100% bit-exacta |
| JSON agéntico (512 tok) | 69,1 tok/s (26,2% acc) | 72,6 tok/s (+5,1%) (27,3%) | 72,8 tok/s (+5,4%) (28,2%) | 100% bit-exacta |
| Media corta 4 dominios | 84,8 tok/s (40,4% acc) | 89,1 tok/s (+5,1%) (41,5%) | 88,9 tok/s (+4,8%) (42,3%) | 4/4 idénticas SHA-256 |
| Contexto largo 31,5K (384 tok, 3/3 needles) | 77,4 tok/s (40,2% acc) | 82,9 tok/s (+7,1%) (44,7% acc) | no medido (VRAM ajustada a 256K) | 100% bit-exacta |
| Contexto largo 134,1K (384 tok, 3/3 needles) | 71,4 tok/s (39,8% acc) | 70,4 tok/s (37,7% acc) | no medido | 100% bit-exacta |

## Requisitos de hardware

- VRAM del borrador: 229,2 MiB (Q4_K_M), 319,9 MiB (Q6_K), 411,2 MiB (Q8_0), 764,4 MiB (BF16). Se suma a la VRAM del modelo objetivo y de la caché KV.
- GPU recomendadas: RTX 5090, 4090, 3090 (CUDA); Apple Silicon (Metal); AMD ROCm; Intel Arc Pro B70/B60 (Vulkan). Los benchmarks se ejecutaron en 1× Arc Pro B70 de 32 GB.
- GPU de consumo: sí cabe en GPUs de 24 GB (RTX 3090/4090, Arc Pro B60) junto al objetivo cuantizado, recomendando -ctk q8_0 -ctv q8_0 y opcionalmente el objetivo compacto de 28,5 GiB.
- Opciones de despliegue: llama.cpp (llama-server) versión b13077 o superior, con --spec-type draft-dflash2, -fa on, -ctk f16 -ctv f16, -b 4096 -ub 2048 y --override-kv qwen4exp.attention.indexer.top_k=int:256.
- Throughput estimado: 89,1 tok/s de media en cargas cortas y 82,9 tok/s a 31,5K de contexto con Q4_K_M en Arc Pro B70; el rendimiento depende del ancho de banda de la GPU.
- Ajuste crítico: limitar --spec-draft-n-max a 3 o 4 en GPUs limitadas por ancho de banda; nunca usar --spec-draft-p-min > 0 con DFlash-2; desactivar DFlash-2 en servicio multiusuario (-np 4+).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media corta) | Licencia | Formato |
|---|---|---:|---:|---|---|
| IncoAI Qwen4-35B-A3B DFlash2 Q4_K_M | 395M (borrador) | 1.048.576 | 89,1 tok/s (41,5% acc) | Apache-2.0 | GGUF |
| RadixArk Qwen4-35B-A3B DFlash2 Q4_K_M | 395M (borrador) | no disponible | 84,8 tok/s (40,4% acc) | Apache-2.0 | GGUF |
| IncoAI Qwen4-35B-A3B DFlash2 Q8_0 | 395M (borrador) | 1.048.576 | 88,9 tok/s (42,3% acc) | Apache-2.0 | GGUF |
| foobarbif/Qwen4-35B-A3B-DFlash2-GGUF (RadixArk base) | 395M (borrador) | no disponible | no disponible | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- No es un modelo generativo: requiere siempre un modelo objetivo Qwen4-35B-A3B y llama.cpp b13077 o superior; no puede usarse de forma autónoma.
- A 134,1K de contexto el borrador Inco AI rinde ligeramente por debajo del RadixArk (70,4 frente a 71,4 tok/s), por lo que la ventaja no es uniforme en todos los regímenes.
- El Q8_0 no se pudo medir a 256K por presión de VRAM, lo que indica que cuantizaciones mayores pueden ser inviables en GPUs de 32 GB con contexto máximo.
- Riesgo de degradación en servicio multiusuario: el autor recomienda desactivar DFlash-2 con -np 4 o más.
- No se dispone de información sobre sesgos, alucinación o cobertura idiomática del borrador; estas propiedades dependen del modelo objetivo Qwen4-35B-A3B.
- El uso de --spec-draft-p-min > 0 con DFlash-2 puede romper el comportamiento esperado según las notas del autor.
- La licencia Apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones de los modelos objetivo de terceros (unsloth, bartowski, etc.) antes de uso comercial.
- El repositorio tiene pocas descargas (838) y un solo like en el momento de la consulta, lo que limita la validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/foobarbif/incoai-Qwen4-35B-A3B-DFlash2-GGUF
- Modelo original del borrador: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Borrador RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio companion (RadixArk base GGUF): https://huggingface.co/foobarbif/Qwen4-35B-A3B-DFlash2-GGUF
- GGUF del modelo objetivo del autor: https://huggingface.co/foobarbif/Qwen4-35B-A3B-B70-GGUF
