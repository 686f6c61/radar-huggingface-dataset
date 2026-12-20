# Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint experimental publicado por el usuario Hooshaai que parte de `Qwen/Qwen2.5-0.5B` y sustituye 18 de sus 24 bloques de atencion por el operador `compressed_attention` de la libreria NeuralOps, basado en descomposicion en valores singulares truncada (SVD) para reducir la complejidad cuadratica de la atencion. Se trata de un ejercicio de "attention surgery" (cirugia de atencion) seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2, orientado a validar empiricamente si un modelo causal de 0,5B puede mantener capacidad de modelado de lenguaje tras reemplazar la mayoria de sus capas de atencion por un mecanismo comprimido.

El modelo conserva 6 capas con la atencion GQA original de Qwen2 (indices 3, 7, 11, 15, 19 y 23) como anclas de recuperacion contextual, configuracion que el autor denomina `hybrid_3_1`. El resultado medido es una perplejidad de 95,76 en el split de validacion de WikiText-2 tras la destilacion, frente a 15,38 del modelo docente original y 340.984,77 inmediatamente despues de la cirugia sin destilar. Es, por tanto, un modelo de investigacion sobre eficiencia de atencion, no un asistente listo para produccion.

Su relevancia actual radica en que documenta de forma reproducible el coste de sustituir atencion softmax por atencion comprimida en un modelo pequeno, y en que la libreria NeuralOps aporta un registro de operadores de atencion intercambiables. El checkpoint usa la licencia MIT y esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `compressed_attention` (SVD truncada) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 501.827.200 (metadatos del Hub); la model card cita 494M para el modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no declara contexto para este checkpoint) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 957,20 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo + adaptador); libreria `neuralops` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B: 24 capas de decoder, dimension oculta D=896, 14 cabezas de consulta, 2 cabezas KV (GQA) y dimension por cabeza de 64, con RoPE y theta=1.000.000. Sobre esa base se aplica una topologia `hybrid_3_1` determinista: las capas [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `CompressedAttentionLayer` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atencion GQA softmax preentrenada como anclas de enrutamiento global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del docente, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador declara soporte causal autorregresivo, gestion de GQA, RoPE y despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consistio en destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con la arquitectura de cacheado offline de representaciones de NeuralOps (0 MB de VRAM del docente en GPU). La etapa 1, con el 30% del presupuesto y 76 pasos, congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0), pesos maestros FP32 con AMP FP16 y una perdida combinada de MSE por capas mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del docente. La etapa 2, con el 70% restante del presupuesto, realiza destilacion de representaciones de extremo a extremo; la model card se corta en la descripcion de esta segunda etapa, por lo que no se detalla su configuracion completa.

## Capacidades

- Generacion de texto causal en ingles, con soporte de decodificacion autorregresiva y enmascarado causal.
- Modelado de lenguaje y evaluacion de perplejidad sobre corpus en ingles (WikiText-2 es el unico conjunto reportado).
- Atencion comprimida mediante SVD truncada en 18 de las 24 capas, con despacho de kernels CUDA, Triton y PyTorch.
- Compatibilidad con GQA y RoPE heredados de Qwen2.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; el modelo esta etiquetado unicamente como ingles.

## Casos de uso

- Investigacion sobre eficiencia de atencion: sirve como punto de partida reproducible para medir el impacto de sustituir atencion softmax por atencion comprimida via SVD en un modelo de 0,5B, comparando la perplejidad antes y despues de la destilacion.
- Validacion de la libreria NeuralOps: permite probar el registro de operadores `ATTENTION_REGISTRY`, el adaptador `QwenAttentionAdapter` y el despacho de kernels CUDA/Triton/PyTorch en un checkpoint ya entrenado.
- Experimentos de destilacion de representaciones: el protocolo de dos etapas con cacheado offline de representaciones del docente es reutilizable en una GPU consumer de 24 GB para destilar modelos pequenos sin cargar el docente en VRAM.
- Estudio de topologias hibridas: la configuracion `hybrid_3_1` (18 capas comprimidas y 6 anclas GQA) permite analizar cuantas capas de atencion exacta son necesarias para mantener la recuperacion contextual en modelos compactos.
- Base para fine-tuning posterior en tareas de generacion de texto en ingles: al estar en safetensors FP16 y con licencia MIT, puede ajustarse con frameworks estandar siempre que se respete la dependencia de la libreria `neuralops` para cargar las capas modificadas.
- Docencia y divulgacion tecnica: ilustra con numeros concretos el coste de una cirugia de atencion agresiva (perplejidad de 340.984,77 sin destilar frente a 95,76 tras destilar) y el papel de la destilacion para recuperar capacidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del docente (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia con GQA softmax causal exacta |
| Perplejidad del estudiante sin destilar (zero-shot tras cirugia) | 340.984,77 | Inmediatamente despues del transplante de 18/24 capas |
| Perplejidad del estudiante tras destilacion (post-KD) | 95,76 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplejidad | -340.889,02 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,97% | Recuperacion respecto al pico posterior a la cirugia |

Evaluacion sobre WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, batch_size 8 y grad_accum 4, en una NVIDIA GeForce RTX 3090 de 24 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,0 GB de pesos (957,20 MB) mas overhead de activaciones y cache KV; el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte CUDA, Triton o PyTorch; el autor valido el entrenamiento en una NVIDIA GeForce RTX 3090 de 24 GB, pero la inferencia es viable en RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con al menos 4 GB de VRAM.
- Opciones de despliegue: la model card declara la libreria `neuralops` como dependencia de carga; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con operadores personalizados probablemente requiera exportacion o adaptacion previa para esos motores.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2` | 501,8M | No disponible | 95,76 (post-KD, validacion, seq 512) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (docente) | 494M | Hasta 32.768 tokens | 15,38 (referencia del autor) | Apache 2.0 | Hugging Face, transformers |
| Alternativas de 0,5B con atencion comprimida o lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al propio modelo base: la perplejidad post-destilacion (95,76) sigue siendo aproximadamente 6,2 veces superior a la del docente (15,38), lo que indica que la cirugia de atencion no es gratuita en calidad de modelado. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perplejidad muy superior a la del modelo base (95,76 frente a 15,38): el checkpoint no es adecuado para tareas de generacion que requieran calidad cercana a la de Qwen2.5-0.5B.
- Solo ingles: el modelo esta etiquetado como `en` y no hay evidencia de capacidades multilingues.
- Entrenado y evaluado unicamente sobre WikiText-2; no hay datos de generalizacion a otros dominios, instrucciones o conversacion real, pese a la etiqueta `conversational` del pipeline.
- Riesgo de alucinacion elevado por la degradacion de la atencion y por la ausencia de ajuste con RLHF o DPO documentado.
- Dependencia de la libreria `neuralops` para cargar los operadores personalizados; la integracion con motores de inferencia estandar no esta documentada.
- La model card esta truncada en la descripcion de la etapa 2 de destilacion, por lo que no se conoce la configuracion completa del entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia se enlaza al repositorio NeuralOps; conviene revisar tambien las condiciones del modelo base Qwen2.5-0.5B (Apache 2.0) al redistribuir.
- Metricas declaradas por el autor y marcadas como no verificadas (`verified: false`); no hay evaluacion independiente.
- No se documenta longitud de contexto soportada tras la cirugia; no asumir los 32.768 tokens del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-compressed-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `CompressedAttentionLayer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
