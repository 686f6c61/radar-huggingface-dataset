# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX

## Resumen

Qwen3.8-27B-Abliterated-MTP-MLX es un derivado comunitario no oficial de Qwen/Qwen3.8-27B publicado por GCSA-AiLab. Se trata de un modelo denso multimodal de 27.000 millones de parametros con arquitectura hibrida de capas Gated DeltaNet y atencion con compuerta, disenado para entrada de texto, imagenes y video y salida de texto, codigo o peticiones de tool calling. La variante anade pesos de multi-token prediction (MTP) para decodificacion especulativa y aplica una modificacion experimental de "abliteration" sobre el comportamiento de rechazo, ademas de cuantizacion en formato MLX para ejecucion en Apple Silicon.

El modelo hereda del upstream una ventana de contexto nativa de 262.144 tokens, ampliable hasta 1.000.000 mediante YaRN, y soporte multilingue. Su relevancia actual radica en que combina razonamiento de largo contexto, comprension de imagen y video y prediccion multi-token en un unico checkpoint denso de 27B, con licencia Apache-2.0, lo que permite despliegue local en hardware de consumo con cuantizacion de 4, 6 u 8 bits.

El repositorio es un archivo publico que agrupa las tres variantes cuantizadas (4bit, 6bit y 8bit), con un tamano total de 69,4 GB; el autor recomienda descargar una sola variante para evitar bajar la coleccion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 64 capas, grupos de 3 capas Gated DeltaNet por cada capa de atencion con compuerta; soporte de multi-token prediction (MTP) |
| Parametros totales | 27B (modelo denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | 4bit, 6bit y 8bit (formato MLX) |
| Idiomas soportados | Multilingue (lista de idiomas concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cuantizacion MLX); tamano del repo 69,4 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura densa de Qwen3.5/Qwen3.8 con 64 capas organizadas en grupos que combinan tres capas Gated DeltaNet con una capa de atencion con compuerta. Esta mezcla busca reducir el coste computacional de la atencion en contextos muy largos manteniendo capacidad de recuperacion de informacion. El checkpoint incorpora pesos de multi-token prediction (MTP), que permiten decodificacion especulativa para aumentar el throughput de generacion, y soporte nativo de comprension de imagen y video en el pipeline image-text-to-text.

El entrenamiento upstream de Qwen/Qwen3.8-27B no se detalla en la informacion disponible: no hay datos sobre numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. Tampoco se documenta el procedimiento concreto de "abliteration" aplicado por GCSA-AiLab mas alla de la advertencia de que se trata de cambios experimentales en el comportamiento de rechazo. El ajuste de esfuerzo de razonamiento es configurable por peticion segun la model card del upstream.

## Capacidades

- Generacion de texto y razonamiento con profundidad de razonamiento ajustable por peticion.
- Comprension nativa de imagenes y video: lectura de diagramas tecnicos, documentos y respuesta a preguntas sobre contenido audiovisual.
- Generacion de codigo.
- Soporte de tool calling / function calling: el modelo puede emitir peticiones de llamada a herramientas.
- Planificacion de tareas multi-paso y revision de pasos intermedios a partir de los resultados devueltos por herramientas.
- Capacidades multilingues (idiomas concretos no disponibles).
- Decodificacion especulativa mediante pesos MTP.
- Etiquetas think para modo de razonamiento segun la model card del upstream (no se detalla el formato exacto en la informacion disponible).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens nativos, recordando el historial completo de la interaccion sin truncar.
- Analisis de documentos tecnicos y diagramas: al aceptar imagen y texto, permite extraer informacion de planos, esquemas y manuales y responder preguntas sobre ellos en un mismo flujo.
- Revision de codigo en pipelines de CI/CD: con tool calling y contexto extendido, puede recibir diffs, ficheros completos y resultados de tests y emitir sugerencias o llamadas a herramientas de analisis.
- Agentes autonomos multi-paso: la planificacion con revision a partir de resultados de herramientas lo hace adecuado para agentes que encadenan busquedas, ejecuciones de codigo y consultas a APIs.
- Analisis de video para soporte o formacion: permite responder preguntas sobre grabaciones, tutoriales o incidencias registradas en video sin transcribir manualmente.
- Asistente de investigacion con contexto masivo: los 1.000.000 de tokens con YaRN permiten cargar corpus extensos, articulos o libros completos para sintesis y preguntas cruzadas.
- Despliegue local en Apple Silicon: las variantes MLX de 4, 6 y 8 bits permiten ejecutar un modelo de 27B en equipos Mac con memoria unificada, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 14-16 GB en 4bit, 21-24 GB en 6bit y 27-30 GB en 8bit para los pesos del modelo de 27B, mas el overhead de contexto y de la torre de vision (estimacion orientativa; no confirmada en la informacion disponible).
- GPU recomendadas: no se especifican en la informacion disponible. Al ser un formato MLX, el destino principal es Apple Silicon con memoria unificada; para CUDA seria necesario disponer de los pesos en otro formato.
- Cabe en GPU de consumo: si, en configuraciones de 4bit o 6bit sobre GPUs con 24 GB o mas (por ejemplo RTX 4090) siempre que se disponga de pesos compatibles; en Apple Silicon depende de la memoria unificada del equipo.
- Opciones de despliegue: runtime MLX / mlx-vlm para las variantes cuantizadas; vLLM, llama.cpp, Ollama y TGI no estan documentados para este repositorio en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de MTP esta orientado a mejorar el throughput mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-MLX (este) | 27B denso | 262.144 (1M con YaRN) | Texto, imagen, video | Apache-2.0 | Hugging Face (derivado comunitario) |
| Qwen/Qwen3.8-27B (upstream) | 27B denso | 262.144 (1M con YaRN) | Texto, imagen, video | Apache-2.0 | Hugging Face (oficial) |
| Alternativas de 27B de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con terceros no esta respaldada por datos en la informacion proporcionada; la unica comparacion documentada es frente al modelo upstream, del que este derivado hereda arquitectura, contexto y licencia, anadiendo cuantizacion MLX, pesos MTP y modificacion experimental del comportamiento de rechazo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un derivado de Qwen3.8-27B hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: no se publican evaluaciones; como todo modelo generativo de 27B, puede producir contenido incorrecto, especialmente en contextos muy largos o con imagenes ambiguas.
- Modificacion experimental del rechazo: la "abliteration" altera los mecanismos de seguridad del modelo base; el autor advierte explicitamente de que deben validarse las salidas y las medidas de seguridad antes de usar el modelo.
- Contexto e idioma: la ventana efectiva depende de los ficheros, el runtime y la memoria disponible; el listado concreto de idiomas soportados no esta disponible.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse los terminos del upstream y las obligaciones de atribucion.
- Formato: los pesos estan en formato MLX, por lo que no son directamente utilizables en runtimes CUDA sin conversion previa.
- Repositorio de archivo: el repo agrupa las tres variantes (69,4 GB en total); descargar la coleccion completa sin seleccionar una variante consume espacio innecesario.
- Sin benchmarks publicados ni descargas registradas en el momento de la consulta, lo que limita la evaluacion previa a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX
- Variante 4bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-4bit
- Variante 6bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-6bit
- Variante 8bit: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-8bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuracion oficial: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guia en ingles: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/en.md
- Guia en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/zh-CN.md
- Guia en chino tradicional: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/zh-TW.md
- Guia en japones: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/ja.md
- Guia en coreano: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/ko.md
- Guia en frances: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/fr.md
- Guia en portugues: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/pt.md
- Detalles tecnicos (ingles): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-en.md
- Detalles tecnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-MLX-Archive/blob/main/docs/technical-zh-CN.md
