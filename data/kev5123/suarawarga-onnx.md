# kev5123/suarawarga-onnx

## Resumen

SuaraWarga ONNX es un clasificador multi-etiqueta de texto en indonesio, derivado del modelo base IndoBERT (`indobenchmark/indobert-base-p1`), que clasifica comentarios de ciudadanos en publicaciones de noticias segun los nueve pilares de servicios publicos. Lo desarrolla Kevin Aditya Pratama (equipo Butuh Magang) y se publica bajo licencia MIT como proyecto de portfolio, no como sistema oficial de ninguna institucion.

El modelo se distribuye en formato ONNX cuantizado a int8, con un peso de repositorio de 0,1 GB, pensado para ejecutarse directamente en el navegador dentro de la web SuaraWarga. Acepta una entrada de tipo `[CLS] caption [SEP] comentario [SEP]` con un maximo de 256 tokens y devuelve logits para 9 etiquetas (aplicando sigmoid) mas un embedding de la media de estados ocultos para agrupamiento.

Su relevancia es practica: demuestra un pipeline completo de clasificacion multi-etiqueta en indonesio, con normalizacion de texto, umbrales calibrados y despliegue en cliente mediante ONNX, lo que permite filtrar y agrupar quejas ciudadanas sin envio de datos a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (IndoBERT base, `indobenchmark/indobert-base-p1`) |
| Parametros totales | No disponible en la informacion proporcionada (arquitectura base tipo BERT base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens maximo en la entrada del modelo |
| Tipos de cuantizacion | ONNX int8 |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`), junto con `tokenizer.json`, `thresholds.json` y `vocab.json` |

## Arquitectura y entrenamiento

El modelo se construye sobre IndoBERT (`indobenchmark/indobert-base-p1`), un transformer encoder tipo BERT entrenado en indonesio, refinado mediante TAPT (Task-Adaptive Pre-Training) segun indica el titulo de la model card. La tarea se formula como clasificacion multi-etiqueta sobre 9 categorias correspondientes a pilares de servicios publicos, con funcion de activacion sigmoid sobre los logits y umbrales por etiqueta almacenados en `thresholds.json`.

El entrenamiento empleo datos de la competicion ACTION 2026 Data Mining bajo permiso del comite organizador; los comentarios del conjunto de datos no son publicos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Como paso de despliegue, el modelo se convierte a ONNX y se cuantiza a int8: segun el autor, esta version conserva el 99,89 % de decisiones de etiqueta identicas frente al modelo original en 700 comentarios de prueba. El flujo requiere una normalizacion previa del texto con un normalizador publicado en el repositorio de GitHub, que usa `vocab.json` como recuento de palabras de referencia.

## Capacidades

- Clasificacion multi-etiqueta de comentarios en indonesio en 9 pilares de servicios publicos, mediante sigmoid sobre los logits.
- Generacion de embeddings (media de estados ocultos) para agrupar o clusterizar comentarios.
- Procesamiento de pares (caption de la publicacion + comentario) en una sola entrada de hasta 256 tokens.
- Inferencia en navegador mediante ONNX Runtime Web, sin necesidad de backend.
- Aplicacion de umbrales por etiqueta definidos externamente en `thresholds.json`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Filtrado de quejas ciudadanas en portales de noticias: el modelo recibe el titulo o caption de la noticia y el comentario, y devuelve las etiquetas de servicio publico afectadas, permitiendo enrutar el comentario al area correspondiente.
- Despliegue en el cliente sin servidor: al estar en ONNX int8 y con 0,1 GB de repositorio, puede ejecutarse en el navegador del usuario final, lo que reduce costes de infraestructura y evita enviar comentarios a un backend.
- Agrupacion tematica de comentarios: los embeddings de la media de estados ocultos permiten clusterizar comentarios similares para detectar problemas recurrentes por zona o servicio.
- Paneles de analisis para redacciones: clasificacion automatica de la conversacion en cada noticia para medir que pilares de servicio concentran la indignacion ciudadana.
- Prototipos de escucha social en indonesio: integracion en pipelines de monitorizacion de medios para etiquetar volumenes de comentarios y priorizar revision humana.
- Investigacion academica y educativa: base reproducible (ONNX + tokenizer + umbrales) para estudiar clasificacion multi-etiqueta y cuantizacion int8 en un idioma de recursos medios como el indonesio.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo original en PyTorch y a la equivalencia de la version int8:

| Metrica | Valor |
|---|---|
| Macro F1 (validacion cruzada por publicacion, modelo PyTorch) | 0,9117 por comentario |
| Macro F1 (modo publicacion, modelo PyTorch) | 0,9146 |
| Equivalencia de etiquetas int8 vs PyTorch | 99,89 % en 700 comentarios de prueba |
| Macro F1 de la version int8 | No calculado por el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB y el modelo es IndoBERT base en int8, por lo que la huella de memoria es reducida y cabe en CPU y en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; por tamano, funciona en CPU y en GPUs consumer (RTX 3060, RTX 4090, etc.) sin requisitos especiales.
- Cabe en GPU de consumo: si; el autor lo orienta ademas a ejecucion en navegador con ONNX Runtime Web, lo que implica que corre en CPU cliente.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web en navegador); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de modelos comparables en la informacion disponible. Como referencia estructural, el modelo se apoya en `indobenchmark/indobert-base-p1`, del que hereda arquitectura y tokenizador, pero no hay cifras de benchmarks que permitan compararlo con alternativas como IndoBERT fine-tuned o clasificadores multilingues (XLM-R, mBERT) en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| SuaraWarga ONNX | No disponible | 256 tokens | MIT | Hugging Face (ONNX int8) | Macro F1 0,9117 (CV, version PyTorch) |
| indobenchmark/indobert-base-p1 | No disponible en la informacion | No disponible | No disponible | Hugging Face | No disponible (es el modelo base) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las etiquetas describen topico, no sentimiento ni veracidad del contenido; no debe interpretarse la salida como validacion de la queja.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea fuera de la distribucion de los datos de entrenamiento (competicion ACTION 2026).
- La entrada esta limitada a 256 tokens; comentarios mas largos deben truncarse y pueden perder informacion relevante.
- Solo cubre indonesio; no hay soporte multilingue documentado.
- Requiere normalizacion previa del texto con el normalizador del repositorio de GitHub; omitirla puede degradar las predicciones.
- La version int8 no tiene Macro F1 calculado de forma independiente: la unica evidencia es la coincidencia del 99,89 % de etiquetas en 700 comentarios.
- Licencia MIT: permite uso comercial, pero el modelo es un proyecto de portfolio y no un sistema oficial de ninguna institucion; los datos de entrenamiento no son publicos y se usaron con permiso del comite, lo que limita la reproducibilidad del entrenamiento.
- Los umbrales de decision estan en `thresholds.json` y son especificos del dominio; reutilizarlo en otro contexto exigira recalibrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/kev5123/suarawarga-onnx
- Repositorio del proyecto: https://github.com/kevinaditya5521-bit/suarawarga
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
