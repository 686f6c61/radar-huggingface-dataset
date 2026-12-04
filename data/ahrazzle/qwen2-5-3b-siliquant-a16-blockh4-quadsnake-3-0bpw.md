# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw es una cuantización agresiva del modelo Qwen/Qwen2.5-3B realizada por Moissanite Labs / Foundation-0 (publicada bajo el usuario de Hugging Face ahrazzle). No es un modelo nuevo entrenado desde cero, sino una receta de compresión de pesos que reduce el checkpoint original de aproximadamente 6 GB en BF16 a 1,84 GiB (1.979.680.423 bytes) manteniendo la arquitectura Qwen2 con embeddings atados (`tie_word_embeddings=True`).

La técnica empleada, denominada SiliQuant, combina codificación algebraica mediante Extended Hamming [16, 11, 4] sobre retículos A_16, rotación Hadamard por bloques de 4 puntos (Block-H4) y ordenación serpentina QuadSnake para el equilibrado de carga. El objetivo declarado es un presupuesto de 3,0 bits por peso (3,9116 bpw efectivos empaquetados), lo que supone una compresión de 4,0904x sobre los pesos cuantizados y 3,1175x sobre el total.

Su relevancia radica en que demuestra que es posible reducir un modelo de 3B a menos de 2 GB con verificación SECDED sin errores de síndrome en 173.408.256 bloques A_16, preservando una perplejidad de 12,14 en WikiText-2 frente a los 10,97 del referencia BF16. Está pensado para despliegues con restricciones severas de memoria y para investigación sobre cuantización reticular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`), embeddings atados |
| Parametros totales | 1.628.452.742 (según safetensors; el modelo base Qwen2.5-3B declara ~3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | SiliQuant A16 + Block-H4, objetivo 3,0 bpw (3,9116 bpw efectivos), grupo g=128, k_bits en {2,3,4} |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | qwen-research (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors con código personalizado (`siliquant-hf-v1`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B, un transformer decoder-only de la familia Qwen2 con embeddings atados. Sobre él se aplica una cuantización post-entrenamiento que afecta a 252 capas lineales (2.774.532.096 pesos): 248 capas con `k_bits=3` y 4 capas con `k_bits=2`. Cada vector de pesos cuantizado se codifica algebraicamente en el retículo A_16 = 2Z^16 + C_[16,11,4] mediante bits sistemáticos Extended Hamming [16, 11, 4] (`qham11`, 0,6875 bpw para reconstruir las 5 coordenadas de paridad {0, 1, 2, 4, 8}), cocientes empaquetados en bytes mínimos (`qquot`) y tuplas de desbordamiento CSR (`qov_rowptr`, `qov_col`, `qov_val`).

La rotación Block-H4 aplica una transformada de Hadamard de 4 puntos con ordenación serpentina QuadSnake y `use_colscale=True`. Las escalas de bloque se almacenan como patrones de bits enteros IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar la truncación de mantisa de BF16. Embeddings, `lm_head`, pesos RMSNorm y sesgos permanecen en bfloat16 sin tocar. La calibración usó 6.144 tokens disjuntos de validación de WikiText-2 (12 x 512). No se realizó entrenamiento adicional ni RLHF/DPO: es puramente una receta de compresión.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-3B.
- Razonamiento y matemáticas básicas propias de un modelo de 3B.
- Generación de código, con perplejidad medida sobre CPython held-out (3,593 frente a 3,112 del BF16).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta cuantización.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: la model card solo declara inglés (`en`); no se detallan otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo base Qwen2.5-3B es solo texto.

## Casos de uso

- Despliegue en dispositivos con memoria muy limitada: el checkpoint de 1,84 GiB cabe en GPUs consumer de 8 GiB o incluso en entornos con menos de 4 GB libres, permitiendo ejecutar un modelo de 3B en hardware modesto.
- Investigación sobre cuantización reticular: sirve como referencia reproducible para comparar Extended Hamming A_16, Block-H4 y QuadSnake frente a otras técnicas (Block-H2, ordenación global) usando las métricas KL y PPL publicadas.
- Generación de texto en inglés en producción ligera: con 81,48% de acuerdo top-1 en WikiText-2, es adecuado para tareas de completado y redacción donde no se exija fidelidad token a token.
- Asistencia de código en local: la perplejidad de 3,59 en CPython held-out lo hace viable para autocompletado y explicación de fragmentos de código en entornos sin conexión.
- Prototipado y evaluación de pipelines: al requerir solo `transformers` y `safetensors` sin compilación CUDA/C++ adicional, se integra rápidamente en pruebas de extremo a extremo.
- Educación y demostraciones: su tamaño permite distribuirlo y ejecutarlo en portátiles con GPU de 8 GiB (la model card reporta pruebas en una RTX 3080 Laptop).
- Servicios de chat de bajo coste: con 650 descargas y licencia de investigación, encaja en entornos académicos y de experimentación más que en producción comercial.

## Benchmarks y rendimiento

| Metrica | Referencia BF16 | Esta version | Comparacion |
|---|---|---|---|
| WikiText-2 Validation PPL | 10,970193 | 12,140713 | 0,168874 KL (-11,42% vs Block-H2, -14,38% vs global sort) |
| WikiText-2 Top-1 Agreement | 100,0% | 81,4824% | margen 2,70x mayor sobre Block-H2 que a 4,5 bpw |
| CPython Held-Out PPL | 3,111936 | 3,593180 | 0,151010 KL medio |
| CPython Top-1 Agreement | 100,0% | 86,4726% | 3,9116 bpw (4,0904x compresión cuantizada / 3,1175x total) |

Datos de eficiencia energética reportados: en RTX 3080 Laptop (8 GiB) el barrido de cuantización registró 13,27 W en reposo y 20,70 W al final del barrido, con 54-61 °C y 0 throttles; el host CPU consumió ~24,49 W de media en una campaña de 7.091,2 s (48,24 Wh, 173.656,88 J). La propia model card advierte que las lecturas energéticas no son garantizadamente consistentes.

## Requisitos de hardware

- VRAM estimada: ~1,84 GiB solo para pesos en safetensors; el uso real en inferencia incluye activaciones y caché KV, por lo que conviene reservar al menos 3-4 GB.
- GPU recomendadas: RTX 3080 Laptop (8 GiB, probada por el autor), RTX 3060/4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM, incluidas GTX 1650 de 4 GB y similares.
- Opciones de despliegue: `transformers` con `from_pretrained` (requiere `custom_code` y `trust_remote_code=True`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma específica; la model card solo aporta telemetría energética agregada del barrido, no tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant (este) | 1.628.452.742 (safetensors) | no disponible | 12,140713 | qwen-research | Hugging Face |
| Qwen/Qwen2.5-3B (BF16) | ~3B | no disponible | 10,970193 | qwen-research | Hugging Face |
| Variante Block-H2 a 3,0 bpw (misma familia) | ~3B | no disponible | 0,190650 KL (peor que este) | qwen-research | Hugging Face (colección SiliQuant) |
| Ordenación global a 3,0 bpw (misma familia) | ~3B | no disponible | 0,197239 KL (peor que este) | qwen-research | Hugging Face (colección SiliQuant) |

Las alternativas de cuantización estándar (GGUF Q4_K_M, AWQ, GPTQ) no aparecen en la informacion proporcionada, por lo que no se comparan numéricamente.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar los términos de Qwen/Qwen2.5-3B antes de cualquier despliegue productivo.
- Pérdida de calidad medible: 18,5% de desacuerdo top-1 en WikiText-2 y 13,5% en CPython respecto al BF16, con PPL un 10,7% superior en WikiText-2.
- Solo declara inglés; el rendimiento en otros idiomas no está verificado y puede degradarse.
- Requiere `trust_remote_code=True` por el código personalizado `siliquant-hf-v1`; auditar el código antes de ejecutarlo en entornos sensibles.
- Riesgo de alucinación heredado del modelo base de 3B, acentuado por la cuantización agresiva a 3 bpw.
- Longitud de contexto no documentada en esta ficha; no asumir la ventana nativa de Qwen2.5 sin verificarla empíricamente.
- La model card no reporta soporte de tool calling ni de agentes para esta variante cuantizada.
- Las métricas energéticas se midieron en hardware concreto y el propio autor advierte de su variabilidad.
- El número de parámetros en safetensors (1.628.452.742) no coincide con los ~3B del modelo base; conviene validar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
