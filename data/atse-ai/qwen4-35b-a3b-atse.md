# atse-ai/qwen4-35b-a3b-atse

## Resumen
Qwen4 35B-A3B for ATSE es una conversión del modelo base Qwen/Qwen4-35B-A3B a un formato propietario denominado ATSE, publicado por el usuario atse-ai el 29 de diciembre de 2026. El modelo original emplea una arquitectura de mezcla de expertos de 35 000 millones de parámetros totales con 3000 millones activos por token (8 de 256 expertos activos por capa). La conversión no entrena un modelo nuevo: aplica cuantización y reorganización de pesos para que el modelo base pueda ejecutarse en equipos domésticos.

El problema que resuelve es el de la inferencia local de modelos MoE de gran tamaño con GPUs de consumo. Mediante una representación en formato "trellis" de 4 bits combinada con 5 bits para parte de los expertos, el autor reduce el peso descargable a 21,8 GB, complementado con una tabla de palabras de 10,9 GB que se lee bajo demanda desde SSD y 0,9 GB para visión, sumando 33,6 GB en total. La memoria RAM recomendada es de 32 GB y se requiere una GPU de 6 GB o más; lo que no cabe en la tarjeta se ejecuta en la CPU.

Es relevante porque permite ejecutar un MoE de 35B con contexto declarado de hasta 12 000 tokens en un PC con 32 GB de RAM y una GPU corriente, sin necesidad de placas de 24 GB o centro de datos, mediante el motor ATSE 0.1.10 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 8 de 256 expertos activos por capa |
| Parámetros totales | 35B |
| Parámetros activos | 3B por token |
| Longitud de contexto | Hasta 12 000 tokens medidos en el benchmark del autor (valor máximo declarado no disponible) |
| Tipos de cuantización | 4 bits formato trellis (70 % de los expertos) y 5 bits (resto); tabla de palabras separada en SSD |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ATSE (`.atse`), con archivos complementarios `.ngram.atse` y `.route.json`; no se ofrece GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, activando 8 de los 256 expertos en cada capa. La conversión a formato ATSE no modifica ni reentrena el modelo original: cuantiza los pesos de los expertos a 4 bits (formato trellis) para el 70 % y 5 bits para el resto, e incluye una capa de borrador (draft) para decodificación especulativa.

El autor reporta una divergencia KL de aproximadamente 0,024 frente al modelo original sobre 2700 posiciones de respuestas de chat (rango 0,023-0,025 en mediciones repetidas), lo que cuantifica la pérdida de fidelidad introducida por la cuantización. La tabla de palabras (`qwen4-35b-a3b.ngram.atse`, 10,9 GB) permanece en SSD y se lee durante la generación; el archivo `.route.json` registra la frecuencia de uso de cada experto para decidir cuáles se mantienen cargados en la GPU. No se dispone de información sobre datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades
- Generación de texto conversacional y de explicaciones, validada con los archivos `qwen4-35b-a3b-summa` y sus variantes.
- Generación de código, con tasas de generación medidas específicamente en el material del autor.
- Capacidades de visión mediante el archivo adicional `qwen4-35b-a3b-summa-vision.atse` (0,9 GB) para imágenes.
- Decodificación especulativa integrada (capa de borrador incluida).
- Ejecución local con motor ATSE que expone API compatible con OpenAI (`atse serve`, endpoint `http://127.0.0.1:8080/v1`).
- Razonamiento multi-token con contexto largo (hasta 12 000 tokens medidos).
- Soporte de tool calling y function calling: no disponible (no se menciona en la información proporcionada).
- Idiomas: no disponible.

## Casos de uso
- Asistente de programación local en estaciones de trabajo sin GPU de 24 GB: el modelo genera código a 166-173 tokens/s con una GPU de 16 GB y 61-93 tokens/s con una de 8 GB, permitiendo autocompletado y explicaciones interactivas con la memoria disponible en equipos de consumo.
- Desarrollo en portátiles o equipos con GPU de 6 GB: la ejecución con contexto de 8K y RAM de 20 GB about permite un asistente conversacional que no depende de la nube y mantiene los datos en local.
- Atención al cliente multi-turno con contexto largo: la ventana de hasta 12 000 tokens y la lectura rápida de prompts (5 900-6 600 tokens/s con 16 GB) permiten mantener conversaciones extensas con historial completo.
- Generación de explicaciones técnicas en documentación: el modelo produce de 149 a 158 tokens/s en GPU de 16 GB, adecuado para resúmenes y borradores de documentación técnica de forma interactiva.
- Procesamiento de imágenes en local: el módulo de visión de 0,9 GB permite describir o analizar capturas e imágenes sin salir del equipo, combinado con el modelo de texto principal.
- Prototipado de aplicaciones con API compatible con OpenAI: el endpoint `atse serve` en `127.0.0.1:8080/v1` permite integrar el modelo en herramientas existentes que consumen la API de OpenAI sin cambiar el código del cliente.
- Investigación y experimentación con MoE en hardware consumer: la tabla de rutas `.route.json` y la arquitectura de descarga híbrida GPU/SSD/CPU permiten estudiar el comportamiento de la mezcla de expertos con instrumentación local.

## Benchmarks y rendimiento
El autor publica mediciones de velocidad y fidelidad, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La calidad se reporta como divergencia KL de ~0,024 frente al modelo original.

| Medición | GPU 16 GB (RTX 5070 Ti) | GPU 8 GB | GPU 6 GB |
|---|---|---|---|
| Generación de código (tokens/s) | 166-173 | 61-93 | 70-81 |
| Explicaciones (tokens/s) | 149-158 | 53-78 | 59-65 |
| Tiempo hasta el primer token | 0,17 s | 0,45-0,55 s | 0,8 s |
| Prompt de 4K (tokens/s) | 5 900 | 3 000-4 000 | 630 |
| Prompt de 12K (tokens/s) | 6 400-6 600 | 3 100-3 700 | no disponible |
| RAM usada | ~10 GB | ~20 GB | ~20 GB |

Las cifras de 8 GB y 6 GB se obtuvieron limitando la memoria de una RTX 5070 Ti de 16 GB, no con tarjetas reales de esa capacidad, que son más lentas según el autor. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la información disponible.

## Requisitos de hardware
- RAM del sistema: 32 GB recomendados; uso medido de ~10 GB con GPU de 16 GB y ~20 GB con GPU de 6 u 8 GB.
- VRAM: 6 GB mínimo en GPU, con sistema RAM para los expertos no cargados.
- GPU recomendadas: RTX 5070 Ti (16 GB) con mediciones publicadas; tarjetas de 24 GB o más compatibles pero sin mediciones; el autor indica que las tarjetas reales de 8 y 6 GB son más lentas que las cifras medidas.
- Almacenamiento: SSD obligatorio, ya que la tabla de palabras de 10,9 GB se lee durante la generación.
- Despliegue: motor ATSE 0.1.10 o superior en Windows o Linux; interfaz de terminal (`atse run`) y servidor API compatible OpenAI (`atse serve`).
- Latencia y throughput: primer token de 0,17 s en GPU de 16 GB; generación de 149-173 tokens/s en el mismo hardware.
- Otros requisitos: cerrar programas que usen la GPU (por ejemplo, navegadores con vídeo) para mantener la velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4 35B-A3B for ATSE | 35B / 3B | Hasta 12 000 medidos | Apache 2.0 | HF (formato ATSE) |
| Qwen4-35B-A3B (base) | 35B / 3B | No disponible | Apache 2.0 | HF |
| Otros MoE de 30-40B (p. ej. Mixtral 8x7B) | 47B / 13B | No disponible | Apache 2.0 | HF |

El modelo base comparte arquitectura y pesos en origen, pero se distribuye sin cuantización ATSE y sin tabla de palabras en SSD. Frente a MoE clásicos como Mixtral 8x7B (47B totales, 13B activos), esta conversión reduce los parámetros activos a 3B y usa un esquema de cuantización híbrido 4/5 bits con descarga de tabla en SSD, lo que permite ejecución en hardware de 6-16 GB. No se dispone de otras cifras comparativas publicadas en la información disponible.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos en la información proporcionada, aunque el modelo base puede heredar los sesgos de sus datos de entrenamiento.
- Alucinación: la cuantización introduce una divergencia KL de ~0,024, y el autor advierte que la misma pregunta puede producir palabras ligeramente distintas entre arranques, ya que la cantidad de expertos que caben en la GPU depende de la memoria libre y la GPU y la CPU redondean de forma diferente.
- Estabilidad en tarjetas pequeñas: en 6 y 8 GB la velocidad varía entre ejecuciones y según el uso previo de la GPU por otros programas.
- La decodificación especulativa (borrador) no debe usarse para evaluar resultados rigurosos, pues no cambia el texto final por sí misma.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; conviene revisar las obligaciones del modelo base (Qwen/Qwen4-35B-A3B) antes de producción.
- Dependencia de un ecosistema propietario: el formato `.atse` solo se ejecuta con el motor ATSE 0.1.10(+) y no hay exportación a GGUF, safetensors ni vLLM/llama.cpp en la información disponible.
- Idiomas y contexto máximo: no disponibles; el autor solo cita hasta 12 000 tokens medidos, sin declarar el máximo oficial.
- El modelo no se distribuye en safetensors; cualquier integración con frameworks estándar (TGI, Ollama, vLLM) requeriría conversión o adaptación no documentada.
- El repositorio tiene 0 descargas y 0 likes a la fecha de la ficha, por lo que no existen validaciones de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/atse-ai/qwen4-35b-a3b-atse
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor ATSE (repositorio): https://github.com/atse-ai/ATSE
- Script de instalación Windows: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.ps1
- Script de instalación Linux: https://raw.githubusercontent.com/atse-ai/ATSE/main/install.sh
- Papers, blogs y demos adicionales: no disponibles
