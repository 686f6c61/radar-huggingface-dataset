# Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2

## Resumen

Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2 es un checkpoint quirúrgico derivado de Qwen/Qwen2.5-0.5B, publicado por el usuario Hooshaai dentro del proyecto NeuralOps "Attention Surgery Zoo". El modelo sustituye 18 de las 24 capas de atencion del transformer original (disposicion hibrida 3:1, indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]) por el operador FullAttention de la libreria NeuralOps, manteniendo las 6 capas restantes (3, 7, 11, 15, 19, 23) como anclas nativas de Grouped-Query Attention de Qwen2.

Tras el trasplante, el modelo fue sometido a una destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (Salesforce/wikitext, wikitext-2-raw-v1), con el objetivo de recuperar la perplejidad perdida por la cirugia arquitectonica. Se trata de un experimento de banco de pruebas controlado: no es un modelo de proposito general, sino una variante de referencia para comparar topologias de atencion densa frente a alternativas subcuadraticas dentro del zoo de NeuralOps.

Su relevancia es metodologica: documenta de forma reproducible (hardware RTX 3090, telemetria completa, checkpoint FP16 de 1021,18 MB mas adaptador) como un trasplante de atencion degrada drasticamente el modelo (perplejidad 460.802,45 en zero-shot) y cuanto se recupera mediante destilacion (215,59), frente a la linea base del profesor Qwen2.5-0.5B (15,38). Es util para investigadores que estudian intercambio de operadores de atencion, destilacion de conocimiento y evaluacion de variantes arquitectonicas en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso basado en Qwen2.5-0.5B, con 18/24 capas de atencion sustituidas por el operador FullAttention de NeuralOps (hibrido 3:1); GQA nativo en 6 capas ancla |
| Parametros totales | 535.364.224 (metadatos del Hub; el modelo base declara 494M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; evaluado con longitud de secuencia 512 |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16, 1021,18 MB, mas adaptador; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) + adaptador |
| Cabezas de atencion | 14 query heads (Qwen2.5-0.5B: H_q=14, H_kv=2, d_h=64) |
| Dimension del modelo | D=896 |
| Capas | 24 bloques decodificadores |
| RoPE | Si, theta = 1.000.000 |
| Libreria | neuralops |
| Repo | 1.3 GB |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen/Qwen2.5-0.5B (494M parametros, 24 capas, D=896, H_q=14, H_kv=2, d_h=64) y aplica una cirugia determinista sobre las capas de atencion: 18 de las 24 capas (75%) usan el operador FullAttention de NeuralOps, es decir, atencion multi-cabeza escalada por producto escalar (Vaswani et al., 2017) envuelta en un QwenAttentionAdapter, con soporte causal, manejo de GQA y RoPE. Las 6 capas restantes (25%) conservan exactamente la atencion softmax GQA preentrenada de Qwen2 como anclas de enrutamiento contextual global. Cada capa trasplantada hereda los tensores q_proj, k_proj, v_proj y o_proj del profesor, sin proyectores de salida duplicados y con expansion de cabezas KV de 2 a 14.

El entrenamiento de recuperacion es una destilacion de conocimiento sobre representaciones ocultas en dos etapas, ejecutada con la arquitectura de cache offline de representaciones de NeuralOps (§21.1) en una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM del profesor en GPU durante la destilacion. La primera etapa (30% del presupuesto, 117 pasos) congela el backbone y entrena solo los modulos de atencion (self_attn) y las normalizaciones (layernorm), manteniendo congelados embeddings, MLPs y lm_head; usa pesos maestros FP32 con AMP FP16 GradScaler y optimizador AdamW (lr=2,0e-4). La informacion disponible no detalla la segunda etapa ni la composicion completa del dataset. El operador incluye despacho de kernel en tres niveles (CUDA / Triton / PyTorch).

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento y generacion de codigo basicos propios de un modelo de 0.5B, aunque fuertemente degradados respecto al modelo base por la destilacion parcial.
- Soporte de conversacion multirrunda segun la etiqueta "conversational" del Hub, aunque no se documentan plantillas de chat en la informacion disponible.
- Longitud de contexto evaluada de 512 tokens; no se documenta ventana ampliada.
- No se documentan tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento con etiquetas think.
- Capacidad principal real: servir como referencia empirica de la topologia full_attention dentro del banco de comparacion de arquitecturas de atencion de NeuralOps.

## Casos de uso

- Investigacion comparativa de operadores de atencion: usar el checkpoint como variante densa de referencia frente a las variantes subcuadraticas del Attention Surgery Zoo, ejecutando la misma evaluacion de perplejidad en WikiText-2 para medir el coste de sustituir GQA por FullAttention.
- Destilacion de conocimiento con cache offline: servir de caso reproducible para validar pipelines de destilacion de representaciones ocultas en dos etapas sobre una GPU consumer de 24 GB sin cargar el profesor en VRAM.
- Estudios de cirugia de redes: analizar el impacto de sustituir selectivamente 18/24 capas frente a configuraciones hibridas alternativas, usando el panel de resultados publicado en Hooshaai/neuralops-results.
- Validacion de kernels de atencion: el operador FullAttention incorpora despacho CUDA/Triton/PyTorch en tres niveles, por lo que el checkpoint permite verificar equivalencia numerica entre backends en un modelo pequeño de 0.5B.
- Pruebas de integracion de la libreria neuralops: comprobar carga de pesos safetensors, adaptadores y serializacion determinista en entornos de desarrollo antes de escalar a modelos mayores.
- Experimentos academicos de cuantificacion del dano por trasplante: el salto documentado de 15,38 a 460.802,45 de perplejidad zero-shot y la recuperacion al 99,95% relativa convierten al modelo en un banco de pruebas para metricas de robustez arquitectonica.
- No es adecuado como modelo de generacion en produccion: la perplejidad de 215,59 frente a la linea base de 15,38 indica una calidad muy inferior para tareas reales de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, marcados como verified: false), medidos en la particion de validacion de WikiText-2 (wikitext-2-raw-v1) con longitud de secuencia 512, batch_size=8 y grad_accum=4, sobre una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Linea base exacta GQA Softmax causal |
| Perplejidad estudiante zero-shot tras cirugia (pre-KD) | 460.802,45 | Inmediatamente despues del trasplante 18/24 |
| Perplejidad estudiante tras destilacion (post-KD) | 215,59 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -460.586,86 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,95% | Recuperacion porcentual respecto al pico zero-shot |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB solo de pesos, mas activaciones y cache KV; con 0.5B de parametros cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas para evaluacion: NVIDIA GeForce RTX 3090 (24 GB), que es la hardware usada por el autor para la destilacion; cualquier GPU con al menos 4-8 GB es suficiente para inferencia.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090 24 GB) e incluso integradas con memoria compartida mediante cuantizacion.
- Opciones de despliegue: la libreria neuralops es la via soportada por el autor; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible, dada la dependencia del operador FullAttention y del adaptador QwenAttentionAdapter.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PPL WikiText-2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2 | 535.364.224 | Evaluado a 512 tokens (no se documenta maximo) | 215,59 (post-KD), descendente de 460.802,45 | MIT | Hugging Face, libreria neuralops |
| Qwen/Qwen2.5-0.5B (modelo base / profesor) | 494M | No disponible en la informacion suministrada | 15,38 | No disponible en la informacion suministrada | Hugging Face |
| Otras variantes del Attention Surgery Zoo (subcuadraticas) | No disponible | No disponible | No disponible en la informacion suministrada | No disponible | Hooshaai/neuralops-results |

## Limitaciones y advertencias

- Calidad muy degradada: la perplejidad post-KD de 215,59 es unas 14 veces la del modelo base Qwen2.5-0.5B (15,38), por lo que la generacion real es de baja calidad y el modelo no deberia usarse para aplicaciones de texto en produccion.
- Solo ingles: la etiqueta de idioma es en; no se documenta soporte multilingue.
- Dependencia de neuralops: el operador FullAttention y el adaptador QwenAttentionAdapter requieren la libreria propria; no se garantiza compatibilidad con ecosistemas estandar de inferencia.
- Entrenamiento limitado: la etapa 1 documentada cubre solo el 30% del presupuesto (117 pasos) y entrena unicamente atencion y layernorm; la segunda etapa no esta descrita en la informacion disponible, lo que limita la reproducibilidad completa.
- Riesgo de alucinacion elevado: dado el espacio de representacion degradado tras la cirugia y la destilacion parcial, no se han publicado evaluaciones de seguridad, sesgos o fidelidad factual.
- Licencia MIT: permisiva en principio, pero conviene verificar la licencia del modelo base Qwen2.5-0.5B (no disponible en la informacion) antes de uso comercial combinado.
- Metrica no verificada: el resultado de perplejidad figura como verified: false en el model-index; no ha sido validado por terceros.
- No se documentan plantillas de chat ni formato de prompt, pese a la etiqueta "conversational".
- No apta para tool calling, agentes, vision ni razonamiento avanzado: estas capacidades no estan documentadas y el tamano (0.5B) junto con la degradacion hacen inviable su uso en esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-full-attention-wikitext2
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados brutos: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/wikitext
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de FullAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
