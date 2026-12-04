# ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

SmolLM2-360M SiliQuant A16 + Block-H4 es una versión cuantizada del modelo SmolLM2-360M de HuggingFaceTB, publicada por ahrazzle (Moissanite Labs / Foundation-0) bajo el formato propietario `siliquant-hf-v1`. No se trata de un modelo entrenado desde cero, sino de un checkpoint de SmolLM2-360M (arquitectura Llama con `tie_word_embeddings=True`) cuyos pesos lineales han sido recomprimidos mediante cuantización de retícula algebraica, reduciendo el checkpoint a 294,5 MiB (2,34x de compresión total frente a BF16) con un ancho de bits efectivo de 5,4448 bpw.

El interés técnico reside en el esquema de codificación: cada vector de pesos se proyecta sobre la retícula `A_16 = 2Z^16 + C_[16,11,4]`, codificada con bits sistemáticos de Hamming extendido `[16,11,4]` (`qham11`, 0,6875 bpw), cocientes empaquetados al mínimo de bytes (`qquot`, `k_bits` en {2,3,4}) y tuplas CSR dispersas para desbordamientos. La rotación `Block-H4` y el plegado offline de `down_proj` (QuadSnake) eliminan el coste de recolección en tiempo de ejecución (`perm_in=None` en las 224 capas).

El modelo declara récords internos de la familia SmolLM2-360M en divergencia KL sobre CPython y WikiText-2, con verificación SECDED sin errores de síndrome en 19.660.800 bloques `A_16`. Es relevante para quienes investigan cuantización extrema de LLM pequeños y para despliegues de generación de texto en inglés con huella de memoria mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base SmolLM2-360M, `tie_word_embeddings=True`) |
| Parámetros totales | 247.237.974 (según safetensors); la model card cita 314.572.800 pesos en capas lineales cuantizadas |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | `siliquant-hf-v1`: retícula `A_16`, Hamming extendido `[16,11,4]`, cocientes `k_bits` en {2,3,4}, escalas en fp16/fp32 con bits IEEE-754 exactos; grupo `g=32`; objetivo 4,5 bpw; 5,4448 bpw efectivos |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (heredada de SmolLM2-360M) |
| Formato de pesos | `safetensors` (`model.safetensors`, 308.775.161 B / 294,5 MiB); requiere `custom_code` |

## Arquitectura y entrenamiento

El modelo base SmolLM2-360M es un transformer decoder-only tipo Llama con embeddings atados. Sobre él se aplica una cuantización post-entrenamiento (PTQ) con receta `b45_hA16_BlockH4_quad_snake_down_zerocost`: rotación `Block-H4`, plegado algebraico offline de las permutaciones de fila de entrada de `down_proj` hacia las filas de salida de `gate_proj`/`up_proj` (QuadSnake), y escalas por columna (`use_colscale=True`). El resultado es `perm_in=None` en las 224 capas, es decir, cero sobrecoste de recolección en inferencia.

La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2 (12 secuencias de 512 tokens, `g=32`). No se realizó entrenamiento adicional ni fine-tuning: es una transformación de pesos. La verificación SECDED reporta 0 errores de síndrome sobre 19.660.800 bloques `A_16` con `max_abs_roundtrip_diff=0.0`. Embeddings, `lm_head`, pesos RMSNorm y sesgos permanecen en `bfloat16` sin tocar. El SHA-256 de `model.safetensors` es `ef5855c685128b99440fb18bd5e5d1d313d1a3972f188ca3d94a159a4e2db5a2`.

## Capacidades

- Generación de texto en inglés, heredada íntegramente de SmolLM2-360M.
- Razonamiento básico y respuesta a instrucciones de complejidad baja, limitado por el tamaño del modelo base (360M).
- Generación de código y matemáticas elementales, con calidad propia de un modelo de 360M.
- Tool calling y function calling: no documentado en la información disponible para esta versión cuantizada.
- Razonamiento multi-paso y uso como agente: no documentado; el tamaño del modelo limita su fiabilidad en cadenas largas.
- Capacidades multilingües: solo inglés declarado.
- Sin modo thinking, visión ni audio.
- Inferencia estándar vía `transformers` `from_pretrained` con `custom_code`, sin compilación CUDA/C++ adicional.

## Casos de uso

- Evaluación de técnicas de cuantización extrema: sirve como referencia reproducible para comparar recetas de retícula (`Block-H2` frente a `Block-H4`) midiendo KL y PPL sobre CPython y WikiText-2 con el mismo checkpoint base.
- Generación de texto en dispositivos con memoria muy limitada: con 294,5 MiB de checkpoint, cabe en entornos embebidos, CPUs y GPUs de gama baja donde un BF16 de 360M no sería viable.
- Prototipado rápido de pipelines de NLP en inglés: autocompletado, resumen corto y clasificación zero-shot de baja exigencia, con arranque casi instantáneo por el tamaño reducido.
- Servicio de alto throughput en CPU: al reducir el ancho de banda de memoria por token, permite desplegar muchas instancias concurrentes en un solo host.
- Docencia e investigación sobre codificación algebraica de pesos: el esquema Hamming `[16,11,4]` con verificación SECDED es un caso de estudio práctico de tolerancia a errores en almacenamiento de pesos.
- Pruebas de integración de `custom_code` en `transformers`: valida el flujo de carga de checkpoints con código personalizado antes de migrar a modelos mayores.
- Baseline para comparativas de compresión: útil para medir el coste real en calidad (PPL 5,12 frente a 5,04 BF16 en CPython) de recetas de 4,5 bpw en modelos pequeños.

## Benchmarks y rendimiento

Métricas declaradas por el autor, medidas contra el SmolLM2-360M BF16 de referencia con las mismas particiones de evaluación:

| Métrica | BF16 referencia | Esta versión | Comparación |
|---|---|---|---|
| PPL CPython held-out | 5,044993 | 5,124338 | KL 0,025417 (-22,88 % frente a Block-H2) |
| Top-1 CPython | 100,0 % | 92,2945 % | `perm_in=None` en 224 capas |
| PPL WikiText-2 validación | 16,394834 | 16,926345 | KL 0,027934 (-21,65 % frente a Block-H2) |
| Top-1 WikiText-2 | 100,0 % | 90,4110 % | 5,4448 bpw cuantizados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,5 GB en FP16/BF16 para el checkpoint (294,5 MiB de pesos más overhead de activaciones y caché KV); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta pruebas en una RTX 3080 Laptop (8 GiB). Funciona también en CPU.
- Cabe en GPU consumer: sí, en todas las generaciones recientes (GTX 1050 en adelante, iGPUs con suficiente memoria compartida).
- Opciones de despliegue: `transformers` con `custom_code` (vía `from_pretrained`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible, dado el formato propietario `siliquant-hf-v1`.
- Latencia y throughput: no registrados. El autor documenta telemetría energética parcial: consumo de 13,27 W a 20,70 W en la RTX 3080 Laptop durante el barrido de cuantización, y 48,24 Wh (173.656,88 J) para la campaña completa en CPU, sin métricas por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M SiliQuant (este) | 247M | No disponible | `siliquant-hf-v1`, 5,4448 bpw, 294,5 MiB | Apache 2.0 | Hugging Face |
| SmolLM2-360M (BF16) | 362M | 8.192 tokens (modelo base) | safetensors BF16 | Apache 2.0 | Hugging Face |
| SmolLM2-360M cuantizado GGUF Q4_K_M | 362M | 8.192 tokens | GGUF, ~4,5 bpw | Apache 2.0 | Hugging Face / llama.cpp |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparación de rendimiento frente a alternativas no está disponible en la información proporcionada; solo se documentan las métricas internas frente al BF16 de referencia.

## Limitaciones y advertencias

- Modelo base de 360M: capacidad de razonamiento, código y matemáticas limitada; no apto para tareas que requieran conocimiento factual amplio o cadenas de razonamiento largas.
- Solo inglés declarado; no hay evaluación multilingüe.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La cuantización introduce degradación medible: PPL 5,12 frente a 5,04 en CPython y 16,93 frente a 16,39 en WikiText-2; top-1 del 92,29 % y 90,41 % respectivamente.
- Formato propietario `siliquant-hf-v1`: requiere `custom_code` y no es compatible con ecosistemas estándar de cuantización (GGUF, AWQ, GPTQ, EXL2); esto limita el despliegue en vLLM, llama.cpp u Ollama.
- Las métricas de récord ("all-time record") son afirmaciones del autor sobre su propia familia de recetas, no comparaciones independientes con terceros.
- Las lecturas energéticas no están garantizadas según el propio autor (estado térmico, temperatura ambiente, curva de ventilador y límites dinámicos de potencia).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base SmolLM2-360M y los términos de `custom_code` del repositorio.
- No hay información sobre tool calling, agentes ni contexto máximo efectivo en esta versión; asumir los del modelo base con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SmolLM2-360M-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Colección SiliQuant Stratified Lattice Quantized LLMs: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Modelo base SmolLM2-360M: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Licencia del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M/blob/main/LICENSE
