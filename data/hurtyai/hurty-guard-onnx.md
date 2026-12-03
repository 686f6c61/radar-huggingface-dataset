# hurtyai/hurty-guard-onnx

## Resumen

Hurty Guard es un modelo de generacion de texto derivado de Google Gemma 3 270M Instruct (`google/gemma-3-270m-it`), afinado por Hurty Labs para clasificar tickets de reporte procedentes de sitios de juegos. El modelo base es un transformer decoder-only de 270 millones de parametros publicado por Google dentro de la familia Gemma 3, pensado para entornos con recursos limitados. Hurty Labs lo ha especializado mediante fine-tuning para una tarea concreta de triaje y ordenacion de reportes, y lo distribuye en formato ONNX optimizado para `transformers.js`, lo que permite ejecutarlo en navegador o en Node.js sin infraestructura GPU dedicada.

La relevancia practica del modelo reside en su formato de despliegue: al estar exportado a ONNX y empaquetado para `transformers.js`, se puede integrar directamente en aplicaciones web o en pipelines ligeros de moderacion sin necesidad de servidores de inferencia dedicados. El repositorio ocupa 0,5 GB, coherente con un modelo de 270M de parametros en varias precisiones ONNX. La licencia es la Gemma Terms of Use, no una licencia open source permisiva, lo que condiciona su uso comercial.

No se dispone de informacion publica sobre el dataset de fine-tuning, el numero de tokens de entrenamiento, los idiomas soportados ni resultados de benchmarks. La model card es minima y solo indica el proposito (ordenar tickets de reporte de sitios de juegos) y la procedencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante texto) |
| Parametros totales | 270 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Gemma 3 270M soporta contexto largo, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | Pesos ONNX; no se detallan las precisiones exactas (probablemente fp32/fp16/int8, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | ONNX (para `transformers.js`) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | `google/gemma-3-270m-it` |
| Libreria | `transformers.js` |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 3 270M Instruct de Google: un transformer decoder-only de 270 millones de parametros, con la variante `gemma3_text` (es decir, la torre de texto, sin componentes multimodales). Gemma 3 emplea atencion con RoPE, normalizacion RMSNorm y activaciones GeGLU, siguiendo la linea de la familia Gemma. El modelo base ya viene instruido (sufijo `-it`), por lo que incorpora un ajuste de instrucciones previo de Google.

Hurty Labs ha realizado un fine-tuning adicional sobre este modelo base para la tarea de ordenar y clasificar tickets de reporte de sitios de juegos. No se especifica en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset, si se empleo RLHF/DPO o tecnicas de alineacion adicionales, ni hiperparametros del fine-tuning. Tampoco se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.). La contribucion principal del autor es la especializacion de la tarea y la exportacion a ONNX para `transformers.js`.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 3 270M Instruct.
- Clasificacion y ordenacion de tickets de reporte de sitios de juegos (tarea principal del fine-tuning).
- Ejecucion en navegador y en Node.js mediante `transformers.js` y ONNX Runtime Web.
- Inferencia ligera en CPU, sin requerir GPU.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta vision ni audio (la variante es `gemma3_text`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje de reportes en comunidades de juegos: el modelo puede recibir el texto de un ticket de reporte (conducta, bug, trampas) y devolver una clasificacion u orden de prioridad, aprovechando el fine-tuning especifico de Hurty Labs.
- Moderacion en el navegador: al estar en ONNX y `transformers.js`, se puede ejecutar del lado del cliente para prefiltrar reportes antes de enviarlos al backend, reduciendo carga de servidor y preservando privacidad.
- Extension de navegador para foros o chats de juego: clasificacion en tiempo real de mensajes reportados sin enviar contenido a un servidor externo.
- Pipeline de soporte en Node.js: integracion en un servicio ligero que ordene la cola de tickets por categoria y urgencia antes de la revision humana.
- Prototipado rapido de clasificadores de texto: el modelo sirve como base para experimentar con fine-tuning adicional sobre categorias propias sin requerir GPU.
- Filtrado previo en sistemas de atencion al cliente: descartar o etiquetar tickets irrelevantes antes de pasarlos a un modelo mayor o a un agente humano.
- Educacion y demos: ejemplo de despliegue de un modelo Gemma cuantizado en ONNX dentro de una aplicacion web didactica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 270M de parametros, la inferencia en fp16 requiere aproximadamente 0,5-0,6 GB de VRAM; en int8, alrededor de 0,3 GB. El repositorio de 0,5 GB sugiere pesos en varias precisiones ONNX.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o RTX 3060 ejecutarian el modelo con holgura, aunque el objetivo del formato ONNX es CPU y navegador.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: `transformers.js` (navegador y Node.js), ONNX Runtime Web, ONNX Runtime (CPU/GPU). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI en este repositorio, ya que los pesos estan en ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU y navegador se espera una latencia de decenas a cientos de milisegundos por generacion corta, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hurty-guard-onnx | 270M | No disponible | ONNX (`transformers.js`) | Gemma Terms of Use | Hugging Face |
| google/gemma-3-270m-it | 270M | No disponible en la informacion | Safetensors | Gemma Terms of Use | Hugging Face |
| Qwen2.5-0.5B-Instruct | 500M | 32K (segun model card publica de Qwen) | Safetensors, GGUF | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K (segun model card publica de Hugging Face) | Safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de benchmarks del modelo Hurty Guard para comparar rendimiento. La ventaja diferencial de Hurty Guard es su empaquetado ONNX para `transformers.js` y su especializacion en triaje de tickets de juegos; sus alternativas ofrecen licencias mas permisivas (Apache 2.0) y mayor ecosistema de despliegue (GGUF, llama.cpp).

## Limitaciones y advertencias

- La model card es minima: no se documentan datos de entrenamiento, idiomas, contexto ni evaluacion, lo que dificulta validar su calidad en produccion.
- Riesgo de alucinacion inherente a los modelos generativos de 270M de parametros; para clasificacion conviene restringir la salida a etiquetas cerradas y validar el formato.
- Sesgos: no documentados, pero heredados del modelo base Gemma 3 y del dataset de fine-tuning no publicado.
- Limitaciones de idioma: no se especifican los idiomas soportados; el fine-tuning esta orientado a tickets de sitios de juegos, probablemente en el idioma del dataset de entrenamiento (no confirmado).
- Licencia Gemma Terms of Use: no es una licencia open source permisiva; impone restricciones de uso comercial y obligaciones de atribucion. Revisar los terminos antes de desplegar en produccion.
- El formato ONNX esta pensado para `transformers.js`; para servidores de alto throughput puede ser necesario convertir a otro formato o usar ONNX Runtime directamente.
- Modelo de 270M de parametros: capacidad limitada para razonamiento complejo, contexto largo o tareas fuera de la clasificacion de tickets.
- Sin likes ni comunidad: 0 likes y 242 descargas en el momento de la consulta, lo que indica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/hurtyai/hurty-guard-onnx
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Documentacion de `transformers.js`: https://huggingface.co/docs/transformers.js
