# asm3515/distilbert-base-uncased-yelp-lora

## Resumen

`asm3515/distilbert-base-uncased-yelp-lora` es un adaptador LoRA de rango 8 sobre `distilbert/distilbert-base-uncased`, desarrollado por Ajinkya Shekhar More (Purdue University) en el marco de su investigacion sobre robustez adversarial de metodos de ajuste fino eficiente en parametros. La tarea es clasificacion de texto: leer una resena de Yelp en ingles y predecir su puntuacion de 1 a 5 estrellas (salida `LABEL_0` a `LABEL_4`).

El modelo resuelve un problema acotado de analisis de sentimiento granular sobre resenas de restaurantes y negocios locales en ingles. Su relevancia no es de producto sino de investigacion: sirve como artefacto reproducible para estudiar si el ajuste con LoRA degrada la robustez frente a ataques adversariales en comparacion con el ajuste completo. La principal conclusion del trabajo asociado es que LoRA no es sistematicamente mas vulnerable: en 54 comparaciones directas, el ajuste completo gano 27, LoRA gano 26 y hubo un empate.

El adaptador se publica bajo licencia Apache 2.0, con pesos en formato safetensors y libreria PEFT. Al ser un adaptador y no un modelo autonomo, requiere cargar la base DistilBERT y fusionar o mantener el LoRA en tiempo de inferencia. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con adaptador LoRA de rango 8 |
| Parametros totales | no disponible (adaptador LoRA sobre DistilBERT base, ~66M en la base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado durante la evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

Configuracion del LoRA segun la model card: rango 8, alpha 32, dropout 0.1, aplicado a las proyecciones `k_lin`, `q_lin` y `v_lin`.

## Arquitectura y entrenamiento

La base es DistilBERT, un transformer encoder de tipo BERT destilado, con 6 capas y aproximadamente 66 millones de parametros, entrenado en ingles sin distincion de mayusculas. Sobre el se inserta un adaptador LoRA de rango bajo en tres matrices de atencion (`k_lin`, `q_lin`, `v_lin`), lo que congela los pesos originales y entrena unicamente los factores de baja dimension.

Los datos de entrenamiento son el split de entrenamiento del dataset `Yelp/yelp_review_full` (resenas de Yelp en ingles con etiqueta de 1 a 5 estrellas). La evaluacion se realizo sobre el split de test completo, con 50.000 ejemplos y texto truncado a 512 tokens. La model card indica que los hiperparametros de entrenamiento no se guardaron con el modelo ("Settings: not saved with this model"), por lo que no constan tasa de aprendizaje, numero de epocas ni tamano de lote. No se menciona ningun proceso de RLHF, DPO ni destilacion adicional sobre este adaptador. Si se necesita un modelo autonomo, la model card documenta el uso de `merge_and_unload()`.

## Capacidades

- Clasificacion de texto en 5 clases: prediccion de la puntuacion de 1 a 5 estrellas de una resena (`LABEL_0` = 1 estrella, `LABEL_4` = 5 estrellas).
- Inferencia de sentimiento granular sobre resenas de Yelp en ingles.
- Compatible con el ecosistema PEFT: se puede cargar sobre la base con `PeftModel.from_pretrained`, o fusionar con `merge_and_unload()` para obtener un modelo estandar de `transformers`.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni capacidades de vision o audio.
- Cobertura multilingue no disponible: solo entrenado en ingles.

## Casos de uso

- Analisis de satisfaccion en plataformas de resenas: clasificar en lote resenas en ingles de restaurantes o comercios locales en una escala de 1 a 5 estrellas para agregar metricas de satisfaccion por local o por zona.
- Investigacion en robustez adversarial: usar el adaptador como punto de partida reproducible para medir la degradacion de exactitud bajo ataques de perturbacion textual, comparando con una version de ajuste completo del mismo DistilBERT.
- Deteccion temprana de crisis reputacionales: identificar automaticamente resenas de 1 y 2 estrellas (`LABEL_0`, `LABEL_1`) para enrutarlas a soporte humano, dada la baja latencia de un encoder de 66M de parametros.
- Enriquecimiento de datasets etiquetados: extender el flujo de `transformers` con `AutoModelForSequenceClassification` y PEFT para preetiquetar grandes volumenes de texto antes de una revision manual.
- Clasificacion de encuestas abiertas en ingles con escala tipo Likert: reutilizar las 5 clases para normalizar respuestas textuales a valores ordinales comparables.
- Linea base ligera en pipelines de analisis de opinion: servir el modelo fusionado en un contenedor CPU sin GPU, ya que DistilBERT permite inferencia en un solo nucleo a coste reducido.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, sobre el split de test de Yelp Review Full. Los valores estan marcados como `verified: false` en los metadatos.

| Dataset | Split | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|---|
| Yelp Review Full | test | 50.000 | 0.669 | 0.6682 |

La model card anade que la medicion se realizo en diciembre de 2026 sobre el conjunto completo, con truncado del texto a 512 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: DistilBERT base (66M) en fp32 ocupa aproximadamente 260 MB de pesos; el adaptador LoRA de rango 8 anade unos pocos MB. En fp16 la huella se reduce a la mitad. El total con activaciones y buffers para batch pequeno cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU de datacenter. Cualquier GPU con 2 GB o mas de memoria es suficiente (RTX 3060, RTX 4090, T4, A10). En CPU la inferencia es viable por ejemplo con un lote pequeno.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en CPU. Tambien es apto para dispositivos edge de gama baja dentro de un flujo de `transformers`.
- Opciones de despliegue: `transformers` con `peft` (carga del adaptador en tiempo de inferencia o `merge_and_unload()`), o exportacion a formato `onnx` a traves de `optimum` del modelo fusionado. No consta soporte especifico documentado para vLLM, TGI o llama.cpp en esta ficha, y Ollama no es aplicable al ser un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

La informacion proporcionada no incluye comparativas con otros modelos en la model card. Se indica "no disponible" para los siguientes ejes frente a posibles alternativas: parametros comparados, contexto, rendimiento en Yelp Review Full, licencia y disponibilidad. Como referencia documentada del propio trabajo, el resumen de resultados de la tesis menciona 54 comparaciones directas de LoRA frente a ajuste completo en distintas tareas, pero no se detallan los modelos base empleados.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte explicitamente que el modelo puede ser enganado con cambios pequenos de redaccion, que es precisamente lo que la investigacion mido. No debe usarse en produccion donde un usuario pueda intentar manipularlo sin proteccion adicional.
- Sobreajuste al dominio: fue entrenado solo con resenas de Yelp en ingles; el rendimiento sera menor sobre textos de otros dominios o en otros idiomas.
- Sesgo no auditado: la model card indica que el modelo es de investigacion y no ha sido comprobado para sesgos.
- Rendimiento modesto: una exactitud de 66.9 % en una tarea de 5 clases (aleatoria = 20 %) es util para experimentos pero limitada para produccion real, especialmente en la diferenciacion entre clases intermedias (2, 3 y 4 estrellas).
- Contexto maximo de 512 tokens: las resenas mas largas se truncan, lo que puede perder informacion relevante para la etiqueta.
- Adaptador, no modelo completo: requiere cargar `distilbert/distilbert-base-uncased` y aplicar el LoRA, o fusionarlas antes de servir.
- Hiperparametros de entrenamiento no documentados, lo que dificulta reproducir el ajuste exacto.
- Licencia Apache 2.0 (permite uso comercial), pero delimitada por la licencia de la base DistilBERT, tambien Apache 2.0. No hay restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-yelp-lora
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/Yelp/yelp_review_full
- Paper: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis (Purdue University): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio con tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
