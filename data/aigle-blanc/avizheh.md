# Aigle-Blanc/Avizheh

## Resumen

Avizheh-LLM es un modelo de lenguaje causal decoder-only compacto, orientado al persian (farsi), desarrollado por el usuario Aigle-Blanc y publicado en Hugging Face bajo licencia MIT. Se trata de un desarrollo from-scratch en PyTorch puro que sustituye la capa feed-forward densa de un transformer GPT clasico por un bloque Sparse Mixture-of-Experts (MoE) con 4 expertos y enrutamiento top-2 con ruido, de modo que el modelo dispone de 4 veces mas capacidad en el FFN mientras activa solo 2 expertos por token.

El modelo tiene aproximadamente 202,57 millones de parametros totales, de los cuales unos 134,32 millones corresponden a pesos de expertos, con 8 capas, dimension de embedding de 1024, 8 cabezas de atencion y una longitud de contexto de 1024 tokens. Incorpora un tokenizador BPE persian propio (vocabulario de 32 756 tokens) con normalizacion de ZWNJ, y se entrena en dos etapas: preentrenamiento causal-LM sobre Persian Wikipedia y ajuste supervisado (SFT) sobre dos conjuntos de instrucciones en persian.

Su relevancia actual reside en que ejemplifica una receta completa y reproducible de MoE esparso en PyTorch legible, disenada para ejecutarse en entornos con recursos limitados como Kaggle, con soporte de tokens especiales para roles de chat, trazas de razonamiento (etiquetas think) y bloques de tool-call/tool-response. El repositorio ocupa 1,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con Sparse Mixture-of-Experts en el FFN (pre-norm, positional embeddings aprendidos, LM head atado) |
| Parametros totales | ~202,57 M (de ellos ~134,32 M en pesos de expertos) |
| Parametros activos | 2 de 4 expertos por token (top-2 routing); el numero exacto de parametros activos no esta disponible |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos PyTorch; no se mencionan GGUF, AWQ, GPTQ ni similares) |
| Idiomas soportados | Persan (fa) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt); libreria declarada: pytorch |

Parametros adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Capas | 8 |
| Dimension de embedding (n_embd) | 1024 |
| Cabezas de atencion | 8 (head size 128) |
| Vocabulario | 32 756 |
| Expertos por bloque | 4 |
| Expertos activos por token (top_k) | 2 |
| Dimension oculta del experto | 2048 (2 x n_embd) |
| Capacity factor | 2.0 |
| Dropout | 0.1 |

## Arquitectura y entrenamiento

La arquitectura sigue la receta clasica GPT: embeddings posicionales aprendidos, bloques residuales con pre-norm, atencion multi-cabeza causal y LM head con pesos atados. La innovacion principal es el bloque SparseMoE que sustituye al FFN denso: un router noisy top-k anade ruido gaussiano escalado con softplus a los logits, conserva solo los top-2 expertos (el resto se fija a -inf) y aplica softmax sobre ellos. Los tokens asignados a cada experto se agrupan, se limitan a una capacidad `expert_capacity = tokens / experts x 2.0`, pasan por el MLP del experto (Linear -> ReLU -> Linear -> Dropout) y se ponderan por la puntuacion del router antes de reincorporarse a la salida mediante scatter-add.

El entrenamiento consta de dos etapas. La primera es preentrenamiento causal-LM sobre `codersan/Persian-Wikipedia-Corpus`, troceado en fragmentos de 1024 tokens (90 000 de entrenamiento y 10 000 de validacion), con 18 000 pasos de entrenamiento. La segunda es SFT con warm-start automatico desde el checkpoint de preentrenamiento, usando `Heydaritoday/Persian-Synthetic-Instruct` y `PersianML/persian-instruction-tuning`, con ejemplos formateados con tokens especiales de chat, thinking y tool-call, filtrados para caber en una ventana de contexto y limitados a 120 000 ejemplos por dataset. El pipeline incluye acumulacion y clipping de gradiente, schedule coseno de learning rate con warmup, checkpointing rolling con retencion configurable, metricas opcionales en MLflow y un script de subida a Hugging Face Hub. Los datasets se cargan en streaming.

El tokenizador BPE persian propio aplica normalizacion NFD, eliminacion de acentos, minusculas, stripping y normalizacion de ZWNJ (U+200C), y se entrena sobre Persian Wikipedia con vocabulario de 32 756 tokens. El modelo incluye tokens especiales listos para usar en roles de chat, trazas ocultas de thinking y bloques de tool-call/tool-response.

## Capacidades

- Generacion de texto causal en persian (farsi), su idioma principal y practicamente unico.
- Razonamiento en modo thinking: el formato SFT incluye etiquetas think para trazas de razonamiento ocultas, y el script de inferencia las parsea.
- Soporte de tool calling / function calling: el tokenizador y el parser de inferencia contemplan bloques de tool-call y tool-response.
- Conversacion multi-turno con roles de chat mediante tokens especiales dedicados.
- Ajuste a instrucciones (instruction tuning) en persian tras la etapa de SFT.
- Generacion autorregresiva con `generate()` integrada en el modelo.
- Capacidades multilingues: limitadas al persian segun la model card; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio, codigo especializado ni matematicas avanzadas.

## Casos de uso

- Asistentes conversacionales en persian: el modelo puede gestionar dialogos multi-turno mediante los tokens especiales de rol y su ventana de 1024 tokens, adecuado para chatbots de dominio acotado donde las respuestas son breves.
- Clasificacion y etiquetado de texto persian: fine-tuning adicional sobre el checkpoint SFT para tareas de analisis de sentimiento, deteccion de spam o categorizacion de noticias en farsi.
- Resumen de documentos cortos en persian: articulos de Wikipedia o noticias que quepan en 1024 tokens, aprovechando el preentrenamiento sobre el corpus de Wikipedia persian.
- Prototipado de agentes con tool calling: los tokens de tool-call/tool-response permiten experimentar con flujos de llamada a funciones en persian, aunque el modelo es pequeno para agentes complejos.
- Educacion e investigacion sobre MoE esparso: el codigo legible (~100 lineas para el MoE) y la receta completa lo convierten en material didactico para estudiar enrutamiento noisy top-k, capacity limiting y balanceo de carga de expertos.
- Generacion aumentada por recuperacion (RAG) en persian: como generador de respuestas sobre fragmentos recuperados que quepan en el contexto de 1024 tokens, con la advertencia de que la calidad estara limitada por el tamano del modelo.
- Experimentacion en entornos Kaggle: el pipeline esta disenado para rutas `/kaggle/working` y datasets en streaming, util para reproducir el entrenamiento con recursos gratuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara el modelo `Avizheh-LLM` con una lista de resultados vacia (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,8-1,0 GB para los pesos (~202,57 M de parametros) mas la cache KV y activaciones; en fp16/bf16, alrededor de 0,4-0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. No requiere GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch con codigo propio (`scripts/inference.py`), no como formato GGUF ni con integracion declarada en vLLM, TGI, Ollama o llama.cpp. Para esos motores seria necesario convertir los pesos y anadir soporte del bloque MoE esparso.
- Latencia y throughput estimados: no disponibles. Con 202 M de parametros y 1024 tokens de contexto se espera una inferencia rapida en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, el modelo es comparable en escala a transformers decoder-only de ~200 M de parametros con contexto de 1024 tokens, pero con FFN MoE esparso (4 expertos, top-2) en lugar de FFN denso, y con foco exclusivo en persian. No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas como GPT-2 small, Pythia-160M o modelos persian de escala similar.

## Limitaciones y advertencias

- Modelo muy pequeno (~202,57 M de parametros totales) y con solo 18 000 pasos de preentrenamiento sobre Wikipedia persian: la calidad esperada de generacion y razonamiento es limitada y el riesgo de alucinacion es alto.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos, conversaciones extensas o RAG con muchos fragmentos.
- Entrenado exclusivamente en persian: el rendimiento en castellano, ingles u otros idiomas no esta garantizado y probablemente sera pobre.
- El SFT usa datasets sinteticos y de instrucciones en persian; no se documenta RLHF ni DPO, por lo que el alineamiento con preferencias humanas es minimo.
- Los tokens de thinking y tool-call existen en el tokenizador y en el formato SFT, pero no hay evidencia publicada de que el modelo los use de forma fiable; el soporte de agentes debe considerarse experimental.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre Wikipedia persian hereda los sesgos de ese corpus.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero el autor no ofrece garantias ni soporte.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni mantenimiento demostrado; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El codigo asume rutas de Kaggle (`/kaggle/working`) por defecto y requiere ejecutarse desde la raiz del proyecto para que las importaciones absolutas resuelvan.

## Enlaces

- Hugging Face: https://huggingface.co/Aigle-Blanc/Avizheh
- Dataset de preentrenamiento: `codersan/Persian-Wikipedia-Corpus` (Hugging Face Datasets)
- Dataset SFT: `Heydaritoday/Persian-Synthetic-Instruct` (Hugging Face Datasets)
- Dataset SFT: `PersianML/persian-instruction-tuning` (Hugging Face Datasets)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
