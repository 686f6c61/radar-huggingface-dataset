# LianGroup-NJU/Qwen3-VL-4B-Instruct

## Resumen

Qwen3-VL-4B-Instruct es un modelo de lenguaje y vision (vision-language model, VLM) de 4.437.815.808 parametros desarrollado por el equipo Qwen de Alibaba. Forma parte de la tercera generacion de la familia Qwen-VL y se distribuye en este repositorio bajo el identificador LianGroup-NJU/Qwen3-VL-4B-Instruct, con licencia Apache 2.0. El modelo resuelve tareas de comprension conjunta de imagen, video y texto: descripcion de imagenes, OCR multilingue, razonamiento espacial, comprension de video de larga duracion y generacion de codigo a partir de capturas visuales.

La arquitectura combina un transformer denso con un codificador visual ViT y mecanismos especificos para alinear ambas modalidades, entre ellos Interleaved-MRoPE, DeepStack y alineacion texto-marca temporal. El contexto nativo es de 256K tokens, ampliable a 1M, lo que lo situa en la gama alta de VLMs con ventana larga. Existe tambien una variante Thinking con razonamiento extendido, aunque este repositorio corresponde a la edicion Instruct.

Su relevancia actual radica en que ofrece capacidades de agente visual (operacion de interfaces GUI), grounding 2D/3D y OCR en 32 idiomas con un tamano de 4B parametros, lo que permite desplegarlo en hardware mas modesto que los modelos frontier de la misma familia. El repositorio tiene un volumen de 8,9 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador visual ViT (Qwen3-VL) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | no disponible de forma explicita; OCR en 32 idiomas segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa con un codificador visual tipo ViT cuyas caracteristicas se fusionan con el flujo de texto. La model card detalla tres innovaciones arquitectonicas: Interleaved-MRoPE, que asigna frecuencias posicionales completas sobre tiempo, anchura y altura para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para capturar detalles finos y afinar la alineacion imagen-texto; y alineacion texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precision temporal en video.

No se especifica en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un preentrenamiento visual mas amplio y de mayor calidad que generaciones anteriores, orientado a reconocer celebridades, anime, productos, puntos de referencia y flora y fauna, y amplia el soporte OCR de 19 a 32 idiomas. El modelo se distribuye como edicion Instruct, sin modo de razonamiento extendido explicito.

## Capacidades

- Generacion de texto y comprension de lenguaje natural a nivel comparable a LLM puros, segun la model card.
- Comprension de imagenes: descripcion, reconocimiento de objetos, escenas, productos, logotipos y personajes.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque e inclinacion, con mejor manejo de caracteres raros o antiguos y jerga tecnica.
- Comprension de video de larga duracion (horas) con indexacion a nivel de segundo y recuperacion completa del contenido.
- Percepcion espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y grounding 3D para IA encarnada.
- Agente visual: operacion de interfaces GUI de PC y movil, reconocimiento de elementos, invocacion de herramientas y ejecucion de tareas.
- Generacion de codigo visual: produce Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Razonamiento multimodal en STEM y matematicas con analisis causal y respuestas basadas en evidencia.
- Soporte de tool calling y function calling segun las capacidades de agente descritas.
- Capacidades multilingues de texto no detalladas de forma explicita en la informacion disponible.

## Casos de uso

- Digitalizacion de documentos: extraccion de texto estructurado de facturas, formularios e informes escaneados aprovechando el OCR en 32 idiomas y el parseo de estructura de documentos largos, incluso con capturas inclinadas o de baja calidad.
- Automatizacion de atencion al cliente multimodal: el modelo puede procesar capturas de pantalla enviadas por el usuario junto con texto y responder en conversaciones multi-turno gracias a la ventana de 256K tokens.
- Agente de operacion de GUI: integrado en pipelines de automatizacion de escritorio o movil para reconocer botones, campos y menus, invocar herramientas y completar flujos de trabajo repetitivos.
- Generacion de interfaces a partir de mockups: convertir imagenes o videos de disenos en codigo HTML, CSS, JS o diagramas Draw.io, util en equipos de prototipado rapido.
- Analisis de video de vigilancia o deportivo: localizacion de eventos con marcas temporales y grounding espacial para identificar posiciones y trayectorias de objetos en grabaciones de horas.
- Asistencia en robotica y IA encarnada: uso del grounding 3D y la percepcion espacial para que agentes fisicos interpreten posiciones, oclusiones y puntos de vista del entorno.
- Moderacion y catalogacion de contenido visual: clasificacion y descripcion de imagenes de producto, reconocimiento de marcas y deteccion de elementos en grandes volumenes.

## Benchmarks y rendimiento

La model card incluye graficos comparativos de rendimiento multimodal y de texto puro para las variantes 4B y 8B Instruct, pero no se proporcionan los valores numericos en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8,9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 12 y 16 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos, con margen adicional para contexto; en 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo (256K-1M) y video; RTX 4090 (24 GB) para uso general; RTX 3090 (24 GB) y RTX 4080 (16 GB) como alternativas de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 con contexto moderado, y en 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (recomendado con flash_attention_2), vLLM y TGI para servido; llama.cpp y Ollama para cuantizaciones GGUF si estan disponibles en la comunidad (no confirmado en la informacion proporcionada).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct | 4,44B | 256K (hasta 1M) | Apache 2.0 | Vision, video, OCR 32 idiomas, agente GUI |
| Qwen3-VL-8B-Instruct | ~8B | 256K (hasta 1M) | Apache 2.0 | Misma familia, mayor capacidad, mas VRAM |
| Qwen2.5-VL-7B | ~7B | no disponible | Apache 2.0 | Generacion anterior, OCR en 19 idiomas |
| Modelos VLM de ~4B de otros proveedores | ~4B | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion en descripciones de imagenes ambiguas o de baja calidad, especialmente en reconocimiento de personas o marcas.
- Sesgos potenciales derivados del corpus de preentrenamiento visual, no documentados en la informacion disponible.
- El rendimiento en idiomas distintos del ingles y del chino no esta cuantificado en la informacion proporcionada; el soporte OCR de 32 idiomas no implica necesariamente paridad en generacion de texto.
- El contexto de 256K y 1M puede degradar la precision en recuperacion de informacion si no se gestiona adecuadamente; se recomienda validar en tareas de recuperacion larga.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones de los datos de entrenamiento subyacentes y las politicas de uso aceptable del proyecto Qwen.
- El repositorio tiene pocas descargas (29) y ningun like en el momento de la consulta; se trata de una redistribucion, no del repositorio oficial, por lo que se recomienda contrastar con Qwen/Qwen3-VL-4B-Instruct.
- Para produccion con video de horas es necesario planificar el coste de memoria y latencia; no se dispone de cifras de throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LianGroup-NJU/Qwen3-VL-4B-Instruct
- Repositorio oficial de referencia: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Qwen Chat: https://chat.qwenlm.ai/
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Qwen2.5-VL Technical Report: https://arxiv.org/abs/2502.13923
- Referencia adicional citada: https://arxiv.org/abs/2409.12191
- Referencia adicional citada: https://arxiv.org/abs/2308.12966
- Diagrama de arquitectura: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Grafico de rendimiento multimodal 4B/8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_vl_instruct.jpg
- Grafico de rendimiento en texto puro 4B/8B: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_4b_8b_text_instruct.jpg
