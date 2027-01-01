# arshutsa/arshutsa-llama-2-13b-chat-GGUF

## Resumen

arshutsa/arshutsa-llama-2-13b-chat-GGUF es una cuantizacion en formato GGUF (concretamente Q4_K_M) del modelo Llama 2 13B Chat de Meta, publicada por el usuario arshutsa en el Hub de Hugging Face. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son identicos a los del fichero original de TheBloke/Llama-2-13B-chat-GGUF, y el autor declara explicitamente que solo ha renombrado el fichero y editado la descripcion interna. El repositorio ocupa 7,9 GB y contiene un unico fichero GGUF listo para ejecutarse con llama.cpp y sus derivados.

El modelo base es un transformer denso de 13.015.864.320 parametros con una ventana de contexto de 4096 tokens, entrenado por Meta para generacion de texto y conversacion en ingles. Su relevancia practica es acotada: Llama 2 es una arquitectura de 2023 y, como el propio autor advierte, modelos posteriores del mismo tamano rinden mejor. Su utilidad hoy es fundamentalmente educativa o de compatibilidad con hardware muy modesto, ya que la cuantizacion Q4_K_M reduce el peso a 7,9 GB y permite ejecucion local en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 2, decoder-only) |
| Parametros totales | 13.015.864.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el repo) |
| Idiomas soportados | Ingles |
| Licencia | Llama 2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es meta-llama/Llama-2-13b-chat-hf, un transformer decoder-only denso de aproximadamente 13.000 millones de parametros, con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y RoPE para el codificado posicional. La variante "chat" de Llama 2 fue ajustada por Meta tras el preentrenamiento mediante tecnicas de ajuste supervisado y optimizacion con retroalimentacion humana (RLHF), orientada a seguir instrucciones y mantener conversaciones de varios turnos. El numero exacto de tokens de entrenamiento, la composicion del dataset y los detalles del pipeline de RLHF no se recogen en la informacion disponible.

La contribucion de este repositorio concreto es unicamente la cuantizacion a GGUF Q4_K_M, heredada de TheBloke/Llama-2-13B-chat-GGUF. La cuantizacion K_M de llama.cpp aplica un esquema de cuantizacion mixto por bloque con 4 bits de precision en la mayoria de tensores, lo que reduce el tamano de aproximadamente 26 GB en fp16 a 7,9 GB con una perdida de calidad moderada. No hay innovaciones tecnicas adicionales ni entrenamiento posterior; el autor lo indica de forma explicita en la model card.

## Capacidades

- Generacion de texto en ingles y respuesta a instrucciones en formato conversacional.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas sencillas, con fiabilidad limitada.
- Soporte de conversaciones multi-turno dentro de la ventana de 4096 tokens.
- Integracion con el formato de prompt de chat de Llama 2 (chat_format="llama-2" en llama-cpp-python).
- Compatibilidad con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- No dispone de soporte de vision, audio, tool calling nativo ni modo de razonamiento explicito.

## Casos de uso

- Prototipado local de asistentes conversacionales en ingles: el fichero GGUF de 7,9 GB se carga directamente con llama-cpp-python o llama.cpp y permite probar un chatbot en un PC sin GPU dedicada, util para experimentar con integracion de prompts antes de migrar a un modelo mayor.
- Educacion y aprendizaje sobre cuantizacion: el repositorio ilustra como se distribuye un modelo cuantizado en GGUF, con un ejemplo reproducible de inferencia via `Llama.from_pretrained` y `chat_format="llama-2"`.
- Inferencia en hardware con poca VRAM o solo CPU: al ocupar 7,9 GB, puede ejecutarse en equipos con 8 GB de RAM o VRAM, o repartir capas entre CPU y GPU con `n_gpu_layers` en llama.cpp.
- Generacion de texto offline en entornos aislados: al ser un unico fichero GGUF autocontenido, es sencillo transferirlo a maquinas sin acceso a internet y ejecutarlo con Ollama (mediante importacion de GGUF) o llama.cpp.
- Evaluacion comparativa de calidad frente a modelos actuales: sirve como linea base para medir cuanto han mejorado los modelos de 13B posteriores en tareas de instrucciones y chat.
- Pruebas de integracion en pipelines con motores compatibles con GGUF: llama.cpp, llamafile o servidores ligeros que consumen el formato, para validar el bucle de peticion-respuesta con el formato de chat de Llama 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y el autor solo indica cualitativamente que modelos posteriores del mismo tamano suelen funcionar mejor.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 8 GB para cargar el fichero Q4_K_M completo (7,9 GB de pesos) mas overhead de contexto; con 4096 tokens de contexto se recomienda disponer de 8-10 GB.
- GPU recomendadas para carga completa: cualquier GPU con 8 GB o mas de VRAM (RTX 3060/3070/4060/4070, RTX 4090, A10, L4); A100 o H100 no aportan ventaja practica a esta cuantizacion.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas de VRAM; tambien puede ejecutarse por capas mixtas CPU/GPU o integramente en CPU.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama (importando el GGUF), llamafile, y servidores compatibles con el formato GGUF; vLLM y TGI no estan indicados para este fichero GGUF.
- Latencia y throughput: no disponible (no se han publicado mediciones en el repositorio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| arshutsa/arshutsa-llama-2-13b-chat-GGUF | 13,0 B | 4096 | GGUF Q4_K_M | Llama 2 Community | Copia renombrada de TheBloke |
| TheBloke/Llama-2-13B-chat-GGUF | 13,0 B | 4096 | GGUF (multiples cuantizaciones) | Llama 2 Community | Fuente original de la conversion |
| meta-llama/Llama-2-13b-chat-hf | 13,0 B | 4096 | safetensors fp16 | Llama 2 Community | Pesos originales sin cuantizar |
| Llama 3.1 8B Instruct | 8,0 B | 131.072 | safetensors/GGUF | Llama 3.1 Community | Generacion posterior, mejor rendimiento |

## Limitaciones y advertencias

- Modelo de 2023: el propio autor advierte de que modelos mas recientes del mismo tamano rinden mejor; no es recomendable para nuevos desarrollos en produccion.
- Riesgo de alucinacion: la model card señala explicitamente que puede dar respuestas incorrectas con seguridad; conviene verificar hechos importantes.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto limitado a 4096 tokens, muy inferior a los 128k o mas de modelos actuales.
- Licencia Llama 2 Community: uso comercial permitido con condiciones (notificacion, politica de uso aceptable y restricciones para empresas con mas de 700 millones de usuarios mensuales); revisar el texto de la licencia antes de desplegar.
- Cuantizacion Q4_K_M: introduce perdida de calidad frente a fp16, especialmente en tareas sensibles a precision como matematicas o codigo.
- Repositorio de terceros sin reproducibilidad verificada: el autor declara que los pesos son identicos al original, pero no se incluyen hashes ni verificacion de integridad.
- Bajo uso en el Hub (0 descargas, 1 like en el momento de la ficha): no hay comunidad ni soporte detras del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arshutsa/arshutsa-llama-2-13b-chat-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-2-13b-chat-hf
- Conversion GGUF original: https://huggingface.co/TheBloke/Llama-2-13B-chat-GGUF
