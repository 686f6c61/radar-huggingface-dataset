# ImAXISOG/iris-gemma-4-e4b-it-mlx

## Resumen

Iris Gemma 4 E4B (MLX) es un ajuste fino mediante LoRA del modelo google/gemma-4-E4B-it de Google, desarrollado por ImAXISOG para ser el motor de escritura de la aplicación Iris, una app de corrección gramatical y de tono que se ejecuta íntegramente en el dispositivo. El modelo no es un asistente de propósito general: está entrenado específicamente para dos tareas de reescritura, la corrección (Fix) de ortografía, gramática, mayúsculas y puntuación sin alterar el estilo del usuario, y la reescritura con tono (Tones) en cinco variantes (Professional, Friendly, Shorter, Clearer y Funny).

El modelo parte de la arquitectura Gemma 4 y cuenta con 7.636.276.266 parámetros totales según los pesos en safetensors, distribuido en un repositorio de 4,6 GB en cuantización de 4 bits con group size 64. Lee inglés, hindi en devanagari e hinglish (hindi escrito con caracteres latinos), y siempre responde en inglés. Está publicado con licencia Apache 2.0 sobre una versión modificada de la licencia de Gemma 4.

Su relevancia actual radica en que demuestra un caso de uso muy concreto de ajuste fino de un modelo base relativamente pequeño para una tarea de escritura cerrada, con métricas de aceptación humana declaradas por el autor y un enfoque explícito en el despliegue local en Apple Silicon mediante MLX. Existe también una variante GGUF para Windows y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino con LoRA sobre google/gemma-4-E4B-it |
| Parametros totales | 7.636.276.266 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group size 64) en MLX; variante GGUF de 4,58 GB |
| Idiomas soportados | en, hi (devanagari) e hinglish como entrada; salida siempre en inglés |
| Licencia | Apache 2.0 (version modificada de la licencia Gemma 4) |
| Formato de pesos | safetensors (MLX); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E4B-it, un transformer de la familia Gemma 4, y se ajusta mediante LoRA para dos tareas de reescritura muy acotadas: corrección de texto sin cambio de estilo y reescritura con tono controlado. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; únicamente se indica el uso de LoRA y el enfoque en las tareas de escritura.

La innovación principal no es arquitectónica sino de producto: el ajuste está deliberadamente restringido para que el modelo no haga nada más que corregir y reescribir, preservando formas cortas, jerga y voz casual del usuario, y devolviendo sin cambios los mensajes que ya son correctos. El modelo se distribuye cuantizado a 4 bits para ejecución en Apple Silicon con MLX, con un pico de memoria declarado de 3,6 GB, y existe una versión GGUF para Windows y llama.cpp.

## Capacidades

- Corrección de texto (Fix): ortografía, gramática, mayúsculas y puntuación, sin modificar el contenido ni el registro del usuario.
- Reescritura con tono (Tones): Professional, Friendly, Shorter, Clearer y Funny, conservando todos los puntos, quién hace qué y las preguntas como preguntas.
- Entrada multilingüe: inglés, hindi en devanagari e hinglish, con salida siempre en inglés.
- Preservación de estilo: mantiene formas cortas, argot y voz casual; los mensajes sin errores se devuelven sin cambios.
- Ejecución en dispositivo: pensado para inferencia local en Apple Silicon mediante MLX.
- Generación de texto conversacional (pipeline text-generation), aunque el ajuste está orientado exclusivamente a las tareas de escritura descritas.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión o audio.

## Casos de uso

- Corrección de correos y mensajes profesionales: el modelo corrige ortografía y gramática sin alterar el tono del autor, adecuado para usuarios que quieren enviar textos pulidos pero con su propia voz.
- Reescritura de mensajes para clientes: la variante Professional permite convertir un borrador informal en una comunicación formal conservando todos los puntos y preguntas, útil en atención al cliente o ventas.
- Acortar y aclarar comunicaciones internas: los tonos Shorter y Clearer sirven para condensar actualizaciones de proyecto o notas de reunión manteniendo la información esencial.
- Normalización de hinglish a inglés: la tarea Fix sobre hindi y hinglish traduce y corrige a inglés, útil para equipos con personal que escribe en hinglish y necesita comunicaciones en inglés.
- Integración en aplicaciones de escritura en macOS: al ejecutarse con MLX en Apple Silicon con un pico de 3,6 GB, puede incorporarse como función de corrección y reescritura dentro de apps de edición o mensajería sin enviar datos a la nube.
- Revisión previa al envío en soporte y RR. HH.: el modelo devuelve sin cambios los mensajes ya correctos, lo que permite usarlo como paso automático de control de calidad antes del envío.
- Generación de variantes de tono para redes sociales o marketing: el tono Funny, aunque con menor tasa de aceptación (66 %), permite producir versiones desenfadadas de un mensaje para pruebas A/B.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el conjunto de pruebas ciegas Iris:

| Tarea | Gemma 4 E4B-it sin ajustar | Iris Lighter (E2B) | Iris Best quality (E4B) |
|---|---|---|---|
| English Fix: aceptado (50 borradores) | 52 % | 86 % | 90 % |
| Professional and Friendly: enviaría (100 respuestas) | 86 % | 88 % | 93 % |
| Shorter and Clearer: enviaría (100 respuestas) | 75 % | 86 % | 90 % |
| Funny: enviaría (50 respuestas) | 4 % | 56 % | 66 % |
| Hindi y Hinglish, Fix (a inglés): aceptado (82 borradores) | 91 % | 71 % | 95 % |
| Hindi y Hinglish, tonos (a inglés): enviaría (240 respuestas) | no disponible | no disponible | 76 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 3,6 GB de pico en MLX según el autor; el repositorio ocupa 4,6 GB y los pesos cuantizados a 4 bits, 4,54 GB.
- GPU recomendadas: Apple Silicon (Mac con 16 GB de memoria o más) para la versión MLX; en Windows, la variante GGUF requiere unos 5,5 GB de memoria de trabajo.
- Cabe en GPU de consumo: sí, en Macs de 16 GB o más; para equipos de 8 GB el autor recomienda los modelos más pequeños de la familia (Qwen 3.5 2B) y para 4 GB el Qwen 3.5 0.8B.
- Opciones de despliegue: MLX en Apple Silicon; llama.cpp en Windows mediante la variante GGUF (iris-gemma-4-e4b-it-gguf). No se documentan opciones para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Iris Gemma 4 E4B (MLX) | 7,64 B | no disponible | Corrección y tono, en/hi/hinglish, en dispositivo | Apache 2.0 (Gemma 4 modificada) | Hugging Face (MLX y GGUF) |
| Iris Lighter (Gemma 4 E2B) | no disponible | no disponible | Misma tarea, menor tamaño | Apache 2.0 (Gemma 4 modificada) | Hugging Face |
| Iris Fast (Qwen 3.5 2B) | ~2 B | no disponible | Misma tarea, orientado a 8 GB de RAM | no disponible | Hugging Face (MLX y GGUF) |
| Iris Tiny (Qwen 3.5 0.8B) | ~0,8 B | no disponible | Misma tarea, mínimo consumo | no disponible | Hugging Face (MLX y GGUF) |

La comparativa se limita a los modelos de la propia familia Iris, ya que no se dispone de datos de benchmarks frente a alternativas externas de corrección gramatical en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea cerrada: solo corrige y reescribe con tono; no es un asistente general y no debe usarse para otras tareas.
- Salida siempre en inglés: aunque acepta hindi y hinglish, no genera respuestas en esos idiomas.
- El tono Funny tiene una tasa de aceptación baja (66 %), por lo que su uso en producción requiere revisión humana.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y se basan en conjuntos de prueba propios (Iris blind test) de tamaño reducido (50-240 muestras).
- Riesgo de alucinación o de alteración no deseada del contenido en reescrituras, especialmente en textos largos o ambiguos; se recomienda validación en flujos críticos.
- Licencia Apache 2.0 sobre una versión modificada de la licencia Gemma 4: conviene revisar los términos concretos antes de uso comercial.
- No se documentan sesgos conocidos, longitud de contexto ni latencias en la información disponible.
- Requiere hardware Apple Silicon con al menos 16 GB para la versión MLX; en equipos menores el autor recomienda modelos más pequeños de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante GGUF: https://huggingface.co/ImAXISOG/iris-gemma-4-e4b-it-gguf
- Iris Lighter (Gemma 4 E2B): https://huggingface.co/ImAXISOG/iris-gemma-4-e2b-it-mlx
- Iris Fast (Qwen 3.5 2B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-2b-mlx
- Iris Tiny (Qwen 3.5 0.8B): https://huggingface.co/ImAXISOG/iris-qwen-3.5-0.8b-mlx
- Colección de modelos Iris: https://huggingface.co/collections/ImAXISOG/iris-writing-models-6afd5f1c54a5d9692f56c625
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
