# Lilju/voicephishing_kobert

## Resumen

`Lilju/voicephishing_kobert` es un modelo de clasificación de texto derivado de la familia BERT, publicado en Hugging Face por el usuario Lilju. Por su nombre y su arquitectura, está orientado a la detección de *voice phishing* (vishing), es decir, la identificación de mensajes o transcripciones asociadas a intentos de fraude telefónico o suplantación de identidad. El modelo cuenta con 92.188.418 parámetros según los pesos en safetensors, lo que lo sitúa en el rango de un BERT-base (aproximadamente 110M en su versión estándar, aquí algo por debajo).

La ficha pública es extremadamente escasa: no se declara pipeline, licencia, idiomas ni model card con detalles de entrenamiento. El repositorio ocupa 0,5 GB e incluye pesos en safetensors y una exportación ONNX, lo que facilita su despliegue en entornos de producción con inferencia optimizada. A pesar de la falta de documentación, su tamaño contenido y el formato ONNX lo hacen candidato a tareas de moderación o filtrado en tiempo real.

Es relevante para equipos que necesiten un clasificador ligero de fraude textual, aunque la ausencia de información sobre el dataset de entrenamiento, métricas y licencia obliga a tratarlo con cautela antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, familia KoBERT por el nombre del checkpoint) |
| Parametros totales | 92.188.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura BERT estándar admite 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors y ONNX; cuantización no declarada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT, un encoder transformer bidireccional con atención completa. El nombre del checkpoint (`kobert`) sugiere que parte de KoBERT, una variante de BERT adaptada al coreano, aunque no hay confirmación en la información disponible. Con 92,2 millones de parámetros, se corresponde con una configuración tipo BERT-base reducida o ajustada, adecuada para clasificación de secuencias.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens, la composición del dataset, ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La única información técnica adicional es la presencia de una exportación ONNX, lo que indica que el modelo fue preparado para inferencia portable.

## Capacidades

- Clasificación de texto binaria o multiclase orientada a detección de *voice phishing* (según el nombre del checkpoint).
- Codificación de secuencias mediante encoder transformer; no genera texto libre.
- Inferencia optimizada mediante ONNX Runtime.
- Compatible con fine-tuning adicional sobre datasets propios de fraude.
- Capacidades multilingües: no disponibles (el nombre sugiere coreano, sin confirmar).
- Tool calling / function calling: no soportado (no es un modelo generativo).
- Razonamiento multi-step o agentes: no aplicable.

## Casos de uso

- Filtrado de transcripciones de llamadas: el modelo puede clasificar transcripciones de centros de llamadas para marcar posibles intentos de vishing antes de que un operario humano intervenga.
- Moderación de mensajes en plataformas de mensajería: integrado como clasificador previo en pipelines de contenido para detectar patrones de suplantación.
- Enriquecimiento de sistemas antifraude: como señal adicional en un motor de scoring que combine reglas, metadatos y texto.
- Detección en correos y SMS de phishing telefónico: clasificación de mensajes que invitan a llamar a números fraudulentos.
- Investigación académica en ciberseguridad: modelo base para experimentos de clasificación de fraude textual con bajo coste computacional.
- Despliegue edge o on-premise: gracias a su tamaño (~92M parámetros) y exportación ONNX, puede ejecutarse en CPU en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,4 GB; en fp16: ~0,2 GB; en int8: ~0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobredimensionada; también funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime, Hugging Face Transformers, FastAPI + onnxruntime, Triton Inference Server.
- Latencia y throughput: no disponibles; por tamaño, se espera inferencia en milisegundos por secuencia en GPU y decenas de milisegundos en CPU, sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lilju/voicephishing_kobert | 92,2M | no disponible | Clasificación de vishing | no disponible | Hugging Face |
| bert-base-multilingual-cased | ~178M | 512 | Clasificación general | Apache 2.0 | Hugging Face |
| monologg/kobert | ~92M | 512 | NLP coreano | Apache 2.0 | Hugging Face |
| RoBERTa-base | ~125M | 512 | Clasificación general | MIT | Hugging Face |

La comparativa es orientativa: no hay datos públicos de rendimiento del modelo de Lilju frente a estas alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, métricas, sesgos ni evaluación.
- Licencia no declarada: riesgo legal para uso comercial; es necesario contactar al autor.
- Idiomas no confirmados: el nombre sugiere coreano, pero no está verificado; podría no funcionar en castellano.
- Riesgo de alucinación no aplicable (modelo clasificador), pero sí de falsos positivos y negativos sin métricas publicadas.
- Contexto máximo no confirmado; asumir 512 tokens si sigue la arquitectura BERT estándar.
- Sin garantías de robustez ante dominios distintos al de entrenamiento (p. ej., jerga local, otros canales).
- Repositorio con muy pocas descargas (21) y sin likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Lilju/voicephishing_kobert
- No se han encontrado papers, blogs, repos ni demos adicionales en la información proporcionada.
