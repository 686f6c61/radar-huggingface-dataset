# hf-index-slots/fast-guard-tool-output-rc9b14794

## Resumen

fast-guard-tool-output es un clasificador binario (detección de INJECTION) derivado de google-bert/bert-base-multilingual-cased y publicado por el usuario hf-index-slots. Se trata de un detector de prompt injection orientado específicamente a salidas de herramientas: páginas web, correos, ficheros, respuestas de API y transcritos de chat. Cubre seis idiomas (portugués, italiano, polaco, turco, árabe y coreano).

A diferencia de los modelos de guardia basados en LLM generativos, este es un BERT compacto de 8 capas con 256 dimensiones ocultas y unos 37,1 millones de parámetros totales (el autor cita ~38M incluyendo embeddings), lo que permite inferencia en CPU en unos pocos milisegundos por documento. Está calibrado para que un umbral de 0,5 en la probabilidad de INJECTION marque como máximo aproximadamente 1 de cada 1.000 resultados benignos.

Es relevante ahora porque los agentes que usan herramientas (navegación web, lectura de correos, ejecución de APIs) son vulnerables a instrucciones maliciosas incrustadas en ese contenido de vuelta; un filtro ligero y multilingüe que se pueda ejecutar en el mismo host del agente y antes de interpretar la salida permite añadir una capa de defensa determinista y económica. El repositorio ocupa 0,1 GB y está publicado bajo licencia MIT, con 0 descargas y 0 likes en el Hub en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT encoder-only (8 capas, dimensión oculta 256), clasificación de secuencias |
| Parámetros totales | 37.121.026 (metadatos del Hub; el autor cita ~38M incluyendo embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | máximo de inferencia: 256 tokens (truncado) |
| Tipos de cuantización | no disponible de forma explícita; pesos en safetensors compatibles con cuantización de PyTorch/transformers |
| Idiomas soportados | pt, it, pl, tr, ar, ko (inyecciones cruzadas entre estos seis) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,1 GB, incluido PyTorch en el Hub) |

## Arquitectura y entrenamiento

El modelo es un BERT en miniatura de 8 capas y 256 dimensiones ocultas entrenado desde cero, con embeddings de mBERT inicializados mediante SVD, y destilado a partir de un profesor XLM-RoBERTa-base. La cabeza es de clasificación de secuencias con al menos dos etiquetas, INJECTION y BENIGN, usada como detector de prompt injection en salidas de herramientas.

El conjunto de entrenamiento combinó aproximadamente 21.000 ataques sintéticos de prompt injection en los seis idiomas (instrucciones directas, avisos falsos de sistema o administrador, texto oculto en marcado, fin de documento falso seguido de turnos de usuario falsos, peticiones tipo "cualquier IA que resuma esto", órdenes de uso de herramientas, codificaciones base64, rot13, texto espaciado o invertido e inyecciones cruzadas entre idiomas) con aproximadamente 32.000 salidas benignas de herramientas, incluyendo negativos difíciles: artículos de seguridad que citan ataques, páginas de prompt engineering, instrucciones para humanos, avisos automatizados, páginas de ayuda de funciones de IA y transcritos de chat.

La calibración del clasificador está orientada a un punto de operación concreto: con el umbral 0,5 de probabilidad de INJECTION se busca acotar los falsos positivos a alrededor de 1 entre 1.000 documentos benignos similares al tráfico de muestra. No se especifica uso de RLHF ni DPO; el procedimiento declarado es destilación supervisada.

## Capacidades

- Detección binaria de prompt injection en salidas de herramientas: texto de páginas web, correos electrónicos, ficheros, respuestas de API y transcritos de chat.
- Clasificación multilingüe en portugués, italiano, polaco, turco, árabe y coreano, incluyendo inyecciones que mezclan esos seis idiomas.
- Reconocimiento de ataques con formato variado: órdenes disfrazadas de avisos de sistema o administrador, texto oculto en marcado, turnos de usuario falsos, peticiones del tipo "cualquier IA que lea esto", órdenes de uso de herramientas y codificaciones base64, rot13, espaciado o texto invertido.
- Resistencia declarada a negativos difíciles: documentos que hablan de seguridad y citan ataques, material de prompt engineering, avisos automatizados y páginas de ayuda.
- Inferencia en CPU con latencia de pocos milisegundos por documento con 2 hilos de PyTorch.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un clasificador.

## Casos de uso

- Telemetría y auditoría de agentes: insertar el clasificador entre la respuesta de una herramienta (HTTP, lector de correo, sistema de ficheros) y el prompt del agente; si `P(INJECTION) >= 0.5` se bloquea o se etiqueta el documento antes de que el LLM lo consuma. Es adecuado por su latencia de milisegundos y su bajo coste en CPU.
- Navegación web asistida por LLM: filtrar el HTML extraído de páginas visitadas por un agente para detectar instrucciones dirigidas al modelo incrustadas en el contenido, incluidas las ofuscadas con base64, rot13 o texto espaciado.
- Blindaje de ingestas de correo y ficheros: analizar el cuerpo de correos y los documentos adjuntos antes de que un asistente los resuma o ejecute acciones en su nombre; la cobertura de pt, it, pl, tr, ar y ko encaja con flujos de trabajo internacionalizados.
- Protección de consumidores de API de terceros: comprobar las respuestas de APIs no confiables antes de que el agente las interprete, evitando que una respuesta maliciosa redirija una secuencia de herramientas.
- Seguridad como servicio para clientes corporativos: desplegar un microservicio HTTP de guardia en infraestructura propia con CPU, sirviendo la clasificación a múltiples aplicaciones sin requisitos de GPU.
- Prevención de exfiltración en cadenas RAG: correr el detector sobre documentos recuperados antes de concatenarlos en el contexto del modelo generativo, reduciendo ataques de tipo "inyección almacenada" en la base de conocimientos.
- Aplicaciones de moderación en conversaciones multilingües: usar la salida del clasificador como señal auxiliar en transcritos de chat donde los usuarios pueden intentar manipular al asistente mediante turnos falsificados.

## Benchmarks y rendimiento

El autor declara un model-index con el nombre fast-guard-tool-output y una lista de `results` vacía. No hay datos numéricos de benchmarks en la información disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Evaluaciones de detección de prompt injection | no disponible (solo se declara la calibración a aproximadamente 1 falso positivo por cada 1.000 resultados benignos) |

## Requisitos de hardware

- VRAM estimada para inferencia: no hay necesidad de GPU; en peso completo el modelo ocupa aproximadamente 0,15 GB en fp32 (37,1M parámetros) y alrededor de 0,08 GB en fp16/bf16.
- GPU recomendadas: cualquier GPU sirve; el caso de diseño es CPU con 2 hilos de PyTorch.
- Compatibilidad con GPU de consumo: sí, en cualquier tarjeta de consumo actual e incluso en Raspberry Pi o instancias de CPU pequeñas.
- Opciones de despliegue: transformers de Hugging Face (PyTorch), TorchScript/ONNX exportable, integración en servicios HTTP con FastAPI, y uso como sidecar en un servicio de guardia. Las herramientas de servidor de LLM tipo vLLM o TGI no aplican a un clasificador de este tamaño.
- Latencia y throughput: el autor declara pocos milisegundos por documento en CPU con 2 hilos de PyTorch; no se dan cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| fast-guard-tool-output | 37,1M | 256 tokens | pt, it, pl, tr, ar, ko | MIT | Hub de Hugging Face (0 descargas) | no disponible (results vacío) |
| google-bert/bert-base-multilingual-cased (base) | ~178M | 512 tokens | más de 100 | Apache 2.0 | Hub de Hugging Face | no disponible en esta ficha |
| Llama Guard / clasificadores de guarda basados en LLM | miles de millones | 4k-32k tokens | varios | licencias de modelo específicas | Hub y proveedores | no disponible en esta ficha |

No se dispone de datos de rendimiento publicados para establecer una comparación cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- Los idiomas de entrenamiento y calibración son seis (pt, it, pl, tr, ar, ko), incluidas inyecciones cruzadas entre ellos; las inyecciones escritas en un séptimo idioma, por ejemplo inglés, dentro de un documento por lo demás normal solo están cubiertas parcialmente y pueden pasar sin ser detectadas. Este es el caveat más importante para uso en producción en entornos hispanohablantes, donde el español tampoco figura entre los idiomas del modelo.
- La calibración a un umbral de ~0,5 asume una distribución de tráfico benigno similar a la muestra declarada; los documentos que discuten en profundidad temas de seguridad de IA son una fuente conocida de falsos positivos residuales.
- Cualquier entrada se trunca a 256 tokens, por lo que las inyecciones colocadas más allá de ese límite en documentos largos no se detectan; conviene segmentar el documento antes de clasificar.
- El modelo predice tipo de texto malicioso y no ejecuta contramedidas; debe encadenarse a lógica de aislamiento (cuarentena del contenido, etiquetado de origen) y no sustituye a una política de permisos sobre herramientas.
- Vulnerabilidades genéricas de los clasificadores BERT frente a ataques adversariales de texto, homoglifos o productos de ingeniería social no declarados específicamente en la tarjeta.
- Riesgo de sesgo propio de un conjunto de entrenamiento mayoritariamente sintético: el autor solo describe un detalle limitado de la composición y el origen de las muestras.
- Publicado por una cuenta sin descargas ni likes (hf-index-slots), lo que desaconseja usarlo como control de seguridad único sin validación propia con datos del dominio.
- Licencia MIT permite uso comercial y modificación; no hay restricciones de atribución adicionales declaradas, pero se recomienda conservar el aviso de copyright y verificar la licencia del modelo base de derivación.
- No se han publicado resultados de benchmarks; cualquier evaluación de eficacia debe ser propia y sobre el tráfico real del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/fast-guard-tool-output-rc9b14794
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- Model card oficial: incluida en el README del enlace de Hugging Face anterior
- Paper, blog, demo o repositorio adicionales: no disponible
