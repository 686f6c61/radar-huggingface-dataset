# chibubu/gelatin-v1-zero-shot

## Resumen

Gelatin v1 - Learned Boundary (Zero-Shot) es un checkpoint de investigacion publicado por el autor chibubu (Chibuzor Okocha) que forma parte de un estudio sobre tokenizacion de audio titulado "Does Learned Boundary Prediction Improve Audio Tokenization?" (ICASSP 2027). El modelo combina un codificador de audio HTSAT-AudioSet de 768 dimensiones con un proyector lineal hacia un modelo de lenguaje SmolLM2-135M, formando un audio-language model de pipeline audio-text-to-text.

La particularidad de este checkpoint es que aplica el modulo de prediccion de fronteras (boundary predictor) en modo zero-shot, es decir, sin entrenamiento adicional: el predictor se inicializa de forma aleatoria y se usa tal cual en inferencia. El objetivo declarado es medir si la prediccion de fronteras aprendida mejora la tokenizacion de audio frente a la linea base Mellow v0, con un presupuesto fijo de 128 tokens.

Es relevante como referencia metodologica y como artefacto reproducible de investigacion: los resultados publicados muestran mejoras marginales en MMAU (36,0 % frente a 35,2 %) y un rendimiento ligeramente inferior en Clotho CIDEr (0,210 frente a 0,246), lo que sugiere que el modulo sin entrenar no aporta ganancias claras. El repositorio ocupa 0,8 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model: codificador HTSAT-AudioSet (768-dim) + boundary predictor + proyector lineal 768 a 576 + LLM SmolLM2-135M |
| Parametros totales | No disponible (el LM base es SmolLM2-135M; no se detalla el total del conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch: `model.ckpt` (640 MB) y `htsat_encoder.ckpt` (122 MB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de audio-language model modular. La entrada de audio se procesa con un codificador HTSAT-AudioSet de 768 dimensiones, cuya salida pasa por un proyector lineal que reduce a 576 dimensiones para alinearse con el espacio de embeddings de SmolLM2-135M, el modelo de lenguaje que genera la respuesta textual. El modulo diferencial es el boundary predictor, que en este checkpoint se aplica en modo `gelatin.mode=learned` pero con inicializacion aleatoria y sin entrenamiento adicional (zero-shot).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. El unico dataset citado en las etiquetas es `reasonaqa`, y la metrica declarada es accuracy. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. El presupuesto de tokens de audio se fija en 128 tanto para este modelo como para la linea base.

## Capacidades

- Generacion de texto condicionada por audio (audio-text-to-text), orientada a descripcion y comprension de audio.
- Prediccion de fronteras de audio mediante un modulo dedicado, aplicado aqui sin entrenamiento (zero-shot).
- Tokenizacion de audio con presupuesto fijo de 128 tokens.
- Evaluacion en tareas de comprension de audio (MMAU) y captioning de audio (AudioCaps, Clotho).
- Soporte multilingue: limitado a ingles.
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, vision ni audio de salida.

## Casos de uso

- Investigacion en tokenizacion de audio: el checkpoint sirve como punto de comparacion controlado para medir el efecto de un boundary predictor sin entrenar frente a la linea base Mellow v0, replicando las metricas MMAU, AudioCaps y Clotho.
- Ablaciones academicas: permite aislar la contribucion del modulo de fronteras respecto al resto del pipeline (codificador HTSAT, proyector y SmolLM2-135M) en experimentos de reproduccion del paper.
- Prototipado de captioning de audio en ingles: con 128 tokens de presupuesto, puede usarse para generar descripciones breves de clips en entornos de laboratorio, aunque el CIDEr en Clotho (0,210) es inferior al de la linea base.
- Docencia y formacion: por su tamano reducido (0,8 GB de repo) y su licencia MIT, es adecuado como ejemplo practico de arquitectura audio-language con proyector lineal.
- Evaluacion de robustez de tokenizadores: el modo zero-shot con inicializacion aleatoria permite estudiar como se degrada o mantiene el rendimiento cuando el modulo de fronteras no ha visto datos.
- Integracion en pipelines de investigacion reproducibles: los checkpoints separados (`model.ckpt` y `htsat_encoder.ckpt`) facilitan cargar el codificador y el modelo completo de forma independiente en scripts de evaluacion.

## Benchmarks y rendimiento

| Metrica | Este modelo | Mellow Baseline (v0) |
|---|---|---|
| MMAU Accuracy | 36,0 % | 35,2 % |
| AudioCaps CIDEr | 0,378 | 0,379 |
| Clotho CIDEr | 0,210 | 0,246 |
| Token Budget | 128 | 128 |

Los datos provienen de la model card del autor. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0,8 GB (640 MB de checkpoint del modelo y 122 MB del codificador HTSAT), por lo que la huella en memoria es reducida y compatible con GPU de consumo.
- GPU recomendadas: no se especifican; por el tamano del modelo (LM de 135M de parametros) es viable en GPU consumer como RTX 3060, RTX 4060 o superiores, asi como en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se publica una cifra exacta.
- Opciones de despliegue: la model card solo documenta carga via PyTorch con `GelModel.from_checkpoint("model.ckpt", mode="learned")` desde el repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gelatin v1 Zero-Shot | LM base SmolLM2-135M; total no disponible | No disponible | MMAU 36,0 %; AudioCaps CIDEr 0,378; Clotho CIDEr 0,210 | MIT | Hugging Face (chibubu/gelatin-v1-zero-shot) |
| Mellow v0 (linea base) | No disponible | No disponible | MMAU 35,2 %; AudioCaps CIDEr 0,379; Clotho CIDEr 0,246 | No disponible | Referenciado como linea base en la model card |
| Gelatin v1 Pred-Only | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face (chibubu/gelatin-v1-pred-only) |

No se dispone de datos suficientes para comparar con otros audio-language models de la literatura.

## Limitaciones y advertencias

- El boundary predictor esta inicializado de forma aleatoria y no entrenado; el propio diseno del checkpoint implica que su contribucion no esta validada y los resultados son marginales o inferiores a la linea base en Clotho.
- Riesgo de alucinacion: no se documenta, pero al tratarse de un LM de 135M de parametros acoplado a un proyector lineal, la fidelidad de las descripciones generadas es limitada.
- Cobertura linguistica restringida a ingles.
- No se especifica la longitud de contexto ni el comportamiento con audios largos; el presupuesto de tokens de audio es fijo en 128.
- Licencia MIT: permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad para produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El checkpoint depende de codigo externo (repositorio GitHub de Gelatin) para su carga; no hay integracion documentada con frameworks de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/chibubu/gelatin-v1-zero-shot
- Repositorio GitHub: https://github.com/unruli/Gelatin
- Gelatin v1 Pred-Only: https://huggingface.co/chibubu/gelatin-v1-pred-only
- Mellow Base Model: https://huggingface.co/chibubu/gelatin-base-mellow
