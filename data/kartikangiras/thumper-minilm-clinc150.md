# kartikangiras/thumper-minilm-clinc150

## Resumen

Thumper-minilm-clinc150 es un clasificador de intenciones en ingles desarrollado por kartikangiras, obtenido mediante fine-tuning de sentence-transformers/all-MiniLM-L6-v2 sobre el conjunto de datos CLINC150. El modelo predice una de 150 intenciones posibles mas una etiqueta adicional `oos` (out-of-scope) para peticiones que no encajan en ninguna de las anteriores, devolviendo 151 probabilidades por entrada con temperature scaling ya aplicado.

Forma parte de Thumper, un servicio que decide, para cada peticion, si responde con la prediccion del clasificador o si delega en un LLM. Se distribuye en formato ONNX en dos variantes: una en precision completa (90,7 MB) y otra cuantizada a 8 bits (23,1 MB). El modelo base MiniLM es un transformer encoder compacto con pooling de media y una capa lineal de clasificacion como cabeza.

Su relevancia practica reside en su papel como enrutador de bajo coste: con 96,4% de acierto en intenciones conocidas y un modelo de solo decenas de megas, permite evitar llamadas a un LLM en una fraccion importante del trafico, siempre que se gestione adecuadamente la calibracion de la confianza en peticiones fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM) con mean pooling y capa lineal de clasificacion |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 48 tokens (truncado; 46 word pieces utiles) |
| Tipos de cuantizacion | FP32 (model.onnx) y INT8 dinamica (model_quantized.onnx) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, model_quantized.onnx), tokenizer.json, meta.json |
| Pipeline | text-classification |
| Etiquetas de salida | 151 (150 intenciones CLINC150 + `oos`) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L6-v2, un transformer encoder pequeno orientado a embeddings de frases. Sobre el encoder se aplica mean pooling y se anade una capa lineal que proyecta a las 151 clases. El fine-tuning se realizo durante 4 epocas sobre el split de entrenamiento de CLINC150 (15.100 peticiones) con AdamW, learning rate de 5e-5 para el encoder y 1e-3 para la cabeza, batch size 32, schedule lineal con 10% de warm-up y truncado a 48 tokens. Posteriormente se ajusto la temperatura de calibracion sobre el split de validacion (3.100 peticiones). El entrenamiento se ejecuto en una unica GPU NVIDIA L4.

Un detalle tecnico relevante es la calibracion: las probabilidades del modelo estan razonablemente calibradas en intenciones conocidas (confianza media del 96,1% frente a un acierto real del 96,4%), pero sobreconfian en peticiones out-of-scope (confianza media del 55,6% con solo un 33,1% de acierto). Esta asimetria es precisamente el problema que Thumper aborda aprendiendo umbrales de confianza a partir de respuestas verificadas.

## Capacidades

- Clasificacion de intenciones en ingles entre 150 categorias de CLINC150.
- Deteccion de peticiones fuera de dominio mediante la etiqueta `oos`, aunque con recall limitado.
- Salida de probabilidades calibradas por clase (temperature scaling aplicado).
- Inferencia en ONNX Runtime (Python y Web) y con la libreria `tokenizers`.
- Variante cuantizada a 8 bits con degradacion minima (98,0% de coincidencia con el modelo completo en 5.500 peticiones).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutamiento de peticiones en asistentes conversacionales: el clasificador decide si una consulta pertenece a una intencion conocida y, si la confianza supera un umbral calibrado, se responde con una accion predefinida sin invocar al LLM, reduciendo coste y latencia.
- Filtrado previo en pipelines de atencion al cliente: clasificacion rapida de tickets o mensajes en categorias como `translate`, `weather` o `book_flight` para dirigirlos al flujo adecuado.
- Deteccion de intenciones en sistemas de voice assistants: con 48 tokens de entrada y modelo de 23 MB cuantizado, es viable ejecutarlo en navegador o en dispositivos con recursos limitados.
- Pre-clasificacion en sistemas RAG o agentes: usar la salida del clasificador como primera etapa para decidir si la consulta requiere recuperacion, llamada a herramienta o respuesta directa.
- Modulo de bajo coste en arquitecturas de routing LLM: combinar la probabilidad del clasificador con un modelo de calibracion (como hace Thumper) para decidir cuando delegar en un LLM mayor.
- Clasificacion de intenciones en entornos con restricciones de latencia: al ser un encoder pequeno en ONNX, la inferencia es del orden de milisegundos en CPU, adecuada para preprocesado en linea.
- Analisis de logs y etiquetado de conversaciones historicas: clasificar grandes volumenes de texto en las 150 intenciones de CLINC150 para construir datasets o metricas de producto.

## Benchmarks y rendimiento

Resultados publicados en el test set de CLINC150 (4.500 peticiones con intencion conocida y 1.000 fuera de dominio):

| Metrica | model.onnx | model_quantized.onnx |
|---|---:|---:|
| Acierto en intenciones conocidas | 96,4% | 96,2% |
| Acierto en peticiones out-of-scope | 33,1% | 33,8% |
| Confianza media en intenciones conocidas | 96,1% | No disponible |
| Confianza media en out-of-scope | 55,6% | No disponible |
| Coincidencia con modelo completo | — | 98,0% (5.500 peticiones) |
| Diferencia media en probabilidad top | — | 0,012 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier configuracion; el modelo completo ocupa 90,7 MB en disco y el cuantizado 23,1 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU sin problema. Cualquier GPU consumer (RTX 3060 o superior) es sobrada.
- Cabe en cualquier GPU consumer y en dispositivos edge, asi como en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python y Web), libreria `tokenizers` para el preprocesado, y el propio paquete `thumper.classifier.Classifier` del repositorio.
- Latencia y throughput: no se han publicado mediciones detalladas; por el tamano del modelo y el limite de 48 tokens, la inferencia es de baja latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto CLINC150 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thumper-minilm-clinc150 | No disponible (base MiniLM) | 48 tokens | 96,4% (conocidas) / 33,1% (oos) | Apache-2.0 | Hugging Face (ONNX) |
| sentence-transformers/all-MiniLM-L6-v2 | No disponible | 256 tokens | No aplica (embeddings, no clasificador) | Apache-2.0 | Hugging Face |
| Clasificadores BERT-base fine-tuned en CLINC150 | ~110M | 512 tokens | No disponible en la informacion proporcionada | Variable | Hugging Face (multiples) |
| DistilBERT fine-tuned en CLINC150 | ~66M | 512 tokens | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparativa directa con otros clasificadores CLINC150 no esta documentada en la informacion disponible; el modelo destaca por su empaquetado ONNX listo para produccion y por la variante cuantizada a 8 bits.

## Limitaciones y advertencias

- CLINC150 es un dataset en ingles, de intencion unica y con etiquetado limpio; las peticiones reales son mas ruidosas y pueden contener multiples intenciones.
- La deteccion out-of-scope es debil: solo acierta el 33,1% de las peticiones fuera de dominio, por lo que la probabilidad no debe interpretarse como garantia de pertenencia a las 150 intenciones.
- El modelo sobreconfia en peticiones out-of-scope (confianza media del 55,6% frente a un acierto real del 33,1%); es imprescindible aplicar umbrales calibrados antes de usarlo como filtro.
- Las peticiones de mas de 46 word pieces se truncan, lo que puede eliminar informacion relevante en consultas largas.
- Solo soporta ingles; no hay capacidades multilingues.
- No es un modelo generativo: no puede responder al usuario, solo clasificar.
- Aunque la licencia Apache-2.0 permite uso comercial, el dataset CLINC150 se distribuye bajo CC BY 3.0, lo que exige atribucion.
- No se han publicado mediciones de latencia, throughput ni evaluaciones fuera del test set de CLINC150.

## Enlaces

- Hugging Face: https://huggingface.co/kartikangiras/thumper-minilm-clinc150
- Repositorio Thumper: https://github.com/kartikangiras/thumper
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kartikangiras/thumper
- Dataset CLINC150: https://github.com/clinc/oos-eval
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Paper CLINC150: Larson et al., *An Evaluation Dataset for Intent Classification and Out-of-Scope Prediction*, EMNLP 2019
