# luvette/lfm3-1.7b-scratch

## Resumen
`lfm3-1.7b-scratch` es un port completo y ejecutable del modelo `LiquidAI/LFM3-1.7B` (1.728.801.536 parámetros) a Scratch 3.0, desarrollado por el usuario luvette. El objetivo no es mejorar la calidad del modelo base, sino demostrar que es posible ejecutar inferencia de texto de un transformer de 1,7B parámetros íntegramente en el navegador, sin llama.cpp, sin Transformers.js, sin servidor de inferencia y sin llamadas a API. Cada capa de la arquitectura tri-híbrida original —tokenización BPE, embeddings, RMSNorm, RoPE parcial, convolución corta con estado persistente, atención GQA con ventana deslizante, MLP SwiGLU, cabeza LM ligada de 128K y bucle de muestreo— está implementada con bloques nativos de Scratch 3.0.

El modelo se distribuye cuantizado en INT4 simétrico con grupo de 32 (975 MB) y se ejecuta en tres niveles: Scratch puro (0,22 tok/s), TurboWarp con kernel JS opcode-verificado (0,86 tok/s) y WebGPU WGSL (6,24 tok/s como techo de matmul). La relevancia actual reside en su diseño de almacenamiento de pesos por clones y decodificación por píxeles de disfraz, que sirve como referencia técnica reproducible para portar modelos locales al navegador de forma totalmente offline.

Se trata de un finetune derivado de `LiquidAI/LFM3-1.7B`, con licencia `lfm-open-license-v1.0`, idioma inglés y soporte de generación de texto y chat con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido: 13 convoluciones cortas con compuerta, 5 capas de atención con ventana deslizante de 256, 6 capas restantes de atención completa (según model card del port) |
| Parametros totales | 1.728.801.536 (1.728.053.248 cuantizados + 748.288 en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K (cabeza LM ligada de vocab_size 128.000); ventana deslizante de 256 en 5 capas |
| Tipos de cuantizacion | INT4 simétrico g=32 (seleccionado); también probados INT4 g=64, g=128, INT4+E8 y INT4 asimétrico |
| Idiomas soportados | en |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | Quantizado INT4 en formato propio del port (repo de 2,0 GB; pesos seleccionados ~975 MB); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo base `LiquidAI/LFM3-1.7B` emplea una arquitectura tri-híbrida de 24 capas con `hidden_size=2048`, `intermediate_size=7680` (SwiGLU) y `vocab_size=128000` con `embed_tokens`/`lm_head` ligados. La configuración combinada por el port incluye 13 convoluciones cortas con compuerta (capas 0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21 y 23), con `in_proj` 2048→6144, convolución causal depthwise de ancho 7 con estado persistente `CS{layer}` de 2048×6, y `out_proj` 2048→2048 sin sesgo; 5 capas de atención con ventana deslizante (`sliding_window=256`, RoPE con theta 10000, QK-RMSNorm y puerta sigmoidea por cabeza) y el resto de capas de atención completa. La model card del port no detalla la composición de datos de entrenamiento ni si hubo RLHF o DPO en el modelo base.

Como innovación técnica del port, destaca el diseño de exprimido de pesos en "clones" de Scratch (247 clones × 18 ranuras) y almacenamiento por píxeles de disfraz con decodificación verificada bit-exacta (256/256 valores de byte 0x00..0xFF), un tokenizador ByteLevel BPE nativo en Scratch (128K vocabulario, 293.320 merges repartidos en dos listas < 200K), y kernels de matmul INT4 verificados por opcode para TurboWarp y WebGPU WGSL. Las capas "no matmul" (RMSNorm, RoPE, conv, gates) se calcularon con precisión FP32.

## Capacidades

- Generación de texto autoregresiva con muestreo greedy o top-k y penalización de repetición.
- Tokenización ByteLevel BPE nativa en Scratch (128K vocabulario), con coincidencia exacta al tokenizador Rust de Hugging Face en 5/5 casos.
- Modo chat con etiquetas especiales: `<|startoftext|>`, `<|im_start|>`, `<|im_end|>` y etiquetas think para razonamiento explícito.
- Resolución de prompts cortos de conocimiento factual y matemáticas básicas (p. ej. `The capital of France is → " Paris"`; `What is 2 + 2? → "2"`).
- Ejecución offline total en el navegador: no depende de servidor, API ni librerías externas.
- Soporte de KV cache con ventana deslizante y estado persistente de convolución corta para decodificación larga.
- Capacidades multilingües: limitadas a inglés según la model card.
- Tool calling / function calling y uso de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Demostración educativa de inferencia LLM en navegador: permite a pedagogos y desarrolladores mostrar cómo funciona un transformer capa a capa con bloques de Scratch, sin infraestructura de servidor, usando el modelo completo de 1,7B.
- Prototipado offline sin dependencias: útil en entornos air-gapped o sin acceso a red, donde se necesita generar texto en cliente (Chrome) con un runtime único y sin instalar llama.cpp ni librerías JS.
- Investigación sobre cuantización de extremo a extremo: la tabla de barrido INT4 (g=32 vs g=64 vs g=128 vs E8 vs asimétrico) ofrece puntos de comparación reproducibles para estudiar el impacto de la cuantización en logits y generación.
- Verificación de kernels: el port incluye comparaciones de paridad frente a una referencia NumPy Q4 empaquetada (coseno de logits ~0,99999999999, max|diff| ~1e-5), útil como banco de pruebas para kernels de matmul INT4 en JS/WebGPU.
- Educación en tokenización BPE: el tokenizador nativo en Scratch replica el tokenizador de Hugging Face, por lo que puede emplearse para enseñar el funcionamiento de merges BPE y clases de caracteres Unicode.
- Evaluación comparativa de motores de ejecución: la discrepancia medida entre Scratch puro (4.577 ms/token), TurboWarp+JS (1.160 ms/token) y WebGPU (160 ms/token) sirve para elegir tier de ejecución según el presupuesto de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor en Apple M4, Chrome 159 + TurboWarp VM son los siguientes:

| Metrica | Valor |
|---|---|
| Tiempo por token, Tier 1 Scratch puro | 4.577,1 ms (0,22 tok/s) |
| Tiempo por token, Tier 2 TurboWarp+JS | 1.160,7 ms (0,86 tok/s) |
| Tiempo por token, Tier 3 WebGPU WGSL | 160,2 ms (6,24 tok/s, techo matmul) |
| Matmul 2048×2048 INT4 (stage 2) Scratch / JS / WebGPU | 104,5 ms / 26,5 ms / 2,56 ms |
| Paridad end-to-end `final_h` coseno vs referencia NumPy Q4 | 0,999999999998 |
| Paridad end-to-end `logits` coseno vs referencia NumPy Q4 | 0,9999999999996 |
| max\|diff\| logits vs referencia NumPy Q4 | 7,58e-6 a 1,02e-5 |
| Coincidencia Top-1 en 3 prompts | 3/3 (`4741`, `597`, `26`) |
| Decodificación greedy 8 tokens | 8/8 exactos (`" Paris and it is known for the Eiffel"`) |
| Memoria JS heap para el modelo completo | 1.235,1 MB |
| Tokenizador nativo Scratch vs Rust tokenizers | 5/5 coincidencias (~21 ms por prompt) |
| Prefill 6 / 24 / 26 tokens (Tier 2) | 5.906 / 22.563 / 24.633 ms |

## Requisitos de hardware

- VRAM estimada: no se mide VRAM de GPU en la información disponible. El modelo cuantizado INT4 g=32 ocupa ~975 MB; en memoria JS del navegador consume 1.235,1 MB de heap.
- GPU recomendadas: el autor valida sobre Apple M4 (Metal 3) con Chrome 159 + TurboWarp. No se ofrecen mediciones para A100, H100, RTX 4090 ni otros.
- Cabe en GPU de consumo: no disponible como medición; el diseño está orientado a ejecución en navegador sobre hardware tipo Apple M4, no a CUDA.
- Opciones de despliegue: Scratch 3.0 puro, TurboWarp + kernel JS opcode-verificado, y WebGPU WGSL. No se soportan vLLM, llama.cpp, Ollama, TGI ni safetensors/GGUF nativos en este repo.
- Latencia y throughput: 0,22 tok/s en Scratch puro; 0,86 tok/s en TurboWarp+JS; 6,24 tok/s en WebGPU (techo de matmul, no extremo a extremo).

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparativas cuantitativas con otros modelos de la misma categoría. Como referencia cualitativa, el propio port cita `GPT-2 in Scratch` (freecode.sh/scratch-gpt2) como inspiración de diseño, pero sin tabla de comparación de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo base es de 1,7B parámetros y la cuantización INT4 reduce el coseno de logits a 0,95 frente a la referencia FP16 (MAE 0,889 en la variante seleccionada); los resultados de generación muestran contenido plausible pero no verificado (p. ej. `" Paris and the population of Paris is 2."`).
- Limitaciones de contexto e idioma: solo inglés; la ventana deslizante de 256 en 5 capas limita la atención efectiva en partes de la pila aunque la cabeza LM soporta 128K.
- Restricciones de licencia: `lfm-open-license-v1.0` no es una licencia permisiva estándar; conviene revisar sus términos antes de uso comercial, dado que la model card enlaza a la licencia del modelo base en `LiquidAI/LFM3-1.7B`.
- Caveat de producción: el tier Scratch puro (0,22 tok/s) y el tier TurboWarp (0,86 tok/s) no son aptos para producción interactiva; solo el tier WebGPU (6,24 tok/s citado como techo de matmul) se acerca a un umbral usable, y no hay medición de throughput extremo a extremo en ese tier.
- El repositorio corresponde a un port de demostración, no a un checkpoint estándar: no hay safetensors ni GGUF, y la ejecución depende de Scratch 3.0, TurboWarp o un navegador compatible con WebGPU.
- La configuración descrita en la model card cubre solo 18 de las 24 capas (13 conv + 5 sliding attention); la composición exacta de las 6 capas restantes no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/lfm3-1.7b-scratch
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia (enlace de la model card): https://huggingface.co/LiquidAI/LFM3-1.7B
- Inspiración de diseño: https://freecode.sh/scratch-gpt2
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
