# ahrazzle/SiliGemma-2.0

## Resumen

SiliGemma-2.0 es la segunda generación del motor de inferencia "bare-metal" C++20/CUDA publicado por Moissanite Labs / Foundation-0 bajo el identificador `ahrazzle/SiliGemma-2.0`. No es un modelo entrenado desde cero, sino un *fine-tune* y reempaquetado del modelo base `google/gemma-4-E2B-it`, orientado a ejecución de altísimo rendimiento sobre GPUs Ampere (`sm_86`) sin dependencias de Python, PyTorch, `transformers` ni `cuBLAS` en tiempo de decodificación.

El artefacto combina un motor de inferencia de 47 kernels CUDA con cero *spills* de registros (≤48 registros, 0 B de pila, 0 instrucciones `LDL`/`STL` verificadas en SASS) y un archivo de pesos cuantizados `gemma4_formb_g32.slgb` con codificación Extended Hamming `[16, 11, 4]` `A_16 Block-H4` a 4,5 bits por peso y grupo de 32. El resultado son 151,39 tok/s en decodificación de un solo flujo y 941,61 tok/s en lote de 16, con un contexto de 128K servido en 2.154,83 MiB de VRAM asignada de forma estática.

La relevancia del proyecto está en su enfoque de ingeniería de sistemas: paridad numérica FP32 verificada frente al archivo `.slgb` original, corrección de errores SECDED en vivo sobre la caché KV, guardas de valores atípicos residuales y contenedor de contexto completo en menos de 2,2 GiB. Está pensado para despliegues de inferencia de bajo consumo y alto *throughput* en hardware consumer de gama Ampere, no para entrenamiento ni para uso generalista fuera de su motor propietario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4) con motor de inferencia CUDA `sm_86` propietario; cuantización Block-H4 con Extended Hamming `[16, 11, 4]` |
| Parámetros totales | no disponible (el modelo base es `gemma-4-E2B-it`; el autor no publica el recuento) |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K, verificado en vivo hasta `pos = 131071`) |
| Tipos de cuantización | INT4 a 4,5 bpw con grupo 32 (`gemma4_formb_g32.slgb`); ablación medida sobre `{3.125bpw_g128, 4.125bpw_g128, 4.500bpw_g32, 16.000bpw_bf16}` |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada del modelo base; enlace a la licencia de Gemma 4) |
| Formato de pesos | `.slgb` (archivo `gemma4_formb_g32.slgb`) con motor CUDA propietario; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4. Sobre él, SiliGemma-2.0 aplica un proceso de cuantización y reempaquetado propietario: los pesos se almacenan en un archivo `.slgb` con codificación Extended Hamming `[16, 11, 4]` `A_16 Block-H4` a 4,5 bpw con grupo de 32, y la decodificación se realiza mediante 47 kernels CUDA escritos a mano para arquitectura Ampere `sm_86`, sin `cuBLAS` ni `transformers`. El motor incluye GEMVs `dp4a22` con radix-128 de tres miembros `int32_t`, atención con `SPLIT_T = 16`, RMSNorm paralela de dos etapas con cuantización `H_4`, GeGLU cacheado en SMEM, `down_proj` con `Split-K=8` y GEMMs de Tensor Core `mma.sync.m16n8k16` con pares FP16.

El autor no documenta el proceso de entrenamiento ni el dataset utilizado para el *fine-tune*; la información disponible se centra en la ingeniería de inferencia. Sí se documentan innovaciones numéricas: guarda de valores atípicos residuales en las dimensiones `{438, 1295, 221, 850}`, persistencia en vivo de U-4 (`rho_cuda = 0.00202`), parada adaptativa por banda limpia (`tau_sr = 1.0041`, `tau_cos = 0.3010`), contracción QR de doble Gram-Schmidt para `K=3` con fuga de subespacio de 1,118e-7, y verificación de que la transformación `Sloane Had.16.3` reduce la perplejidad de `WT2 test` un 30,53 % (de 397,41 a 276,06) frente a `Block-H4`. La ablación de Pareto-BPW sobre las 277 matrices cuantizadas confirma que 4,500 bpw es el punto mínimo de MSE dentro del presupuesto de 1.282.203.648 B.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base `gemma-4-E2B-it`.
- Razonamiento de múltiples pasos con modo de parada adaptativa (`Adaptive`, `K` medio en vivo de 1,601) y modo determinista `K=1`.
- Decodificación por lotes de hasta `B=16` con Tensor Cores, orientada a servir múltiples peticiones concurrentes.
- Contexto largo de 128K tokens con caché KV en BF16 y corrección SECDED en vivo.
- Ejecución sin dependencias de Python, PyTorch, `transformers` ni `cuBLAS` en tiempo de decodificación.
- No se documentan capacidades de visión, audio, *tool calling* ni *function calling* en la información disponible.

## Casos de uso

- Servicio de chat de bajo consumo en GPU consumer Ampere: el motor sostiene 151,39 tok/s en un solo flujo con 0,5323 J/tok a 79,82 W, adecuado para asistentes conversacionales en una única RTX con 2,2 GiB de VRAM ocupada.
- Servidor de inferencia por lotes: con 941,61 tok/s a `B=16` y 0,0852 J/tok, encaja en despliegues de alta concurrencia donde el coste energético por token es crítico.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en entornos embebidos o *edge* con GPU Ampere: la ausencia de Python y PyTorch en tiempo de decodificación simplifica el empaquetado en contenedores mínimos y reduce la superficie de ataque.
- Investigación en cuantización: el archivo `.slgb` y las métricas de paridad FP32 (3,042e-4 en `B=1 K=1`) sirven como referencia reproducible para estudiar esquemas Block-H4 y Extended Hamming.
- Evaluación de fiabilidad de memoria: la implementación SECDED/IRIS con 27/27 ejecuciones sin disparos no inyectados permite probar tolerancia a fallos en caché KV sobre hardware con ECC.
- Prototipado de motores de inferencia: el código CUDA de 47 kernels con cero *spills* es una base para estudiar optimizaciones de registros y ocupación en `sm_86`.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Throughput `B=1 K=1` | 151,39 tok/s (+11,14 % vs. SiliGemma 1.0) |
| Throughput `B=1 K=2` | 118,75 tok/s |
| Throughput `B=1` adaptativo (K medio 1,601) | 129,34 tok/s |
| Throughput `B=16 K=1` | 941,61 tok/s (+6,58 % vs. SiliGemma 1.0) |
| Throughput `B=16 K=2` | 740,94 tok/s |
| Eficiencia energética `B=1` | 0,5323 J/tok / 1,879 tok/J a 79,82 W |
| Eficiencia energética `B=16` | 0,0852 J/tok / 11,735 tok/J a 79,83 W |
| VRAM asignada para 128K | 2.154,83 MiB (2.158,80 MiB con ECC72) |
| Paridad FP32 `B=1 K=1` | 3,042e-4 (6/6) |
| Paridad FP32 `LoopCD` | 3,128e-4 (6/6) |
| Paridad FP32 `K=3` | 4,873e-4 (6/6) |
| Paridad FP32 `B=16` | 3,196e-4 (48/48) |
| NLL `GSM8K test` (`K=1`) | 2,0493 (frente a 2,1174 sin guarda) |
| NLL `GSM8K test` adaptativo | 2,0688 |
| NLL `WT2 test` adaptativo | 5,8571 |
| Perplejidad `WT2 test` con `Sloane Had.16.3` | 276,06 (frente a 397,41 con `Block-H4`) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K en precisión) en la información disponible; las cifras anteriores son métricas internas del motor y de paridad numérica.

## Requisitos de hardware

- VRAM: 2.154,83 MiB asignados de forma estática para el contexto completo de 128K; 2.158,80 MiB incluyendo la disposición ECC72 `P4`/`P6`/`P8`.
- GPU: exclusivamente arquitectura Ampere `sm_86` (RTX 30xx, A10, A40, A100); no se soportan arquitecturas anteriores ni posteriores según la información disponible.
- Cabe en GPUs consumer Ampere con al menos 4 GiB de VRAM libre, como RTX 3060, 3070, 3080 o 3090.
- Despliegue: motor propietario C++20/CUDA con `libsiligemma_kernels.so` y binario independiente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 151,39 tok/s en `B=1` y 941,61 tok/s en `B=16`; consumo medido de 79,82–79,83 W.
- No requiere Python, PyTorch, `transformers` ni `cuBLAS` en tiempo de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Motor de inferencia |
|---|---|---|---|---|---|
| SiliGemma-2.0 | no disponible | 128K | Apache 2.0 | `.slgb` propietario | CUDA `sm_86` propietario |
| google/gemma-4-E2B-it | no disponible | no disponible | Gemma 4 (Apache 2.0 heredada) | safetensors | `transformers`, vLLM, etc. |
| SiliGemma 1.0 | no disponible | no disponible | Apache 2.0 | `.slgb` propietario | CUDA `sm_86` propietario |

No se dispone de datos de benchmarks estándar para comparar el rendimiento en tareas (MMLU, HumanEval, GSM8K) frente a alternativas de la misma categoría. La comparación disponible se limita a métricas de *throughput* y eficiencia energética del motor: SiliGemma-2.0 supera a SiliGemma 1.0 en un 11,14 % en `B=1` y un 6,58 % en `B=16`.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- Requiere hardware Ampere `sm_86`; no funciona en GPUs anteriores (Turing, Volta) ni posteriores (Hopper, Blackwell) según la información disponible.
- El formato de pesos `.slgb` y el motor CUDA son propietarios; no hay soporte para ecosistemas estándar como `transformers`, vLLM, llama.cpp u Ollama.
- No se documentan datos de sesgos, alucinación ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 se hereda del modelo base, pero el enlace a la licencia de Gemma 4 debe revisarse para uso comercial, ya que puede imponer restricciones adicionales.
- El autor no publica el recuento de parámetros, la composición del dataset de *fine-tune* ni los resultados de benchmarks estándar, lo que limita la evaluación independiente.
- El proyecto tiene 0 *likes* y 676 descargas; la madurez y el soporte de la comunidad son limitados.
- Las métricas de paridad y corrección SECDED son internas del autor y no han sido verificadas de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-2.0
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Repositorio GitHub: https://github.com/Moissanite-Labs/siligemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
