# naklitechie/human-detector-v5-onnx

## Resumen

human-detector-v5-onnx es un clasificador de texto binario que distingue entre contenido generado por IA y contenido escrito por humanos. Lo publica el usuario naklitechie y consiste en una exportacion a ONNX en precision FP16 del modelo `modernbert_base` afinado, originalmente alojado en `naklitechie/Inkling-2-Mini-tweet-v5`. Su proposito es la inferencia directamente en el navegador mediante la libreria `@huggingface/transformers` (transformers.js), lo que lo hace util para aplicaciones web que necesitan filtrar o etiquetar texto sin enviar los datos a un servidor.

El modelo emplea la arquitectura ModernBERT en su variante base y resuelve una tarea de clasificacion de secuencias con dos etiquetas: `0 = AI` y `1 = Human`. Es relevante por su enfoque practico de despliegue en el cliente: un unico fichero ONNX FP16 de 286 MB que cabe en el repositorio (0,3 GB en total) y que reproduce casi exactamente el comportamiento del modelo de referencia en FP32, con una diferencia de solo 0,03 puntos porcentuales en AUC.

La informacion publicada es escasa: no se detallan idiomas soportados, numero de parametros ni datos de entrenamiento mas alla del conjunto de evaluacion `naklitechie/tweet-human-vs-ai-v5` (327 filas). La ficha refleja por tanto solo lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (variante base, encoder transformer) |
| Parametros totales | no disponible (arquitectura base de ModernBERT; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (fichero `onnx/model_fp16.onnx`); referencia FP32 en el modelo origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (FP16), distribuido para transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT en configuracion base, reentrenado o afinado para clasificacion binaria de texto. ModernBERT incorpora mejoras sobre BERT clasico como rotary position embeddings, atencion con alternancia local/global y un preentrenamiento sobre contextos mas largos, aunque la model card no detalla la configuracion concreta de capas ni la longitud de contexto efectiva de esta instancia.

El autor indica que se trata de una exportacion ONNX FP16 del modelo `human_detector_v5/modernbert_base` procedente de `naklitechie/Inkling-2-Mini-tweet-v5`. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo tecnicas de alineacion como RLHF o DPO; para una tarea de clasificacion supervisada lo habitual seria un ajuste fino con pares texto-etiqueta, pero no se confirma. La unica innovacion tecnica documentada es la conversion a FP16 para inferencia en navegador, que mantiene practicamente intacta la calidad (AUC 89,14 % frente a 89,17 % en FP32).

## Capacidades

- Clasificacion binaria de texto: asigna la etiqueta `0 = AI` o `1 = Human` a cada entrada.
- Inferencia en el navegador del cliente mediante `@huggingface/transformers` con `dtype: "fp16"`, sin necesidad de backend.
- Deteccion de texto generado por IA en publicaciones cortas tipo tuit, segun el conjunto de evaluacion empleado.
- Ejecucion ligera: un unico fichero ONNX de 286 MB apto para despliegue web.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.
- Capacidades multilingues: no documentadas; el conjunto de evaluacion son tuits, sin indicacion de idioma.

## Casos de uso

- Moderacion de contenido en foros y redes: clasificar publicaciones entrantes como generadas por IA o escritas por humanos para aplicar etiquetas o filtros, ejecutando el modelo en el navegador del moderador.
- Extension de navegador para marcar texto sospechoso: integrar el pipeline de transformers.js y resaltar en tiempo real los textos clasificados como `AI` sin enviar datos a terceros.
- Formularios y encuestas con validacion en el cliente: detectar respuestas generadas automaticamente antes de enviarlas, aprovechando que el modelo corre localmente y reduce costes de servidor.
- Investigacion sobre deteccion de IA en redes sociales: usar el modelo como linea base para analisis de corpus de tuits, dado que se evaluo sobre un conjunto de este tipo.
- Filtrado previo en pipelines de curación de datos: descartar o marcar contenido sintetico en la recoleccion de textos para entrenamiento de otros modelos, con un coste de infraestructura minimo.
- Demos educativas y prototipos: mostrar en una web como funciona un detector de texto IA frente a humano sin montar backend, gracias al formato ONNX y a la licencia MIT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUC en `naklitechie/tweet-human-vs-ai-v5` (327 filas), FP16 ONNX | 89,14 % |
| AUC en el mismo conjunto, referencia FP32 | 89,17 % |
| Delta respecto a FP32 | 0,03 pp |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero FP16 ocupa 286 MB, por lo que el consumo de memoria en GPU o en el runtime de navegador sera del orden de unos cientos de MB.
- GPU recomendadas: no especificadas; al ser un modelo pequeno de clasificacion, deberia ejecutarse en cualquier GPU consumer moderna e incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier tarjeta con al menos 1-2 GB de memoria libre, aunque no hay cifras publicadas.
- Opciones de despliegue: transformers.js en navegador (caso de uso principal), y en servidor mediante ONNX Runtime o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| human-detector-v5-onnx | no disponible (ModernBERT base) | no disponible | Clasificacion AI/humano | MIT | Hugging Face, ONNX FP16 |
| Alternativas de deteccion de texto IA | no disponible | no disponible | Clasificacion AI/humano | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse y evaluarse sobre tuits, puede comportarse peor en otros generos textuales.
- Riesgo de falsos positivos y negativos: la AUC de 89,14 % implica una tasa de error no despreciable; no debe usarse como unica prueba para acusar a un autor.
- Limitaciones de contexto e idioma: no se especifican la longitud maxima de entrada ni los idiomas soportados, lo que dificulta prever su comportamiento fuera del dominio de tuits en el idioma de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero conviene revisar las condiciones del modelo origen `naklitechie/Inkling-2-Mini-tweet-v5` por si difieren.
- Caveat de produccion: el conjunto de evaluacion tiene solo 327 filas, por lo que la metrica puede no ser representativa; se recomienda validar sobre datos propios antes de desplegar.
- Al ser un clasificador, no genera explicaciones ni puntuaciones calibradas mas alla de la probabilidad de la etiqueta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naklitechie/human-detector-v5-onnx
- Modelo origen: https://huggingface.co/naklitechie/Inkling-2-Mini-tweet-v5
- Conjunto de evaluacion: https://huggingface.co/datasets/naklitechie/tweet-human-vs-ai-v5
- Aplicacion de referencia: https://write.naklitechie.com
