# dgwebsite/bolgujju-gemma3-tutor-gguf

## Resumen

BolGujju Guru es un ajuste fino (fine-tuning) del modelo google/gemma-3-1b-it orientado a la ensenanza de ingles e hindi a hablantes nativos de guyarati. Lo desarrolla el usuario dgwebsite para integrarlo en BolGujju, una aplicacion Android de aprendizaje bilingue que funciona sin conexion. El modelo se distribuye en formato GGUF cuantizado (Q4_K_M, 768,7 MB) para su ejecucion en dispositivos moviles mediante llama.cpp y llama.rn.

El problema que aborda es concreto: los modelos byte-BPE tokenizan el guyarati y el devanagari de forma muy ineficiente, lo que degrada la ortografia y los diacriticos. Al partir de Gemma 3, con un vocabulario SentencePiece de 262k tokens, el autor afirma que la tokenizacion del guyarati mejora 3,2 veces (12 subtokens frente a 38 fragmentos de bytes). El modelo tiene 999.885.952 parametros y una ventana de contexto no especificada en la informacion disponible.

Es relevante en el nicho de la IA en el dispositivo (on-device) para lenguas de la India: demuestra que un modelo de ~1B puede cubrir traduccion trilingue, correccion gramatical y entrenamiento de pronunciacion en un telefono Android con 3 GB o mas de RAM, sin conexion a internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), ajuste fino de google/gemma-3-1b-it |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado, 768,7 MB); otras variantes GGUF no disponibles |
| Idiomas soportados | Guyarati (gu), hindi (hi), ingles (en) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 0,8 GB |
| Modelo base | google/gemma-3-1b-it |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 en su variante de 1B parametros: un transformer decoder-only denso con atencion por cabezas y normalizacion RMSNorm, adaptado por Google para instrucciones. El ajuste fino lo realiza el autor sobre la version instruct (it) del modelo base, aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion tecnica destacable es el uso del vocabulario de 262k tokens de Gemma, que reduce de forma sustancial la fragmentacion del guyarati y el devanagari en comparacion con modelos byte-BPE. El prompt de sistema del modelo define un rol de tutor trilingue con instrucciones explicitas de responder en ingles correcto, explicaciones en guyarati Unicode puro, transcripcion fonetica en escritura guyarati y equivalentes en devanagari. La publicacion se limita a pesos GGUF; no se documentan checkpoints en safetensors del ajuste.

## Capacidades

- Traduccion bidireccional guyarati-ingles-hindi de uso cotidiano, con devanagari limpio y guyarati natural.
- Correccion gramatical del ingles con explicacion en guyarati (y equivalente en hindi): tiempos verbales, formas V1/V2/V3, articulos (a/an/the), preposiciones (since/for/in/on/at) y concordancia sujeto-verbo.
- Entrenador de pronunciacion fonetica: transcribe frases en ingles y hindi a escritura guyarati para facilitar la lectura a principiantes.
- Roleplay conversacional: dialogos de mercado, visita a casa, medico, banco/UPI, entrevista de trabajo y viajes.
- Ejercicios estructurados: preguntas tipo test de gramatica, rellenar huecos y homonimos.
- Generacion de texto conversacional multi-turno con el formato de chat de Gemma 3 (etiquetas start_of_turn y end_of_turn).
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agente multi-paso: no documentadas.
- Vision y audio: no disponibles (es un modelo de texto).

## Casos de uso

- Aplicacion movil de aprendizaje de idiomas sin conexion: el modelo corre en llama.rn sobre Android con 3 GB o mas de RAM, lo que permite a la app de BolGujju ofrecer tutorizacion en zonas con conectividad limitada o nula.
- Correccion gramatical en el aula: un estudiante escribe "I going to market yesterday" y el modelo devuelve la correccion, la explicacion del error de tiempo verbal en guyarati y el equivalente en hindi, sirviendo como material de refuerzo autonomo.
- Practica de pronunciacion: el modelo convierte frases en ingles a transcripcion fonetica en escritura guyarati, de modo que un principiante puede leer en voz alta sin conocer el alfabeto latino.
- Simulacion de conversaciones cotidianas: dialogos guiados de mercado, banco/UPI o entrevista de trabajo permiten ensayar situaciones reales antes de enfrentarse a ellas.
- Traduccion de apoyo en atencion al ciudadano: traduccion guyarati-hindi-ingles de mensajes breves en ventanillas, comercios o consultas sanitarias donde no hay interprete disponible.
- Generacion de ejercicios y material didactico: el modelo produce preguntas de gramatica, huecos y homonimos que un profesor puede revisar y reutilizar en clase.
- Asistente de bajo coste en dispositivos economicos: al caber en 768,7 MB cuantizado, permite desplegar un tutor trilingue en telefonos de gama baja sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la comparacion cualitativa de tokenizacion (12 subtokens de guyarati frente a 38 fragmentos de bytes en modelos byte-BPE, una mejora de 3,2 veces) y el tamano del fichero cuantizado.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M ocupa 768,7 MB; se recomienda al menos 3 GB de RAM en el dispositivo, segun el autor, para ejecucion holgada.
- GPU recomendadas: no aplica para el caso de uso principal (movil). En escritorio, cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutar el modelo con holgura, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM en cuantizacion Q4_K_M; en CPU funciona en telefonos Android de gama media.
- Opciones de despliegue: llama.cpp y llama.rn (integracion movil); Ollama y otros runners compatibles con GGUF son viables, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BolGujju Guru (este modelo) | ~1B | No disponible | gu, hi, en | Gemma | GGUF |
| google/gemma-3-1b-it | ~1B | No disponible | Multilingue | Gemma | Safetensors, GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32k (segun documentacion del modelo) | Multilingue | Apache 2.0 | Safetensors, GGUF |

Frente al gemma-3-1b-it original, este ajuste anade especializacion en guyarati e hindi y un formato de tutor, a costa de perder generalidad. Frente a Qwen2.5-1.5B-Instruct, ofrece menor tamano y licencia mas restrictiva (Gemma frente a Apache 2.0), pero esta especificamente entrenado para el caso de uso trilingue. No se dispone de datos de benchmarks que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3 hereda los sesgos del modelo base.
- Riesgo de alucinacion: el prompt de sistema pide explicitamente "nunca adivinar texto ilegible", lo que sugiere que el modelo puede inventar contenido ante entradas ambiguas o mal transcritas.
- Limitaciones de contexto e idioma: la ventana de contexto no esta publicada; el modelo solo cubre guyarati, hindi e ingles, y su calidad fuera de ese dominio no esta evaluada.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos antes de un despliegue en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evaluaciones independientes publicadas; conviene validar la calidad en el dominio propio antes de usarlo.
- Formato: solo se publican pesos GGUF; no hay checkpoints en safetensors del ajuste para reentrenamiento o evaluacion con otras herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dgwebsite/bolgujju-gemma3-tutor-gguf
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama.rn: https://github.com/mybigday/llama.rn
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
