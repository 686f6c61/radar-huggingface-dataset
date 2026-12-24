# Hooshaai/bert-phantom-sst2

## Resumen

`Hooshaai/bert-phantom-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros, 12 capas de transformer encoder) en el que los bloques de atencion softmax cuadraticos se han sustituido por el mecanismo `phantom`, una atencion subcuadratica de la libreria NeuralOps que promete complejidad efectiva O(N) u O(N log N) frente a O(N^2) de la multi-head attention estandar. El modelo se ha afinado y destilado para clasificacion binaria de sentimiento sobre la tarea SST-2 del benchmark GLUE, con una precision reportada del 78,78 % en el split de validacion (872 muestras).

Lo relevante es la propuesta de serializacion: el repositorio no redistribuye los 450 MB completos de BERT, sino unicamente los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, ~55 MB), que se reconstruyen al vuelo sobre la base congelada mediante codigo remoto (`modeling_neuralops_bert.py`). Es un experimento de investigacion sobre eficiencia de atencion, no un modelo listo para produccion: la precision obtenida queda 12,85 puntos por debajo del profesor BERT-base (91,63 %) y el propio autor describe la destilacion como calibrada, no como estado del arte.

El autor es Mohammad Taha Majlesi (Hoosha AI), el checkpoint es de noviembre de 2026 (actualizado en diciembre de 2026), tiene 37 descargas y cero likes, y se distribuye bajo licencia MIT. Su interes practico esta en validar la viabilidad de atencion subcuadratica en encoders tipo BERT y en el formato de pesos modulares, no en la calidad final de la clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas) con atencion subcuadratica `phantom` en sustitucion de la atencion softmax cuadratica |
| Parametros totales | 110 millones (heredados de `bert-base-uncased`; no se especifica el recuento exacto del checkpoint parcheado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no indica ventana; BERT-base soporta 512 tokens, no confirmado explicitamente para la atencion `phantom`) |
| Tipos de cuantizacion | FP16 para los pesos de atencion publicados (`attention_weights_fp16`); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`), solo atencion y cabeza de clasificacion (~55 MB) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza, en las 12 capas del encoder, los bloques de multi-head self-attention cuadraticos por el mecanismo `phantom` de NeuralOps, con escalado subcuadratico declarado de O(N) o O(N log N). El resto del backbone (embeddings, feed-forward, normalizacion) se mantiene congelado y se carga dinamicamente desde el modelo base original mediante el shim de codigo remoto, de modo que el repositorio solo almacena los tensores de atencion destilados en FP16 (~55 MB) mas la cabeza de clasificacion.

El entrenamiento sigue el protocolo de destilacion de representaciones en cache de NeuralOps (sin reservar VRAM para el profesor, alineando representaciones offline) en dos fases: una primera de alineamiento de subespacios ocultos y una segunda con perdida KL sobre logits mas entropia cruzada de la tarea. Segun la model card, se ejecuto en una NVIDIA GeForce RTX 3090 (24 GB) del cluster HPC de Sharif, con 276 pasos de optimizacion, 51,8 segundos de duracion, 43 677,2 tokens/s de throughput efectivo y un pico de VRAM de 6870 MB. El dataset de evaluacion y ajuste es SST-2 (GLUE), tarea de clasificacion binaria de sentimiento.

## Capacidades

- Clasificacion de texto binaria de sentimiento (etiquetas 0 = negativo, 1 = positivo) mediante `AutoModelForSequenceClassification`.
- Extraccion de representaciones contextuales en ingles a traves del encoder BERT parcheado.
- Ejecucion con atencion subcuadratica `phantom`, pensada para reducir coste computacional y memoria efectiva frente a atencion cuadratica en secuencias largas.
- Carga modular: solo descarga los pesos de atencion y reconstruye la base al vuelo con `trust_remote_code=True` o la API `neuralops.hub`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo razonamiento: la tarea declarada es exclusivamente `text-classification`.
- Capacidades multilingues limitadas al ingles; sin datos que respalden otros idiomas.

## Casos de uso

- Clasificacion de sentimiento en resenas o encuestas en ingles: el modelo devuelve etiqueta binaria (negativo/positivo) y permite etiquetar lotes de opiniones cortas con un coste de descarga de ~55 MB frente a los ~450 MB de BERT completo.
- Analisis de feedback de producto a escala: encaja en pipelines de etiquetado masivo de comentarios de usuarios en ingles, aunque su precision (78,78 %) obliga a supervision humana o a usar un modelo mayor cuando la precision sea critica.
- Prototipado rapido de atencion subcuadratica: sirve como referencia reproducible para investigar el efecto de sustituir atencion softmax por esquemas O(N) o O(N log N) en encoders BERT, con telemetria publicada de entrenamiento (276 pasos, 51,8 s).
- Enrutado de documentos prioritarios: clasificar si un ticket o mensaje es positivo o negativo para decidir cola de atencion, dado el bajo footprint de inferencia.
- Monitorizacion de redes sociales en ingles: deteccion de polaridad en publicaciones y menciones como filtro de segunda fase antes de un analisis mas profundo.
- Evaluacion comparativa de formatos de pesos modulares: probar el flujo de serializacion `attention_only_fp16` y su reconstruccion con codigo remoto en entornos CI.
- Experimentos academicos de destilacion con profesor en cache offline: replicar el protocolo de alineamiento de subespacios y KL sobre logits en hardware consumer (RTX 3090).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`phantom`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 78,78 % | +27,87 % |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4713 | no disponible |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable ocupa ~55 MB en FP16; al cargar el backbone BERT-base completo (110 M de parametros) mas tokenizador, el consumo tipico en FP16 ronda los 250-450 MB, sin datos medidos publicados para este checkpoint concreto.
- GPU recomendadas: entrenamiento y destilacion ejecutados en NVIDIA GeForce RTX 3090 (24 GB) con 6870 MB de pico de VRAM; para inferencia basta una GPU modesta de consumo (GTX 1660, RTX 2060 o superior) o incluso CPU.
- Si cabe en GPU de consumo: si, con margen amplio; el footprint de pesos es de ~55 MB y la base BERT congelada se carga adicionalmente.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API `neuralops.hub.bert_zoo.load_pretrained_bert` / `load_surgeried_model`. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (el modelo es solo encoder y requiere activacion de codigo remoto).
- Latencia y throughput: solo se publica throughput de entrenamiento de 43 677,2 tokens/s en RTX 3090; no hay mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-phantom-sst2` | 110 M (base) | no disponible | 78,78 % | MIT | Hugging Face, req. codigo remoto |
| `google-bert/bert-base-uncased` (profesor directo) | 110 M | 512 tokens | 91,63 % (afinado SST-2) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `distilbert-base-uncased` afinado en SST-2 | 66 M | 512 tokens | ~90-91 % (referencia habitual, no confirmada aqui) | Apache 2.0 | Hugging Face, `transformers` nativo |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~94-95 % (reportado habitualmente, no confirmado aqui) | Apache 2.0 | Hugging Face |

La comparativa deja claro que el checkpoint de NeuralOps prioriza la experimentacion con atencion subcuadratica y la reduccion del tamano de artefacto (~55 MB frente a cientos de MB), sacrificando precision frente a ajustes estandar de BERT-base y DistilBERT.

## Limitaciones y advertencias

- Precision muy lejos del estado del arte: 78,78 % frente al 91,63 % del profesor y a modelos afinados estandar de SST-2 en el rango 90-95 %.
- La model card declara el resultado como "Calibrated", no como optimo, lo que sugiere margen de mejora no explotado.
- El checkpoint pre-KD acerto 50,92 %, es decir, equivale a un clasificador binario casi aleatorio; sin la base congelada correctamente cargada el modelo no funciona.
- Requiere `trust_remote_code=True` y la libreria `neuralops`: introduce riesgo de seguridad en produccion (ejecucion de codigo remoto) y dependencia de un SDK de terceros.
- Solo ingles; sin datos sobre sesgos, robustez ante dominio adverso o comportamiento fuera de SST-2.
- Riesgo de sobreajuste al formato y distribucion de SST-2 (resenas de pelicula); la generalizacion a otros dominios no esta evaluada.
- Licencia MIT permisiva para uso comercial, pero hereda las condiciones de `bert-base-uncased` (Apache 2.0) y exige atencion al cargar el modelo base correcto.
- Longitud de contexto y comportamiento real de la atencion `phantom` en secuencias largas no estan documentados; la implementacion no se ha validado con herramientas de despliegue estandar (vLLM, TGI, Ollama).
- El repositorio figura con 0,0 GB de tamano reportado y 37 descargas: la replicabilidad del flujo de carga remoto no esta contrastada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-phantom-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Libreria NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modele card: https://huggingface.co/Hooshaai/bert-phantom-sst2/blob/main/README.md
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
