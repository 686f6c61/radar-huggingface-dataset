# Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2

## Resumen
`Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que el autor ha sustituido 18 de las 24 capas de atencion del decoder original por el operador `factorised_matrix_state` (atencion lineal recurrente con estado matricial factorizado mediante SVD) de la libreria NeuralOps. Las 6 capas restantes conservan la atencion GQA softmax nativa de Qwen2, dando lugar a una topologia hibrida 3:1. Tras la sustitucion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre WikiText-2 para recuperar la calidad del modelo docente.

El modelo tiene 536.396.668 parametros (494M en el backbone segun la model card) y un tamano de repositorio de 1,3 GB en safetensors FP16. Su relevancia es fundamentalmente experimental: sirve como banco de pruebas reproducible de "attention surgery" y atencion subcuadratica sobre un transformer pequeno, no como un modelo listo para produccion. La perplexity final en WikiText-2 es de 343,56 frente a los 15,38 del docente original, lo que indica que la destilacion recupera solo una fraccion de la calidad perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder hibrido: 18/24 capas `factorised_matrix_state` (SVD, atencion lineal recurrente) + 6/24 capas GQA softmax nativa de Qwen2 |
| Parametros totales | 536.396.668 (metadatos Hub); 494M en el backbone Qwen2.5-0.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explicitamente; el backbone Qwen2.5-0.5B soporta hasta 32.768 tokens, la evaluacion se hizo a 512 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, 1023,15 MB) + adaptador |

## Arquitectura y entrenamiento
El backbone es Qwen2.5-0.5B: 24 capas, dimension oculta D=896, 14 cabezas de query y 2 cabezas KV (GQA), dimension de cabeza 64 y RoPE con theta=1.000.000. La cirugia reemplaza las capas de indice `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` por `FactorisedMatrixState` envuelto en `QwenAttentionAdapter`, manteniendo las capas `[3, 7, 11, 15, 19, 23]` como anclas GQA para preservar el enrutamiento contextual global. Cada capa transplantada hereda exactamente los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del docente, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta causalidad autoregresiva, GQA y RoPE gestionado por el adaptador, con despacho de kernels CUDA/Triton/PyTorch.

La destilacion se realizo en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`) en una RTX 3090 de 24 GB con cacheado offline de representaciones (0 MB de VRAM del docente). La etapa 1 (30% del presupuesto, 66 pasos) entreno solo modulos de atencion y layer norm con AdamW (lr=2.0e-4, weight decay 0.01, grad clipping 1.0) y perdida MSE + 0.25*(1 - coseno) entre estados ocultos. La etapa 2 (70% del presupuesto, 156 pasos) hizo destilacion end-to-end sobre los 24 flujos residuales con lr=6.0e-5 y perdida MSE + 0.50*(1 - coseno).

## Capacidades
- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (heredada del pipeline `text-generation`/`conversational` de Qwen2.5).
- Razonamiento basico y generacion de codigo limitados por el tamano del backbone (0.5B) y por la degradacion introducida por la cirugia.
- Capacidades multilingues reducidas al ingles declarado en la model card.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think).
- No se documenta vision ni audio.

## Casos de uso
- Investigacion en atencion subcuadratica: punto de partida reproducible para comparar `factorised_matrix_state` frente a GQA softmax en un modelo de 0.5B, con el docente Qwen2.5-0.5B como referencia directa.
- Validacion de pipelines de "attention surgery": permite verificar que el transplant de 18/24 capas con herencia de pesos `q/k/v/o_proj` y expansion GQA 2->14 funciona sin colapso de proyecciones.
- Experimentos de destilacion de representaciones: el protocolo en dos etapas con cacheado offline (0 MB VRAM del docente) es replicable en GPUs de consumo como la RTX 3090.
- Benchmarking de perplexity en WikiText-2: util como baseline negativo (PPL 343,56 frente a 15,38 del docente) para cuantificar cuanto recupera una tecnica de destilacion concreta.
- Pruebas de kernels CUDA/Triton/PyTorch: el despacho de tres niveles del operador `FactorisedMatrixState` puede ejercitarse con este checkpoint para medir latencia y throughput en atencion lineal.
- Docencia y divulgacion: ejemplo concreto de hibridacion 3:1 entre atencion lineal y softmax, con telemetria completa de perplexity pre y post destilacion.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni agentes, dado el nivel de perplexity y la ausencia de soporte documentado de tool calling.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexity docente (`Qwen/Qwen2.5-0.5B`) | 15,38 | GQA softmax causal de referencia |
| Perplexity estudiante pre-KD (zero-shot) | 420.412,82 | Tras el transplant de 18/24 capas |
| Perplexity estudiante post-KD | 343,56 | Tras destilacion en dos etapas |
| Delta absoluto de perplexity | -420.069,27 | Cambio logrado por destilacion |
| Reduccion relativa de PPL | 99,92% | Recuperacion desde el pico post-cirugia |

Evaluado en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size=8, grad_accum=4, sobre NVIDIA GeForce RTX 3090 24GB. Los resultados son declarados por el autor (`verified: false`). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos mas overhead de activaciones y KV cache; en torno a 1,5-2 GB en la practica.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,6 GB; en 4 bits: aproximadamente 0,35-0,4 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3090 (usada por el autor para destilacion), RTX 4090, A100 o H100 sobran para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: la libreria nativa es `neuralops` (requerida para el operador `factorised_matrix_state`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Para GGUF habria que convertir y portar el operador, lo cual no esta soportado segun la informacion disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2` | 536M (494M backbone) | No disponible (evaluado a 512) | 343,56 | MIT | Hugging Face (171 descargas) |
| `Qwen/Qwen2.5-0.5B` (docente) | 494M | 32.768 | 15,38 | Apache 2.0 (Qwen) | Hugging Face |
| Otros modelos de 0.5B de la familia Qwen2.5 | ~0,5B | 32.768 | No disponible en esta informacion | Apache 2.0 | Hugging Face |

La comparativa relevante es frente a su propio docente: el checkpoint quirurgico multiplica por 22 la perplexity del modelo original (343,56 frente a 15,38), lo que lo situa muy por debajo en calidad de generacion. Su interes no es competitivo sino metodologico.

## Limitaciones y advertencias
- Perplexity de 343,56 en WikiText-2 frente a 15,38 del docente: la calidad de generacion es muy inferior a la del modelo base y no es apta para produccion.
- La destilacion solo recupera parcialmente la degradacion: la PPL pre-KD era 420.412,82 y la post-KD 343,56, aun muy lejos del docente.
- Solo ingles declarado; no hay evaluacion multilingue.
- Sin soporte documentado de tool calling, function calling ni agentes; el pipeline es `text-generation` basico.
- Requiere la libreria `neuralops` para cargar el operador `factorised_matrix_state`; no es compatible con ecosistemas estandar (vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible.
- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no han sido reproducidos de forma independiente.
- Riesgo de alucinacion elevado por la degradacion de perplexity y el tamano reducido del backbone.
- Sesgos: no se documentan analisis de sesgo; hereda los del backbone Qwen2.5-0.5B y los de WikiText-2 como corpus de destilacion.
- Licencia MIT en el repositorio del modelo, pero el backbone Qwen2.5-0.5B tiene licencia Apache 2.0 de Qwen; conviene revisar la compatibilidad para uso comercial.
- El checkpoint se creo en noviembre de 2026 y se actualizo en diciembre de 2026; con 171 descargas y 0 likes, el soporte de la comunidad es minimo.

## Enlaces
- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-factorised-matrix-state-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/factorised_matrix_state.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/Salesforce/wikitext
