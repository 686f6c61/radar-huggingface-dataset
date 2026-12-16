# duydotpy/visobert-vihsd-moderation

## Resumen

`duydotpy/visobert-vihsd-moderation` es un modelo de clasificacion de texto en vietnamita obtenido mediante ajuste fino (fine-tuning) del encoder `uitnlp/visobert` sobre el conjunto de datos `uitnlp/vihsd`, orientado a la moderacion de contenido y la deteccion de discurso de odio. Clasifica cada texto en tres etiquetas: `0 = CLEAN` (limpio), `1 = OFFENSIVE` (ofensivo) y `2 = HATE` (odio).

El modelo cuenta con 97.568.259 parametros (aproximadamente 97,6 M) y se distribuye en formato `safetensors` con un tamano de repositorio de 0,4 GB. Su arquitectura subyacente es XLM-RoBERTa, segun las etiquetas del Hub, lo que lo situa en la categoria de encoders multilingues de tipo transformer. El autor reporta una precision (accuracy) de 0,8885 y un Macro-F1 de 0,6833 en el conjunto de test.

Es relevante como ejemplo de un clasificador ligero y desplegable en hardware modesto para tareas de moderacion en vietnamita, un idioma con menos recursos que el ingles o el castellano. No obstante, la ficha publica es minima: no se detallan la licencia, los idiomas soportados ni el pipeline, y el repositorio no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, segun tags del Hub) |
| Parametros totales | 97.568.259 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset base es en vietnamita) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | uitnlp/visobert |
| Dataset de ajuste | uitnlp/vihsd |
| Etiquetas | 0 = CLEAN, 1 = OFFENSIVE, 2 = HATE |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `uitnlp/visobert`, un encoder basado en XLM-RoBERTa desarrollado por el grupo UIT NLP para vietnamita. Sobre esa base se realizo un ajuste fino supervisado de clasificacion de secuencias sobre el dataset `uitnlp/vihsd`, que contiene textos etiquetados en tres clases: limpio, ofensivo y odio.

Los hiperparametros reportados en la model card son: tasa de aprendizaje `lr=3e-05`, batch efectivo `8x2` (probablemente 8 por dispositivo con 2 pasos de acumulacion, aunque no se especifica), 3 epocas, `weight_decay=0.01` y `warmup=0.06`. No se indica si hubo tecnicas adicionales como RLHF, DPO, data augmentation o balanceo de clases. Tampoco se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica es limitada: se trata de un fine-tuning estandar de un encoder preentrenado. El dato mas relevante es la brecha entre accuracy (0,8885) y Macro-F1 (0,6833), que sugiere un desequilibrio de clases apreciable en el dataset, con la clase mayoritaria dominando el rendimiento global.

## Capacidades

- Clasificacion de texto en tres categorias: `CLEAN`, `OFFENSIVE` y `HATE`.
- Deteccion de contenido ofensivo y discurso de odio en vietnamita (segun el dataset base).
- Inferencia ligera: al ser un encoder de ~97,6 M de parametros, puede ejecutarse en CPU y en GPUs de consumo.
- No soporta generacion de texto, razonamiento multi-paso ni tool calling: es un modelo discriminativo de clasificacion.
- No se ha documentado soporte multilingue explicito, aunque el modelo base XLM-RoBERTa es multilingue por construccion; el ajuste fino se realizo sobre datos en vietnamita.
- No se documentan capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales en vietnamita: el modelo clasifica cada mensaje en limpio, ofensivo u odio, permitiendo filtrar o marcar contenido automaticamente antes de su publicacion.
- Pre-moderacion en plataformas de comercio electronico o reseñas: se usa para detectar reseñas con lenguaje ofensivo y derivarlas a revision humana, reduciendo la carga de moderadores.
- Filtrado de datasets para entrenamiento de modelos: se aplica como clasificador previo para eliminar contenido toxico de corpus en vietnamita antes de usarlos en entrenamiento.
- Sistemas de alerta temprana en comunidades online: integrado en un pipeline que monitoriza mensajes y escala los casos `HATE` a equipos de confianza y seguridad.
- Clasificacion en lotes offline: al ser un encoder pequeno, puede procesar grandes volumenes de texto en CPU para auditorias de contenido historico.
- Componente de un ensamblado de moderacion: combinado con reglas lexicas o un segundo clasificador para reducir falsos positivos en la clase `OFFENSIVE`, donde el Macro-F1 reportado (0,6833) indica margen de mejora.
- Investigacion en NLP vietnamita: como linea base reproducible para comparar tecnicas de deteccion de discurso de odio sobre `uitnlp/vihsd`.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test Accuracy | 0,8885 |
| Test Macro-F1 | 0,6833 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se proporcionan metricas por clase (precision, recall o F1 de `CLEAN`, `OFFENSIVE` y `HATE`), lo que impide evaluar el rendimiento en la clase minoritaria.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,4 GB para los pesos (97,6 M de parametros), mas memoria para activaciones segun la longitud de secuencia; en la practica, menos de 1-2 GB en la mayoria de configuraciones.
- VRAM estimada en FP16/BF16: alrededor de 0,2 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Funciona en RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo sin problemas, y en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime` tras exportacion a ONNX, y servidores de inferencia como TorchServe o BentoML. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duydotpy/visobert-vihsd-moderation | 97,6 M | no disponible | Clasificacion de odio (vietnamita) | no disponible | Hugging Face |
| uitnlp/visobert (base) | no disponible | no disponible | Encoder multilingue/vietnamita | no disponible | Hugging Face |
| Modelos XLM-RoBERTa base | ~278 M | 512 tokens (tipico) | Clasificacion/generacion de representaciones | MIT (segun el modelo original) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad. No se han identificado otros clasificadores especificos de moderacion en vietnamita en la informacion disponible.

## Limitaciones y advertencias

- La licencia no esta especificada: no se puede asumir uso comercial libre sin consultar al autor.
- El Macro-F1 de 0,6833 es notablemente inferior al accuracy de 0,8885, lo que indica un posible sesgo hacia la clase mayoritaria y un rendimiento debil en `OFFENSIVE` o `HATE`.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a sarcasmo, jerga o variantes dialectales del vietnamita.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de falsos positivos y falsos negativos en la clasificacion.
- La longitud de contexto no esta documentada; se desconoce el maximo de tokens soportado en inferencia.
- El modelo no registra descargas ni "likes" en el Hub, lo que sugiere que no ha sido validado por la comunidad.
- No se especifica el pipeline en el Hub, por lo que la integracion con `transformers` requiere configurar manualmente la cabeza de clasificacion.
- El ajuste fino se limita a 3 epocas con un dataset no descrito en detalle; no hay garantia de generalizacion fuera del dominio de `uitnlp/vihsd`.

## Enlaces

- Hugging Face: https://huggingface.co/duydotpy/visobert-vihsd-moderation
- Modelo base: https://huggingface.co/uitnlp/visobert
- Dataset: https://huggingface.co/datasets/uitnlp/vihsd
