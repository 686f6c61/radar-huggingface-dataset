# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw

## Resumen

Qwen2.5-3B SiliQuant A16 + Block-H4 es una versión cuantizada del modelo Qwen2.5-3B de Alibaba Qwen, publicada por ahrazzle (Moissanite Labs / Foundation-0) bajo el formato propietario `siliquant-hf-v1`. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint de Qwen2.5-3B cuyos pesos lineales han sido comprimidos mediante una técnica de cuantización en retícula (lattice quantization) que combina un código Extended Hamming [16, 11, 4] con una rotación Hadamard Block-H4 y un balanceo de carga QuadLPT con ponderación de raíz cuadrada (p=0.5).

El interés de esta ficha reside en el método de compresión, no en las capacidades del modelo base, que son las de Qwen2.5-3B. El autor reporta un checkpoint de 2,27 GiB (frente a los aproximadamente 6,2 GB en BF16 del original), una compresión total de 2,5298x y un bitwidth efectivo de 5,2377 bpw sobre las 252 capas lineales cuantizadas, con verificación SECDED sin errores de síndrome en 173.408.256 bloques.

La relevancia actual es doble: por un lado, demuestra que es posible empaquetar pesos cuantizados en un contenedor compatible con `transformers` sin compilación de kernels CUDA personalizados; por otro, introduce un formato de cuantización nuevo que requiere `trust_remote_code` y cuyos resultados solo se han validado en perplejidad y acuerdo top-1, no en benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, `tie_word_embeddings=True`) |
| Parametros totales | 2.050.689.684 (safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B soporta 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | `siliquant-hf-v1`, `A_16` Extended Hamming [16, 11, 4], Block-H4 Hadamard, QuadLPT Sqrt p=0.5, grupo g=128, objetivo 4,5 bpw, bitwidth efectivo 5,2377 bpw |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | Qwen Research License (heredada de Qwen2.5-3B), etiquetada como `other` |
| Formato de pesos | safetensors con `custom_code` (`siliquant-hf-v1`), 2.439.562.756 B (2,27 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B, un transformer decoder-only denso de la familia Qwen2, con embeddings y `lm_head` atados. Sobre ese checkpoint, el autor aplica una cuantización post-entrenamiento en la que cada vector de pesos se codifica como un punto de la retícula `A_16 = 2Z^16 + C_[16,11,4]`, es decir, una retícula construida sobre un código Extended Hamming sistemático de 11 bits de información y 4 de paridad mínima, que reconstruye las 5 coordenadas de paridad `{0, 1, 2, 4, 8}`. Los cocientes se empaquetan en bytes mínimos con `k_bits` variable en `{2, 3, 4}` según la capa, y los desbordamientos se almacenan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`).

Antes de cuantizar, los pesos se rotan con una transformada de Hadamard de 4 puntos (Block-H4) y se permutan columnas mediante QuadLPT con `load_power=0.5` y `use_colscale=True`, de modo que los valores atípicos se reparten de forma equilibrada entre los carriles Hadamard de 4 elementos. Las escalas de bloque se guardan como patrones de bits IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncación de mantisa de BF16. Embeddings, `lm_head`, pesos de RMSNorm y sesgos permanecen en `bfloat16` sin tocar. La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2 (12 fragmentos de 512 tokens). No se especifica ningún entrenamiento adicional, RLHF ni DPO: es puramente una compresión post-entrenamiento.

## Capacidades

- Generación de texto conversacional y completado, heredadas del modelo base Qwen2.5-3B.
- Razonamiento, código y matemáticas en la medida en que las conserva el modelo base tras la cuantización; el autor solo valida perplejidad y acuerdo top-1, no tareas.
- Capacidad multilingüe del modelo base, aunque la model card declara únicamente inglés.
- No se documenta soporte de tool calling ni function calling en esta versión cuantizada.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Inferencia estándar vía `transformers` con `from_pretrained`, sin kernels CUDA/C++ personalizados (requiere `trust_remote_code` por el `custom_code`).

## Casos de uso

- Despliegue en GPUs de consumo con VRAM limitada: el checkpoint de 2,27 GiB permite cargar el modelo completo en tarjetas de 8 GiB o incluso menos, dejando margen para el contexto y el tokenizador, algo inviable con el BF16 original.
- Prototipado rápido de aplicaciones de chat en local: al integrarse con `transformers` sin compilación adicional, sirve para validar pipelines conversacionales antes de migrar a un modelo mayor.
- Evaluación de técnicas de cuantización: investigadores que comparen métodos de compresión pueden usar este checkpoint como referencia de `siliquant-hf-v1` frente a GPTQ, AWQ o GGUF, ya que el autor publica métricas de KL y acuerdo top-1 frente al BF16.
- Servicio de generación de texto de bajo coste en CPU o GPU modesta: el tamaño reducido y la ausencia de kernels especiales facilitan el despliegue en entornos con recursos acotados.
- Generación de texto por lotes en pipelines de datos: tareas de etiquetado, resumen o aumento de datos donde la fidelidad exacta no es crítica y prima el coste por token.
- Educación y experimentación: útil para estudiar cómo afecta la cuantización en retícula a la distribución de salida de un LLM, con métricas reproducibles de perplejidad y divergencia KL.

## Benchmarks y rendimiento

| Metrica | BF16 de referencia | Esta version | Comparacion |
|---|---|---|---|
| Perplejidad CPython (held-out) | 3,111936 | 3,171149 | KL 0,019520; -15,04% vs Block-H2; -10,32% vs ordenación global |
| Acuerdo top-1 CPython | 100,0% | 95,1076% | 5,2377 bpw, compresión cuantizada 3,0548x |
| Perplejidad WikiText-2 validación | 10,970193 | 11,187559 | KL media 0,025296 |
| Acuerdo top-1 WikiText-2 | 100,0% | 92,1722% | 0 errores de síndrome en 252 capas cuantizadas |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,27 GiB; con activaciones y KV cache para contexto moderado, cabe holgadamente en 4-6 GiB.
- GPU recomendadas: RTX 3080 Laptop (8 GiB) es la que el autor usa para medir el barrido de cuantización; cualquier GPU con 6 GiB o más es suficiente. A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 3080 Laptop 8 GB y similares.
- Opciones de despliegue: `transformers` con `from_pretrained` y `trust_remote_code=True` (requerido por el `custom_code`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y el formato propietario probablemente no es compatible con ellos.
- Latencia y throughput: no disponibles. El autor solo reporta telemetría de energía agregada (20,35 W a 27,50 W en el límite del barrido en RTX 3080 Laptop; 30,20 Wh en la campaña completa en CPU), sin medidas por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B (BF16) | 3.090 M aprox. | 32.768 (segun documentacion del base) | safetensors BF16 | Qwen Research | Hugging Face |
| Este modelo (SiliQuant A16) | 2.050 M (safetensors) | No disponible | `siliquant-hf-v1`, 5,2377 bpw | Qwen Research | Hugging Face |
| Alternativas GGUF/AWQ de Qwen2.5-3B | ~3.090 M | Igual que el base | GGUF, AWQ, GPTQ | Qwen Research | Amplia comunidad |

No se dispone de datos de benchmarks de tareas para comparar rendimiento funcional con alternativas de cuantización como GPTQ o AWQ de Qwen2.5-3B; la comparación disponible se limita a perplejidad y KL frente al BF16 de referencia.

## Limitaciones y advertencias

- La model card solo declara inglés; el comportamiento en otros idiomas no está validado.
- El acuerdo top-1 cae al 92,17% en WikiText-2 y al 95,11% en CPython, lo que implica divergencias de token respecto al BF16 original; en tareas sensibles a la fidelidad exacta puede degradar resultados.
- Riesgo de alucinación heredado del modelo base, no cuantificado en esta ficha.
- Licencia Qwen Research: restricciones para uso comercial; hay que revisar los términos del modelo base antes de desplegar en producción.
- Formato propietario `siliquant-hf-v1` con `custom_code`: requiere `trust_remote_code=True` y no es compatible con ecosistemas como llama.cpp, Ollama o vLLM, lo que limita las opciones de serving.
- No se documentan sesgos específicos; los del modelo base aplican sin cuantificar.
- La verificación SECDED garantiza la integridad del empaquetado (0 errores de síndrome), no la calidad de las salidas.
- Las métricas de energía no son reproducibles de forma fiable según el propio autor (estado térmico, temperatura ambiente, curva de ventiladores).
- El repositorio tiene 0 likes y 626 descargas en el momento de la consulta; es un artefacto de investigación, no un modelo con validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw
- Colección SiliQuant Stratified Lattice Quantized LLMs: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub del proyecto: https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
