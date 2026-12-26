# Chargezen/Chargezen-SlopMeter-10M-ONNX

## Resumen

Chargezen-SlopMeter-10M-ONNX es un clasificador de texto en ingles disenado para detectar "slop" (prosa inflada, relleno estructural y patrones tipicos de reescritura automatica) en borradores editoriales, con un coste computacional minimo y sin salida de datos a terceros. Lo desarrolla Chargezen y se distribuye en formato ONNX con cuantizacion dinamica INT8, lo que permite ejecutarlo en navegador via WASM o en un paso de CI sin llamar a APIs de modelos generativos.

El modelo combina un encoder de convolucion dilatada y atencion de 9.911.461 parametros activos (`d_model = 384`, tokenizer por hash FNV-1a de 4.096 entradas) con un vector determinista de 8 caracteristicas estilisticas calculadas externamente ("Computed-Facts Hook"). Devuelve logits de 4 clases, una puntuacion de riesgo y una saliencia por token para explicar que fragmentos disparan la deteccion.

Su relevancia practica esta en el despliegue: el artefacto INT8 ocupa 18,01 MB y reporta una latencia mediana de 8,086 ms en un hilo de CPU sobre Apple M5 Pro, con un techo de falsos positivos calibrado por conformal prediction. Esto lo hace apto para edicion en tiempo real en CMS, extensiones de navegador y validaciones de pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con 3 ramas paralelas de Conv1D dilatada (dilation 1, 2, 4) y 5 capas de self-attention Pre-Norm, mas vector de 8 caracteristicas deterministas |
| Parametros totales | 9.911.461 parametros activos (modelo encoder); tamano del artefacto INT8: 18,01 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud fija de entrada en el ejemplo de tokenizacion) |
| Tipos de cuantizacion | Dynamic INT8 ONNX (y checkpoint FP32 ONNX de referencia, 44,05 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/encoder_int8.onnx`), tokenizer en JSON, `config.json` |
| Tarea | Clasificacion de texto (4 clases) + puntuacion de riesgo + saliencia por token |
| Dimensionalidad | `d_model = 384` |
| Tokenizer | Hash FNV-1a con 4.096 entradas, entrenado solo en el split `train` de PlainShapeBench-2027 |
| Calibracion | Split-conformal sobre `validation` negativos, `q_hat = 0.1618`, `alpha = 0.02` |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo, identificado internamente como `ChargezenDomainEncoder11M`, es un encoder de texto que procesa secuencias mediante tres ramas paralelas de convolucion 1D con dilataciones 1, 2 y 4, combinadas con cinco capas de self-attention con normalizacion previa (Pre-Norm). La dimension oculta es 384 y el vector de salida se fusiona con un vector de 8 floats calculados de forma determinista a partir del texto (densidad de rayas y guiones, variabilidad de longitud de frase, metadatos de estilo y estructura), antes de aplicar un pooling atencional y clasificacion.

El tokenizador no es subword: utiliza un vocabulario de 4.096 entradas con hash FNV-1a para palabras fuera de vocabulario y tokens especiales `<CLS>` y `<SEP>`, entrenado exclusivamente con el split de entrenamiento de `Chargezen/PlainShapeBench-2027`. Esto reduce el coste de inferencia y el tamano del modelo a cambio de perder granularidad subword, lo que limita la capacidad de modelar morfologia fina.

La calibracion se realiza con split-conformal sobre los negativos del conjunto de validacion (no de entrenamiento ni de test), fijando `q_hat = 0.1618` con `alpha = 0.02`. En el split de test disjunto por grupos reporta un FPR empirico del 0,91% y un TPR del 100%. El modelo no realiza generacion: es un clasificador de puntuacion con salida de saliencia por token (`token_saliency`) para auditar las decisiones.

## Capacidades

- Clasificacion de texto en 4 clases de calidad/estilo de prosa, orientadas a detectar relleno estructural y patrones de texto generado.
- Puntuacion continua de riesgo ("slop risk") calibrada con control de falsos positivos por conformal prediction.
- Saliencia por token para localizar los fragmentos que determinan la clasificacion.
- Integracion de 8 caracteristicas estilisticas deterministas (densidad de puntuacion, variabilidad de longitud de frase, etc.) ademas del encoder contextual.
- Ejecucion en ONNX Runtime (CPU y WASM), sin dependencias de GPU ni de red.
- Coincidencia del 100% de predicciones top-1 entre el checkpoint FP32 y el INT8 en el split de test reportado.
- No soporta tool calling, generacion, agentes, vision ni audio: es un modelo de clasificacion puro.

## Casos de uso

- Edicion en CMS con deteccion en tiempo real: el modelo cabe en un fichero ONNX de 18,01 MB y ejecuta en 8,086 ms p50 en un hilo de CPU, por lo que puede engancharse al evento `input` del editor para resaltar párrafos con relleno antes de publicar, sin enviar el borrador a servicios externos.
- Extension de navegador con WASM: la demo de Chargezen ejecuta el modelo localmente en la pestana del navegador, de modo que el texto nunca sale del equipo; util para redaccion en dominios con requisitos de confidencialidad.
- Control de calidad en CI/CD de contenidos: un paso de pipeline que descarga `onnx/encoder_int8.onnx` y evalua cada borrador de la rama de pull request con un umbral calibrado (`q_hat = 0.1618`, `alpha = 0.02`) bloquea articulos con prosa inflada antes de mergear.
- Filtrado de salidas de modelos en produccion: clasificar textos generados por un LLM antes de enviarlos a un editor humano, usando la saliencia por token para destacar las frases concretas que concentran el riesgo.
- Enrutado selectivo a reescritura: si la puntuacion supera el umbral, derivar el borrador a `Chargezen/Chargezen-PlainShape-4B-GGUF` para una reescritura que preserve cifras y hechos, evitando aplicar un modelo generativo a todo el corpus.
- Investigacion sobre calidad de prosa y conformal prediction: el repositorio y el dataset `PlainShapeBench-2027` permiten reproducir la calibracion sobre validacion negativa y comparar con un baseline TF-IDF + regresion logistica.
- Monitorizacion de regresiones estilisticas: publisher que comparan la distribucion de puntuaciones de riesgo de un lote de articulos frente a una referencia historica para detectar cambios en el proceso editorial o en los modelos de generacion empleados.

## Benchmarks y rendimiento

Resultados reportados por el autor en el split `test` disjunto por grupos de `Chargezen/PlainShapeBench-2027` (`n = 295`):

| Metrica | TF-IDF (1-2g) + L2 LogReg | SlopMeter-10M (FP32 ONNX) | SlopMeter-10M (Dynamic INT8 ONNX) |
|---|---:|---:|---:|
| Exactitud 4 clases | 93,56% | 98,98% | 98,98% |
| Macro-F1 | 0,9391 | 0,9887 | 0,9887 |
| Balanced accuracy | 92,43% | 98,80% | 98,80% |
| AUROC / AUPRC binario | 0,9760 / 0,9881 | no disponible | 1,0000 / 1,0000 |
| ECE (10 bins) / Brier | 0,0642 / 0,1173 | no disponible | 0,0112 / 0,0184 |
| Conformal `q_hat` (`alpha = 0.02`) | no disponible | no disponible | 0,1618 (test FPR 0,91%, TPR 100,00%) |
| Tamano del artefacto | no disponible | 44,05 MB | 18,01 MB |
| Latencia CPU 1 hilo (Apple M5 Pro) | no disponible | no disponible | p50 8,086 ms / p95 9,086 ms |

El autor reporta frente al baseline una mejora pareada de +5,42 puntos en exactitud, con IC bootstrap al 95% de [+3,05%, +8,14%] y prueba exacta de McNemar bilateral con p = 3,052e-05.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia ONNX en CPU con INT8 no requiere GPU.
- GPU recomendadas: no especificadas; el modelo esta orientado a CPU (CPUExecutionProvider en ONNX Runtime).
- GPU de consumo: irrelevante para su proposito; en CPU de portatil, el autor reporta 8,086 ms p50 y 9,086 ms p95 por inferencia en un hilo sobre Apple M5 Pro.
- Despliegue: ONNX Runtime en Python, runtime WASM para navegador, e integracion en cualquier pipeline con acceso al fichero ONNX (CI, CMS, backend). No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador ONNX.
- Latencia de referencia: 8,086 ms p50 / 9,086 ms p95 (1 hilo, CPU Apple M5 Pro, checkpoint INT8).
- Almacenamiento: 18,01 MB para el ONNX INT8; 44,05 MB para el FP32; repo total 0,1 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Entrada de caracteristicas | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Chargezen-SlopMeter-10M-ONNX | Clasificador de prosa en ONNX | 9,91 M | 128 tokens | 8-caracteristicas deterministas | Apache 2.0 | Hugging Face, ONNX / WASM |
| TF-IDF (1-2g) + L2 LogReg | Baseline clasico | no disponible | bolsa de palabras | no | no disponible | Reproducible localmente |
| Chargezen-PlainShape-4B-GGUF | Modelo generativo de reescritura | 4 B (no confirmado) | no disponible | no | no disponible | Hugging Face, GGUF |

No se dispone de datos publicados que permitan comparar `SlopMeter-10M` con otros clasificadores de calidad de prosa o detectores de texto generado de terceros.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); el pipeline de tokenizacion por hash y el vocabulario estan entrenados sobre texto en ingles.
- Longitud de secuencia fija de 128 tokens: los documentos largos deben trocearse y agregarse, y la estrategia de agregacion no esta documentada.
- Riesgo de falsos positivos en generos legitimos que usan rayas, transiciones formales o ritmo homogeneo (ensayos literarios, dialogos, citas historicas); el autor lo admite y mitiga con la calibracion conformal (`0,91%` de FPR empirico en test) y la saliencia por token.
- El umbral de risk y el `q_hat = 0,1618` dependen del dataset de calibracion (`PlainShapeBench-2027`); en dominios distintos el control de falsos positivos puede degradarse y deberia recalibrarse.
- Las metricas provienen de un conjunto de test de 295 filas de un dataset propio del autor; son resultados de un unico split y no han sido replicados por terceros.
- Es un clasificador, no un generador: no reescribe, no verifica hechos y no distingue contenido incorrecto de contenido correcto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no publica condiciones adicionales de responsabilidad ni garantia de exactitud.
- No hay resultados publicados sobre sesgos, robustez a texto adversarial o distribucion por genero editorial; tratar como modelo experimental.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion practica por la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chargezen/Chargezen-SlopMeter-10M-ONNX
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PlainShapeBench-2027
- Demo WASM: https://huggingface.co/spaces/Chargezen/SlopMeter-and-PlainShape-Writer
- Modelo de reescritura relacionado: https://huggingface.co/Chargezen/Chargezen-PlainShape-4B-GGUF
- Guia tecnica: https://chargezen.com/blog/slopmeter-plainshape-strip-ai-slop-macbook-mlx
- Smartytap / Bellwether Studio: https://chargezen.com/smartytap
