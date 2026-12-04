# ImAXISOG/iris-gemma-4-e2b-it-mlx

## Resumen

Iris Gemma 4 E2B (MLX) es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de corrección gramatical y reescritura de tono que se ejecuta en el dispositivo. El modelo está especializado en dos tareas concretas: corregir ortografía, gramática, mayúsculas y puntuación sin alterar el estilo original del usuario, y reescribir mensajes en distintos tonos (profesional, amistoso, más breve, más claro o divertido). Con 4.799 millones de parámetros totales y un tamaño de repositorio de 3,8 GB en formato MLX cuantizado a 4 bits, está diseñado para funcionar en Apple Silicon con un consumo de memoria moderado.

El modelo lee inglés, hindi (en escritura devanagari) e hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Se distribuye bajo licencia Apache 2.0, una versión modificada de la licencia Gemma 4, y está disponible tanto en formato MLX (para Mac) como en GGUF (para Windows y llama.cpp). Su relevancia actual radica en que representa un caso de uso muy específico de ajuste fino: un modelo pequeño y especializado que prioriza la fidelidad al texto original sobre la creatividad, algo poco habitual en los modelos de propósito general.

Cabe señalar que, según la propia model card, este modelo ha sido reemplazado en la aplicación Iris 0.7.0 por Fast (Qwen 3.5 2B), que iguala su rendimiento en inglés con menos de la mitad del tamaño de descarga y aproximadamente 1,4 veces más velocidad en Windows 11. El repositorio se mantiene para usuarios existentes y para uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), ajuste fino con LoRA |
| Parametros totales | 4.799.472.931 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64) con capas MLP a 8 bits; version GGUF disponible |
| Idiomas soportados | Ingles, hindi (devanagari), hinglish (entrada); salida solo en ingles |
| Licencia | Apache 2.0 (version modificada de la licencia Gemma 4) |
| Formato de pesos | safetensors (MLX), GGUF (version alternativa) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 E2B de Google, un transformer de 4.799 millones de parametros, y se ha ajustado mediante LoRA (Low-Rank Adaptation) sobre el checkpoint instructivo original (google/gemma-4-E2B-it). El ajuste fino esta orientado exclusivamente a dos tareas de escritura: correccion gramatical (Fix) y reescritura de tono (Tones). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion del repositorio MLX es de 4 bits con group size 64, manteniendo las capas MLP en 8 bits, lo que coincide con la copia quantization-aware desde la que se entreno. Esta configuracion busca preservar la calidad en las tareas especializadas mientras reduce el peso del modelo a 3,72 GB. La version GGUF ocupa 2,81 GB y esta pensada para Windows y llama.cpp.

## Capacidades

- Correccion gramatical y ortografica (Fix): corrige ortografia, gramatica, mayusculas y puntuacion sin alterar el vocabulario, las abreviaturas, el slang ni la voz casual del usuario. Un mensaje sin errores se devuelve sin cambios.
- Reescritura de tono (Tones): reescribe un mensaje en cinco estilos predefinidos (Professional, Friendly, Shorter, Clearer, Funny), conservando todos los puntos, quien hace que y las preguntas formuladas como preguntas.
- Multilingue en entrada: comprende ingles, hindi en devanagari e hinglish (hindi transcrito a caracteres latinos).
- Salida monolingue: responde siempre en ingles, independientemente del idioma de entrada.
- Generacion de texto conversacional: pipeline text-generation con soporte para conversaciones.
- Ejecucion en dispositivo: optimizado para Apple Silicon mediante MLX y para Windows mediante GGUF.
- No se ha documentado soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Correccion de correos electronicos en entornos profesionales: el modelo aplica Fix para eliminar errores ortograficos y de puntuacion sin reescribir el mensaje, preservando el tono y las abreviaturas del autor, lo que resulta adecuado para comunicaciones internas rapidas.
- Reescritura de mensajes para atencion al cliente: con el tono Professional, el modelo transforma borradores internos en respuestas formales manteniendo intactos los datos concretos (quien hace que, plazos, preguntas), reduciendo el riesgo de introducir informacion nueva.
- Adaptacion de mensajes para equipos distribuidos: el tono Friendly permite suavizar instrucciones o feedback sin perder precision, util en herramientas de mensajeria de equipo donde el tono escrito puede malinterpretarse.
- Sintesis de comunicaciones largas: el tono Shorter condensa mensajes extensos conservando todos los puntos y preguntas, apropiado para resumenes de hilos de correo o notas de reunion.
- Clarificacion de instrucciones ambiguas: el tono Clearer reescribe instrucciones tecnicas o procedimientos para eliminar ambiguedades, manteniendo las preguntas como preguntas, lo que encaja en documentacion de soporte o base de conocimiento.
- Normalizacion de texto hinglish a ingles: el modelo acepta entradas en hindi y hinglish y las devuelve en ingles, lo que facilita la comunicacion de equipos con miembros que escriben en estas variantes hacia interlocutores angloparlantes.
- Integracion en editores de texto y apps de mensajeria: al ser un modelo de 3,72 GB en MLX y funcionar en Apple Silicon, puede integrarse como funcion local de correccion y reescritura sin enviar el texto a la nube, lo que resulta relevante por privacidad.
- Generacion de variantes de tono para pruebas A/B: el tono Funny, aunque con menor tasa de aceptacion (56 %), permite generar alternativas desenfadadas para campanas o comunicaciones internas informales.

## Benchmarks y rendimiento

Los resultados proceden de la model card del autor y corresponden a pruebas ciegas denominadas "Iris blind test". No estan verificados de forma independiente.

| Tarea | Conjunto de prueba | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 86 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 88 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 86 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 56 |
| Hindi and Hinglish, Fix (into English) | Iris blind test (82 borradores) | accepted (%) | 71 |
| Hindi and Hinglish, tones (into English) | Iris blind test (240 respuestas) | would send (%) | 47 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3,72 GB para la version MLX 4-bit (group size 64, MLP a 8 bits); aproximadamente 5,5 GB de working set para la version GGUF de 4,58 GB de descarga.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) para la version MLX. Para la version GGUF, cualquier GPU compatible con llama.cpp en Windows.
- Cabe en GPU de consumo: si, en Mac con 8 GB o mas de memoria unificada (la model card recomienda 16 GB o mas para la version de mayor calidad E4B; para este E2B, 8 GB es suficiente segun el tamano del repositorio).
- Opciones de despliegue: MLX (Apple Silicon), llama.cpp (version GGUF), y potencialmente Ollama si se importa el GGUF. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: la model card indica que el modelo sucesor Fast (Qwen 3.5 2B) es aproximadamente 1,4 veces mas rapido en Windows 11, pero no se proporcionan cifras absolutas de latencia o tokens por segundo para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-gemma-4-e2b-it-mlx (este modelo) | 4.799 M | no disponible | English Fix 86 %, Professional 88 %, Hindi Fix 71 % | Apache 2.0 (mod. Gemma 4) | Hugging Face, MLX y GGUF |
| iris-qwen-3.5-2b-mlx (Fast) | no disponible (Qwen 3.5 2B) | no disponible | Iguala a E2B en ingles segun la model card | no disponible en la informacion | Hugging Face, MLX y GGUF |
| iris-gemma-4-e4b-it-mlx (Best quality) | no disponible (Gemma 4 E4B) | no disponible | Mejor calidad que E2B segun la model card | Apache 2.0 (mod. Gemma 4) | Hugging Face, MLX y GGUF |
| google/gemma-4-E2B-it (base) | 4.799 M | no disponible | Sin ajuste especifico para Fix/Tones | Gemma 4 | Hugging Face |

La model card indica que Fast (Qwen 3.5 2B) reemplaza a este modelo como opcion por defecto en Iris 0.7.0 por su menor tamano y mayor velocidad, y que Best quality (E4B) ofrece mejor rendimiento, especialmente en hindi y hinglish.

## Limitaciones y advertencias

- Modelo especializado: solo realiza dos tareas (Fix y Tones); no es adecuado para generacion abierta, razonamiento general, codigo ni matematicas.
- Salida solo en ingles: aunque comprende hindi y hinglish, siempre responde en ingles, lo que limita su uso en flujos que requieran salida en otros idiomas.
- Rendimiento limitado en hindi y hinglish: la tasa de aceptacion en Fix cae al 71 % y en tonos al 47 %, muy por debajo de los resultados en ingles.
- Tono Funny con baja aceptacion: solo el 56 % de las respuestas se considerarian enviables, por lo que no es fiable para produccion sin revision humana.
- Riesgo de alucinacion: aunque el modelo esta disenado para no cambiar el contenido, no se documentan garantias formales; en reescrituras de tono podria introducir variaciones no deseadas.
- Licencia: Apache 2.0 con modificaciones de la licencia Gemma 4; es necesario revisar los terminos adicionales de Gemma 4 para uso comercial.
- Modelo reemplazado: la propia model card indica que ha sido sustituido por Fast (Qwen 3.5 2B) en la aplicacion Iris, lo que sugiere que no recibira mejoras futuras.
- Sin datos de sesgos: no se ha publicado informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta planificar su uso con textos largos.
- Benchmarks no verificados: todos los resultados proceden del autor y no han sido validados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version GGUF: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Modelo sucesor Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo de mayor calidad (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Coleccion de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
