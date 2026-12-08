# ImAXISOG/iris-gemma-4-e2b-it-mlx

## Resumen

Iris Gemma 4 E2B (MLX) es un ajuste fino mediante LoRA del modelo google/gemma-4-E2B-it de Google, desarrollado por ImAXISOG para la aplicación Iris, una app de corrección gramatical y reescritura de tono que se ejecuta en local. El modelo está especializado en dos tareas concretas: corregir ortografía, gramática, mayúsculas y puntuación sin alterar el resto del texto (modo "Fix"), y reescribir mensajes en tonos Professional, Friendly, Shorter, Clearer o Funny conservando todos los puntos y preguntas del original (modo "Tones").

El modelo lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Con 4.799.472.931 parámetros totales y un peso de 3,72 GB en formato MLX de 4 bits (con las capas MLP en 8 bits), está pensado para inferencia en Apple Silicon. La model card indica que fue reemplazado en Iris 0.7.0 por el modelo Fast (Qwen 3.5 2B) como opción por defecto en equipos modestos, y se mantiene disponible para usuarios existentes y uso directo.

La relevancia actual del modelo radica en su enfoque de especialización extrema: no es un modelo de propósito general, sino un corrector y reescritor de textos con un contrato de comportamiento muy definido (no cambiar las palabras del usuario en modo Fix, conservar la estructura en modo Tones). Está publicado bajo licencia Apache 2.0, una versión modificada de la licencia de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B), ajuste fino con LoRA |
| Parametros totales | 4.799.472.931 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group size 64, capas MLP en 8 bits (MLX); existe version GGUF de 2,81 GB |
| Idiomas soportados | en, hi (devanagari), hinglish; salida siempre en ingles |
| Licencia | apache-2.0 (version modificada de la licencia de Gemma 4) |
| Formato de pesos | safetensors (MLX), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un transformer de la familia Gemma 4 con 4.799.472.931 parámetros, y se ha ajustado mediante LoRA para dos tareas de escritura muy acotadas: corrección gramatical y reescritura de tono. La cuantizacion del repo es de 4 bits con group size 64, manteniendo las capas MLP en 8 bits, replicando la copia con quantization-aware training desde la que se entrenó el ajuste. El resultado ocupa 3,72 GB en formato MLX.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card describe el comportamiento esperado del modelo (no alterar el texto en modo Fix, conservar puntos y preguntas en modo Tones) pero no detalla el proceso de entrenamiento más allá del uso de LoRA sobre el modelo base. La especialización es deliberadamente estrecha: el autor indica que el modelo "hace dos trabajos y no está entrenado para nada más".

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación en inglés sin modificar el resto del texto (modo Fix).
- Preservación de formas cortas, jerga y registro informal del usuario en modo Fix; un mensaje sin errores se devuelve sin cambios.
- Reescritura de mensajes en cinco tonos: Professional, Friendly, Shorter, Clearer y Funny (modo Tones).
- Conservación de todos los puntos, de quién hace qué y de las preguntas formuladas como preguntas en las reescrituras.
- Comprensión de hindi en devanagari y hinglish (hindi en caracteres latinos), con salida siempre en inglés.
- Inferencia en local sobre Apple Silicon mediante MLX; existe variante GGUF para Windows y llama.cpp.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de correos y mensajes antes de enviarlos: el modo Fix corrige ortografía y puntuación sin tocar el estilo del usuario, adecuado para profesionales que escriben rápido y quieren revisar sin perder su voz.
- Reescritura de comunicaciones en tono profesional: el modo Tones convierte un borrador informal en un mensaje Professional conservando todos los puntos, útil en atención al cliente o comunicación interna.
- Acortado de textos largos: el tono Shorter condensa mensajes manteniendo la información esencial, aplicable a resúmenes de hilos de correo o notas.
- Clarificación de instrucciones ambiguas: el tono Clearer reescribe mensajes confusos manteniendo las preguntas como preguntas, útil en documentación técnica o mensajes de soporte.
- Adaptación de mensajes para usuarios de hindi y hinglish: el modelo entiende el texto original en devanagari o hinglish y produce la versión en inglés, adecuado para equipos con personal multilingüe en India.
- Integración en aplicaciones de escritura en local: al ejecutarse con MLX en Apple Silicon y con GGUF en Windows, puede incorporarse a editores de texto o clientes de correo sin enviar datos a la nube, lo que resulta relevante por privacidad.
- Generación de variantes de tono para pruebas A/B de comunicación: permite producir varias versiones de un mismo mensaje (Friendly, Funny, Professional) para evaluar cuál funciona mejor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre su propio conjunto de pruebas ciegas "iris-blind-test":

| Tarea | Conjunto de prueba | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 86 |
| Professional and Friendly | Iris blind test, Professional and Friendly (100 respuestas) | would send (%) | 88 |
| Shorter and Clearer | Iris blind test, Shorter and Clearer (100 respuestas) | would send (%) | 86 |
| Funny | Iris blind test, Funny (50 respuestas) | would send (%) | 56 |
| Hindi and Hinglish, Fix (into English) | Iris blind test (82 borradores) | accepted (%) | 71 |
| Hindi and Hinglish, tones (into English) | Iris blind test (240 respuestas) | would send (%) | 47 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,72 GB de pesos en MLX 4 bits; la model card indica 3,6 GB de pico en MLX para el modelo E4B superior, por lo que este E2B debería situarse en torno a esa cifra o por debajo.
- GPU recomendadas: Apple Silicon (MLX) como plataforma principal; para la variante GGUF, CPU o GPU compatibles con llama.cpp.
- Cabe en GPUs de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (la model card sugiere 8 GB o más para los modelos de la gama; este E2B es el modelo "Lighter").
- Opciones de despliegue: MLX (Apple Silicon) para este repo; llama.cpp para la variante GGUF (iris-gemma-4-e2b-it-gguf, 2,81 GB).
- Latencia y throughput: la model card indica que el modelo Fast (Qwen 3.5 2B) es aproximadamente 1,4 veces más rápido que este E2B en Windows 11, sin dar cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Gemma 4 E2B (este modelo) | 4.799.472.931 | no disponible | Correccion y tono, en/hi/hinglish, salida en ingles | apache-2.0 (modificada de Gemma 4) | MLX y GGUF |
| Iris Fast (Qwen 3.5 2B) | no disponible | no disponible | Correccion y tono; reemplaza a E2B como opcion por defecto | no disponible | MLX y GGUF |
| Iris Best quality (Gemma 4 E4B) | no disponible | no disponible | Correccion y tono, mejor calidad, mejor en hindi/hinglish | no disponible | MLX y GGUF |
| Iris Tiny (Qwen 3.5 0.8B) | no disponible | no disponible | Correccion y tono, minima memoria | no disponible | MLX y GGUF |

La model card señala que el modelo Fast (Qwen 3.5 2B) iguala a E2B en inglés (Fix y tonos) con menos de la mitad del tamano de descarga y aproximadamente 1,4 veces la velocidad en Windows 11. Para hindi o hinglish, el autor recomienda el modelo E4B cuando el equipo dispone de 16 GB o más.

## Limitaciones y advertencias

- Modelo especializado: solo realiza corrección y reescritura de tono; no está entrenado para otras tareas de generación.
- Salida siempre en inglés aunque la entrada sea hindi o hinglish, lo que limita su uso en flujos que requieran respuesta en el idioma original.
- El rendimiento en hindi y hinglish es notablemente inferior al de inglés: 71 % de aceptación en corrección y 47 % en tonos, frente a 86-88 % en inglés.
- El tono Funny obtiene solo un 56 % de "would send", el peor resultado de la gama de tonos.
- Los benchmarks son declarados por el autor sobre su propio conjunto de pruebas ciegas y no están verificados de forma independiente.
- Riesgo de alucinación no documentado en la información disponible; el contrato de comportamiento (no cambiar palabras en Fix, conservar puntos en Tones) reduce pero no elimina el riesgo de alteraciones no deseadas.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Licencia Apache 2.0 pero descrita como versión modificada de la licencia de Gemma 4; conviene revisar los términos concretos antes de uso comercial.
- Modelo reemplazado en la aplicación Iris 0.7.0 por Fast (Qwen 3.5 2B); se mantiene por compatibilidad con usuarios existentes.
- Longitud de contexto no disponible, lo que impide planificar su uso en documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version GGUF para Windows y llama.cpp: https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-gguf
- Modelo Fast (Qwen 3.5 2B, MLX): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo Fast (Qwen 3.5 2B, GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Modelo Tiny (Qwen 3.5 0.8B, MLX): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Modelo Tiny (Qwen 3.5 0.8B, GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Modelo Best quality (Gemma 4 E4B, MLX): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo Best quality (Gemma 4 E4B, GGUF): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Coleccion de modelos de escritura Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Aplicacion Iris: https://iris.imabhishek.fyi/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
