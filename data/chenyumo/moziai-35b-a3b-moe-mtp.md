# chenyumo/moziAI-35B-A3B-MOE-MTP

## Resumen

MoziAier-35B V4.0 es una distribucion cuantizada y empaquetada del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, distribuidos en 256 expertos. Esta version, publicada por el usuario chenyumo bajo el identificador moziAI-35B-A3B-MOE-MTP, anade una cuantizacion hibrida por niveles propia, una capa de protocolo de razonamiento en tres niveles incrustada en la plantilla de chat y decodificacion especulativa MTP integrada en el propio archivo GGUF.

El modelo resuelve el problema de desplegar un MoE de clase 35B en una unica GPU de consumo: el archivo principal ocupa 24,68 GiB, de los cuales 24,02 GiB son pesos efectivos que se cargan con 16,49-16,64 GiB de VRAM y el resto queda residente en memoria del sistema, de modo que una tarjeta de 20 GB ejecuta 256K de contexto con comodidad y una de 24 GB alcanza 500K medidos.

Es relevante ahora porque combina contexto largo nativo (1M de tokens en el modelo base, 256K por defecto de fabrica), vision mediante proyector incluido y un protocolo de tipado de tareas que funciona sin flags adicionales, con licencia libre para uso comercial. El modelo base declarado es ornith-ai/Ornith-1.5-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos |
| Parametros totales | 56.376.690.560 (segun safetensors); la model card declara 35B totales y 3B activos |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M nativo en el base; 256K por defecto de fabrica; 500K-1M con 32 GB combinados de VRAM y RAM |
| Tipos de cuantizacion | Hibrida por niveles (distinta precision por tensor), guiada por imatrix; formato GGUF |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | other (libre para uso comercial segun la model card; base Apache-2.0) |
| Formato de pesos | GGUF (libreria llama-cpp) |
| Tamano del archivo principal | 24,68 GiB (24,02 GiB de pesos efectivos) |
| Vision | Proyector de vision incluido (pipeline image-text-to-text) |
| Decodificacion especulativa | MTP integrado en el GGUF principal, activado por defecto |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 256 expertos, 35.000 millones de parametros totales y 3.000 millones activos por token. El modelo base es Qwen4-35B-A3B de Alibaba Qwen, con licencia Apache-2.0, y esta version parte del checkpoint ornith-ai/Ornith-1.5-35B-A3B. La cuantizacion es puramente post-entrenamiento (PTQ): no hay entrenamiento del protocolo en los pesos, y el comportamiento de razonamiento proviene exclusivamente de la plantilla de chat incrustada.

La innovacion tecnica principal es la cuantizacion hibrida por niveles, que aplica distinta precision a tensores de distinta sensibilidad, equilibrando tamano y calidad y guiada por calibracion imatrix. A esto se suma la decodificacion especulativa MTP (multi-token prediction) integrada en el archivo GGUF principal y activada por defecto, y una capa de protocolo de tres niveles escrita en la plantilla de chat: razonamiento en siete dimensiones (entender intencion, recuperar informacion, optimizar la tarea, gestionar proceso, programar recursos, evaluar impacto y riesgo, y verificacion cruzada), descomposicion de tareas complejas, recuperacion activa para preguntas sensibles al tiempo y autocorreccion en bucle con ciclo ejecutar-evaluar-ajustar-verificar. No se dispone del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con protocolo de tres niveles: preguntas simples reciben una dimension y respuesta directa, las analiticas se expanden a 3-5 dimensiones y las complejas usan las siete.
- Descomposicion de tareas multi-etapa y multi-sistema en pasos ejecutables antes de empezar.
- Recuperacion activa: para preguntas que requieren datos actuales, el modelo declara su intencion de recuperacion y genera una consulta en lugar de responder desde el entrenamiento.
- Autocorreccion en bucle con ciclo ejecutar-evaluar-ajustar-verificar y marcador de finalizacion por ronda.
- Capacidades de vision mediante proyector incluido (pipeline image-text-to-text).
- Contexto largo de hasta 1M de tokens nativo, con 256K por defecto.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa MTP para acelerar la generacion.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Despliegue local en una unica GPU de consumo: con 16,49-16,64 GiB de VRAM a 256K de contexto, el modelo cabe en tarjetas de 20 GB y permite a desarrolladores individuales ejecutar un MoE de clase 35B sin infraestructura de servidor.
- Analisis de documentos largos: el contexto de 256K por defecto (y hasta 500K-1M con 32 GB combinados) permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin fragmentacion.
- Asistentes con recuperacion activa: el protocolo genera consultas de recuperacion cuando detecta preguntas sensibles al tiempo, lo que lo hace adecuado para integraciones con motores de busqueda o APIs de datos en tiempo real.
- Tareas de razonamiento complejo por etapas: la descomposicion y el bucle de autocorreccion encajan en pipelines de planificacion donde el modelo debe evaluar y ajustar su propia salida antes de entregarla.
- Procesamiento de imagenes con texto: el proyector de vision permite construir flujos de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados, con salida en ingles o chino.
- Prototipado de agentes con protocolo predefinido: equipos que necesitan un formato listo de identidad, tipado de tarea, bucle y declaraciones de recuperacion pueden partir de la plantilla incrustada en lugar de disenarla desde cero.
- Inferencia acelerada en produccion local: el MTP activado por defecto ofrece decodificacion de aproximadamente 100 t/s a 256K y 60,18 t/s a 500K, suficiente para interfaces conversacionales interactivas.

## Benchmarks y rendimiento

La model card reporta metricas de rendimiento y de protocolo, no benchmarks academicos estandar:

| Metrica | Resultado |
|---|---|
| VRAM a 256K de contexto | 16,49-16,64 GiB |
| VRAM instantanea a 512K | 17,99 GiB (solo asignacion verificada, sin prueba de saturacion) |
| Pico de VRAM a 500K (arranque en frio, 509.740 tokens inyectados) | 22,65 GiB |
| Decodificacion a 256K | ~100 t/s |
| Decodificacion a 500K | 60,18 t/s |
| Protocolo propio (120 preguntas) | 92% |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,49-16,64 GiB para 256K de contexto; 17,99 GiB de asignacion instantanea a 512K; pico medido de 22,65 GiB a 500K en arranque en frio.
- Memoria del sistema: aproximadamente 11,5 GiB de pesos quedan residentes en RAM; se recomienda un minimo de 32 GB de RAM para contextos de 500K-1M.
- GPU recomendadas: tarjetas de 20 GB para 256K; 24 GB o mas para 500K; 32 GB o mas dan mas margen pero no son obligatorias. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 20 GB o superiores, con derrame automatico del resto a memoria del sistema.
- Opciones de despliegue: llama.cpp (libreria declarada), con compatibilidad de endpoints indicada en las etiquetas; no se confirman vLLM, Ollama ni TGI.
- Latencia y throughput: decodificacion de aproximadamente 100 t/s a 256K y 60,18 t/s a 500K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoziAier-35B V4.0 (este) | 35B totales / 3B activos | 256K por defecto, 1M nativo | other, uso comercial libre | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Pesos originales de Alibaba Qwen |
| Ornith-1.5-35B-A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; el modelo base esta entrenado principalmente en ingles y chino, lo que limita su calidad en castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el protocolo de recuperacion activa mitiga parcialmente las preguntas sensibles al tiempo, pero no elimina el riesgo.
- El contexto de 1M es el techo nativo del base y no ha sido probado segun el autor; 500K se midio solo en arranque en frio y 512K solo verifico la asignacion, sin prueba de saturacion.
- La licencia es "other": la model card declara uso comercial libre y redistribucion permitida conservando la tarjeta y la atribucion, pero conviene verificar los terminos completos antes de integrarlo en productos.
- El comportamiento de razonamiento depende de la plantilla de chat incrustada; modificarla o sustituirla puede degradar el protocolo y el 92% reportado en el conjunto propio de 120 preguntas.
- El rendimiento depende del derrame a memoria del sistema: en maquinas con poca RAM o ancho de banda limitado, la decodificacion a contextos largos puede caer por debajo de las cifras medidas.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes con herramientas externas.
- La discrepancia entre los 56,4B de parametros en safetensors y los 35B declarados en la model card debe tenerse en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP
- Modelo base declarado: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model card en espanol (referenciada en el README): V4.0/README.es.md dentro del repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
