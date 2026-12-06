# japan-opendata/ja-phish-guard-v1

## Resumen

ja-phish-guard-v1 es un clasificador de texto en japones especializado en la deteccion de phishing, fraude y spam, desarrollado por Japan Open Data Lab (organizacion japan-opendata). El modelo toma el cuerpo de un mensaje o correo y lo clasifica en cinco categorias (phishing, fraud, spam, benign_hard y benign), devolviendo ademas un risk score calculado como la suma de probabilidades de las tres clases de ataque. Esta construido sobre el modelo base tohoku-nlp/bert-base-japanese-v3, un transformer tipo BERT adaptado al japones, con 111 millones de parametros.

El modelo se posiciona explicitamente como un scorer auxiliar de riesgo, no como sustituto de mecanismos como DMARC, inspeccion de URL o autenticacion de remitente. Su interes actual reside en que cubre un nicho poco poblado: la deteccion de fraude textual en japones con licencia permisiva (Apache 2.0) y artefactos ONNX listos para despliegue en CPU. El contexto maximo de entrada es de 512 tokens, adecuado para el cuerpo tipico de un correo o SMS.

La limitacion fundamental es que tanto el entrenamiento como la evaluacion se han realizado con datos sinteticos, por lo que las metricas perfectas reportadas por el autor deben interpretarse como un limite superior teorico y no como rendimiento esperado en produccion sobre correos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: tohoku-nlp/bert-base-japanese-v3) |
| Parametros totales | 111.211.013 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_length de tokenizacion indicado en la model card) |
| Tipos de cuantizacion | No disponible (se distribuye fp32 en safetensors y ONNX fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, fp32) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer clasico de la familia BERT, inicializado desde tohoku-nlp/bert-base-japanese-v3 y con una cabeza de clasificacion de secuencias de cinco clases. Con 111 millones de parametros y contexto de 512 tokens, es un modelo ligero orientado a inferencia de baja latencia, no a generacion. Se distribuye en safetensors para uso con transformers y en ONNX fp32 para ejecucion con onnxruntime.

El entrenamiento se realizo integramente con texto japones sintetico generado por familias de tecnicas de ataque; el autor indica que no se emplearon correos reales ni informacion personal, y que las marcas reales se sustituyeron por marcas ficticias y nombres de rol. Para las clases benignas se uso parcialmente HuggingFaceFW/fineweb-2 en japones (licencia ODC-By 1.0). El diseno experimental reserva familias de tecnicas no vistas durante el entrenamiento para el conjunto de desarrollo y el conjunto sellado de test, con el objetivo de medir generalizacion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa (no aplicables a un clasificador).

## Capacidades

- Clasificacion de texto en cinco clases: phishing, fraud, spam, benign_hard y benign.
- Calculo de un risk score continuo como suma de las probabilidades de las tres clases de ataque, con umbral recomendado de 0,5.
- Deteccion sobre cuerpo de mensaje en japones (correo electronico, SMS, mensajeria).
- Inferencia en CPU con latencia medida de 27,6 ms por elemento en un Core i7-11700F usando ONNX.
- Despliegue via transformers (AutoModelForSequenceClassification) y via onnxruntime.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking: es exclusivamente un clasificador discriminativo.
- Capacidad multilingue limitada al japones; no se reporta soporte de otros idiomas.

## Casos de uso

- Filtrado previo en pasarelas de correo: integrar el modelo como etapa de scoring textual antes de las reglas heuristicas, usando el risk score con umbral 0,5 para marcar mensajes sospechosos y derivarlos a cuarentena o revision humana.
- Moderacion de SMS y mensajeria corporativa: clasificar mensajes entrantes en japones en busca de tecnicas de smishing (por ejemplo, solicitudes de codigo de verificacion) y activar avisos al usuario.
- Enriquecimiento de alertas en SOC: adjuntar el risk score a cada alerta de correo para priorizar la cola de analisis, combinando la senal textual con DMARC, reputacion de IP y analisis de URL.
- Formacion y simulacros de phishing internos: puntuar automaticamente el texto de campanas de concienciacion para verificar que el contenido sintetico genera senales de riesgo detectables antes de enviarlo a los empleados.
- Clasificacion por lotes de corpus historicos: procesar buzones archivados en japon con ONNX en CPU para etiquetar conversaciones y construir informes de exposicion a fraude sin necesidad de GPU.
- Prototipado rapido de productos antiphishing: al ser Apache 2.0 y con pesos ONNX, permite integrar un baseline funcional en una aplicacion japonesa en horas, con coste de infraestructura minimo.
- Investigacion sobre deteccion de fraude textual: servir como punto de partida o baseline para comparar con modelos entrenados con datos reales, dado que el pipeline de datos sinteticos esta descrito.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto sellado de 2.990 elementos sinteticos no usados en entrenamiento ni en seleccion de umbral:

| Metrica | Valor reportado |
|---|---|
| Tasa de deteccion (3 clases de ataque) | 1,0 (1.640/1.640) |
| Tasa de falsos positivos con umbral 0,5 | 0,0 |
| Tasa de falsos positivos con umbral bajo fijado en dev (restriccion FPR 1%) | 0,0022 |
| Precision por clase (5 clases) | 1,0 en todas |
| Deteccion en familias no vistas (SMS con codigo de verificacion, fraude de alquiler) | 1,0 |
| AUC del risk score | 1,0 |
| Precision de la clase fraud en dev | 0,7483 |
| Latencia (ONNX, CPU, Core i7-11700F) | 27,6 ms/elemento de media |

No se han publicado resultados sobre correos reales ni comparaciones con otros modelos en la informacion disponible. Las cifras anteriores corresponden a datos sinteticos y no deben extrapolarse a produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (111 millones de parametros); menos de 0,3 GB si se cuantiza a int8, aunque el autor no distribuye variantes cuantizadas.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) y tambien en CPU.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes con transformers; para volumenes moderados, CPU es suficiente.
- Despliegue: transformers con PyTorch, onnxruntime (via onnx/model.onnx), y potencialmente servidores de inferencia compatibles con modelos de clasificacion (por ejemplo, Text Embeddings Inference no aplica; vLLM y llama.cpp no son adecuados para un clasificador BERT). Ollama no soporta este formato de forma nativa.
- Latencia medida: 27,6 ms/elemento en CPU (Core i7-11700F) con ONNX. El throughput en GPU no se documenta.
- Memoria en disco: repositorio de 0,9 GB (incluye safetensors y ONNX fp32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| ja-phish-guard-v1 | 111 M | 512 tokens | Clasificacion phishing/fraude/spam en japones | Apache 2.0 | Entrenado con datos sinteticos; ONNX disponible |
| tohoku-nlp/bert-base-japanese-v3 | ~111 M | 512 tokens | Modelo base japones (MLM) | Apache 2.0 | No es un clasificador de phishing; requiere fine-tuning |
| Clasificadores antispam genericos (por ejemplo, variantes de BERT multilingue ajustadas) | 100-300 M | 512 tokens | Clasificacion de spam | Variable | No disponibles en la informacion proporcionada con metricas comparables en japones |

No se dispone de datos publicados que permitan una comparacion cuantitativa con alternativas especificas de deteccion de phishing en japones; los modelos comparables citados no aportan metricas sobre la misma tarea.

## Limitaciones y advertencias

- Datos de entrenamiento y test completamente sinteticos: las metricas perfectas del conjunto sellado no son extrapolables a correos reales; el propio autor advierte que el rendimiento caera en produccion.
- Las familias "no vistas" del test se generaron con el mismo mecanismo de sintesis, por lo que no representan tecnicas de ataque nuevas reales.
- Debilidad documentada en la clase fraud: precision de 0,7483 en dev, inferior al resto de clases; las formulaciones de fraude mas variadas pueden pasar desapercibidas.
- No incluye marcas reales en el entrenamiento (se usaron marcas ficticias); el rendimiento con textos que suplantan marcas reales no esta verificado.
- Analiza unicamente el texto: no sustituye a DMARC, SPF, DKIM, inspeccion de URL ni analisis de adjuntos; debe combinarse con esas capas.
- Solo japones; no se ha evaluado en otros idiomas.
- Contexto limitado a 512 tokens: mensajes largos se truncan y pueden perder senales relevantes.
- Riesgo de sesgo por el proceso de generacion sintetica: los estilos de redaccion representados son los de las plantillas usadas, no la diversidad del japones real.
- Licencia Apache 2.0 permisiva para uso comercial, pero la ausencia de validacion con datos reales desaconseja su uso como unico filtro en produccion.
- Riesgo de falsos negativos ante ataques dirigidos o redactados de forma atipica, dado el origen sintetico del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-phish-guard-v1
- Pagina de presentacion del modelo: https://jpopendata.jp/models/ja-phish-guard-v1/
- Catalogo de modelos de Japan Open Data Lab: https://jpopendata.jp/models/
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Dataset usado para texto benigno: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
