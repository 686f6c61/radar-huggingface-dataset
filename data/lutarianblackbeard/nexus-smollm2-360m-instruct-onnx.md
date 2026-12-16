# LutarianBlackBeard/nexus-smollm2-360m-instruct-onnx

## Resumen

NEXUS es un ajuste fino mediante LoRA de SmolLM2-360M-Instruct (HuggingFaceTB), destilado a partir de un Qwen2.5-0.5B tambien ajustado, y exportado a ONNX con cuantizacion de 4 bits para ejecutarse en el navegador con transformers.js. Lo publica el usuario LutarianBlackBeard y su proposito no es la conversacion general, sino reescribir respuestas ya aprobadas de un sitio web (el portfolio de Ratul Chakraborty) para adaptarlas a la pregunta del visitante, siempre a partir del contenido del propio sitio.

El modelo tiene 360 millones de parametros, un unico idioma (ingles) y una licencia Apache 2.0. Su relevancia radica en el enfoque: un modelo de menos de 250 MB en disco, ejecutable en WebGPU y WebAssembly, con un pipeline de verificacion externo (comprobacion de respuestas y un fact-checker NLI DeBERTa-v3) que filtra cada salida antes de mostrarla al usuario. Es un ejemplo de diseno para despliegue en el dispositivo con control estricto de fidelidad factual.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct), ajuste LoRA fusionado y exportado a ONNX |
| Parametros totales | 360 millones (modelo base SmolLM2-360M-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MatMulNBits asimetrico, block size 32) con escalas fp16; tabla de embeddings empaquetada en bytes de 4 bits; variante `q4f16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`, ~238 MB); tokenizer y config incluidos; tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros, y se ajusta con LoRA. Posteriormente se fusiona y se exporta a ONNX con pesos de 4 bits (MatMulNBits asimetrico, block size 32, escalas fp16) y una tabla de embeddings empaquetada en bytes de 4 bits que se desempaqueta con operaciones ONNX estandar, lo que permite cargarlo tanto en el backend WebGPU como en WebAssembly de onnxruntime-web. La carga se realiza con `dtype: "q4f16"`.

El entrenamiento se basa en destilacion de conocimiento: 742 reescrituras generadas por el modelo profesor (un Qwen2.5-0.5B ajustado previamente para el mismo sitio) a partir de 338 preguntas derivadas del contenido publico del sitio. Solo se conservaron las respuestas que pasaban la comprobacion de respuesta del sitio, en las que un fact-checker NLI DeBERTa-v3 encontraba soporte para cada frase en la respuesta original, y que cubrian al menos el 60 % de esa respuesta. No se usaron datos privados. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reescritura de respuestas: reformula una respuesta aprobada del sitio para adaptarla a la pregunta del visitante, manteniendo el contenido factual de la fuente.
- Generacion de texto en ingles, orientada a un dominio cerrado (contenido del portfolio del autor).
- Ejecucion en el navegador mediante transformers.js sobre ONNX, con soporte para los backends WebGPU y WebAssembly de onnxruntime-web.
- Integracion en un asistente on-device con verificacion posterior de cada salida (comprobacion de respuesta y fact-checker NLI).
- No es un modelo de chat general: no esta disenado para responder de memoria ni para elegir acciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Asistente de portfolio web en el navegador: el modelo reescribe en el cliente la respuesta aprobada que selecciona el sitio, de modo que el visitante recibe una respuesta adaptada a su pregunta sin enviar datos a un servidor y con un peso de ~238 MB.
- Reescritura con control de fidelidad: en cualquier flujo donde exista una respuesta canonica verificada y se quiera variar la formulacion segun la pregunta, el modelo actua como parafraseador condicionado, y un verificador NLI externo descarta las salidas no soportadas.
- Despliegue en dispositivos con recursos limitados: al caber en WebGPU y WebAssembly, es adecuado para entornos sin GPU dedicada o con restricciones de privacidad, donde no se quiere depender de una API remota.
- Filtrado y sustitucion de respuestas: el sitio muestra su propia respuesta cuando la salida del modelo no supera la comprobacion, lo que permite usarlo como capa de reformulacion con fallback determinista.
- Prototipado de pipelines de destilacion: sirve como referencia para destilar un modelo profesor de ~0,5B a un alumno de 360M con LoRA y exportarlo a ONNX cuantizado para inferencia en el cliente.
- Evaluacion de tecnicas de cuantizacion ONNX: el uso de MatMulNBits 4 bits con escalas fp16 y embeddings empaquetados en 4 bits es un caso practico para medir compatibilidad entre WebGPU y WebAssembly.

## Benchmarks y rendimiento

Resultados publicados en la model card para este archivo:

| Test | Preguntas | Mostradas | Mostradas y fieles | Frase no soportada mostrada |
|---|---|---|---|---|
| Test final congelado (nuevas formulaciones, 45 sobre proyectos excluidos del entrenamiento) | 231 | 95,2 % | 94,4 % | 0,9 % |
| Sonda coloquial ("TL;DR on X?", "nuts and bolts") | 182 | 96,7 % | 92,9 % | 3,8 % |

Comparacion indicada en la model card: el modelo Qwen2.5-0.5B de 775 MB al que sustituye obtiene en el mismo test final 87,0 % / 86,1 % / 0,9 %. La mayoria de los fallos restantes son frases de apertura vagas ("Here's how X works step-by-step.") y no hechos inventados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo ONNX ocupa ~238 MB con pesos de 4 bits, por lo que el consumo de memoria es del orden de cientos de MB.
- GPU recomendadas: no se especifican modelos concretos; el modelo esta pensado para ejecutarse en el navegador con WebGPU o WebAssembly.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 360M con cuantizacion de 4 bits; no se detallan modelos concretos.
- Opciones de despliegue: transformers.js con onnxruntime-web (backends WebGPU y WebAssembly), carga con `dtype: "q4f16"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test final | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEXUS (este modelo, ONNX q4f16) | 360M | No disponible | 95,2 % mostradas / 94,4 % fieles / 0,9 % no soportadas | Apache 2.0 | Hugging Face, ~238 MB |
| Qwen2.5-0.5B ajustado (modelo al que sustituye) | 500M | No disponible | 87,0 % / 86,1 % / 0,9 % | No disponible en la informacion | Hugging Face, 775 MB |
| SmolLM2-360M-Instruct (modelo base) | 360M | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo pequeno: puede anadir relleno o combinar mal detalles; por eso el sitio verifica cada respuesta y nunca le permite elegir acciones.
- Solo ingles: no soporta otros idiomas.
- Dominio cerrado: solo responde a preguntas sobre el sitio del autor; no es un modelo de chat general ni responde de memoria.
- Riesgo de alucinacion mitigado por verificacion externa, pero no eliminado: la sonda coloquial muestra un 3,8 % de frases no soportadas mostradas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios); no se documentan restricciones adicionales.
- Dependencia de infraestructura: el uso previsto requiere transformers.js y onnxruntime-web, y el rendimiento depende del soporte de WebGPU o WebAssembly del navegador.
- Sin datos publicados de contexto maximo, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LutarianBlackBeard/nexus-smollm2-360m-instruct-onnx
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
