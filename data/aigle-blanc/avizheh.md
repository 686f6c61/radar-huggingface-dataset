# Aigle-Blanc/Avizheh

## Resumen

Avizheh (publicado en Hugging Face como `Aigle-Blanc/Avizheh`) es un modelo de lenguaje decoder-only de tipo Transformer con un bloque feed-forward de tipo Mixture-of-Experts disperso (Sparse MoE), desarrollado desde cero en PyTorch por el autor Aigle-Blanc. Su rasgo diferencial es que esta orientado al persa: incorpora un tokenizador BPE propio disenado para persa con normalizacion de ZWNJ y un pipeline de dos etapas (pretraining causal-LM sobre Wikipedia en persa y posterior SFT sobre dos conjuntos de instrucciones en persa).

El modelo es compacto: aproximadamente 118 millones de parametros totales, de los cuales unos 67,2 millones corresponden a los pesos de los expertos. Tiene 4 capas, dimension de embedding de 1024, 8 cabezas de atencion y una longitud de contexto de 512 tokens. El bloque MoE usa 4 expertos con enrutamiento top-2 y gating ruidoso, lo que le da 4 veces la capacidad del FFN denso activando solo 2 expertos por token.

Su relevancia radica en ser un ejemplo reproducible y ligero de arquitectura MoE implementada en PyTorch legible, con soporte de tokens especiales para roles de chat, trazas de razonamiento (etiquetas think) y bloques de tool-call/tool-response, pensado para ejecutarse en entornos tipo Kaggle. No obstante, la informacion publica disponible es escasa: no constan licencia, idiomas declarados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Sparse MoE (top-2 de 4 expertos, gating ruidoso) |
| Parametros totales | ~118,06 M (de ellos ~67,2 M en pesos de expertos) |
| Parametros activos | No disponible de forma explicita; con top-2 de 4 expertos y ~67,2 M en expertos, la activacion de FFN es aproximadamente la mitad de esos pesos |
| Longitud de contexto | 512 tokens (`block_size`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Persa (entrenado sobre corpus en persa); no se declaran otros idiomas |
| Licencia | No disponible |
| Formato de pesos | No disponible de forma explicita; el pipeline guarda checkpoints `.pt` (PyTorch) y se empaqueta con codigo y tokenizador para el Hub |

Otros datos de arquitectura: 4 capas, `n_embd` = 1024, 8 cabezas de atencion (head size 128), vocabulario de 32 756, dimension oculta de experto 2048 (2 x `n_embd`), factor de capacidad 1,25, dropout 0,1.

## Arquitectura y entrenamiento

La arquitectura sigue la receta clasica GPT: embeddings posicionales aprendidos, bloques residuales con pre-norm, atencion multi-cabeza causal y LM head con pesos atados. La innovacion principal es sustituir la capa feed-forward densa por un bloque Sparse MoE con 4 expertos y enrutamiento top-2. El router (NoisyTopkRouter) anade ruido gaussiano escalado con `softplus` a los logits, conserva solo los 2 expertos superiores (el resto se pone a `-inf`) y aplica softmax sobre ellos. Los tokens asignados a cada experto se agrupan, se limitan a `expert_capacity = tokens / experts x 1,25`, pasan por el MLP del experto (Linear -> ReLU -> Linear -> Dropout) y se ponderan por la puntuacion del router antes de reincorporarse a la salida.

El entrenamiento se estructura en dos etapas. La primera es pretraining causal-LM sobre `codersan/Persian-Wikipedia-Corpus`, troceado en fragmentos de 512 tokens (20 000 de entrenamiento y 500 de validacion), con 5 000 pasos. La segunda es SFT sobre `Heydaritoday/Persian-Synthetic-Instruct` (formato instruction/input/output) y `PersianML/persian-instruction-tuning` (listas de mensajes con role/content), con 10 000 pasos y warm-start automatico desde el mejor checkpoint de pretraining. Los ejemplos SFT se formatean con tokens especiales de BOS, thinking y EOS, y se filtran para caber en una ventana de contexto (hasta 30 000 ejemplos por dataset). El entrenamiento usa acumulacion de gradiente con clipping, schedule coseno de learning rate con warmup, checkpoints rolling con retencion configurable y metricas opcionales de MLflow. Los datasets se cargan en streaming.

## Capacidades

- Generacion de texto en persa con un tokenizador BPE propio (normalizacion NFD, eliminacion de acentos, minusculas y normalizacion de ZWNJ `U+200C`).
- Modelado causal de lenguaje y generacion autoregresiva con funcion `generate()`.
- Soporte de tokens especiales para roles de chat y para trazas de razonamiento (etiquetas think).
- Soporte de bloques de tool-call y tool-response mediante tokens especiales dedicados, con parseo en el script de inferencia.
- Capacidad de seguir instrucciones en persa tras la etapa de SFT.
- Enrutamiento MoE con activacion dispersa (top-2) para mayor capacidad de FFN con coste de activacion reducido.
- No se documentan capacidades de vision, audio, codigo ni matematicas de forma especifica.

## Casos de uso

- Asistente conversacional en persa: el modelo puede mantener conversaciones de chat gracias a los tokens especiales de rol y a la ventana de 512 tokens, adecuado para turnos cortos en aplicaciones de atencion al cliente o asistencia en persa.
- Prototipado e investigacion de arquitecturas MoE: al estar implementado en PyTorch legible (~100 lineas para el MoE), sirve como base reproducible para experimentar con enrutamiento top-k, gating ruidoso y limitacion de capacidad.
- Generacion de texto en persa a pequena escala: util para tareas de redaccion breve, resumenes o completado de texto dentro del limite de 512 tokens.
- Pipelines de instrucciones en persa: tras el SFT, puede usarse para tareas de seguimiento de instrucciones simples en entornos de investigacion o demos.
- Integracion de flujos con herramientas (tool calling): los tokens especiales de tool-call/tool-response permiten experimentar con agentes sencillos que invocan funciones externas, aunque con las limitaciones de contexto del modelo.
- Educacion y formacion: por su tamano compacto (~118 M) y su codigo estructurado, es adecuado como ejemplo didactico de como construir un LLM desde cero con tokenizador, pretraining y SFT.
- Ejecucion en entornos con recursos limitados: su tamano permite entrenamiento e inferencia en GPUs de consumo o en notebooks tipo Kaggle, facilitando pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~118 M de parametros, en precision FP32 ocuparia aproximadamente 0,5 GB de pesos; en FP16/BF16 alrededor de 0,25 GB; en cuantizacion de 8 bits o 4 bits seria aun menor (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: no se especifican; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU para inferencia lenta.
- Cabe en consumer GPU: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: el proyecto usa PyTorch puro con scripts propios (`scripts/inference.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y no se indica formato GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Avizheh | ~118 M | 512 | No disponible | Hugging Face (`Aigle-Blanc/Avizheh`) | Transformer MoE top-2, orientado a persa |
| GPT-2 small | 124 M | 1024 | MIT (segun version) | Amplia | Transformer denso, multilingue limitado |
| DistilGPT-2 | 82 M | 1024 | MIT (segun version) | Amplia | Transformer denso destilado |
| Modelos persas tipo ParsBERT | ~110-160 M | 512 | No disponible / variable | Hugging Face | Encoder-only, tareas de clasificacion, no generacion |

La comparativa es orientativa: no se dispone de benchmarks publicados de Avizheh que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Ventana de contexto muy corta (512 tokens), lo que limita conversaciones largas, documentos extensos y tareas de razonamiento multi-paso.
- Entrenado principalmente en persa; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera pobre.
- Tamano reducido (~118 M) y entrenamiento limitado (5 000 pasos de pretraining y 10 000 de SFT), lo que implica riesgo alto de alucinacion y baja calidad factual.
- Posibles sesgos derivados del corpus de Wikipedia en persa y de los datasets sinteticos de instrucciones.
- El soporte de tool calling y trazas de razonamiento depende de tokens especiales y de parseo en el script de inferencia; no hay garantia de robustez en produccion.
- No se documentan tecnicas de alineacion como RLHF o DPO; solo SFT.
- El modelo parece orientado a investigacion y experimentacion, no a despliegue en produccion critica.

## Enlaces

- Hugging Face: https://huggingface.co/Aigle-Blanc/Avizheh
- Dataset de pretraining: `codersan/Persian-Wikipedia-Corpus` (referenciado en la model card)
- Dataset SFT: `Heydaritoday/Persian-Synthetic-Instruct` (referenciado en la model card)
- Dataset SFT: `PersianML/persian-instruction-tuning` (referenciado en la model card)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
