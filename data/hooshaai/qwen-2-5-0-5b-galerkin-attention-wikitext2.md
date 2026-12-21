# Hooshaai/qwen-2.5-0.5b-galerkin-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-galerkin-attention-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` publicado por el autor Hooshaai dentro del proyecto NeuralOps "Attention Surgery Zoo". La intervencion consiste en sustituir 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `galerkin_attention` (`GalerkinAttention`), una atencion de proyeccion Petrov-Galerkin de complejidad lineal, y aplicar despues una destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El objetivo es doble: por un lado, estudiar la viabilidad de reemplazar atencion softmax cuadratica por operadores lineales en modelos causales pequenos sin destruir la capacidad de recuperacion contextual; por otro, servir como referencia reproducible de "cirugia de atencion" con telemetria completa de perplexidad antes y despues de la destilacion. El modelo base tiene 494M parametros, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 cabezas KV (GQA), con RoPE de theta 1.000.000.

Es relevante ahora porque documenta de forma cuantitativa el coste real de sustituir atencion softmax por atencion lineal en un modelo de 0,5B: la perplexidad en WikiText-2 pasa de 15,38 (profesor) a 153,16 tras la destilacion, frente a 295.128,06 inmediatamente despues del transplante sin entrenar. Es un experimento de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Qwen2 con atencion hibrida: 18/24 capas con `GalerkinAttention` (lineal, Petrov-Galerkin) y 6/24 con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); 494M en el modelo base segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens; la evaluacion se hizo a longitud de secuencia 512) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 bloques de decoder, D=896, Hq=14, Hkv=2, dh=64, RoPE con theta=1.000.000). Sobre esa base se aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan `galerkin_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atencion GQA softmax preentrenada como anclas de enrutamiento global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansion de cabezas KV de 2 a 14 y sin proyecciones de salida duplicadas. El operador soporta enmascarado causal y GQA, y dispone de despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento es una destilacion de representaciones ocultas en dos etapas ejecutada con la arquitectura de cache offline de NeuralOps sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupada por el profesor. La etapa 1 (30% del presupuesto, 124 pasos) congela el backbone y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, clipping 1.0) y pesos maestros en FP32 con AMP FP16, minimizando un MSE por capa mas 0,25 veces (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70% del presupuesto, 285 pasos) realiza destilacion de representaciones de extremo a extremo; el detalle completo de su objetivo no aparece en la informacion disponible.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (el pipeline declarado es `text-generation` y los tags incluyen `conversational`).
- Razonamiento y codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la sustitucion de atencion y la destilacion sobre un corpus de dominio unico.
- Soporte de enmascarado causal y GQA en el operador `galerkin_attention`.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint sirve como punto de partida reproducible para medir el impacto de sustituir atencion softmax por operadores lineales en modelos de 0,5B, con telemetria completa de perplexidad antes y despues de la destilacion.
- Experimentos de destilacion de representaciones: la arquitectura de cache offline de NeuralOps permite reproducir el protocolo de dos etapas en una unica GPU de 24 GB sin mantener el profesor en memoria.
- Benchmarking de operadores de atencion: los kernels CUDA, Triton y PyTorch de `galerkin_attention` pueden compararse frente a GQA softmax en latencia, memoria y calidad de generacion a longitud de secuencia 512.
- Evaluacion de arquitecturas hibridas: el reparto 3:1 entre capas lineales y capas softmax permite estudiar que capas necesitan atencion cuadratica para mantener la recuperacion de contexto en modelos pequenos.
- Generacion de texto en ingles de baja exigencia: para tareas de continuacion de texto o chat simple donde la perplexidad de 153,16 sea aceptable, el modelo cabe en GPU de consumo y se sirve con frameworks estandar de transformers.
- Docencia y formacion: ejemplo practico de cirugia de pesos, expansion de cabezas KV y destilacion de estados ocultos con codigo y metricas publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Notas |
|---|---:|---|
| Perplexidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplexidad del estudiante antes de destilacion | 295.128,06 | Inmediatamente tras el transplante de 18/24 capas |
| Perplexidad del estudiante tras destilacion | 153,16 | WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud 512 |
| Delta absoluto de perplexidad | -294.974,90 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplexidad | 99,95% | Recuperacion desde el pico posterior a la cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos (1021,18 MB) mas la cache KV; en la practica, entre 1,5 y 2,5 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y tambien en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: el modelo se publica con la libreria `neuralops` y requiere el operador `galerkin_attention` de NeuralOps; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/qwen-2.5-0.5b-galerkin-attention-wikitext2` | 535M (494M base) | no disponible | 153,16 (autor) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens | 15,38 (autor) | Apache 2.0 (segun el modelo base; no confirmado en la informacion disponible) | Hugging Face, transformers |
| `Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `Hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los dos checkpoints hermanos del mismo autor aplican cirugias de atencion distintas sobre el mismo modelo base, pero no se han publicado sus metricas en la informacion disponible, por lo que no es posible compararlos numericamente.

## Limitaciones y advertencias

- La perplexidad tras la destilacion (153,16) es aproximadamente diez veces peor que la del modelo base (15,38), lo que indica una degradacion sustancial de la calidad del lenguaje.
- La destilacion se realizo exclusivamente sobre WikiText-2, un corpus de dominio unico; es previsible un rendimiento pobre fuera de ese dominio y en tareas de instruccion o codigo.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- El modelo requiere la libreria `neuralops` y el operador `galerkin_attention`; no es un checkpoint estandar de transformers y puede no cargar en pipelines convencionales sin adaptacion.
- Las metricas del `model-index` estan marcadas como no verificadas (`verified: false`).
- Riesgo de alucinacion elevado por el tamano (0,5B) y por la degradacion de la atencion; no se recomienda su uso en produccion.
- La licencia MIT del repositorio remite al fichero LICENSE del proyecto NeuralOps; conviene revisar las condiciones del modelo base Qwen2.5 antes de cualquier uso comercial.
- No se documentan sesgos especificos, pero el modelo hereda los del corpus WikiText-2 y del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-galerkin-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `galerkin_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/galerkin_attention.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Checkpoint hermano (primal attention): https://huggingface.co/Hooshaai/qwen-2.5-0.5b-primal-attention-wikitext2
- Checkpoint hermano (preconditioned GDN attention): https://openmodelstats.com/models/hooshaai/qwen-2.5-0.5b-preconditioned-gdn-attention-wikitext2
- Qwen2.5 Technical Report: https://arxiv.org/abs/2412.15115
