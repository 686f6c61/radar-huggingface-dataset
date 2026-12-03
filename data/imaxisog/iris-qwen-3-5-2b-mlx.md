# ImAXISOG/iris-qwen-3.5-2b-mlx

## Resumen

Iris Qwen 3.5 2B (MLX) es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de escritura y corrección gramatical que se ejecuta en local sobre el dispositivo del usuario. El modelo no es un asistente conversacional de propósito general: está entrenado específicamente para dos tareas de escritura, la corrección de textos ("Fix") y la reescritura con tono controlado ("Tones": Professional, Friendly, Shorter, Clearer, Funny), y está pensado para funcionar en equipos con 4-8 GB de RAM.

Con 1.881.825.088 parámetros totales (aproximadamente 1,88 mil millones), se distribuye cuantizado en 4 bits (group size 64) con un peso de 1,08 GB, lo que lo sitúa en la franja de modelos pequeños orientados a inferencia on-device. Lee inglés, hindi en devanagari y hinglish (hindi escrito con caracteres latinos), pero siempre responde en inglés. Su relevancia actual radica en que sustituye a modelos más pesados (Gemma 4 E2B) como opción por defecto en equipos de 8 GB, manteniendo una calidad comparable en escritura inglesa con una huella de memoria notablemente menor.

La versión documentada es la v0.8.0, que introduce un modo de corrección "edit-only" híbrido basado en tokens de control (`✓` para borradores limpios y `§k` para fragmentos modificados), diseñado para acelerar la inferencia en CPU x86 con AVX2. La licencia es Apache 2.0, aunque el autor la describe como una versión modificada de Qwen 3.5 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B), ajuste fino con LoRA |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en MLX; Q6_K en la variante GGUF |
| Idiomas soportados | en, hi (devanagari), hinglish; salida siempre en inglés |
| Licencia | Apache 2.0 (versión modificada de Qwen 3.5 2B) |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |
| Tamano del repositorio | 2,1 GB (pesos 4-bit: 1,08 GB) |
| Libreria de inferencia | MLX |
| Modelo base | Qwen/Qwen3.5-2B |
| Version documentada | v0.8.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros, y se ajusta mediante LoRA para especializarlo en dos tareas concretas de edición de texto. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el autor solo indica que el ajuste se realizó con LoRA sobre el modelo base.

La innovación técnica destacable de la versión v0.8.0 es el modo "Hybrid Edit-only Fix", entrenado con datos balanceados de corrección edit-only y de tono. En este esquema, un borrador sin errores devuelve un único token `✓` (lo que acelera la respuesta entre 4,0 y 4,7 veces en borradores largos y limpios sobre CPU x86 AVX2), mientras que un borrador con errores localizados emite únicamente las líneas del fragmento modificado con el prefijo `§k` (2,2 a 2,3 veces más rápido en borradores largos con un solo error). Este diseño reduce el número de tokens generados y, por tanto, la latencia en hardware modesto. No se detalla si el entrenamiento incluyó fases de alineación adicionales más allá del ajuste supervisado.

## Capacidades

- Corrección de textos ("Fix"): corrige ortografía, gramática, mayúsculas y puntuación sin alterar el resto del contenido; conserva formas abreviadas, jerga y registro informal del original.
- Detección de borradores limpios: devuelve un único token `✓` cuando no hay errores, sin reescribir el texto.
- Corrección localizada: emite solo los fragmentos modificados con el prefijo `§k`, lo que reduce la salida generada.
- Reescritura con tono ("Tones"): transforma un mensaje a Professional, Friendly, Shorter, Clearer o Funny, preservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Multilingüe de entrada: comprende inglés, hindi en devanagari y hinglish; la salida es siempre en inglés.
- Generación de texto conversacional (pipeline text-generation), aunque el entrenamiento está orientado a las tareas de escritura descritas.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Corrección gramatical en local para procesadores de texto: el modelo cabe en 1,08 GB de pesos y 1,4 GB de pico en MLX, por lo que puede integrarse en una app de escritorio que corrija borradores sin enviar datos a la nube.
- Reescritura de correos profesionales: dado un borrador informal, el tono Professional reescribe el mensaje conservando los puntos y las preguntas, útil en clientes de correo con asistencia integrada.
- Acortado de mensajes para chats y SMS: el tono Shorter condensa el texto manteniendo la información esencial, adecuado para apps de mensajería con límites de longitud.
- Clarificación de instrucciones técnicas: el tono Clearer reorganiza frases ambiguas en documentación interna o tickets de soporte, manteniendo las preguntas como preguntas.
- Normalización de hinglish a inglés: lectura de mensajes escritos en hindi transliterado y devolución de una versión corregida en inglés, útil en equipos con personal multilingüe en India.
- Asistencia de escritura en equipos de 4-8 GB: al ejecutarse en CPU x86 con AVX2 (GGUF Q6_K, 1,21 GB) o en Apple Silicon (MLX), permite desplegar corrección y tono en portátiles antiguos o equipos de gama baja sin GPU dedicada.
- Preprocesado de textos antes de su publicación: filtro de calidad que corrige borradores y detecta textos ya limpios con el token `✓` antes de enviarlos a un CMS o a un revisor humano.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (test ciego propio "Iris blind test", no verificado de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 74 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 75 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 62 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 26 |
| Hindi and Hinglish, Fix (hacia ingles) | Iris blind test (82 borradores) | accepted (%) | 49 |
| Hindi and Hinglish, tones (hacia ingles) | Iris blind test (120 respuestas) | would send (%) | 16 |

Datos adicionales aportados por el autor: en una comparación ciega cara a cara sobre 250 elementos de Fix y tono en inglés, este modelo empató con Gemma 4 E2B (174/250 cada uno) y lo superó en Shorter + Clearer (+5 puntos), con una velocidad 1,4 veces mayor en Windows 11 y la mitad de espacio en disco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,4 GB de pico en MLX (1,08 GB de descarga); 1,53-1,58 GB de working set en Windows 11 con GGUF Q6_K (1,21 GB de descarga).
- GPU recomendadas: no requiere GPU dedicada; está optimizado para Apple Silicon (MLX) y para CPU x86 con AVX2 (GGUF).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM libre, aunque el diseño prioriza CPU y Apple Silicon.
- Opciones de despliegue: MLX (formato nativo del repositorio), llama.cpp con el repositorio GGUF asociado; no se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no se publican cifras absolutas; el autor indica aceleraciones relativas de 4,0-4,7× en borradores limpios largos y 2,2-2,3× en borradores con un error localizado sobre CPU x86 AVX2, y 1,4× más rápido que Gemma 4 E2B en Windows 11.
- Equipos objetivo: PCs Windows de 4-8 GB, portátiles antiguos y Macs de 8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-qwen-3.5-2b-mlx (este) | ~1,88 B | no disponible | 1,4 GB (MLX) / 1,53-1,58 GB (GGUF Win 11) | Apache 2.0 | MLX y GGUF |
| iris-gemma-4-e2b-it-mlx | no disponible | no disponible | 2,8-3,8 GB (referencia del autor) | no disponible | MLX y GGUF |
| iris-qwen-3.5-0.8b-mlx | no disponible (~0,8 B) | no disponible | 0,87 GB (MLX) / 0,79-0,85 GB (GGUF Win 11) | no disponible | MLX y GGUF |
| iris-gemma-4-e4b-it-mlx | no disponible | no disponible | 3,6 GB (MLX) / ~5,5 GB (GGUF) | no disponible | MLX y GGUF |

El autor sitúa este modelo como la opción "Fast" por defecto para equipos de 8 GB, con calidad comparable a Gemma 4 E2B en escritura inglesa y una huella de memoria tres veces menor y disco 2,2 veces menor. Para máxima calidad recomienda Gemma 4 E4B; para equipos de 4 GB, Qwen 3.5 0.8B.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza corrección y reescritura de tono; no es adecuado como asistente general, para código, matemáticas o razonamiento complejo.
- Salida siempre en inglés: aunque acepta hindi y hinglish como entrada, no genera texto en esos idiomas.
- Rendimiento limitado en tono Funny (26% "would send") y en tareas de hindi/hinglish (49% en Fix y 16% en tonos hacia inglés), según los propios datos del autor.
- Los benchmarks son un test ciego interno del autor, marcados como no verificados; no hay evaluación independiente con MMLU, HumanEval u otros estándares.
- Riesgo de alucinación y de introducir cambios no solicitados en el texto, especialmente en el modo de reescritura de tono; conviene revisión humana en producción.
- No se documenta la longitud de contexto, lo que limita la planificación para documentos largos.
- Licencia Apache 2.0 descrita como "versión modificada de Qwen 3.5 2B": conviene revisar los términos del modelo base antes de uso comercial.
- No se documenta soporte de tool calling ni de agentes, por lo que no es integrable en pipelines que requieran function calling.
- El formato principal es MLX; para Windows y llama.cpp hay que usar el repositorio GGUF separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Version Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Version Tiny GGUF: https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Version ligera (Gemma 4 E2B): https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Version de maxima calidad (Gemma 4 E4B): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Version de maxima calidad GGUF: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Coleccion de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
