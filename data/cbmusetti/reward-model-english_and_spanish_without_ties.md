# cbmusetti/reward-model-english_and_spanish_without_ties

## Resumen

`cbmusetti/reward-model-english_and_spanish_without_ties` es un modelo de recompensa (reward model) de tipo pairwise para evaluar chistes, desarrollado por cbmusetti como parte de una tesis sobre generacion de humor con aprendizaje por refuerzo. Dado un texto de noticia y dos chistes candidatos, el modelo puntua cada uno de forma que el chiste preferido por anotadores humanos recibe una recompensa mayor.

Se construye sobre el encoder `microsoft/mdeberta-v3-base` y se entrena con una formulacion Bradley-Terry sobre preferencias estrictas, descartando los pares empatados. El repositorio incluye tanto el mejor trial de una busqueda de hiperparametros con Optuna (`best_trial/`) como el modelo final en forma de ensamblado de tres semillas (`ensemble/`), que es el que el autor recomienda usar.

Su relevancia es acotada pero especifica: sirve como componente de recompensa en pipelines de RLHF o generacion de humor, y esta disponible en ingles y castellano con licencia MIT. El tamano del repositorio (43,2 GB) es desproporcionado respecto al modelo base y sugiere la inclusion de multiples checkpoints de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mDeBERTa-v3-base) con cabeza de clasificacion secuencial para scoring pairwise |
| Parametros totales | no disponible (el modelo base mDeBERTa-v3-base tiene aproximadamente 278 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length` del mejor trial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y castellano (`english_and_spanish`) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint estandar de `transformers` mas un wrapper de configuracion) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base` y anade una cabeza de clasificacion secuencial para producir una puntuacion de recompensa por par (noticia, chiste). La variante `RewardModelWithoutTies` aplica una formulacion Bradley-Terry sobre preferencias estrictas: los pares empatados se eliminan del conjunto de entrenamiento. El mejor trial (numero 76) se selecciono por su objetivo medio en validacion cruzada de 0,6205, con hiperparametros `batch_size` 64, `dropout` 0,1382, `encoder_learning_rate` 4,157e-05, `head_learning_rate` 0,0004021, `epochs` 8, `freeze_strategy` `last_2`, `layer_lr_decay` 0,9379, `max_length` 256, `micro_batch_size` 16, `scheduler_type` cosine, `warmup_ratio` 0,06132 y `weight_decay` 0.

El modelo final (`ensemble/`) reentrena la configuracion ganadora sobre el split de entrenamiento completo una vez por semilla, con semillas 42, 43 y 44, y promedia las recompensas entre miembros. Los datos de entrenamiento constan de 4203 pares en train y 2817 pares en test, con semilla de particion 42 y sin empates. No se documenta el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de la referencia al CSV de origen (sha256 `68a17263085470cbd7d76413d2bcfe5f0d82b95ef801d1372152e30c40212a97`).

## Capacidades

- Puntuacion pairwise de chistes dado un contexto de noticia, orientada a preferencias humanas.
- Clasificacion de preferencia estricta (sin manejo de empates; los pares empatados se descartaron en entrenamiento).
- Soporte bilingue ingles y castellano.
- Integracion como reward model en pipelines de RLHF o entrenamiento con refuerzo para generacion de humor.
- No es un modelo generativo: no produce texto, solo puntuaciones de recompensa.
- No dispone de tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Entrenamiento por refuerzo de generadores de chistes: el modelo actua como funcion de recompensa en un bucle RLHF o PPO, puntuando candidatos generados frente a un contexto de noticia y guiando la politica hacia chistes preferidos por humanos.
- Filtrado y ranking de candidatos en produccion: dado un conjunto de chistes generados por un LLM, el reward model ordena y selecciona los mejores antes de mostrarlos, reduciendo la exposicion a salidas de baja calidad.
- Evaluacion automatica de sistemas de generacion de humor: sirve como metrica proxy de calidad humana en experimentos comparativos, con la ventaja de ser reproducible y barato frente a anotacion manual.
- Investigacion academica en humor computacional: el modelo y sus logs de experimentos (en el repositorio de la tesis) permiten reproducir y comparar configuraciones de entrenamiento de reward models.
- Construccion de datasets de preferencia: el modelo puede pre-etiquetar pares de chistes para priorizar que ejemplos requieren anotacion humana, acelerando la creacion de nuevos conjuntos.
- Aplicaciones bilingues de contenido humoristico: al cubrir ingles y castellano, es util en productos o estudios que operan en ambos idiomas sin necesidad de dos modelos separados.
- Analisis de sesgo en generacion de humor: al puntuar sistematicamente chistes generados, permite detectar patrones de preferencia del anotador y auditar sesgos en el pipeline.

## Benchmarks y rendimiento

Metricas en el conjunto de test reportadas por el autor:

| Modelo | `non_tied_preference_accuracy` | `eval_loss` | `mean_margin` |
|---|---|---|---|
| `RewardModelWithoutTies_seed_42` | 0,6031 | 0,6676 | 0,2269 |
| `RewardModelWithoutTies_seed_43` | 0,5971 | 0,7437 | 0,4328 |
| `RewardModelWithoutTies_seed_44` | 0,6038 | 0,7071 | 0,4107 |
| `seeds_mean` | 0,6013 | 0,7061 | 0,3568 |
| `seeds_std` | 0,003026 | 0,03107 | 0,0923 |
| `RewardModelWithoutTies_ensemble` | 0,6088 | 0,6743 | 0,3568 |

El ensamblado mejora ligeramente la precision media de semillas (0,6088 frente a 0,6013). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable dado que se trata de un reward model especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de mDeBERTa-v3-base (encoder de tamano base) y operar con `max_length` 256, la huella de inferencia es pequena, del orden de unos pocos GB en precision completa y menos en fp16/bf16. El ensamblado de 3 miembros multiplica por tres el coste de memoria si se cargan todos en paralelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente para inferencia; para entrenamiento o evaluacion a gran escala se recomiendan A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas de VRAM, aunque no se documenta una medicion concreta.
- Opciones de despliegue: el modelo se carga a traves del codigo de la tesis (`load_ensemble_from_hub`, `load_best_trial_from_hub`), que restaura el wrapper con `max_length`, umbral de empate y demas configuracion. Al ser un checkpoint estandar de `transformers`, es compatible con `transformers` y con servidores de inferencia basados en el, aunque no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `microsoft/mdeberta-v3-base` (aproximadamente 278 M de parametros, contexto nativo de 512 tokens, multilingue y licencia MIT), pero no se han encontrado en la informacion disponible otros reward models de humor pairwise en ingles y castellano con los que comparar directamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `cbmusetti/reward-model-english_and_spanish_without_ties` | no disponible (base ~278 M) | 256 tokens | MIT | Hugging Face |
| `microsoft/mdeberta-v3-base` (modelo base) | ~278 M | 512 tokens | MIT | Hugging Face |
| Alternativas de reward model para humor | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión modesta: la exactitud de preferencia en test ronda el 0,60, lo que implica que el modelo se equivoca en aproximadamente el 40% de los pares; no es adecuado como juez unico sin supervision humana.
- No maneja empates: los pares empatados se descartaron en entrenamiento, por lo que el modelo fuerza una preferencia estricta incluso cuando dos chistes son equivalentes en calidad.
- Contexto limitado a 256 tokens: noticias o chistes mas largos se truncan, lo que puede degradar la puntuacion.
- Dominio muy restringido: entrenado exclusivamente para puntuar chistes dado un contexto de noticia; su uso fuera de ese dominio no esta validado.
- Sesgos no documentados: no se reporta analisis de sesgos por genero, etnia, religion u otras dimensiones, algo especialmente sensible en humor.
- Riesgo de sobreajuste al anotador: al aprender de preferencias humanas de un dataset concreto, reproduce los sesgos y criterios de esos anotadores.
- Carga no estandar: requiere el codigo de la tesis para restaurar el wrapper de configuracion; no es un checkpoint directamente desplegable con la API estandar de `transformers` sin ese codigo.
- Repositorio de gran tamano (43,2 GB): la descarga completa es costosa; conviene descargar solo las carpetas necesarias (`ensemble/` o `best_trial/`).
- Licencia MIT: permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones adicionales que conviene verificar.
- Sin datos de cuantizacion ni de despliegue en produccion: no hay evidencia publicada de latencia, throughput ni estabilidad en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/cbmusetti/reward-model-english_and_spanish_without_ties
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio de la tesis: https://github.com/carlos-musetti/tesis (carpeta `reward-model/`)
