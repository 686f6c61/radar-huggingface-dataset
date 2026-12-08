# ImAXISOG/iris-qwen-3.5-2b-mlx

## Resumen

Iris Qwen 3.5 2B (MLX) es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-2B, desarrollado por ImAXISOG para la aplicación Iris, una herramienta de corrección gramatical y reescritura de tono que se ejecuta en local. El modelo está diseñado específicamente para dos tareas acotadas: corregir ortografía, gramática, mayúsculas y puntuación sin alterar el estilo del usuario (modo "Fix"), y reescribir mensajes en cinco tonos predefinidos (Professional, Friendly, Shorter, Clearer, Funny). No está entrenado para ninguna otra función.

Con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) y distribuido en formato MLX de 4 bits con un tamaño de descarga de 1,08 GB, el modelo apunta explícitamente a equipos con 4-8 GB de RAM, portátiles antiguos y Macs con memoria limitada. El autor lo posiciona como el modelo "Fast" dentro de la familia Iris, sustituyendo a Gemma 4 E2B como opción por defecto en Macs de 8 GB y PCs Windows de 8 GB o más a partir de la versión 0.7.0 de la aplicación.

Su relevancia actual reside en la combinación de un tamaño muy reducido, un consumo de memoria de pico declarado de 1,4 GB en MLX y una licencia Apache 2.0 que facilita su integración en productos comerciales. Lee inglés, hindi (devanagari) y hinglish, aunque siempre responde en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), ajuste fino con LoRA |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64); GGUF Q6_K en repo separado |
| Idiomas soportados | en, hi (entrada también en hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros, y se ajusta mediante LoRA para las tareas de corrección y reescritura de tono. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

La innovación técnica destacable es el formato de salida "Hybrid Edit-only Fix" introducido en la versión v0.8.0: el modelo se entrenó con datos equilibrados de corrección en modo solo-edición y de tono, de forma que los borradores limpios devuelven un único token `✓` (entre 4,0 y 4,7 veces más rápido en borradores largos limpios sobre CPU x86 AVX2) y los borradores con errores localizados emiten solo las líneas de chunk modificadas con el prefijo `§k` (entre 2,2 y 2,3 veces más rápido). Este diseño reduce la latencia en el caso común de texto ya correcto y minimiza la generación innecesaria.

## Capacidades

- Corrección de ortografía, gramática, mayúsculas y puntuación en inglés sin alterar formas cortas, jerga ni el registro casual del usuario.
- Devolución del texto sin cambios cuando no hay errores (token `✓`).
- Reescritura en cinco tonos: Professional, Friendly, Shorter, Clearer y Funny, conservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Comprensión de entrada en inglés, hindi (devanagari) y hinglish; salida siempre en inglés.
- Formato de edición selectiva por chunks (`§k`) para corregir solo los fragmentos con errores.
- Ejecución en dispositivo (on-device) optimizada para Apple Silicon mediante MLX y para Windows mediante GGUF.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección gramatical integrada en editores de texto: el modelo detecta errores localizados y emite únicamente los chunks modificados con `§k`, lo que permite aplicar parches quirúrgicos sobre el texto del usuario sin reescribir párrafos completos.
- Reescritura de correos profesionales: a partir de un borrador informal, el modo Professional genera una versión adecuada para comunicación laboral manteniendo cada punto y cada pregunta original.
- Acortado de mensajes para chat y mensajería: el tono Shorter reduce la longitud conservando la información esencial, útil en interfaces con límite de caracteres.
- Clarificación de instrucciones técnicas: el tono Clearer reordena y simplifica frases ambiguas en documentación o tickets de soporte, sin añadir contenido nuevo.
- Normalización de hinglish a inglés: equipos con personal que escribe en hinglish pueden convertir borradores a inglés correcto antes de enviarlos a clientes o publicarlos, aunque el rendimiento declarado en esta tarea es limitado (49 % aceptado en corrección, 16 % en tonos).
- Asistente de escritura en local para portátiles de bajos recursos: con 1,08 GB de descarga y 1,4 GB de pico en MLX, puede desplegarse en Macs de 8 GB o PCs Windows de 4-8 GB sin conexión a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Preprocesado de texto en pipelines de publicación: integrado como paso previo a un CMS, corrige borradores y aplica un tono consistente antes de la revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Conjunto de prueba | Métrica | Valor |
|---|---|---|---|
| English Fix | Iris blind test, English Fix (50 borradores) | accepted (%) | 74 |
| Professional and Friendly | Iris blind test (100 respuestas) | would send (%) | 75 |
| Shorter and Clearer | Iris blind test (100 respuestas) | would send (%) | 62 |
| Funny | Iris blind test (50 respuestas) | would send (%) | 26 |
| Hindi and Hinglish, Fix (a inglés) | Iris blind test (82 borradores) | accepted (%) | 49 |
| Hindi and Hinglish, tones (a inglés) | Iris blind test (120 respuestas) | would send (%) | 16 |

El autor indica además que, en una comparación ciega cara a cara sobre 250 elementos de English Fix y tono, este modelo empató con Gemma 4 E2B (174/250 cada uno), lo superó en Shorter + Clearer (+5 puntos) y resultó 1,4 veces más rápido en Windows 11 con la mitad de huella en disco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,4 GB de pico en MLX (descarga de 1,08 GB); 1,53-1,58 GB de working set en Windows 11 con GGUF Q6_K (descarga de 1,21 GB).
- GPU recomendadas: no se especifican GPU discretas; el modelo está orientado a Apple Silicon (MLX) y a CPU x86 con AVX2 (GGUF/llama.cpp).
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM libre, aunque el diseño prioriza ejecución en CPU y Apple Silicon.
- Opciones de despliegue: MLX (Apple Silicon) y llama.cpp/GGUF (Windows, CPU x86 AVX2). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: el autor declara mejoras de 4,0-4,7 veces en borradores limpios largos y de 2,2-2,3 veces en borradores con errores localizados sobre CPU x86 AVX2, y 1,4 veces más rápido que Gemma 4 E2B en Windows 11. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-qwen-3.5-2b-mlx (este) | ~1,88 B | no disponible | 74 % English Fix; 75 % Professional/Friendly; 1,4 GB pico MLX | Apache 2.0 | Hugging Face (MLX y GGUF) |
| iris-gemma-4-e2b-it-mlx | no disponible | no disponible | Empate 174/250 en juicio ciego; 3,6 GB pico | no disponible | Hugging Face |
| iris-qwen-3.5-0.8b-mlx | ~0,8 B (implícito) | no disponible | No disponible | no disponible | Hugging Face (0,87 GB pico, 444 MB descarga) |
| iris-gemma-4-e4b-it-mlx | no disponible | no disponible | Calidad máxima según el autor; 3,6 GB pico | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: solo realiza corrección y reescritura de tono; no es adecuado para generación libre, código, matemáticas ni razonamiento general.
- Rendimiento limitado en hindi y hinglish: 49 % de aceptación en corrección y 16 % en tonos, muy por debajo de los resultados en inglés.
- El tono Funny obtiene solo un 26 % de "would send", lo que sugiere una calidad poco fiable para uso en producción sin revisión humana.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento en documentos largos.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se basan en conjuntos de prueba propios (Iris blind test) de tamaño reducido (50-120 elementos).
- Riesgo de alucinación y de alteración no deseada del contenido en reescrituras: el propio diseño "edit-only" mitiga parte de este riesgo, pero no lo elimina.
- Licencia Apache 2.0 permite uso comercial, pero se trata de una versión modificada de Qwen 3.5 2B; conviene revisar los términosheredados del modelo base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; la información disponible no cubre estos aspectos.
- El formato de salida con `✓` y `§k` exige un parser específico en la aplicación cliente; no es texto plano directamente consumible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión GGUF para Windows/llama.cpp: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-gguf
- Modelo Tiny (Qwen 3.5 0.8B, MLX): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Modelo Tiny (Qwen 3.5 0.8B, GGUF): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-gguf
- Modelo Best quality (Gemma 4 E4B, MLX): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo Best quality (Gemma 4 E4B, GGUF): https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Modelo Lighter (Gemma 4 E2B, MLX): https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Aplicación Iris: https://iris.imabhishek.fyi/
- Banner del modelo: https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx/resolve/main/assets/banner.png
