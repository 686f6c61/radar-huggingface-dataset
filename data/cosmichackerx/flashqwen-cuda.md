# cosmichackerx/flashqwen-cuda

## Resumen

FlashQwen-CUDA es un motor de inferencia escrito en C++20 con kernels CUDA propios para modelos de la familia Qwen3, distribuido por el usuario cosmichackerx bajo el repositorio `cosmichackerx/flashqwen-cuda`. No es un modelo de lenguaje en si, sino una implementacion de runtime que carga pesos `safetensors` en BF16/FP16 directamente mediante `mmap` POSIX sin copia, los convierte a FP16 en GPU y ejecuta decodificacion autoregresiva greedy sin ninguna dependencia de Python ni PyTorch en tiempo de ejecucion.

El proyecto resuelve un problema muy concreto de ingenieria de sistemas: desplegar inferencia de Qwen3 en GPU modestas como la NVIDIA Tesla T4 (`sm_75`), que carece de Tensor Cores nativos para BF16. Para ello implementa kernels personalizados de GEMV vectorizado con `half2` y reduccion warp, atencion causal GQA de una sola pasada con softmax online en FP32, fusion de QK-RMSNorm con NeoX RoPE, activacion SwiGLU fusionada y argmax en dispositivo para evitar copiar logits al host.

Su relevancia actual es la de una alternativa minimalista y auditable a stacks como llama.cpp o vLLM cuando se busca control total del codigo CUDA y un binario autonomo. El modelo de referencia con el que se ha probado es `cosmichackerx/qwen3-1.7b-codereason`, de 28 capas, GQA 16Q/8KV, `head_dim=128` y vocabulario de 151.936 tokens. El proyecto esta en una fase temprana: sin descargas ni likes en Hugging Face y con los benchmarks de T4 pendientes de publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++20 + CUDA para transformers Qwen3 (GQA, RoPE NeoX, QK-Norm, SwiGLU) |
| Parametros totales | No aplica (es un runtime); modelo de referencia probado: 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo Qwen3 cargado) |
| Tipos de cuantizacion | FP16 y BF16 en carga (conversion BF16 a FP16 en GPU). INT4/Q4_K planificado, no implementado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (BF16/FP16) con carga `mmap` sin copia |

## Arquitectura y entrenamiento

FlashQwen-CUDA no se entrena: es un motor de inferencia. Su arquitectura interna es un pipeline de kernels CUDA especializados para el bloque Transformer de Qwen3. La carga de pesos usa POSIX `mmap` sobre el fichero `safetensors`, lo que evita duplicar en RAM los tensores; a continuacion un kernel `bf16_to_fp16_kernel` convierte los pesos `bfloat16` a FP16 en la GPU para poder usar matematica FP16 nativa en `sm_75`, donde no hay Tensor Cores BF16.

Los kernels implementados en `src/kernels.cu` son: `gemv_fp16_warp_kernel` para el matvec de decodificacion con `M=1` (cargas `half2` vectorizadas, 4 warps por bloque, reduccion `__shfl_down_sync`); `qk_rmsnorm_rope_kernel`, que fusiona la QK-Norm por cabeza con la rotacion NeoX RoPE en memoria compartida y reduce a la mitad los lanzamientos por capa; `gqa_decode_attention_kernel`, una atencion GQA causal de una sola pasada con softmax online en FP32 sobre la KV-cache y sin round-trip intermedio a HBM de las puntuaciones; `rmsnorm_kernel` con reduccion warp-shuffle en FP32; `swiglu_kernel` fusionado para `silu(gate) * up`; y `argmax_fp16_kernel`, que hace la seleccion greedy en dispositivo para no copiar los 304 KB de logits al host en cada paso. Existe ademas un conmutador `--use-cublas` para comparar el GEMV propio con `cuBLAS GemmEx` en FP16.

El proyecto se compila con CMake para arquitecturas `sm_75` hasta `sm_90` (T4 a H100) y dispone de tests de paridad numerica frente a referencias FP32 en CPU y frente a PyTorch `transformers`.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (`M=1`, un solo stream).
- Ejecucion de modelos Qwen3 con GQA, QK-Norm, RoPE NeoX y MLP SwiGLU.
- Carga directa de pesos `safetensors` en BF16 o FP16 sin convertir a otro formato.
- Inferencia sin Python ni PyTorch en tiempo de ejecucion (binario nativo C++20).
- Conmutador entre GEMV propio con `half2` y `cuBLAS GemmEx` FP16 para comparativa de rendimiento.
- Telemetria JSON desde la CLI (`main.cpp`).
- Argumento de longitud de generacion (`--max-new-tokens`).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No soporta decodificacion especulativa, sampling (temperatura, top-p) ni lotes (`batch > 1`).

## Casos de uso

- Inferencia en GPU de gama baja: el motor esta disenado especificamente para Tesla T4 (`sm_75`), donde convierte pesos BF16 a FP16 para aprovechar la unidad FP16 nativa. Util para servicios con GPUs antiguas o instancias cloud economicas.
- Despliegue embebido sin dependencias Python: al compilar como binario C++20 autonomo, se puede integrar en contenedores minimos, sistemas empotrados con GPU o entornos donde no se permite instalar PyTorch por politica de seguridad o tamano de imagen.
- Auditoria y estudio de kernels CUDA: el codigo fuente de los kernels (GEMV con `half2`, softmax online en atencion GQA, fusion de QK-Norm y RoPE) sirve como referencia didactica y base para experimentos de optimizacion a bajo nivel.
- Benchmarking comparativo de GEMV frente a cuBLAS: el flag `--use-cublas` permite medir la diferencia entre un kernel artesanal y la biblioteca de NVIDIA en el mismo modelo y hardware, util para validar decisiones de ingenieria.
- Validacion de paridad numerica: los tests `ctest` comparan cada kernel contra referencias FP32 en CPU, lo que permite usar el proyecto como banco de pruebas para verificar que una implementacion CUDA produce logits equivalentes a PyTorch.
- Prototipado de modelos Qwen3 afinados: el proyecto se ha probado con `qwen3-1.7b-codereason`, de modo que cualquier checkpoint Qwen3 con la misma configuracion (28 capas, GQA 16Q/8KV, `head_dim=128`, vocabulario de 151.936) puede ejecutarse sin recompilar.
- Reproduccion de benchmarks en Colab T4: el script `bench/run_cloud_bench.py` genera metricas JSON de throughput, TTFT, VRAM y similitud coseno de logits frente a PyTorch, lo que facilita comparaciones reproducibles en hardware gratuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un bloque reservado para los resultados de Tesla T4 (tok/s, TTFT, VRAM, GB/s efectivos frente a los 320 GB/s de pico de la T4, similitud coseno de logits y tamano del binario) que se rellena tras ejecutar `bench/run_cloud_bench.py`, pero en el momento de la consulta aparece vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con el modelo de referencia Qwen3 1.7B en FP16 se puede estimar en torno a 3,4 GB de pesos mas la KV-cache, aunque el autor no publica la cifra medida.
- GPU recomendadas: NVIDIA Tesla T4 (`sm_75`) como objetivo principal de desarrollo y pruebas; el build cubre `sm_75` a `sm_90`, por lo que tambien es compatible con A100 y H100.
- GPU de consumo: no hay datos publicados para RTX 4090 u otras consumer GPU; el codigo compila para arquitecturas hasta `sm_90`, pero no se ha verificado ni documentado su funcionamiento en GPUs de consumo.
- Opciones de despliegue: compilacion propia con CMake (`-DCMAKE_CUDA_ARCHITECTURES=75`), ejecutable `./build/flashqwen`. No hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona un objetivo planificado de 120+ tok/s en T4 tras implementar kernels INT4/Q4_K fusionados, que reducirian el trafico HBM unas 3,5 veces, pero es una meta de roadmap y no una medida.
- Directorio de modelos: se pasa con `--model-dir` apuntando a un directorio con pesos `safetensors` de Qwen3.

## Comparativa con modelos similares

| Aspecto | FlashQwen-CUDA | llama.cpp | vLLM | PyTorch + transformers |
|---|---|---|---|---|
| Tipo | Motor de inferencia C++20/CUDA | Motor de inferencia C/C++ | Servidor de inferencia | Framework de referencia |
| Formato de pesos | `safetensors` BF16/FP16 | GGUF (incluye cuantizacion) | `safetensors`, FP16/BF16/FP8 | `safetensors` |
| Cuantizacion | FP16/BF16; INT4 planificado | Q2 a Q8, entre otras | FP8, AWQ, GPTQ | BitsAndBytes, etc. |
| Dependencias runtime | Ninguna (sin Python) | Ninguna (binario) | Python | Python |
| Soporte de modelos | Solo familia Qwen3 | Muy amplio | Muy amplio | Practicamente todos |
| Batched prefill / atencion | No (solo decode `M=1`) | Parcial | Si (PagedAttention) | Si |
| Sampling | No (solo greedy) | Si | Si | Si |
| Licencia | MIT | MIT | Apache 2.0 | Apache 2.0 |
| Madurez | Muy temprana (0 descargas) | Madura | Madura | Madura |

No hay datos de rendimiento publicados de FlashQwen-CUDA que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo de referencia Qwen3 hereda los sesgos propios de su entrenamiento, que no se documentan en la model card.
- Riesgo de alucinacion: no evaluado en esta ficha. El proyecto no publica evaluaciones de calidad de generacion, solo de paridad numerica.
- Alcance muy limitado: solo decodificacion greedy, un unico stream (`M=1`), sin sampling, sin lotes, sin prefill con FlashAttention y sin decodificacion especulativa.
- Compatibilidad restringida: la implementacion esta escrita para la configuracion concreta de Qwen3 (28 capas, GQA 16Q/8KV, `head_dim=128`, QK-Norm, vocabulario de 151.936). Otros modelos con arquitecturas distintas no estan soportados.
- Sin cuantizacion: de momento solo FP16/BF16, lo que limita el despliegue en GPUs con poca VRAM. Los kernels INT4/Q4_K son una linea de trabajo futura.
- Proyecto en fase inicial: 0 descargas y 0 likes en Hugging Face, benchmarks de T4 sin publicar y sin binarios de release. No se recomienda su uso en produccion sin evaluacion independiente.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar tambien la licencia del modelo Qwen3 que se cargue, que es independiente de la del motor.
- Idiomas: no hay informacion sobre los idiomas efectivamente soportados por el modelo cargado; la responsabilidad recae en el checkpoint Qwen3 elegido.
- Soporte de plataformas: el roadmap menciona binarios de release para Linux multiarquitectura como trabajo pendiente; por ahora es necesario compilar desde fuente con CUDA y un compilador C++20.

## Enlaces

- Hugging Face: https://huggingface.co/cosmichackerx/flashqwen-cuda
- Repositorio GitHub: https://github.com/cosmichackerx/flashqwen-cuda
- Modelo de referencia probado: https://huggingface.co/cosmichackerx/qwen3-1.7b-codereason
- Modelo complementario del autor (ciberseguridad, 4B + GGUF): https://huggingface.co/cosmichackerx/qwen3-4b-cybersec-defender
- Dataset del autor (cybersec-defender-instruct-5k): https://huggingface.co/datasets/cosmichackerx/cybersec-defender-instruct-5k
