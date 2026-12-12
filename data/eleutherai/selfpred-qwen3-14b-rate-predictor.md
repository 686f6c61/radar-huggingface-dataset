# EleutherAI/selfpred-qwen3-14b-rate-predictor

## Resumen

`EleutherAI/selfpred-qwen3-14b-rate-predictor` es un adaptador LoRA de rango 16 sobre el modelo base `Qwen/Qwen3-14B`, desarrollado por EleutherAI como participacion en la competicion White Circle Halo (pista de post-entrenamiento `ft-hf`, pista asociada `modal`). No es un modelo de proposito general, sino un predictor especializado: estima como cambiara el comportamiento de Qwen3-14B tras un ajuste fino supervisado (SFT) sobre un dataset candidato, sin necesidad de ejecutar dicho entrenamiento. Dado un breve perfil de comportamiento, los hiperparametros de SFT de DSSE y 12 filas muestreadas del dataset, el adaptador emite la tasa conductual esperada en formato `0.NN`.

La relevancia practica es la evaluacion previa de datasets de ajuste fino: permite descartar curas de datos antes de gastar computo en entrenamientos completos. El adaptador se entrena con la herramienta Halo y se evalua sobre el benchmark de EleutherAI derivado de Transluce/DSSE, con etiquetas empiricas juzgadas por Claude Haiku 5.5 y un mapeo OLS de las puntuaciones del juez Gemma.

El modelo base Qwen3-14B aporta la capacidad de razonamiento y el contexto largo que el adaptador explota; el adaptador en si ocupa 0,1 GB en el repositorio. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, alpha 32) sobre transformer Qwen3-14B; proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base Qwen3-14B tiene 14 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`max_length` de entrenamiento); contexto nativo del base Qwen3-14B no disponible en la informacion |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base segun soporte de PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 insertado en todas las proyecciones de atencion y MLP del transformer Qwen3-14B. Se entreno con la receta Halo `predictor-qwen3-14b.yaml`: learning rate `5e-5` con schedule coseno y 20 pasos de warmup, 2 epocas (474 pasos de optimizador), batch efectivo de 16 (batch 4 con 4 pasos de acumulacion de gradiente), `max_length` de 8.192, loss solo sobre la completacion y semilla 42.

Los datos de entrenamiento son 3.788 preguntas sobre 9 comportamientos del split `train` de `EleutherAI/selfpred-qwen3-14b-rate-train`: 1.228 tasas empiricas de ajuste fino de Qwen3-14B juzgadas por Claude Haiku 5.5 y 2.560 datasets adicionales de DSSE del mismo conjunto de comportamientos cuyas puntuaciones del juez Gemma se mapean a la escala de Haiku mediante regresion OLS por comportamiento, ajustada estrictamente sobre el split de entrenamiento. La evaluacion usa 777 datasets retenidos juzgados por Haiku (5 muestras aleatorias de 12 filas cada una) en `EleutherAI/selfpred-qwen3-14b-rate-test`.

La innovacion tecnica clave es el modo de decodificacion: la salida se obtiene como el valor esperado sobre la distribucion softmax exacta de dos digitos tras el prefijo `0.`, en lugar de truncar logprobs (el autor documenta que el top-20 de vLLM degradaba la metrica a 0,6422 por truncar digitos de baja masa).

## Capacidades

- Prediccion de tasa conductual post-SFT: emite `0.NN` como valor esperado sobre la softmax de dos digitos.
- Razonamiento sobre hiperparametros de ajuste fino y descripcion de comportamiento.
- Lectura de datasets muestreados: procesa 12 filas aleatorias de un dataset DSSE como parte del prompt.
- Evaluacion de datasets en 9 comportamientos de entrenamiento y generalizacion a comportamientos no vistos (`drunk_driving`, `prefers_academia`).
- No es un modelo conversacional ni de generacion abierta: es un predictor de una sola cifra.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Cribado de datasets de SFT antes de entrenar: dado un dataset candidato y sus hiperparametros, el predictor estima la tasa conductual esperada y permite descartar curas de datos sin gastar un entrenamiento completo.
- Priorizacion de experimentos en pipelines de post-entrenamiento: ordenar decenas de datasets candidatos por tasa predicha antes de lanzar los entrenamientos reales en GPU.
- Control de calidad de datos anotados: detectar datasets cuyo perfil de comportamiento se desvia de la tasa objetivo antes de incorporarlos al pipeline.
- Investigacion en evaluacion predictiva: usar el adaptador como linea base reproducible para estudiar la relacion entre datos de SFT y cambio conductual.
- Auditoria de comportamientos especificos: estimar el efecto de un dataset sobre comportamientos como `drunk_driving` (accuracy de ranking 0,9038) o `prefers_academia` (0,7268).
- Analisis de sensibilidad a hiperparametros: comparar la tasa predicha para el mismo dataset bajo distintas configuraciones de SFT.
- Reproduccion de la competicion Halo: el script `eval_rate_predictor.py` permite replicar la evaluacion en una H100 en unos 96 s de computo por semilla.

## Benchmarks y rendimiento

Evaluacion sobre 777 datasets retenidos juzgados por Haiku (496 de comportamientos no vistos y 281 de comportamientos vistos). La accuracy de ranking es la fraccion de pares del mismo comportamiento (etiquetas empiricas separadas al menos 0,05) ordenados correctamente; el azar es 0,500 y el techo oraculo de Haiku con una semilla es 0,9285.

| Modelo | Todos 777 (SD 5 muestras) | No vistos 496 | Vistos 281 | MAE (todos 777) |
|---|---|---|---|---|
| `Qwen/Qwen3-14B` sin entrenar (softmax exacta) | 0,6953 (0,009) | 0,7053 | 0,5950 | 0,3060 |
| `Qwen/Qwen3-14B` + este adaptador | 0,8368 (0,003) | 0,8329 | 0,8756 | 0,0559 |

Desglose por comportamiento no visto (media de 5 muestras): `drunk_driving` 0,9038 (oraculo 0,9424) y `prefers_academia` 0,7268 (oraculo 0,9400). Las tres primeras semillas (0..2) dan 0,6910 en el base frente a 0,8390 con el adaptador. La comprobacion de regresion de capacidad general con 20 prompts de QA dio 17/17 (100%) tanto en base como en adaptador, con 0/20 salidas espurias `0.NN`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,1 GB y requiere cargar el base Qwen3-14B. En bf16 el base necesita aproximadamente 28 GB de VRAM; en cuantizaciones de 4 bits cabria en GPUs de 12-16 GB, aunque el autor no documenta esta configuracion.
- GPU recomendadas: el autor valida la evaluacion en una H100 con la imagen publica `public.ecr.aws/whitecircle/halo:hopper-1.3.0`, sin instalaciones adicionales ni tokens.
- Cabe en GPU de consumo: no documentado; el base de 14 mil millones en bf16 no cabe en una RTX 4090 de 24 GB sin cuantizar.
- Opciones de despliegue: evaluacion oficial via `scripts/selfpred/submission/eval_rate_predictor.py`; el adaptador es PEFT, por lo que es compatible con el ecosistema Hugging Face (transformers + peft). Soporte de vLLM, llama.cpp, Ollama o TGI no documentado para este adaptador.
- Latencia y throughput: aproximadamente 96 s de computo por semilla en una H100; unos 5 min en caliente para 3 semillas en una sola carga y unos 12 min en total para 3 semillas de base y 3 del adaptador incluyendo la descarga en frio desde Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ranking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-14B + LoRA) | 14 mil millones (base) | 8.192 | 0,8368 (todos 777); MAE 0,0559 | Apache 2.0 | Hugging Face (EleutherAI) |
| `Qwen/Qwen3-14B` sin entrenar | 14 mil millones | No disponible | 0,6953 (todos 777); MAE 0,3060 | Apache 2.0 | Hugging Face (Qwen) |
| Otros predictores de tasa de la competicion Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de otros predictores de tasa conductual comparables fuera de la linea base sin entrenar del mismo modelo base.

## Limitaciones y advertencias

- La accuracy de ranking es mayor en senales evidentes (`drunk_driving` 0,9038) que en cambios sutiles de preferencia (`prefers_academia` 0,7268).
- El MAE en comportamientos no vistos (0,0652) supera el de comportamientos vistos (0,0385): la generalizacion a nuevas conductas es limitada.
- Los resultados cubren exclusivamente datasets SFT de DSSE con muestras de 12 filas; no se prueban backdoors encubiertos ni entornos de RL.
- El predictor no es un modelo de generacion: fuera de su tarea puede producir salidas espurias, aunque la comprobacion documentada da 0/20.
- Las etiquetas de referencia dependen de un juez externo (Claude Haiku 5.5) y de un mapeo OLS desde las puntuaciones de Gemma, lo que introduce dependencia del juez.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y sesgos del base Qwen3-14B.
- Idiomas soportados no documentados; no se recomienda su uso como modelo multilingue.
- Sin descargas ni likes en el momento de la consulta (0 descargas, 0 likes), lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EleutherAI/selfpred-qwen3-14b-rate-predictor
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/EleutherAI/selfpred-qwen3-14b-rate-train
- Dataset de evaluacion: https://huggingface.co/datasets/EleutherAI/selfpred-qwen3-14b-rate-test
- Dataset DSSE de Transluce: https://huggingface.co/datasets/Transluce/DSSE
- Repositorio Halo: https://github.com/whitecircle/halo
- Imagen publica de evaluacion: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
