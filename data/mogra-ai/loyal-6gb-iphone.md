# mogra-ai/loyal-6gb-iphone

## Resumen

Loyal 6GB for iPhone es una conversión no oficial del modelo Loyal 6GB (desarrollado por Loyal AI) publicada por el usuario mogra-ai en Hugging Face. El modelo original es una construcción ternaria de 27B parámetros derivada de Qwen3.8-27B, con un tamaño de pesos de aproximadamente 6,16 GB. El problema que resuelve esta conversión es de compatibilidad: el archivo GGUF original de Loyal 6GB no se puede cargar en llama.cpp estándar ni en aplicaciones de iPhone como PocketPal AI, porque sus pesos están en una base rotada marcada como `explicit-post` (que llama.cpp rechaza) y empaquetados como `TQ1_0` (que el backend Metal de Apple no ejecuta).

La conversión reescribe el archivo para que las aplicaciones con llama.cpp actualizado puedan cargarlo, manteniendo los mismos valores ternarios pero empaquetados como `TQ2_0` y con el modo de signos de Hadamard cambiado a `identity`. El resultado es un archivo de 7.304.051.392 bytes (unos 7,3 GB) orientado a iPhones recientes con 12 GB de RAM, como iPhone 17 Pro, iPhone 17 Pro Max e iPhone Air. Es relevante para desarrolladores que quieran ejecutar un modelo conversacional con soporte de tool calling y razonamiento directamente en dispositivos Apple sin depender de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B, arquitectura `qwen35` en llama.cpp) con pesos ternarios y rotación de Hadamard |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda configurar 2048 o 4096 tokens en la app |
| Tipos de cuantizacion | Ternaria empaquetada como `TQ2_0` en esta conversión (el original usa `TQ1_0`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`loyal-6gb-iphone.gguf`, 7.304.051.392 bytes) |

## Arquitectura y entrenamiento

El modelo base es Loyal 6GB, una construcción ternaria de 27B parámetros de Qwen3.8-27B. Los pesos del decodificador son ternarios (valores en `{-1, 0, +1}`) y se almacenan en una base rotada mediante una transformación de Hadamard. En el formato original, cada peso plegado se representa como `W_f` y los signos de columna se aplican después de la rotación: `y = W_f * (D * (H * x))`. Esta orden de operaciones, marcada como `explicit-post`, es la que llama.cpp estándar rechaza.

La conversión de mogra-ai multiplica cada columna de entrada de `W_f` por su signo `+1` o `-1`, plegando `D` dentro de los pesos: `W' = W_f * D`, de modo que la operación queda como `y = W' * (H * x)`. El archivo resultante usa `prism.hadamard.sign_mode = identity` y mantiene la rotación de Hadamard en los metadatos, que llama.cpp aplica en tiempo de ejecución. Como los pesos son ternarios, cambiar el signo de una columna no altera la escala ni saca los valores del conjunto `{-1, 0, +1}`. Los embeddings de tokens y la cabeza de salida no estaban rotados en el archivo original y se copian sin cambios. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según los tags de la model card (`conversational`).
- Razonamiento con traza de pensamiento: la model card indica que se puede mantener activado el modo de razonamiento (etiquetas think) para obtener la traza o desactivarlo para respuestas más cortas.
- Soporte de tool calling y function calling, con recomendación de usar una penalización de presencia de 1,5 (reducida hacia 0 si el modelo empieza a reescribir nombres, IDs o código que debe repetir).
- Capacidades de razonamiento multi-paso, según el tag `reasoning`.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Asistente conversacional en iPhone sin conexión: el modelo se carga en PocketPal AI con contexto de 2048 o 4096 tokens y permite conversaciones multi-turno en el dispositivo, sin enviar datos a servidores externos.
- Automatización de tareas con tool calling en movilidad: gracias al soporte de function calling y a la penalización de presencia recomendada, se puede usar para invocar herramientas locales (calendario, notas, APIs) desde una app iOS.
- Razonamiento asistido en el dispositivo: con el modo de razonamiento activado, el modelo genera trazas de pensamiento útiles para depuración de problemas o análisis de decisiones paso a paso.
- Prototipado de aplicaciones iOS con IA local: desarrolladores que quieran integrar un modelo de 27B ternario en apps nativas pueden usar este GGUF como base con llama.cpp actualizado y el backend Metal.
- Evaluación de modelos ternarios en hardware de consumo: sirve para medir latencia y calidad de un modelo ternario de 27B en iPhones con 12 GB de RAM, comparándolo con alternativas cuantizadas tradicionales.
- Generación de código y consultas técnicas en movilidad: el modelo hereda las capacidades de Qwen3.8-27B, por lo que puede usarse para asistencia de programación puntual desde el teléfono.
- Investigación sobre rotaciones de Hadamard y cuantización ternaria: el repositorio incluye scripts de conversión y verificación (`convert_loyal_iphone.py`, `verify_conversion.py`) que documentan el procedimiento y pueden servir de referencia para otros modelos con el mismo formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF ocupa 7,3 GB; la caché de contexto se suma por encima. En iPhone se recomienda contexto de 2048 o 4096 tokens.
- Dispositivos objetivo: iPhones recientes con 12 GB de RAM, especialmente iPhone 17 Pro, iPhone 17 Pro Max e iPhone Air. iPhones más antiguos o con límite de memoria de app en torno a 6 GB pueden rechazar la carga de un archivo de 7,3 GB.
- GPU de escritorio: no disponible; la model card solo documenta ejecución en iPhone/Metal y en llama.cpp con `-ngl 99`.
- Opciones de despliegue: llama.cpp (`llama-cli`), PocketPal AI en iOS. No se mencionan vLLM, Ollama ni TGI.
- Parámetros de muestreo recomendados: temperatura 1.0, top-p 0.95, top-k 20, min-p 0; penalización de presencia de 1.5 para tool calls.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal 6GB for iPhone (esta conversión) | 26,9B | no disponible (recomendado 2048-4096) | GGUF `TQ2_0` | Apache 2.0 | Hugging Face, compatible con llama.cpp y PocketPal AI |
| LoyalAI/loyal-6gb (original) | 26,9B | no disponible | GGUF `TQ1_0` con `explicit-post` | Apache 2.0 | Hugging Face; no carga en llama.cpp estándar ni en PocketPal |
| Qwen3.8-27B (modelo base) | 27B | no disponible | no disponible | Apache 2.0 | no disponible en la información proporcionada |

## Limitaciones y advertencias

- La conversión es no oficial y no está afiliada a Loyal AI.
- Requiere una versión reciente de llama.cpp que entienda la arquitectura `qwen35` y los metadatos `prism.hadamard`; versiones antiguas no cargarán el archivo.
- No se debe usar el archivo original `LoyalAI/loyal-6gb` en PocketPal: las apps estándar rechazan su diseño `explicit-post`.
- El archivo de 7,3 GB puede no cargar en iPhones con límite de memoria de app en torno a 6 GB; se necesita hardware con 12 GB de RAM.
- El contexto está limitado en la práctica por la memoria disponible en el dispositivo; la model card recomienda 2048 o 4096 tokens.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero se deben consultar los archivos `LICENSE` y `NOTICE` del repositorio.
- La penalización de presencia de 1,5 para tool calls puede degradar la repetición de nombres, IDs o código si no se ajusta hacia 0 cuando el modelo empieza a reescribirlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Modelo base Loyal 6GB: https://huggingface.co/LoyalAI/loyal-6gb
- Página del modelo original: https://loyal.ai/6gb
- PocketPal AI (App Store): https://apps.apple.com/app/pocketpal-ai/id6502579498
