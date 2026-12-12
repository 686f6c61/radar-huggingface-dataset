# ahrazzle/Hone-0-v2-600Cell-Muon-125M

## Resumen

Hone-0-v2-600Cell-Muon-125M es un modelo de lenguaje causal compacto entrenado desde cero por el desarrollador independiente ahrazzle, orientado a investigación sobre arquitecturas y cuantización extrema. Su propuesta central es mantener todo el núcleo transformer recursivo y la memoria product-key dentro del envelope de una caché L3 de CPU de 24 MiB, con un footprint activo de 22,583 MiB y un checkpoint empaquetado de 60,78 MiB en safetensors. No es un modelo de propósito general: es un experimento controlado de compresión geométrica y optimización.

La arquitectura combina un núcleo de 6 capas con un bucle de 2 pasos (12 capas efectivas) y un esquema de cuantización a 2,00 bits por peso. Cada bloque de 4 pesos se mapea a la tres-esfera unitaria S^3 usando los 60 pares de vértices antípodas del politopo regular de 600 celdas, más 4 vértices tetraédricos duales (64 direcciones unitarias, 6 bits), 1 bit de signo y 1 bit de ganancia radial de dos capas chi_4. Cada bloque de 4 pesos ocupa exactamente 1 byte.

El modelo tiene 54.026.130 parámetros reales según safetensors (la model card declara 100.293.890 para la configuración de referencia, incluyendo embeddings atados en bfloat16). Está publicado bajo licencia Apache 2.0, solo en inglés, y su relevancia actual es como banco de pruebas reproducible para técnicas de cuantización esférica, optimizadores Muon y arquitecturas ultracompactas en entornos con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con núcleo de 6 capas en bucle de 2 pasos (12 capas efectivas) y memoria product-key |
| Parametros totales | 54.026.130 (safetensors); 100.293.890 declarados en la configuración de referencia de la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con seq_len=256) |
| Tipos de cuantizacion | 2,00 bits por peso (600-cell+8 S^3), int8 empaquetado para product-key memory, bfloat16 para embeddings atados |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (uint8 empaquetado con row_scale FP32 para el núcleo; int8 con scale FP16 para product-key) |

## Arquitectura y entrenamiento

El núcleo es un transformer causal con 6 capas ejecutadas en un bucle de 2 pasos, lo que da 12 capas efectivas. Cada proyección lineal del núcleo mapea bloques de 4 pesos a la tres-esfera unitaria S^3 mediante 64 direcciones unitarias derivadas del politopo de 600 celdas (60 pares antípodas más 4 vértices tetraédricos duales), con 1 bit de signo y 1 bit de ganancia radial de dos capas con valores {1,356056, 2,430043}. El resultado son 2,0000 bits por peso exactos. Las claves de atención usan sesgos alineados rotacionalmente con media centrada y sin bits extra, y la memoria product-key se empaqueta en int8 con 180 x 180 = 32.400 slots, val_dim=896 y top_k=8.

El entrenamiento se realizó desde cero sobre 13.626.140 tokens de entrenamiento (WikiText-103 más streaming de FineWeb-Edu), con tokenizador BPE-8192 estricto solo de train, 1.500 pasos de optimizador, batch_size=32, grad_accum=4, seq_len=256, 32.768 tokens por paso y 49.152.000 tokens vistos en total, semilla 42, en una sola GPU NVIDIA H200 SXM. La innovación destacable es el optimizador Positive-Basin Muon con Newton-Schulz y norma espectral acotada (||X_0||_2 <= 1,5 < sqrt(3)) sobre maestros FP32, combinado con acumulación de microbatches ponderada por token exacta. El ablation de 4 brazos muestra que esta configuración cierra el 168,4 % y el 226,1 % de la brecha de perplejidad frente al baseline denso bf16 en WikiText-103 y FineWeb-Edu respectivamente.

## Capacidades

- Generación de texto causal en inglés, con decodificación autorregresiva estándar vía `model.generate`.
- Razonamiento de lenguaje limitado: el modelo está entrenado con solo 13,6 M tokens, por lo que su competencia lingüística es acotada.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso más allá del bucle interno de 2 pasos del núcleo.
- Capacidad multilingüe: solo inglés.
- Capacidad especial: cuantización geométrica a 2,00 bpw con recarga verificada del checkpoint empaquetado (113/113 tensores, 0 claves faltantes o inesperadas).
- Memoria product-key integrada de 32.400 slots con top_k=8.

## Casos de uso

- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el impacto de mapear pesos a S^3 con 2,00 bpw frente a ternario o enteros por coordenada, con ablation de 4 brazos documentado.
- Evaluación de optimizadores Muon: el modelo permite comparar Positive-Basin Muon con AdamW sobre pesos idénticos de 22,583 MiB, aislando el efecto del optimizador de la geometría.
- Despliegue en entornos con caché L3 de 24 MiB: su footprint activo de 22,583 MiB lo hace adecuado para experimentos de inferencia en CPU donde el núcleo y la memoria caben en caché, reduciendo accesos a DRAM.
- Estudio de arquitecturas recursivas compactas: el bucle de 6 capas x 2 pasos permite investigar trade-offs entre profundidad efectiva y parámetros almacenados.
- Benchmark de eficiencia energética: la model card publica telemetría NVML (3,691488 J/tok, 39,581 tok/s en bucle eager sin KV cache en H200), útil como baseline para comparar optimizaciones de decodificación.
- Docencia y divulgación: ejemplo didáctico de politopos de 600 celdas aplicados a compresión de pesos, con verificación de recarga y métricas de perplejidad publicadas.
- Pruebas de pipelines de carga con `trust_remote_code`: útil para validar flujos de `AutoModelForCausalLM.from_pretrained` con código personalizado y pesos empaquetados.

## Benchmarks y rendimiento

Resultados del ablation controlado publicado en la model card (evaluación en WikiText-103 validation con 294.810 tokens y FineWeb-Edu validation con 524.288 tokens):

| Modelo | Parametros | Footprint nucleo+memoria | Optimizador | Train CE | WikiText-103 PPL | FineWeb-Edu PPL |
|---|---:|---:|---|---:|---:|---:|
| Baseline denso BF16 (12L) | 133.063.680 | 237,750 MiB | AdamW | 3,4294 | 51,5392 | 76,7539 |
| Hone-0 v1 ternario (1,67 bpw) | 129.992.450 | 25,422 MiB | AdamW | 3,9067 | 56,7245 | 82,3249 |
| Hone-0 v2 600-Cell+8 (2,00 bpw) | 100.293.890 | 22,583 MiB | AdamW | 3,8064 | 54,8681 | 80,1894 |
| Hone-0 v2 600-Cell+8 + Muon (esta release) | 100.293.890 | 22,583 MiB | Muon + acumulación exacta | 3,5978 | 47,9927 | 69,7296 |

Verificación de recarga del checkpoint empaquetado: WikiText-103 Val PPL 48,1224 (293.632 tokens, diferencia de 0,1297 frente a la evaluación con maestros FP32/BF16) y FineWeb-Edu Val PPL 69,7154 (522.240 tokens, diferencia de 0,0142).

Telemetría de decodificación autorregresiva en NVIDIA H200 SXM (6 x 4 prompts, 1.536 tokens generados, greedy, use_cache=False): 39,581 tok/s, 146,113 W de media, 3,691488 J/tok, 1,575035 Wh totales, 34,3 C de temperatura media y máscara de throttling 0x0.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint empaquetado ocupa 60,78 MiB en disco; en memoria, el núcleo activo y la memoria suman 22,583 MiB, más embeddings bfloat16 atados. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento y la telemetría se realizaron en NVIDIA H200 SXM, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o iGPU con soporte de bfloat16 o fp16.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `dtype=torch.bfloat16` (ruta verificada en la model card). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato empaquetado personalizado.
- Latencia y throughput: 39,581 tok/s en H200 SXM con bucle eager de Python y sin KV cache; con KV cache y kernels optimizados el throughput no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WikiText-103 PPL | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Hone-0 v2 600-Cell+8 + Muon | 100.293.890 (declarados) / 54.026.130 (safetensors) | No disponible (seq_len=256 en entrenamiento) | 47,9927 | Apache 2.0 | Hugging Face |
| Hone-0 v1 ternario | 129.992.450 | No disponible | 56,7245 | No disponible | Referenciado en la model card |
| Baseline denso BF16 (12L) | 133.063.680 | No disponible | 51,5392 | No disponible | Referenciado en la model card |

No se dispone de comparación con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: entrenado con solo 13,6 M tokens y 1.500 pasos; su calidad lingüística es muy inferior a la de modelos de producción del mismo tamaño nominal.
- Sesgos: no documentados, pero el corpus (WikiText-103 y FineWeb-Edu) puede introducir sesgos de dominio y de estilo enciclopédico.
- Riesgo de alucinación: alto por la escasez de datos de entrenamiento y la ausencia de RLHF o DPO documentados.
- Limitación de idioma: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- Limitación de contexto: entrenado con seq_len=256; no se documenta longitud de contexto efectiva ni soporte más allá de esa ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- Formato empaquetado personalizado: no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; el despliegue está limitado a transformers con código personalizado.
- Discrepancia de parámetros: safetensors reporta 54.026.130 parámetros frente a los 100.293.890 declarados en la model card; conviene verificar qué cuenta cada cifra antes de comparar.
- Telemetría provisional: las lecturas de energía son de datacenter no controlado y el propio autor advierte que no son consistentes.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Hone-0-v2-600Cell-Muon-125M
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
