# 84390980539048a/miniHong-68M-v3-Base

## Resumen

miniHong-68M-v3-Base, apodado "Apex" por su autor (usuario 84390980539048a), es un modelo de lenguaje de 68,4 millones de parámetros entrenado desde cero sobre 1,50 mil millones de tokens en chino de alta densidad. Se distribuye como base preentrenada pura, sin ajuste por instrucciones, bajo licencia MIT, y su objetivo es explorar combinaciones de arquitecturas eficientes en el rango de los ~70M de parámetros: transformer con núcleo recurrente (looped transformer), LoRA por bucle, tablas de memoria condicional, hiperconexiones de variedad, atención agregada entre bucles y optimizador NorMuon.

El modelo destaca por su densidad computacional: mediante una incrustación de vocabulario factorizada y compartida (32.768 × 256 → 640), un núcleo recurrente de 6 bloques repetidos 4 veces más preludio y coda (28 capas efectivas) y un módulo de memoria de n-gramas por hash, consigue una relación capacidad/parámetros poco habitual en su rango. El autor reporta 1,3264 BPB sobre el conjunto oficial C-Eval (15 asignaturas, 208 preguntas) con cero solapamiento con el entrenamiento, superando a modelos de 1,5 a 2 veces su tamaño como UER-GPT2-Chinese-102M, MiniMind2-104M o SmolLM2-135M.

Es relevante ahora porque demuestra que técnicas de 2025-2026 (NorMuon, MTP de 2 tokens, early-exit Ouro) pueden aplicarse a presupuestos de cómputo mínimos (dos T4 gratuitas de Kaggle, ~24 horas) y producir bases competitivas en chino para experimentación, destilación y ajuste fino downstream. No es un modelo conversacional ni apto para producción seria, sino una base de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo recurrente (looped transformer): preludio (2 capas) + núcleo (6 bloques × 4 bucles) + coda (2 capas) = 28 capas efectivas |
| Parametros totales | 68.408.993 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en fp32/bf16; no se mencionan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 261,0 MB) + tokenizer.json + modeling_minihong_v3.py |

## Arquitectura y entrenamiento

La arquitectura combina varias innovaciones. La incrustación de vocabulario está factorizada y estrictamente compartida entre entrada y salida (32.768 × 256 → 640), lo que reduce el peso del vocabulario y eleva el porcentaje de parámetros dedicados a cómputo efectivo por encima del 85%. El tronco es un transformer con profundidad recurrente: 2 capas de preludio, 6 bloques de núcleo repetidos 4 veces y 2 capas de coda, con LoRA de rango 8 independiente por bucle y escalado residual 1/√R para evitar conflictos de pesos compartidos. Incorpora un módulo Engram de memoria condicional: tablas hash deterministas de 2-gramas y 3-gramas (32.768 ranuras) con puerta contextual y convolución causal corta, que permiten consultas O(1) de colocaciones chinas estáticas. Además usa hiperconexiones de variedad mHC (residual de doble flujo Sinkhorn-Knopp), Loop-AttnRes con agregación de atención entre bucles, GQA (10 cabezas de consulta, 2 de clave/valor), QK-Norm, puerta de salida G1 por cabeza, RMSNorm tipo sándwich y MLP ReLU². La predicción es MTP de 2 tokens (t+1 y t+2) con cabeza de salida temprana adaptativa tipo Ouro.

El entrenamiento consistió en 1.499.987.968 tokens (1,275B en fase estable + 225M en fase de decaimiento de alta densidad), sobre dos GPU T4 gratuitas de Kaggle durante aproximadamente 24 horas, con optimizador NorMuon (actualización ortogonal Newton-Schulz con normalización por filas de neurona) y programación WSD (warmup-stable-decay). El autor reporta que NorMuon mejora más de 2× la eficiencia por token frente a AdamW con Llama estándar en el mismo presupuesto de datos. No se menciona RLHF ni DPO; es un base puro.

## Capacidades

- Generación de texto en chino: continuación de prosa y texto libre (modelo base, sin instrucciones).
- Modelado de lenguaje y puntuación de secuencias: útil para calcular perplejidad, BPB y log-verosimilitudes condicionadas.
- Razonamiento de sentido común básico y respuesta a preguntas de opción múltiple (28,37% en C-Eval 15 asignaturas frente al 25% aleatorio).
- Memoria de colocaciones y frases hechas en chino gracias al módulo Engram de n-gramas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (base sin SFT).
- Capacidades multilingües: solo chino; no se reporta inglés ni otros idiomas.
- Capacidades especiales: predicción multi-token (MTP) y cabeza de salida temprana Ouro, que permiten decodificación con salida anticipada; no hay visión ni audio.

## Casos de uso

- Investigación en arquitecturas eficientes: sirve como banco de pruebas reproducible para estudiar transformers recurrentes, NorMuon, MTP y early-exit con un presupuesto de dos T4; el repositorio incluye scripts de entrenamiento y ablación.
- Ajuste fino downstream en chino: al ser una base MIT de 68M, se puede especializar con SFT o DPO en dominios concretos (atención al cliente, clasificación, extracción) con coste mínimo de GPU.
- Destilación de modelos mayores: su tamaño reducido y su licencia permisiva lo hacen adecuado como alumno para destilar modelos chinos de mayor escala.
- Puntuación y filtrado de corpus: el modelo puede calcular log-verosimilitudes por byte (BPB) para deduplicar, puntuar calidad o detectar anomalías en datasets chinos.
- Prototipado educativo: permite ejecutar un LLM completo en CPU con el script generate.py y el modeling_minihong_v3.py sin dependencias adicionales, útil para docencia y demos.
- Generación de texto asistida en entornos con recursos mínimos: continuación de prosa, titulares o descripciones en chino en dispositivos sin GPU, aceptando la calidad limitada propia de 68M de parámetros.
- Evaluación comparativa de tokenizadores: su vocabulario BPE de 32.768 y la métrica BPB entre vocabularios permiten estudiar el impacto del tokenizador en modelos pequeños.

## Benchmarks y rendimiento

Ablación estricta con parámetros equivalentes (20M tokens chinos, misma semilla y batch):

| Modelo | Parámetros | Optimizador | BPB prosa congelada ↓ | PPL prosa ↓ | BPB QA congelado ↓ | PPL QA ↓ |
|---|---:|---|---:|---:|---:|---:|
| BaselineLlamaV3 (11 capas Llama + SwiGLU) | 69,65M | AdamW | 2,0756 | 1483,4 | 2,2309 | 811,9 |
| miniHong-68M-v3-Base | 68,41M | NorMuon | 1,8037 | 569,8 | 1,9342 | 333,1 |

Métricas finales tras 1,50B tokens (conjuntos congelados sin fuga):

| Conjunto | Tokens | BPB ↓ | NLL | PPL ↓ |
|---|---:|---:|---:|---:|
| val_prose | 3M | 0,9435 | 3,3191 | 27,64 |
| val_qa | 1,5M | 0,8652 | 2,5980 | 13,44 |

Comparativa entre modelos con BPB UTF-8 entre vocabularios y C-Eval oficial (15 asignaturas, 208 preguntas, cero solapamiento):

| Modelo | Parámetros | Vocabulario | BPB C-Eval ↓ | Tasa UNK | BPB prosa ↓ | BPB QA ↓ | C-Eval 4 opciones ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (referencia superior) | 494,0M | 151.936 | 1,0087 | 0,0% | 0,6972 | 0,6902 | 37,50% |
| miniHong-68M-v3-Base | 68,4M | 32.768 | 1,3264 | 0,0% | 0,8097 | 0,7987 | 28,37% |
| UER-GPT2-Chinese-102M | 102,1M | 21.128 | 1,5185 | 1,4% | 0,9166 | 1,0296 | 23,56% |
| MiniMind2-104M | 104,0M | 6.400 | 1,6231 | 0,0% | 0,8416 | 1,6434 | 25,96% |
| Wenzhong-GPT2-110M | 124,5M | 50.304 | 1,6836 | 0,0% | 1,0092 | 1,1298 | 27,88% |
| MiniMind2-Small-26M | 25,8M | 6.400 | 1,8809 | 0,0% | 0,9624 | 1,8545 | 30,77% |
| SmolLM2-135M | 134,5M | 49.152 | 2,0178 | 0,0% | 1,3199 | 1,3420 | 20,19% |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa 261,0 MB; en fp32 la inferencia requiere aproximadamente 0,3 GB de memoria, y en CPU es viable sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100); el autor entrenó en 2× T4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU o CPU.
- Opciones de despliegue: scripts propios (generate.py, modeling_minihong_v3.py) con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponible; el autor solo indica que el entrenamiento de 1,5B tokens en 2× T4 llevó ~24 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | C-Eval 4 opciones | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| miniHong-68M-v3-Base | 68,4M | No disponible | 28,37% | MIT | Hugging Face |
| MiniMind2-104M | 104,0M | No disponible | 25,96% | No disponible en la información | Hugging Face |
| UER-GPT2-Chinese-102M | 102,1M | No disponible | 23,56% | No disponible en la información | Hugging Face |
| SmolLM2-135M | 134,5M | No disponible | 20,19% | No disponible en la información | Hugging Face |
| Qwen2.5-0.5B | 494,0M | No disponible | 37,50% | No disponible en la información | Hugging Face |

miniHong ofrece el mejor BPB y la mejor precisión en C-Eval entre los modelos de ~100M comparados, con menos parámetros y licencia MIT explícita, aunque Qwen2.5-0.5B sigue siendo superior en todas las métricas con 7,2 veces más parámetros.

## Limitaciones y advertencias

- Es un modelo base sin SFT: no sigue instrucciones ni mantiene diálogo multi-turno de forma fiable; requiere ajuste fino para uso conversacional.
- Alucinación notable en memoria de hechos, matemáticas complejas y detalles de programación, según admite el propio autor; no apto para verificación factual ni razonamiento serio en producción.
- Solo chino: no hay capacidades en castellano ni en otros idiomas, y el vocabulario BPE está optimizado para chino.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que limita su uso en tareas de contexto largo sin validación empírica.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse solo con corpus chino hereda los sesgos de dichas fuentes; no hay evaluación de seguridad ni de alineación.
- Licencia MIT: permite uso comercial, modificación, ajuste fino y distribución sin restricciones, pero sin garantías.
- Ecosistema limitado: sin pesos GGUF, sin integración con vLLM/Ollama/TGI y sin pipeline declarado en Hugging Face; el despliegue depende de los scripts propios del autor.
- Trazabilidad baja: 0 descargas y 0 likes en el momento de la consulta, autor anónimo y sin paper asociado; conviene validar los benchmarks de forma independiente antes de confiar en ellos.

## Enlaces

- Hugging Face: https://huggingface.co/84390980539048a/miniHong-68M-v3-Base
- Script de evaluación comparativa (referenciado en la model card): eval_results/peer_bench_report.json dentro del repositorio
- Resultados de ablación (referenciado en la model card): eval_results/ablation_20m_iso_param.json dentro del repositorio
- Script de entrenamiento (referenciado en la model card): scripts/train_minihong_68m_v3.py dentro del repositorio
- Script de benchmark (referenciado en la model card): scripts/bench_peer_models.py dentro del repositorio
- No se han encontrado papers, blogs, repositorios externos ni demos en la información disponible.
