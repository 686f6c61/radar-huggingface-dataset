# got2bjoe/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GB10

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GB10 es una cuantizacion NVFP4 de grupo uniforme del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicada por el usuario got2bjoe. El checkpoint ocupa 2,94 GB y esta empaquetado especificamente para aceleracion nativa en hardware Blackwell SM121 (DGX Spark, GB10, ARM64) bajo vLLM con `TP=PP=1`. Incorpora un parche de despacho W4A16 en CuTe-DSL (`vllm-gb10/dory2-adaptive-v3.py`) que sustituye el emulador Marlin generico.

El modelo base Dory 2.0 es un transformer hibrido con proyecciones Gated Delta Product (GDP) y atencion, con seleccion dinamica de bucle de 1 a 4 iteraciones y ventana de contexto de 256K tokens. La cuantizacion agrupa las 29 proyecciones GDP y de atencion, mas `lm_head`, en un formato NVFP4 uniforme por grupo, lo que reduce el peso de 3,50 GB a 2,94 GB y, segun el autor, mejora la velocidad de decodificacion entre un 36,5 % y un 68,7 % frente al checkpoint oficial.

Su relevancia es acotada pero tecnica: es una build de nicho para despliegues en DGX Spark que necesitan maximizar throughput de decodificacion en un modelo de 4B con contexto muy largo, sacrificando precision numerica frente a la version BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated Delta Product (GDP) y atencion; seleccion dinamica de 1 a 4 bucles |
| Parametros totales | 2.504.463.680 (segun metadatos del Hub; denominado "4B" por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | NVFP4 weight-only (block size 16, escalas `float8_e4m3fn`, escala global `float32`); 415 tensores NVFP4 y 359 BF16 sobre 1.604 tensores almacenados |
| Idiomas soportados | ingles (`en`) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors (pares NVFP4 empaquetados en `uint8`); repo de 3,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que combina capas de atencion con proyecciones Gated Delta Product (GDP), una variante de mecanismos de estado recurrente/lineal. Dory 2.0 introduce seleccion dinamica del numero de bucles de computo (`num_loops` de 1 a 4), lo que permite intercambiar calidad de razonamiento por latencia en tiempo de inferencia. El checkpoint cuantizado conserva esta funcionalidad, el contexto de 256K y el soporte de tool calling del modelo original.

La cuantizacion se realizo con NVIDIA ModelOpt 0.49.0 sobre la revision `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be` del modelo BF16. Todas las proyecciones GDP (`z, v, k, q, b, a`) y de atencion (`q, k, v`) se fusionaron en grupos NVFP4 uniformes con una escala global comun por grupo, evitando la fragmentacion en multiples llamadas de precision por matriz que sufren las builds NVFP4 genericas. El error relativo L2 maximo de pesos reportado es 0,09999. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento iterativo con seleccion dinamica de 1 a 4 bucles de computo.
- Razonamiento matematico: en AIME25 alcanza 25/30 (83,3 %) con `K=4` y tope de 32.768 tokens.
- Tool calling estructurado en JSON (verificado con el parser `qwen3_coder` en `K=4`).
- Aritmetica basica verificada en `K=1..4` (por ejemplo, 17 x 23 = 391).
- Contexto largo de hasta 262.144 tokens con cache KV `last_loop`.
- Decodificacion especulativa con `loop_draft` (`num_speculative_tokens=3`, `draft_loops=1`).
- Soporte exclusivo de ingles; no se declaran capacidades multilingues.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Razonamiento matematico de alta precision en local: con `K=4` y un tope de 32.768 tokens el modelo resuelve problemas de competicion (83,3 % en AIME25), adecuado para entornos sin acceso a API externa en DGX Spark.
- Agentes con tool calling: el soporte verificado de JSON estructurado permite integrarlo en pipelines de agentes que invocan funciones, con el parser `qwen3_coder` en vLLM.
- Analisis de documentos largos: la ventana de 256K tokens permite procesar libros tecnicos o bases de codigo completas en una sola pasada, con cache KV `last_loop` para reducir huella de memoria.
- Despliegue en DGX Spark con throughput maximizado: el parche CuTe-DSL W4A16 eleva la decodificacion de 26,28 a 35,88 t/s en `K=1`, util para servidores de inferencia de un solo usuario en GB10.
- Generacion de codigo asistida con razonamiento por bucles: la seleccion dinamica de `K` permite usar `K=1` para autocompletado rapido y `K=4` para tareas de depuracion compleja.
- Investigacion sobre cuantizacion NVFP4 en Blackwell: el repo incluye manifiestos (`track-b-manifest.json`, `quantization_allocation.json`) y el parche de despacho, utiles como referencia reproducible para estudiar el impacto de la cuantizacion por grupos en modelos hibridos.

## Benchmarks y rendimiento

Hardware de referencia: NVIDIA GB10 (SM121, 48 SMs, 128 GB LPDDR5X unificada), CUDA 13.0.2, PyTorch 2.14.0+cu130, FlashInfer 0.7.2.post1, vLLM `ff70447`, `TP=PP=1`, `FLASH_ATTN`.

Throughput de decodificacion en una sola peticion (prompt fijo, `temperature=1.0`, `top_p=0.95`, `seed=42`, `max_tokens=256`, `ignore_eos=True`):

| Bucles (`num_loops`) | Checkpoint oficial 3,50 GB (Marlin) | Checkpoint oficial 3,50 GB (B12x W4A4) | Este paquete 2,94 GB + parche GB10 | Mejora vs. original |
| :---: | :---: | :---: | :---: | :---: |
| K = 1 | 26,28 t/s | 22,86 t/s | 35,88 t/s | +36,5 % |
| K = 2 | 22,62 t/s | 20,79 t/s | 34,70 t/s | +53,4 % |
| K = 3 | 18,09 t/s | 17,96 t/s | 30,52 t/s | +68,7 % |
| K = 4 | 18,44 t/s | 16,01 t/s | 27,97 t/s | +51,7 % |

Ablacion: aplicar solo el parche adaptativo sobre el checkpoint oficial de 3,50 GB alcanza 32,13 / 25,06 / 23,74 / 22,45 t/s en `K=1..4`; el resto de la ganancia proviene del checkpoint NVFP4 de 2,94 GB.

Calidad en AIME25 (`math-ai/aime25`, 30 problemas, `temperature=0.6`, `top_p=0.95`, `seed=42`, una ejecucion):

| Configuracion | Tope de tokens | Puntuacion | Precision en completados | Cortados por tope | Respuestas erroneas | Tokens medios |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| K = 1 | 16.384 | 14/30 (46,7 %) | 14/14 (100 %) | 16 | 0 | 12.517 |
| K = 4 | 32.768 | 25/30 (83,3 %) | 25/25 (100 %) | 5 | 0 | 15.328 |

El autor advierte que no es una comparacion controlada frente a BF16 ni frente a los numeros oficiales de NeMo Evaluator, que los topes de tokens difieren entre `K=1` y `K=4`, y que `K=2`, `K=3`, divergencia KL, perplejidad e IFBench, GPQA y AA-LCR no se han evaluado en esta build.

## Requisitos de hardware

- VRAM/almacenamiento: 2,94 GB de pesos en NVFP4; el repo completo ocupa 3,0 GB.
- Hardware objetivo: NVIDIA GB10 / DGX Spark (SM121, ARM64) con 128 GB de memoria unificada. Requiere Compute Capability 12.1.
- No es una build portable: el parche CuTe-DSL W4A16 esta escrito para SM121 y el autor exige `TP=PP=1`, `--dtype bfloat16`, vLLM con soporte Dory 2.0 (rama `ff70447` / PR #69214) y FlashInfer >= 0.7.2.post1.
- GPU consumer: no disponible; no se reportan pruebas en RTX 4090 u otras arquitecturas.
- Despliegue: vLLM en contenedor Docker con CUDA 13.0 y el parche `vllm-gb10/dory2-adaptive-v3.py` montado sobre `dory2.py`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,97 a 35,88 t/s de decodificacion en una sola peticion segun `num_loops`, medidos en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Dory2.0-4B-NVFP4-GB10) | 2,50B (metadatos) | 256K | NVFP4 weight-only + parche CuTe-DSL SM121 | openmdw-1.1 | Hugging Face, 0 descargas |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | no disponible | 256K | BF16 | openmdw-1.1 | Hugging Face (oficial NVIDIA) |
| Checkpoint oficial NVFP4 3,50 GB | no disponible | 256K | NVFP4/MXFP8/BF16 por matriz | no disponible | referenciado en la model card |

La comparativa con modelos de otros fabricantes de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no se declara soporte multilingue.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de IFBench, GPQA ni AA-LCR en esta build.
- La cuantizacion NVFP4 introduce error numerico (relL2 maximo 0,09999); no se ha medido la degradacion frente a BF16 en tareas generales.
- Dependencia fuerte de hardware: SM121 (GB10) y un parche de despacho no oficial; no funcionara en GPUs sin esa arquitectura.
- Requiere una version especifica de vLLM (rama `ff70447` / PR #69214) y FlashInfer >= 0.7.2.post1, lo que limita la portabilidad a produccion.
- El resultado de AIME25 se obtuvo con una sola ejecucion y topes de tokens distintos entre configuraciones; no es comparable directamente con cifras oficiales.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el Hub la etiqueta como `other`.
- Los metadatos del Hub muestran "8-bit" por los tensores de escala `float8_e4m3fn`, aunque los pesos son 4-bit NVFP4 empaquetados en `uint8`.
- Repositorio con 0 descargas y 0 likes; el mantenimiento y soporte del parche no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/got2bjoe/NVIDIA-Nemotron-Labs-Dory2.0-4B-NVFP4-GB10
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de vLLM para Dory 2.0: PR #69214 (rama `ff70447`)
