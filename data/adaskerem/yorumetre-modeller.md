# adaskerem/yorumetre-modeller

## Resumen

Yorumetre modelleri es un paquete de tres clasificadores de sentimiento para turco, publicado por el usuario adaskerem bajo licencia MIT. El objetivo es etiquetar comentarios de usuarios como olumsuz, notr u olumlu (negativo, neutro o positivo), y el sitio web Yorumetre los ejecuta directamente en el navegador del visitante. El repositorio agrupa tres aproximaciones distintas: un BERTurk afinado y exportado a ONNX con cuantizacion int8, un BiLSTM cuya capa de embedding tambien se cuantiza a int8, y un clasico TF-IDF con regresion logistica.

El modelo principal, en lo que respecta a la libreria declarada (transformers.js), es el BERTurk afinado, una arquitectura transformer encoder de tipo BERT adaptada al turco y distribuida en formato ONNX para inferencia en cliente. El repositorio pesa solo 0,1 GB, lo que confirma que los pesos publicados son versiones cuantizadas y ligeras, pensadas para ejecutarse sin GPU en un navegador mediante WebAssembly o WebGPU.

Se trata de un proyecto de clase (Uygulamali Sinir Aglari, es decir, redes neuronales aplicadas) con 30 descargas y ningun like en el momento de la consulta. Su relevancia es limitada fuera del ambito docente y del caso de uso concreto del sitio Yorumetre, pero resulta un ejemplo util de despliegue de clasificacion de texto en el navegador con modelos cuantizados y de comparacion entre enfoques neuronales y clasicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERTurk (transformer encoder tipo BERT) afinado; ademas BiLSTM y TF-IDF + regresion logistica como alternativas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (BERTurk en ONNX int8; capa de embedding del BiLSTM en int8) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (via transformers.js) |

## Arquitectura y entrenamiento

El componente principal es un BERTurk afinado para clasificacion de secuencias con tres etiquetas de salida (negativo, neutro, positivo). BERTurk es un modelo BERT preentrenado especificamente con corpus en turco, lo que aporta un tokenizador y unos embeddings adaptados a la morfologia aglutinante del idioma. Sobre esa base, el autor aplica un ajuste fino supervisado para la tarea de analisis de sentimiento y exporta el resultado a ONNX con cuantizacion int8, de modo que el modelo pueda ejecutarse en el navegador a traves de transformers.js.

El repositorio incluye tambien dos alternativas no transformer: un BiLSTM con embeddings cuantizados a int8 y un pipeline clasico de TF-IDF con regresion logistica. La model card no detalla el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de regularizacion, aumento de datos o ajuste de hiperparametros. No se menciona el uso de RLHF, DPO ni ninguna innovacion de decodificacion; es un clasificador discriminativo, no un modelo generativo.

## Capacidades

- Clasificacion de sentimiento en turco con tres clases: negativo, neutro y positivo.
- Inferencia en el navegador del cliente mediante transformers.js y pesos ONNX, sin necesidad de servidor.
- Ejecucion CPU-friendly gracias a la cuantizacion int8 de los pesos.
- Tres implementaciones alternativas en el mismo repositorio, lo que permite comparar enfoques neuronales y clasicos sobre la misma tarea.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.
- Cobertura multilingue limitada al turco; no se declaran otros idiomas.

## Casos de uso

- Moderacion de comentarios en un sitio web turco: el modelo etiqueta cada comentario como negativo, neutro o positivo y permite priorizar la revision manual de los negativos, ejecutandose en el propio navegador del moderador.
- Analisis de resenas de producto en turco: integrado en un formulario o panel web, clasifica las opiniones de los clientes en tiempo real sin enviar los textos a un servidor externo.
- Procesamiento en cliente con requisitos de privacidad: al correr via transformers.js en el navegador, los comentarios no salen del dispositivo, lo que encaja con escenarios de datos personales o regulados.
- Prototipado rapido de analisis de sentimiento: el repositorio sirve como plantilla para montar una demo de clasificacion de texto en turco con ONNX y transformers.js en pocas horas.
- Comparacion de enfoques en docencia o experimentacion: las tres variantes (BERTurk, BiLSTM, TF-IDF + regresion logistica) permiten medir el coste y la calidad de cada aproximacion sobre el mismo conjunto de datos.
- Filtrado previo en pipelines de encuestas: clasificar respuestas abiertas de usuarios turcos para separar quejas de comentarios neutros antes de un analisis mas profundo.
- Etiquetado de bajo coste en entornos sin GPU: la cuantizacion int8 y el tamano reducido del repositorio permiten desplegar el modelo en dispositivos modestos o incluso en el navegador de un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,1 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se requieren; el modelo esta pensado para ejecutarse en el navegador (WebAssembly o WebGPU) o en CPU.
- Cabe en GPU de consumo: si, con margen amplio, dado el tamano reducido del repositorio.
- Opciones de despliegue: transformers.js (libreria declarada), ONNX Runtime en navegador o servidor; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador BERT de este tamano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaskerem/yorumetre-modeller | no disponible | no disponible | Clasificacion de sentimiento en turco | MIT | Hugging Face (transformers.js, ONNX) |
| BERTurk (base) | no disponible | no disponible | Modelo base preentrenado en turco | no disponible | Hugging Face |
| Alternativas de analisis de sentimiento en turco | no disponible | no disponible | Clasificacion de sentimiento | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proyecto academico con 30 descargas y ningun like: no hay evidencia de validacion externa ni de uso en produccion.
- No se documentan metricas de calidad (accuracy, F1) ni el conjunto de evaluacion, por lo que se desconoce su fiabilidad real.
- Entrenado exclusivamente para turco; no funcionara correctamente con textos en castellano u otros idiomas.
- Clasificador de tres clases; no distingue matices finos de sentimiento ni emociones especificas.
- Riesgo de sesgo y de alucinacion de etiquetas en textos ironicos, sarcasticos o fuera de dominio, comun en modelos de sentimiento de este tamano.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de integrarlo.
- El formato ONNX int8 puede degradar ligeramente la precision respecto al modelo original en punto flotante; no se publican comparativas entre ambas versiones.
- No se especifican la longitud maxima de secuencia ni el preprocesado esperado, lo que complica la integracion sin revisar los ficheros del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adaskerem/yorumetre-modeller
- Sitio del proyecto Yorumetre: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible
