# bartowski/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Muse-Glimmer-1.5-30B, un modelo multimodal de tipo vision-language desarrollado por Meta Superintelligence Labs. La cuantizacion la firma bartowski, un publicador de referencia en el ecosistema de llama.cpp, y esta pensada para ejecutar el modelo en local con llama.cpp y derivados (Ollama, LM Studio, etc.). El modelo base cuenta con 27.854.794.240 parametros segun los metadatos del Hub, lo que corresponde a la clase de 30B anunciada por el autor.

El modelo esta construido sobre la arquitectura Muse Glimmer 1.0 e incorpora un codificador de percepcion para imagenes y video, orientado a flujos de trabajo agenticos, uso de herramientas y generacion de codigo. La cuantizacion emplea llama.cpp release b13436 con imatrix, lo que mejora la fidelidad de los pesos cuantizados respecto a una cuantizacion sin calibracion. El repositorio ocupa 436,6 GB e incluye multiples niveles de cuantizacion, desde bf16 completo (55,73 GB) hasta variantes de 4 bits (Q4_K_M, 17,31 GB).

Su relevancia actual radica en que permite desplegar un modelo multimodal de 30B con soporte de tool calling y decodificacion especulativa en hardware de consumo o servidores modestos, con licencia Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse Glimmer 1.0 con codificador de percepcion multimodal (transformer, detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; clase 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q4_K_M y otras variantes GGUF (tabla completa en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de llama.cpp b13436 con imatrix) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Muse Glimmer 1.0 de Meta Superintelligence Labs. Se trata de un modelo vision-language que combina un backbone de lenguaje con un codificador de percepcion para imagenes y video. Un detalle tecnico relevante es que el proyector de vision procesa fotogramas individuales: el video no se fusiona entre fotogramas, sino que llega al modelo como imagenes separadas. El prompt del sistema indica un corte de conocimiento en 2026-02-28 y un parametro configurable de "Reasoning strength" (512 en el ejemplo), lo que sugiere un modo de razonamiento con presupuesto de tokens ajustable.

La cuantizacion se realizo con llama.cpp release b13436 aplicando imatrix, una tecnica de calibracion que reduce la perdida de calidad en cuantizaciones agresivas. El modelo soporta decodificacion especulativa mediante un modelo borrador dflash, lo que puede aumentar el throughput en inferencia local. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes mediante el fichero mmproj (proyeccion multimodal).
- Procesamiento de video como secuencia de fotogramas independientes (sin fusion temporal).
- Razonamiento con presupuesto ajustable ("Reasoning strength") y etiquetas think para razonamiento privado.
- Soporte de tool calling / function calling mediante bloques XML parseados con expresiones regulares, con llamadas paralelas emitidas en mensajes consecutivos.
- Flujos agenticos con multiples destinatarios de mensaje: "self" (razonamiento privado y planificacion de herramientas), "commentary" (actualizaciones intermedias visibles), nombre de herramienta y "user" (fin del turno).
- Generacion de codigo, segun la descripcion del autor del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes de codigo en local: el modelo puede generar y revisar codigo dentro de un IDE o pipeline de CI/CD, invocando herramientas mediante function calling para ejecutar tests, consultar documentacion o aplicar parches, sin enviar codigo a servicios externos.
- Agentes de automatizacion con herramientas: su soporte nativo de bloques de llamada a funciones y de mensajes "commentary" permite construir agentes que informan al usuario del progreso entre llamadas, por ejemplo para consultar precios de acciones, bases de datos o APIs REST.
- Analisis de imagenes en flujos documentales: con el fichero mmproj, el modelo puede extraer informacion de capturas, formularios o diagramas y combinarla con razonamiento textual para clasificar o resumir documentos.
- Revision de video por fotogramas: aunque no fusiona informacion temporal, puede procesar videos como secuencias de imagenes para tareas de inspeccion, etiquetado o descripcion de escenas en lotes.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M (17,31 GB) y similares permiten ejecutar el modelo en un unico equipo con GPU de consumo, util para prototipado y entornos con requisitos de privacidad.
- Atencion al cliente con contexto multimodal: el modelo puede gestionar conversaciones donde el usuario adjunta imagenes (capturas de error, fotos de producto) y el asistente responde con razonamiento y llamadas a herramientas internas.
- Investigacion en agentes: el formato de prompt con destinatarios "self"/"commentary"/"user" y presupuesto de razonamiento lo hace adecuado para experimentos de planificacion multi-paso y evaluacion de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto ni KV cache):
  - bf16: 55,73 GB.
  - Q8_0: 29,61 GB.
  - Q4_K_M: 17,31 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, las cuantizaciones de 4 bits caben en GPUs de consumo de 24 GB (por ejemplo, RTX 4090) y las de 8 bits requieren GPUs de 32 GB o superiores.
- Cabe en GPU de consumo: si, en las cuantizaciones de 4 bits y similares con GPUs de 24 GB o mas.
- Opciones de despliegue: llama.cpp (release b13436 o posterior), y por compatibilidad de formato GGUF, Ollama y LM Studio; el tag endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles. La decodificacion especulativa con modelo borrador dflash puede mejorar el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 27.854.794.240 | no disponible | Apache 2.0 | safetensors (presumible, no confirmado) | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-GGUF (esta ficha) | 27.854.794.240 | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones) | Hugging Face (bartowski) |

## Limitaciones y advertencias

- El video no se fusiona entre fotogramas: el proyector de vision procesa fotogramas individuales, por lo que no hay comprension temporal real del video.
- El corte de conocimiento indicado en el prompt es 2026-02-28; informacion posterior puede no estar cubierta.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- El formato de llamada a herramientas se parsea con expresiones regulares y el autor advierte de que la salida no es XML valido, lo que exige un parser tolerante en produccion.
- Solo se permite una llamada a herramienta por mensaje; las llamadas paralelas deben emitirse en mensajes consecutivos.
- No hay datos sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben citarse conforme a la licencia.
- El repositorio ocupa 436,6 GB: descargar solo los ficheros necesarios (por ejemplo, Q4_K_M y el mmproj) para evitar consumos de disco y ancho de banda innecesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fichero Q4_K_M: https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13436: https://github.com/ggml-org/llama.cpp/releases/tag/b13436
