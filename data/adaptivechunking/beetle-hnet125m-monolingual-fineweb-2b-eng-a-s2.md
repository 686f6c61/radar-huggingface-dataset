# AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s2

## Resumen

beetle-hnet125m-monolingual-fineweb-2b-eng-a-s2 es un modelo de lenguaje de 125 millones de parametros (124.979.328 segun los metadatos del Hub) desarrollado por AdaptiveChunking dentro del proyecto de investigacion beetle-hnet. Se trata de un experimento de arquitectura H-Net (hierarchical network) con tokenizacion byte-level y chunking dinamico, entrenado sobre un subconjunto de FineWeb de 2.000 millones de bytes en un regimen monolingue en ingles. El modelo no es un asistente conversacional ni un modelo instructivo: es un checkpoint de investigacion orientado a estudiar objetivos de entrenamiento basados en ratios de compresion y esquemas de chunking adaptativo.

La relevancia de este modelo es metodologica mas que de producto. Su model card documenta de forma exhaustiva el proceso de entrenamiento (17.566 pasos x 32 x 2.048 bytes, semilla 2, objetivo `ratio`, `schedule=None`, `dechunk=ema`) y publica checkpoints intermedios con estado completo del entrenador para reproducibilidad. El repositorio ocupa 23,0 GB porque incluye ramas `step-N` con `training_state/checkpoint.pt` reanudables, no solo los pesos finales.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors y con `library_name: pytorch`. Su uso practico fuera de investigacion sobre tokenizacion y chunking dinamico es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (hierarchical network) con tokenizacion byte-level y chunking dinamico |
| Parametros totales | 124.979.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa secuencias de 2.048 bytes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | entrenado con datos de 12 idiomas (en, de, vi, tr, fi, ru, el, hi, ta, th, zh, my), pero la variante es monolingue en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `tied_weights` en `config.json` para tensores compartidos) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura H-Net del proyecto beetle-hnet (`architecture=hnet`), una red jerarquica que opera sobre bytes en lugar de tokens BPE y aplica chunking dinamico: el modelo decide dinamicamente como agrupar la secuencia de bytes en unidades de mayor nivel. El objetivo de entrenamiento es `ratio`, una funcion de perdida basada en ratios de compresion, con `schedule=None` y una estrategia de dechunking `dechunk=ema` (media movil exponencial). El entrenamiento se ejecuto durante 17.566 pasos con batch de 32 y secuencias de 2.048 bytes, con semilla 2.

Aunque la configuracion de datos lista 12 idiomas, el nombre del run indica que esta variante es monolingue en ingles sobre FineWeb 2B. El repositorio conserva checkpoints en una programacion logaritmica por fases (pasos 0, 1, 2, 4, 6, 8, 16, ..., 2^k desde el inicio de cada fase, mas el paso final), cada uno con `model.safetensors`, `config.json`, `training_config.yaml` y el estado completo del entrenador en `training_state/checkpoint.pt`. La rama `main` contiene los pesos del ultimo paso, `log.jsonl`, `final.json` y sondas de frontera FLORES+ en `probe/`.

## Capacidades

- Generacion de texto a nivel de bytes en ingles (modelo base, no instructivo).
- Modelado de lenguaje autoregresivo con chunking dinamico aprendido.
- Investigacion sobre tokenizacion byte-level y segmentacion jerarquica de secuencias.
- Reproduccion y reanudacion de entrenamiento gracias a los checkpoints con estado completo del optimizador y del entrenador.
- Evaluacion de fronteras de chunking mediante las sondas FLORES+ incluidas en la rama `main`.
- No soporta tool calling, function calling ni modo agente.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Investigacion en tokenizacion sin vocabulario fijo: el modelo permite comparar un esquema byte-level con chunking dinamico frente a tokenizadores BPE clasicos en tareas de modelado de lenguaje, usando los checkpoints intermedios para estudiar la evolucion de las fronteras de chunk.
- Estudio de objetivos de compresion: al entrenarse con objetivo `ratio`, sirve como banco de pruebas para analizar como la perdida basada en ratios afecta a la perplexidad por byte frente a objetivos de entropia cruzada estandar.
- Reproduccion de experimentos: los estados `training_state/checkpoint.pt` permiten reanudar el entrenamiento exactamente desde cualquier paso de la programacion logaritmica, util para replicar resultados con la semilla 2.
- Analisis de segmentacion jerarquica: las sondas FLORES+ en `probe/` permiten inspeccionar donde el modelo coloca fronteras de chunk en texto multilingue, aunque el entrenamiento sea monolingue en ingles.
- Prototipado de modelos compactos en CPU: con 125 millones de parametros y pesos safetensors, es viable ejecutar inferencia en CPU para experimentos de investigacion sin GPU dedicada.
- Baseline para comparativas de arquitectura: sirve como referencia de H-Net a escala 125M frente a transformers clasicos del mismo tamano en estudios de eficiencia por byte procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB solo de pesos (124,98 M x 4 bytes), mas activaciones y cache; en fp16/bf16 alrededor de 250 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada para inferencia; para reanudar entrenamiento con estado completo conviene una GPU con al menos 16-24 GB.
- Cabe en GPU consumer: si, con amplio margen, e incluso en CPU para inferencia.
- Opciones de despliegue: al ser un modelo de investigacion con arquitectura H-Net y tokenizacion byte-level propia, no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI; la via prevista es PyTorch directo con el codigo de beetle-hnet.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repo completo ocupa 23,0 GB por los multiples checkpoints con estado del entrenador; para inferencia basta descargar `model.safetensors` y `config.json` de una rama concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beetle-hnet125m-monolingual-fineweb-2b-eng-a-s2 | 124,98 M | no disponible (entrena con 2.048 bytes) | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face (repo de investigacion) |
| GPT-2 124M | 124 M | 1.024 tokens | Transformer decoder clasico con BPE | MIT | Hugging Face, ampliamente soportado |
| Pythia 160M | 162 M | 2.048 tokens | Transformer decoder con tokenizador GPT-NeoX | Apache 2.0 | Hugging Face, EleutherAI |
| SmolLM 135M | 135 M | 2.048 tokens | Transformer decoder con BPE | Apache 2.0 | Hugging Face, HuggingFaceTB |

La comparativa debe leerse con cautela: los tres modelos de referencia son transformers con tokenizacion BPE y soporte maduro en frameworks de inferencia, mientras que beetle-hnet125m es un experimento de arquitectura sin ecosistema de despliegue y sin benchmarks publicados.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Entrenado solo con 2.000 millones de bytes de FineWeb en ingles: el conocimiento del mundo y la calidad del texto generado seran muy limitados.
- Aunque la configuracion lista 12 idiomas, esta variante es monolingue en ingles; el rendimiento en otros idiomas no esta caracterizado.
- Riesgo alto de alucinacion y de generacion incoherente por el tamano reducido y el regimen de entrenamiento corto.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.
- La arquitectura H-Net y el chunking dinamico no tienen soporte en los motores de inferencia habituales, lo que dificulta su uso en produccion.
- El repo de 23,0 GB incluye estados de entrenador; descargar el repo completo sin filtrar por rama consume espacio innecesario.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias de calidad hace desaconsejable su uso en produccion.
- La model card menciona etiquetas think solo como parte de la descripcion generica del ecosistema beetle-hnet; no hay modo de razonamiento verificado en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/AdaptiveChunking/beetle-hnet125m-monolingual-fineweb-2b-eng-a-s2
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
- FineWeb (dataset de entrenamiento): no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
