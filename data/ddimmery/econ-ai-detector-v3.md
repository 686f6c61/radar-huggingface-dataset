# ddimmery/econ-ai-detector-v3

## Resumen

Econ AI Detector v3 es un clasificador de texto binario (humano / IA) especializado en prosa de cuerpo de working papers de economia. Esta ficha concreta, publicada por ddimmery, es una conversion no oficial a ONNX del modelo `paulgp85/econ-ai-detector-distilroberta-v3`, la mitad neuronal del detector de dos modelos disenado por Paul Goldsmith-Pinkham. El modelo original se fine-tuneo a partir de `distilroberta-base` y se distribuye bajo licencia Apache 2.0.

La relevancia de esta version radica en su formato: al estar exportada con Hugging Face Optimum a ONNX (fp32 y 8 bits), puede ejecutarse en el navegador mediante la libreria Loupette, sin backend de Python ni GPU. El repo pesa 0,4 GB y la libreria asociada es transformers.js. No se ha reentrenado ningun peso: la conversion parte del commit `fb7fb8b` del repositorio original.

Es importante subrayar que esta publicacion es solo la mitad del detector. El sistema original marca un paper como generado por IA unicamente si la segunda ventana con mayor P(AI) supera los umbrales de este clasificador neuronal y de un modelo TF-IDF de regresion logistica, que no se incluye aqui. Por tanto, las tasas de falsos positivos publicadas (0,1 %, 0,5 %, 1 %) no son aplicables a este modelo por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilRoBERTa, base de distilroberta-base) para clasificacion de secuencias |
| Parametros totales | no disponible (distilroberta-base ronda los 82 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens; ventanas de 250 palabras en el pipeline original |
| Tipos de cuantizacion | ONNX fp32 (`onnx/model.onnx`) y ONNX 8 bits (`onnx/model_quantized.onnx`) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo es un encoder DistilRoBERTa con cabeza de clasificacion binaria (etiquetas `0: Human`, `1: AI`). El autor original lee `logits[1] - logits[0]` como margen AI-menos-humano, de modo que P(AI) equivale a `sigmoid(margen)`. La conversion a ONNX se realizo con Hugging Face Optimum (`task="text-classification"`); los margenes logit del ONNX fp32 coinciden con PyTorch con un error inferior a 1e-5, mientras que la version de 8 bits desplaza los margenes hasta 0,09, por lo que se recomienda fp32 cuando se comparen contra umbrales.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la model card no los detalla. El preprocesado, reproducido en `loupette.json`, normaliza el texto (NFKC, comillas y guiones tipograficos enderezados, digitos enmascarados a `0`, espacios colapsados), lo divide en ventanas consecutivas de 250 palabras (se descarta una ventana final de menos de 120 palabras) y puntua con la **segunda** P(AI) mas alta. Los textos de hasta 370 palabras se puntuan enteros. La innovacion practica es el despliegue en navegador via ONNX y Loupette, no un cambio arquitectonico.

## Capacidades

- Clasificacion binaria de texto: distingue prosa humana de prosa generada por IA en el registro de working papers de economia.
- Salida de margen logit y probabilidad P(AI) por ventana de 250 palabras.
- Ventaneo y agregacion por segunda ventana mas alta, replicando la logica upstream.
- Normalizacion de texto integrada (NFKC, comillas, guiones, enmascarado de digitos).
- Ejecucion en navegador mediante transformers.js y ONNX Runtime Web.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Triaje editorial de manuscritos: pre-puntuar el cuerpo de un working paper de economia para priorizar revisiones humanas, usando el margen logit como senal preliminar (nunca como veredicto).
- Revision academica asistida: marcar secciones sospechosas de prosa generada por IA antes de la revision por pares, con la advertencia de que es solo una de las dos senales del sistema original.
- Herramienta web interactiva: desplegar el modelo en el navegador con Loupette para que editores comprueben textos sin enviar contenido a un servidor, gracias a la conversion ONNX.
- Filtrado de corpus de investigacion: descartar candidatos de prosa sintetica en pipelines de recopilacion de literatura economica, combinando con reglas de longitud minima (dos ventanas).
- Auditoria interna de publicaciones: detectar posibles casos de texto asistido por IA en documentos institucionales del ambito economico, con revision manual obligatoria.
- Prototipado de clasificadores en frontend: servir de ejemplo de integracion de un clasificador DistilRoBERTa en aplicaciones JavaScript sin backend.
- Docencia y formacion: ilustrar los limites de los detectores de IA y la importancia de umbrales calibrados en un registro concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona tasas de falsos positivos del sistema original completo (0,1 %, 0,5 %, 1 %), que no son aplicables a este modelo por separado. El punto de operacion del 0,1 % corresponde a un margen neuronal de 7,4827, es decir, P(AI) >= 0,99944; los puntos de 0,5 % y 1 % usan margenes negativos (P(AI) >= 0,024 y 0,004) y dependen casi por completo del modelo TF-IDF ausente, por lo que no se ofrecen.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo DistilRoBERTa ocupa del orden de cientos de MB en fp32 y menos en 8 bits (el repo completo pesa 0,4 GB).
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) sobra para lotes grandes.
- Cabe en cualquier GPU consumer e incluso en navegador via WebGPU o WASM con ONNX Runtime Web.
- Opciones de despliegue: transformers.js + Loupette (navegador), ONNX Runtime (Python, C++, JS), Hugging Face Optimum, y el modelo base en PyTorch con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder pequeno, la inferencia es de milisegundos por ventana en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ddimmery/econ-ai-detector-v3 (este) | no disponible (DistilRoBERTa) | 384 tokens | Deteccion IA en economia (mitad neuronal) | apache-2.0 | ONNX, navegador |
| paulgp85/econ-ai-detector-distilroberta-v3 | no disponible (DistilRoBERTa) | 384 tokens | Deteccion IA en economia (modelo base) | apache-2.0 | PyTorch, safetensors |
| Detector completo upstream (neuronal + TF-IDF) | no disponible | 250 palabras/ventana | Deteccion IA con regla de dos modelos | Apache 2.0 / MIT (codigo) | Repositorio GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es solo la mitad del detector: un score alto es condicion necesaria pero no suficiente para marcar un paper; falta el modelo TF-IDF.
- Las tasas de falsos positivos publicadas (0,1 %, 0,5 %, 1 %) no aplican a este modelo aislado.
- Calibrado exclusivamente para prosa de cuerpo de working papers de economia; portadas, tablas, ecuaciones y referencias quedan fuera de registro y la tasa de falsos positivos en otros registros es desconocida.
- No reproduce la puerta de prosa a nivel de frase del upstream, por lo que se debe pegar prosa limpia.
- Textos cortos: el original exige al menos dos ventanas; aqui un texto de hasta 370 palabras se puntua como una sola ventana.
- La version de 8 bits altera los margenes hasta 0,09; usar fp32 al comparar contra umbrales.
- Solo ingles; el modelo no es multilingue.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de clasificacion erronea en textos atipicos.
- Conversion no oficial, no afiliada ni respaldada por el autor original.
- Uso comercial permitido por Apache 2.0, pero conviene citar el working paper de Goldsmith-Pinkham (2026) al usar el detector o sus cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ddimmery/econ-ai-detector-v3
- Modelo base original: https://huggingface.co/paulgp85/econ-ai-detector-distilroberta-v3
- Repositorio del detector original: https://github.com/paulgp/econ-ai-detector
- Loupette (ejecucion en navegador): https://github.com/ddimmery/loupette
- Demo en navegador: https://loupette.pages.dev/run#model=ddimmery/econ-ai-detector-v3
- distilroberta-base: https://huggingface.co/distilbert/distilroberta-base
