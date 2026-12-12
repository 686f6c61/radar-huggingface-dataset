# appppps/Qwen2.5-7B-Instruct-abliterated-v2-Q4_K_M-GGUF

## Resumen

Este repositorio distribuye una cuantizacion GGUF Q4_K_M del modelo Qwen2.5-7B-Instruct en su variante "abliterated v2", publicada originalmente por huihui-ai y convertida a formato GGUF por el usuario appppps (bajo la etiqueta Lumen Models). El modelo base es un transformer decoder-only de Qwen (Alibaba) con 7.615.616.512 parametros, adaptado mediante la tecnica de "abliteration", que elimina direcciones de activacion asociadas al rechazo de peticiones para reducir el comportamiento de censura del modelo original.

La relevancia de esta ficha es practica: ofrece un modelo de 7B en espanol e ingles, con licencia Apache 2.0, empaquetado en un unico archivo GGUF de aproximadamente 4,7 GB, pensado para inferencia local en equipos de consumo con 8-16 GB de RAM. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantizacion de un derivado del Qwen2.5-7B-Instruct, por lo que hereda tanto las capacidades del original como los riesgos de la modificacion.

Es importante subrayar que la model card no aporta datos de entrenamiento, benchmarks ni detalles tecnicos verificables sobre el proceso de abliteration; la informacion disponible es fundamentalmente descriptiva y comercial. Cualquier evaluacion de calidad debe hacerse empiricamente sobre el modelo base Qwen2.5-7B-Instruct y sobre la variante abliterated de huihui-ai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5), segun modelo base; no detallada en la model card |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el Qwen2.5-7B-Instruct original soporta 32.768 tokens, dato no confirmado para este derivado) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB); libreria declarada: transformers |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por herencia del modelo base, se trata de un transformer decoder-only de la familia Qwen2.5, con 7.615.616.512 parametros, afinado para instrucciones (Instruct) y posteriormente modificado por huihui-ai mediante abliteration: una tecnica que identifica y resta direcciones de activacion responsables del comportamiento de rechazo, sin reentrenar los pesos desde cero.

Sobre el proceso de abliteration no se aportan detalles (capas intervenidas, metodologia de calculo de direcciones, datos de calibracion). Tampoco hay informacion sobre el dataset de instrucciones, volumen de tokens, uso de RLHF/DPO ni innovaciones de decodificacion. La cuantizacion Q4_K_M aplicada por appppps reduce el peso a aproximadamente 4,7 GB manteniendo, segun la model card, "casi intacta" la inteligencia del original, afirmacion no respaldada con mediciones.

## Capacidades

- Generacion de texto conversacional multi-turno en espanol e ingles.
- Redaccion creativa, juegos de rol y escritura literaria sin filtros de rechazo (objetivo declarado de la variante abliterated).
- Analisis y resumen de textos complejos.
- Respuesta directa a peticiones que el modelo original rechazaria por politicas de contenido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el Qwen2.5-7B-Instruct original lo soporta, pero no se confirma para este derivado).
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a es y en segun los metadatos.
- Modo thinking, vision o audio: no disponible (no declarado).

## Casos de uso

- Escritura creativa y ficcion sin restricciones: el modelo esta disenado para generar narrativa, dialogos y escenas que el modelo original bloquearia; adecuado para autores que trabajan tematicas adultas o complejas en local.
- Juegos de rol (RP) privados: con 7B parametros y cuantizacion Q4_K_M cabe en 8-16 GB de RAM, lo que permite sesiones locales sin enviar conversaciones a servicios externos.
- Analisis de textos sensibles: investigacion sobre discurso, violencia o contenido extremista donde un modelo censurado se negaria a procesar el material; el contexto de uso debe ser estrictamente de investigacion.
- Asistente personal en espanol offline: tareas de redaccion, resumen y correo en un equipo de consumo mediante LM Studio u Ollama, sin coste de API.
- Pruebas de robustez y red teaming: evaluar como responde un modelo sin alineacion de seguridad ante prompts adversarios, como caso de estudio de las limitaciones de la abliteration.
- Prototipado rapido de aplicaciones conversacionales: al ser un unico archivo GGUF, permite integrar un chatbot en demos locales con llama.cpp u Ollama antes de decidir si se necesita un modelo mayor.
- Generacion de codigo en produccion: no recomendado con la informacion disponible, ya que no se confirman capacidades de tool calling ni calidad de codigo en este derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa aproximadamente 4,7 GB; se recomienda un minimo de 8 GB de RAM/VRAM y 16 GB para comodidad con contexto largo (estimacion basada en el tamano del repo, no en mediciones publicadas).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en A100/H100 el modelo es sobredimensionado para su tamano y quedaria limitado por ancho de banda de memoria.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Faraday (mencionados en la model card); vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| appppps/Qwen2.5-7B-Instruct-abliterated-v2-Q4_K_M-GGUF | 7,6 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Objeto de esta ficha; sin benchmarks publicados |
| huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2 | 7,6 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar; mismo comportamiento esperado con mayor precision |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun documentacion oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Original con alineacion de seguridad; benchmarks publicos por Alibaba |
| Meta Llama 3.1 8B Instruct | 8,0 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mayor y licencia mas restrictiva |

## Limitaciones y advertencias

- La abliteration elimina barreras de rechazo, pero no garantiza la ausencia de contenido danino; el modelo puede generar material ilegal, difamatorio o peligroso y el usuario asume la responsabilidad legal.
- Riesgo elevado de alucinacion: no hay datos de evaluacion de veracidad para este derivado, y la cuantizacion Q4_K_M puede degradar ligeramente la precision respecto al modelo en FP16.
- Sesgos: hereda los sesgos del corpus de entrenamiento de Qwen2.5, sin que se documente ningun proceso de mitigacion adicional.
- Idiomas: solo se declaran es y en; el rendimiento en otras lenguas no esta garantizado.
- Contexto: la model card no especifica la ventana real soportada tras la cuantizacion; conviene verificar empiricamente antes de usarlo con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el modelo exclusivamente para investigacion, literatura creativa, testeo de ciberseguridad y desarrollo local privado; esta restriccion declarativa no modifica la licencia, aunque conviene valorarla.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad; la calidad de la cuantizacion no esta verificada de forma independiente.
- No se confirman capacidades de tool calling ni de agente, por lo que no deberia integrarse en pipelines automatizados que dependan de ellas sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/appppps/Qwen2.5-7B-Instruct-abliterated-v2-Q4_K_M-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2
- Licencia del modelo base: https://huggingface.co/huihui-ai/Qwen2.5-7B-Instruct-abliterated-v2/blob/main/LICENSE
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
