# mawbbot/mawbt-qwen05b-yelp

## Resumen

mawbt-qwen05b-yelp es un adaptador LoRA de rango 8 sobre el modelo base Qwen2.5-0.5B, desarrollado por el autor mawbbot (MawbT / MawBSwarm). Su funcion es clasificar resenas de restaurantes del conjunto Yelp en una escala ordinal de 1 a 5 estrellas, respondiendo con un unico digito. Se trata del sexto adaptador de una escalera de experimentos (squad, xsum, emotion, mnli-BETA, agnews y este) y el primero con una tarea ordinal de grano fino dentro del portafolio del autor.

El modelo no es un modelo generativo de proposito general, sino un clasificador especializado construido mediante fine-tuning ligero: solo se entrenan 1.081.344 parametros sobre los modulos de atencion (q, k, v, o) del transformer de 0,5 mil millones de parametros. Resuelve un problema concreto de analisis de sentimiento granular (prediccion de rating en lugar de polaridad binaria) con un coste de computo muy reducido: un unico entrenamiento de 1000 pasos en una GPU Quadro P2200.

Es relevante ahora como ejemplo reproducible de adaptacion eficiente de modelos pequenos a tareas de clasificacion estructurada, y por su enfoque de evaluacion honesta con puertas precomprometidas (gates) y comparacion explicita contra el modelo base. No obstante, se trata de un experimento de pequena escala (2000 filas de entrenamiento) y no de un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=8, alpha=16) sobre q/k/v/o |
| Parametros totales | No disponible (modelo base Qwen2.5-0.5B, aproximadamente 0,5 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Parametros entrenables | 1.081.344 |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dataset de entrenamiento es en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Tamano del repositorio | 0,0 GB (adaptador de aproximadamente 4 MB mas ficheros de tokenizer) |
| Libreria | peft |
| Pipeline | text-classification |
| Modelo base | Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5. La intervencion LoRA utiliza rango 8, alpha 16 y dropout 0.05 sobre las proyecciones de query, key, value y output de la atencion. El entrenamiento emplea entropia cruzada de siguiente token con teacher forcing, tomando como objetivo el primer digito de la respuesta (de "1" a "5"), con 1000 pasos, batch de 2, optimizador AdamW con learning rate 2e-4, gradient clipping de 1.0 y gradient checkpointing.

Los datos provienen del split de entrenamiento de `setfit/yelp_review_full`, con 400 filas por clase de estrella (2000 en total), mezcladas con semilla 42. La evaluacion se realiza sobre el split de test (25 filas por clase, 125 en total). El entrenamiento se ejecuto en una unica GPU Quadro P2200 en fp16, con un pico de memoria de 2,50 GB y un tiempo de 1753 segundos. La perdida descendio de 6,08 a 0,15 a lo largo de los 1000 pasos. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre la tarea de clasificacion.

## Capacidades

- Clasificacion de sentimiento ordinal: asigna una puntuacion de 1 a 5 estrellas a una resena de restaurante, respondiendo con un unico digito.
- Prediccion de rating de grano fino: distingue cinco niveles, no solo polaridad positiva o negativa.
- Formato de salida controlado: genera un digito como primer token, lo que simplifica el parseo en pipelines.
- Integracion con el ecosistema transformers y PEFT: se carga como adaptador sobre el modelo base mediante `PeftModel.from_pretrained`.
- Capacidad multilingue: no disponible; el entrenamiento se realizo exclusivamente sobre resenas en ingles de Yelp.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles; el adaptador no esta entrenado para estas funciones.

## Casos de uso

- Analisis de resenas de restaurantes a escala: el adaptador permite etiquetar automaticamente resenas con una puntuacion de 1 a 5 estrellas, lo que facilita la agregacion de opiniones y la deteccion de tendencias de satisfaccion por local o producto.
- Monitorizacion de reputacion en plataformas de opinion: se puede integrar en un pipeline que procese resenas entrantes y asigne un rating estimado para priorizar alertas cuando la puntuacion predicha sea baja.
- Enriquecimiento de datasets de opinion: util para preetiquetar grandes volumenes de texto con una estimacion ordinal antes de una revision humana, reduciendo el coste de anotacion.
- Filtrado y moderacion de contenido: combinado con reglas de negocio, permite clasificar rapidamente resenas y derivar las de puntuacion extrema a revision manual.
- Experimentacion academica y docencia: sirve como ejemplo reproducible de fine-tuning LoRA sobre un modelo pequeno, con receta, logs y evaluacion publicados.
- Prototipado rapido de clasificadores de sentimiento ordinal: al requerir solo un adaptador de aproximadamente 4 MB y un modelo base de 0,5B, se puede desplegar en entornos con recursos limitados para validar una idea antes de invertir en un modelo mayor.
- Benchmark interno de adaptadores: util como referencia en la escalera MawbT para comparar el rendimiento de tareas ordinales frente a tareas de clasificacion discreta.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de `setfit/yelp_review_full` (25 filas por clase, 125 en total), no visto durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Precision en holdout | 0,632 (79/125) |
| Baseline de clase mayoritaria (5 clases uniformes) | 0,200 (el adaptador es 3,16 veces superior) |
| Modelo base sin adaptador | 0,000 (0/125), perplejidad 354,7 |
| Perplejidad del adaptador en holdout | 1,403 |
| Perdida a lo largo de 1000 pasos | 6,08 a 0,15 |
| Distribucion de predicciones | {1: 13, 2: 37, 3: 19, 4: 36, 5: 20} (las 5 clases presentes) |

Puertas precomprometidas: G1 (precision en holdout mayor o igual a 0,200) superada con 0,632; G2 (cobertura de las 5 clases sin colapso) superada con 5/5; G3 (modelo base claramente por debajo del adaptador) superada con 0,000 frente a 0,632.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,50 GB de pico en fp16 durante el entrenamiento; en inferencia el modelo base de 0,5B en fp16 ocupa del orden de 1 GB, mas el adaptador de aproximadamente 4 MB.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; el autor entreno en una Quadro P2200. Para despliegue en produccion se puede usar una T4, L4 o RTX 3060 en adelante.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 2060 o superior) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con PEFT (receta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento completo tardo 1753 segundos en una Quadro P2200, lo que sugiere una inferencia por peticion del orden de decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mawbt-qwen05b-yelp | Base 0,5B + LoRA 1,08M | No disponible | Rating ordinal 1-5 | 0,632 en holdout | No disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B (base) | 0,5B | No disponible | Generacion general | 0,000 en la tarea | No disponible en esta ficha | Hugging Face |
| Clasificadores SetFit sobre el mismo dataset | No disponible | No disponible | Rating ordinal | No disponible en esta ficha | No disponible | Hugging Face |
| Modelos de sentimiento BERT-base | Aproximadamente 110M | 512 tokens | Clasificacion de sentimiento | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Se trata de un experimento de pequena escala: 2000 filas de entrenamiento y 1000 pasos sobre un modelo base de 0,5B; no es un clasificador listo para produccion.
- El modelo se inclina hacia las clases intermedias (pico de predicciones en 2 y 4 estrellas); se espera mayor error cerca de los extremos reales de 1 y 5 estrellas.
- Las resenas del mundo real (idioma mixto, sarcasmo, textos muy largos) son mas ruidosas que el benchmark de Yelp y pueden degradar la precision.
- Entrenado exclusivamente con resenas en ingles; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion y de salida no numerica: aunque el entrenamiento fuerza un digito como primer token, no hay garantia de que la generacion se limite a un unico caracter valido.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base; conviene verificar la licencia de Qwen2.5-0.5B por separado.
- El adaptador no redistribuye los pesos del modelo base; es necesario descargar Qwen2.5-0.5B por separado.
- Sin datos de sesgos demograficos o culturales; no se ha realizado una evaluacion de equidad.
- Contexto maximo no documentado en la ficha; se hereda del modelo base y conviene verificarlo antes de procesar resenas largas.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mawbbot/mawbt-qwen05b-yelp
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset setfit/yelp_review_full: https://huggingface.co/datasets/setfit/yelp_review_full
- Libreria PEFT: https://github.com/huggingface/peft
- Repositorio MawbT (scripts y logs en `work/lora6/`): no disponible como enlace publico en la informacion proporcionada.
