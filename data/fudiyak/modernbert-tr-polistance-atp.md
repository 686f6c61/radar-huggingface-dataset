# fudiyak/modernbert-tr-polistance-atp

## Resumen

modernbert-tr-polistance-atp es un modelo de clasificacion de texto en turco especializado en deteccion de postura (stance detection), desarrollado por Mohammed Darrige en el marco de DIYAK (club de investigacion de NLP e IA de la Universidad de Firat). Se trata de un fine-tuning de `ytu-ce-cosmos/modernbert-tr-base` sobre el conjunto de datos PoliStance-TR (postura politica en redes sociales turcas).

La caracteristica tecnica principal es que no emplea una cabeza de clasificacion `[CLS]` entrenada desde cero, sino que conserva la cabeza de modelado de lenguaje enmascarado (MLM) preentrenada y formula la tarea como Answer Token Prediction (ATP): el modelo predice un unico token verbalizador turco (`destek`, `karşı`, `nötr`) en la posicion `[MASK]`, siguiendo el metodo de Clavie, Cooper y Warner (2025).

Con 149,4 millones de parametros, arquitectura ModernBERT y licencia MIT, el modelo alcanza un Macro-F1 de 0,8348 y una precision de 0,8402 en el split de test de PoliStance-TR (n = 1.189), lo que lo convierte en una alternativa compacta y reproducible frente a clasificadores basados en BERTurk o modelos encoder clasicos para tareas de postura en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder con MLM head) |
| Parametros totales | 149.378.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con max_length = 160 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion delegada a la libreria de inferencia) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ytu-ce-cosmos/modernbert-tr-base`, un encoder de la familia ModernBERT adaptado al turco. Sobre esa base se aplica un fine-tuning con un objetivo compuesto: `0.8 * ATP_loss + 0.2 * MLM_aux_loss` con `mlm_mask_prob = 0.15`. En lugar de descartar la cabeza MLM y entrenar una capa de clasificacion nueva, se reutiliza la cabeza preentrenada y se mapean las tres clases de postura a tres tokens verbalizadores del vocabulario turco (`destek` = favor, `karşı` = contra, `nötr` = neutral), cuyos IDs verificados en el contexto del prompt son 2753, 2327 y 26174 respectivamente.

El entrenamiento se realizo sobre PoliStance-TR con `n_train = 6.056`, `n_val = 674` y `n_test = 1.189`. Hiperparametros: `lr = 2e-5`, `batch_size = 16`, `epochs = 5` con `patience = 3`, `weight_decay = 0.01`, `warmup_ratio = 0.1`, `max_length = 160` y `fp16` en una Kaggle Tesla T4. Se recogen resultados de tres semillas (42, 43 y 44); el checkpoint publicado corresponde a la ejecucion con mayor Macro-F1 de validacion (`seed=42`). La innovacion tecnica es la formulacion ATP, que convierte el modelo enmascarado en un clasificador generativo sin necesidad de anadir una cabeza nueva, facilitando el reciclado del conocimiento linguistico adquirido en el preentrenamiento.

## Capacidades

- Clasificacion de postura en turco en tres clases: favor (`destek`), contra (`karşı`) y neutral (`nötr`).
- Prediccion mediante un unico token verbalizador en la posicion `[MASK]` (ATP), con salida de probabilidades normalizada sobre los tres IDs de token.
- Fine-tuning sobre texto de redes sociales politicas en turco (dominio Politica / PoliStance-TR).
- Funciona con tokenizador y modelo `AutoModelForMaskedLM` de la libreria `transformers`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion libre de texto: es un encoder de clasificacion, no un modelo generativo.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Analisis de opinion politica en redes sociales: dado un tweet o comentario en turco, el modelo devuelve la postura (favor/contra/neutral) en una sola pasada, lo que permite agregar tendencias por topic o cuenta y medir polarizacion.
- Moderacion y monitorizacion de campanas: permite clasificar en lote miles de mensajes para detectar discurso contra un partido, lider o propuesta concreta y derivar alertas a un equipo humano.
- Investigacion en ciencias sociales: clasificacion reproducible de corpus politicos con 6.000+ ejemplos etiquetados, util para estudios longitudinales de opinion en las elecciones turcas.
- Clasificacion de respuestas a encuestas abiertas: deteccion automatica de postura hacia una reforma economica o social en respuestas de texto libre.
- Componente en pipelines de analisis de sentiment y stance combinados: al ser un encoder de 149 M, se puede orquestar con modelos de extraccion de temas sin incurrir en coste de GPU grande.
- Baseline rapido de stance detection en turco: sirve como referencia comparable (Macro-F1 0,8348) para nuevos experimentos en el area, ya que se publica el prompt de inferencia y los IDs de verbalizador.
- Clasificador de "stance" en entornos con recursos limitados: por su tamano reducido puede ejecutarse en CPU o en GPU consumer, integrandose en servicios de inferencia de baja latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor en PoliStance-TR (test, n = 1.189):

| Metrica | Checkpoint `seed=42` | Media 3 semillas (s42/43/44) |
|---|---|---|
| Test Macro-F1 | 0.8348 | 0.8361 ± 0.0011 |
| Test Accuracy | 0.8402 | 0.8424 |
| Validation Macro-F1 | 0.8316 | 0.8294 |
| Best epoch | 5 / 5 | — |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor indica que el modelo es solo para clasificacion de texto en turco.

## Requisitos de hardware

- VRAM estimada para inferencia: ~300 MB en fp16 (149 M de parametros) mas overhead de activaciones y tokenizador; en practica cabe ampliamente en cualquier GPU con 2-4 GB.
- GPU recomendadas: funciona en T4, RTX 3060, RTX 4090, L4, A10 y A100/H100; el entrenamiento se realizo en Kaggle Tesla T4 con fp16.
- Cabe en GPU de consumo actual y en portatiles con GPU dedicada; tambien puede ejecutarse en CPU para inferencias por lotes moderados.
- Opciones de despliegue: `transformers` (AutoModelForMaskedLM), ONNX Runtime, TorchScript, Triton; llama.cpp/Ollama/vLLM no son necesarios (no es generativo), aunque vLLM puede servir `AutoModelForMaskedLM` en modo clasificacion.
- Latencia y throughput: no disponibles en la model card; por el tamano del modelo se espera del orden de milisegundos por peticion en GPU moderna, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Stance-TR (Macro-F1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fudiyak/modernbert-tr-polistance-atp` (este) | ModernBERT + ATP | no disponible | 0.8361 (media 3 semillas) | MIT | HF |
| `ytu-ce-cosmos/modernbert-tr-base` | ModernBERT turco | no disponible | no disponible (base preentrenada) | no disponible | HF |
| `fudiyak/berturk-wikistance-atp` | BERTurk + ATP | no disponible | no disponible (tarea distinta: Wikipedia) | no disponible | HF |
| Clasificador BERTurk clasico | BERT en turco | no disponible | no disponible | no disponible | HF |

La comparativa concreta se limita al modelo base (`ytu-ce-cosmos/modernbert-tr-base`, sin resultados de stance publicados) y al companion `fudiyak/berturk-wikistance-atp` (mismo metodo ATP, pero entrenado en Wikipedia para stance entre temas, no en PoliStance-TR). No se han publicado numeros comparables de otros modelos de stance en turco en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos politicos de redes sociales en turco (PoliStance-TR); el rendimiento puede caer en dominios fuera de ese ambito (textos legales, medicos, lenguaje tecnico) o en formulaciones sarcasticas o implicitamente opuestas.
- Disenado para inferencia ATP con la plantilla de prompt documentada; si se carga con `AutoModelForSequenceClassification` se obtiene una cabeza nueva sin entrenar y las predicciones seran invalidas.
- Requiere respetar el tokenizador y la plantilla concreta (`Metin: ...\nDuruş: <mask>`); cambios en el prompt pueden alterar la distribucion de probabilidades.
- Riesgo de sesgo derivado del corpus politico fuente: puede heredar sesgos en la anotacion de "neutral" o en la cobertura de partidos y temas.
- Licencia MIT permite uso comercial, redistribucion y modificacion, siempre manteniendo aviso de copyright y atribucion.
- Los resultados de benchmark son muy recientes (`verified: false`), uno de los autores no tiene tanta exposicion como un modelo publicado con revision; conviene validar en un corpus propio antes de produccion.
- En la model card no se documenta el truco de probar en texto fuera de Turkish; el modelo no tiene capacidades multilingues.
- Recordatorio: solo se debe utilizar la formula de clasificacion con los tokens verbalizadores `destek`, `karşı`, `nötr` (IDs 2753, 2327 y 26174) en el contexto indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fudiyak/modernbert-tr-polistance-atp
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Modelo companion (Wikipedia stance): https://huggingface.co/fudiyak/berturk-wikistance-atp
- Repositorio de codigo y reporte experimental: https://github.com/Mohammed-Darrige/all-in-the-mask-tr
- Organizacion DIYAK: https://github.com/diyak-firat
- Paper del metodo (ATP): https://arxiv.org/abs/2502.03793
