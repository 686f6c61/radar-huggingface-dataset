# fudiyak/berturk-wikistance-atp

## Resumen

`fudiyak/berturk-wikistance-atp` es un modelo BERT en turco ajustado para deteccion de postura (stance detection) en un dominio muy concreto: discusiones de borrado de articulos en la Wikipedia turca (Wiki-Stance-TR), clasificando cada comentario como `sil` (borrar), `kal` (mantener) o `yorum` (comentar). Lo desarrolla Mohammed Darrige en el marco de DİYAK (club de investigacion en PLN e IA de la Universidad de Firat) y parte del checkpoint `dbmdz/bert-base-turkish-cased` (BERTurk).

Su particularidad es el objetivo de entrenamiento: en lugar de anadir una cabeza de clasificacion `[CLS]` inicializada aleatoriamente, mantiene la cabeza de modelado de lenguaje enmascarado (MLM) y predice directamente un unico token verbalizador turco en la posicion `[MASK]`, siguiendo el metodo Answer Token Prediction (ATP) de Clavie, Cooper y Warner (2025). Es relevante para investigadores interesados en clasificacion generativa de bajos recursos, evaluacion cross-topic (el 71,05 % de los temas del test no aparecen en entrenamiento) y tecnicas de verbalizacion sobre modelos encoder preentrenados.

El modelo tiene 110.650.880 parametros, ventana de 384 tokens y licencia MIT, con un repo de 0,4 GB en formato `safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base, cased) con cabeza MLM |
| Parametros totales | 110.650.880 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos `safetensors` en fp16/bf16/fp32 segun carga) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El backbone es BERTurk (`dbmdz/bert-base-turkish-cased`), un encoder transformer de 12 capas y ~110,6 M de parametros con vocabular cased turco. Sobre este checkpoint se aplica un ajuste fino con objetivo puro de Answer Token Prediction (`mlm_aux_weight = 0.0`): se conservan los pesos de la cabeza MLM y se fuerza al modelo a emitir un unico token verbalizador en `[MASK]` tras la plantilla `"Konu: {topic}\nVikipedi tartismasindaki karari tek kelimeyle yaz (sil, kal veya yorum).\nYorum: {comment}\nKarar: [MASK]"`. Los IDs de token verificados en ese contexto son `sil` = 5492, `kal` = 2235 y `yorum` = 3568. La probabilidad de clase se obtiene aplicando softmax restringido a esos tres logits.

El entrenamiento se hizo sobre Wiki-Stance-TR con `n_train = 655`, `n_val = 44` y `n_test = 190`, con el 71,05 % de temas no vistos en train. Hiperparametros: `lr = 5e-5`, batch efectivo 16 (`batch_size = 8`, `grad_accum_steps = 2`), 5 epocas, paciencia 3, `weight_decay = 0.01`, `warmup_ratio = 0.1`, `max_length = 384` y `fp16` sobre una Tesla T4 de Kaggle. El checkpoint publicado corresponde al mejor Macro-F1 de validacion de 3 semillas (semilla 42); no se reporta RLHF ni DPO (no aplica a un modelo encoder).

## Capacidades

- Clasificacion de postura cross-topic en turco en un espacio cerrado de tres etiquetas (`delete`, `keep`, `comment`) mediante verbalizadores de un solo token.
- Clasificacion generativa con cabeza MLM (ATP): el modelo no expone logits de una cabeza de clasificacion, sino probabilidades sobre tokens `[MASK]`.
- Razonamiento sobre texto turco: inferior a large language models, limitado por el tamano y el dominio del dataset.
- Multilingue: **no**. Solo turco.
- Tool calling / function calling: **no**.
- Agentes y multi-step reasoning: **no**.
- Vision / audio: **no**.
- Definicion de contexto: 384 tokens (plantilla incluida).

## Casos de uso

- **Moderacion de articulos de Wikipedia turca**: priorizar comentarios `sil` o `yorum` en discusiones AfD; el modelo se ajusto exactamente con ese dominio y proporciona etiqueta y probabilidades por clase en una sola pasada.
- **Investigacion reproducible sobre ATP**: replicar el metodo *It's All in The [MASK]* con el repo del autor de forma directa usando `AutoModelForMaskedLM` y la plantilla verificada.
- **Linea base para stance detection en turco**: usar el checkpoint como baseline de comparacion contra modelos clasicos con cabeza `[CLS]` o LLMs de few-shot en tareas cross-topic.
- **Clasificacion zero-shot por verbalizadores**: cambiar los tokens verbalizadores (respetando la tokenizacion turca de un solo token) permite adaptar la tecnica a nuevas tareas cerradas sin reentrenar la cabeza.
- **Formacion y divulgacion en PLN**: ejemplo didactico de fine-tuning de bajo recurso para cursos y clubes de investigacion (DİYAK).
- **Pipelines de revision humana asistida**: sugerir una etiqueta preliminar al moderador antes de la decision final; el modelo es ligero (110 M) y cabe en CPU para inferencia por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en Wiki-Stance-TR (split `test`, `n = 190`, 71,05 % de temas no vistos en entrenamiento):

| Metrica | Checkpoint (`seed=42`) | Media 3 semillas (`s42/43/44`) |
|---|---:|---:|
| Test Macro-F1 | 0,7424 | 0,7303 |
| Test Accuracy | 0,7579 | 0,7439 |
| Validation Macro-F1 | 0,6575 | 0,6361 |
| Mejor epoca | 3 / 5 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- **VRAM para inferencia**: ~0,2-0,5 GB en fp16 para pesos; las activaciones con `max_length = 384` y batch pequeno caben comodamente en menos de 1 GB.
- **GPU recomendadas**: cualquier GPU consumer (RTX 3060/4090) para inferencia y fine-tuning pequeno; el autor entreno en una Tesla T4 de Kaggle con `fp16`.
- **Cabe en CPU**: si; el modelo es pequeno y la plantilla de inferencia requerida es de todas formas corta (`max_length = 384`), por lo que solo exige el prompt mas corto del dataset.
- **Opciones de despliegue**: `transformers` (unica via documentada, con `AutoModelForMaskedLM`); vLLM, TGI, llama.cpp o Ollama no estan documentados.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| `fudiyak/berturk-wikistance-atp` | 110,65 M | 384 | ATP `[MASK]` sobre BERTurk, stance en Wiki-Stance-TR | MIT |
| `dbmdz/bert-base-turkish-cased` | ~110 M | 512 (estandar BERT) | MLM base turco, sin finetune | MIT |
| `fudiyak/modernbert-tr-polistance-atp` (modelo companion, segun el autor) | no disponible | no disponible | ModernBERT turco con ATP para stance politico | no disponible |

No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- **Dataset pequeno**: `n_train = 655` y `n_val = 44`; la varianza entre semillas es apreciable (Macro-F1 0,7424 frente a 0,7303 de media) y la validacion cae a 0,6575, por lo que las cifras no son extrapolables a dominios mas amplios.
- **Cabeza de clasificacion no entrenada**: cargarlo con `AutoModelForSequenceClassification` inicializa una cabeza nueva; es obligatorio usar `AutoModelForMaskedLM` con la plantilla de prompting y los verbalizadores del autor.
- **Solo turco y dominio Wikipedia**: no esta validado fuera de discusiones de borrado de articulos; el 71,05 % de los temas del test son no vistos, pero el dominio sigue siendo el mismo.
- **Riesgo de alucinacion**: no genera texto libre, pero las probabilidades sobre los tres verbalizadores pueden ser planas y poco fiables fuera del dominio de entrenamiento (casos fuera de distribucion).
- **Restricciones de licencia**: MIT, sin restricciones para uso comercial; sin embargo, el autor pide citar tanto el paper ATP como su repo de replicacion.
- **Sesgo**: el sesgo depende de la fuente, discusiones de Wikipedia turca, y de los criterios de borrado de la comunidad; no hay analisis de sesgo publicado.
- **Contexto**: para entradas con mas de 384 tokens es necesario truncar y se pierde informacion del hilo.

## Enlaces

- Hugging Face: https://huggingface.co/fudiyak/berturk-wikistance-atp
- Modelo companion (stance politico): https://huggingface.co/fudiyak/modernbert-tr-polistance-atp
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Repositorio del autor / informe experimental: https://github.com/Mohammed-Darrige/all-in-the-mask-tr
- Perfil del autor: https://github.com/Mohammed-Darrige
- DİYAK (Fırat University NLP & AI Research Club): https://github.com/diyak-firat
- Paper ATP (Clavie, Cooper & Warner, 2025): https://arxiv.org/abs/2502.03793
