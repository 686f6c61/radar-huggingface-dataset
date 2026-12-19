# km6slf/Inkling-2-Mini-Prime-NVFP4-GGUF

## Resumen

Inkling-2-Mini-Prime-NVFP4-GGUF es una cuantización GGUF del modelo multimodal Inkling-2-Mini-Prime, publicada por el usuario km6slf. El modelo original Inkling-2-Mini fue desarrollado por Thinking Machines Lab y publicado con pesos de expertos en formato NVFP4; posteriormente, nokeepai entrenó un adaptador LoRA (Inkling-2-Mini-Prime) para reducir el razonamiento superfluo y mejorar la finalización de tareas multi-paso, fusionándolo en los pesos cuantizados.

Este repositorio concreto no entrena ni modifica pesos: reempaqueta Prime en GGUF preservando byte a byte los pesos NVFP4 de los expertos, con el resto de tensores en Q8_0 y BF16, siguiendo el mismo layout que Unsloth UD-Q4_K_XL para permitir un intercambio directo. El resultado es un archivo de 17,63 GB (más un proyector de visión de 0,64 GB) con 26.070.390.272 parámetros totales, orientado a inferencia con llama.cpp en hardware de consumo y estaciones de trabajo con GPU AMD o NVIDIA.

Su relevancia actual radica en que evita el ciclo de expansión a BF16 y recuantización, conservando la precisión de los expertos NVFP4 originales, y en que ofrece una alternativa práctica para ejecutar un modelo multimodal de razonamiento de ~26B en equipos con 16-24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura "expert weights" del modelo base; detalles de capas no disponibles |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de ejemplo de llama-server; contexto maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (expertos, copiados byte a byte), Q8_0 (atencion, embeddings, salida y 4 capas MXFP8), BF16 (proyecciones sink y conv), F32 (norms y scales); proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, es un modelo multimodal de arquitectura transformer con pesos de expertos en NVFP4 y licencia Apache 2.0. nokeepai derivó Inkling-2-Mini-Prime entrenando un adaptador LoRA que modifica el comportamiento de razonamiento: reduce el pensamiento excesivo y mejora la finalización de tareas multi-paso, fusionando después el adaptador en los pesos cuantizados. Los detalles concretos de datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación técnica de este repositorio es el método de empaquetado: en lugar de expandir los expertos NVFP4 a BF16 y recuantizarlos (como hacen las cuantizaciones GGUF convencionales), copia los pesos y escalas NVFP4 byte a byte, almacena las 4 capas liberadas en MXFP8 como Q8_0, y usa Q8_0 para atención, embeddings y salida, BF16 para proyecciones sink y conv, y F32 para norms y scales. El autor verificó el método reproduciendo Unsloth UD-Q4_K_XL con 744 tensores byte-idénticos; al comparar Prime con ese archivo, 552 tensores coinciden y 192 difieren (atención y expertos), que es donde se fusionó el adaptador LoRA de nokeep. El proyector de visión es una copia sin cambios del de Unsloth (mismo checksum).

## Capacidades

- Generación de texto conversacional con modo de razonamiento configurable mediante "reasoning effort" (niveles none, low, medium, high; valor por defecto 0.9) y etiquetas think en la plantilla de chat.
- Razonamiento multi-paso y finalización de tareas complejas, mejorado por el adaptador LoRA de Prime.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión mmproj-F16.gguf.
- Generación de código y matemáticas, segun los benchmarks citados por el autor (LiveCodeBench, AIME, GPQA, MMLU-Pro, IFEval).
- Soporte de tool calling y function calling a través de la plantilla de chat con --jinja en llama.cpp (no se detallan capacidades específicas de agentes).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.

## Casos de uso

- Asistente de razonamiento local con control de esfuerzo: el parámetro reasoning_effort permite ajustar entre respuestas rápidas (none/low) y razonamiento profundo (high), útil en estaciones de trabajo sin conexión con 16-24 GB de VRAM.
- Análisis de documentos e imágenes: el proyector de visión permite enviar capturas, diagramas o páginas escaneadas y obtener descripciones o extracción de información estructurada en un flujo image-text-to-text.
- Generación y revisión de código en pipelines de desarrollo: con tool calling y modo de razonamiento, puede integrarse en asistentes de IDE o scripts de CI/CD para revisar parches y proponer correcciones.
- Atención al cliente automatizada multi-turno: la ventana de hasta 32.768 tokens (configuración de ejemplo) permite mantener conversaciones largas con historial extenso y contexto de producto.
- Resolución de problemas matemáticos y analíticos: su rendimiento en AIME y GPQA (segun las cifras del autor, no detalladas en la información) lo hace adecuado para tutoría o verificación de cálculos en entornos educativos.
- Despliegue en hardware AMD (Strix Halo): el autor midió 28,3 tok/s de generación en un Ryzen AI Max+ 395 con ROCm, lo que permite servir el modelo en un mini-PC con iGPU y 99 GB de RAM para uso personal o de equipo pequeño.
- Servicio multiusuario ligero: con 4 usuarios concurrentes a 512 tokens cada uno, el rendimiento medido es de 47-52 tok/s totales (12,1-13,3 tok/s por usuario), viable para prototipos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible para este archivo concreto. El autor menciona, como dato indirecto, que la versión ternaria de 8 GB de Prime obtiene una media de 84,0 frente a 83,3 de Q4_K_M de nokeep sobre GPQA, MMLU-Pro, IFEval, AIME y LiveCodeBench, pero no se aportan las puntuaciones por benchmark de este archivo NVFP4.

Rendimiento medido en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151, 99 GB de RAM, llama.cpp b12651 ROCm, flash attention activado, caché KV q8_0):

| Metrica | Original (UD-Q4_K_XL) | Prime (este archivo) |
|---|---|---|
| Procesamiento de prompt, 512 / 2048 tokens (tok/s) | 458 / 316 | 423 / 319 |
| Generación, contexto vacío (tok/s) | 27,7 | 28,3 |
| Generación, 16K tokens de contexto (tok/s) | 25,1 | 26,2 |
| 4 usuarios concurrentes, 512 tokens cada uno: total / por usuario (tok/s) | 51-54 / 13,2-13,7 | 47-52 / 12,1-13,3 |

## Requisitos de hardware

- VRAM estimada: el archivo principal pesa 17,63 GB y el proyector de visión 0,64 GB; con caché KV en q8_0 y contexto de 32K, se necesitan aproximadamente 19-22 GB de memoria total (VRAM o memoria unificada).
- GPU recomendadas: NVIDIA A100/H100 para servidor; RTX 4090 (24 GB) para estación de trabajo; en AMD, iGPU Radeon 8060S (Strix Halo) con memoria unificada, segun las mediciones del autor.
- En GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs con 20 GB o más; para tarjetas de 12-16 GB no cabe el archivo completo, aunque el autor ofrece una versión ternaria de 8 GB (km6slf/T-Inkling-2-Mini-Prime) con opciones de offload de capas de expertos a RAM.
- Opciones de despliegue: llama.cpp (requiere una build con soporte de Inkling 2 que incluya la corrección del bucle, PR #32704; las releases etiquetadas hasta b12608 no la incluyen; probado con la build de Unsloth b12651-mix-c7059d6 en ROCm y Vulkan), llama-server con --jinja, -ngl 99, -fa on, -ctk q8_0, -ctv q8_0, -c 32768, --temp 0.6, --top-p 1.0, --top-k 0, --min-p 0.0.
- Latencia y throughput: 28,3 tok/s de generación en contexto vacío y 26,2 tok/s con 16K de contexto en Strix Halo; 47-52 tok/s agregados con 4 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime-NVFP4-GGUF (este) | 26.070.390.272 | hasta 32.768 en config. de ejemplo | GGUF, NVFP4 + Q8_0/BF16 | Apache 2.0 | Hugging Face, 2968 descargas |
| nokeepai/Inkling-2-Mini-Prime-GGUF | mismos pesos base | no disponible | GGUF Q4_K_M y otras | Apache 2.0 | Hugging Face |
| unsloth/Inkling-2-Mini-GGUF (UD-Q4_K_XL) | mismos pesos base (modelo original) | no disponible | GGUF UD-Q4_K_XL | Apache 2.0 | Hugging Face |
| km6slf/T-Inkling-2-Mini-Prime | mismos pesos base | no disponible | GGUF ternario (~1,6 bits), 8,0 GB | Apache 2.0 | Hugging Face + GitHub |

La diferencia clave entre este archivo y las cuantizaciones de nokeep y Unsloth es la preservación byte a byte de los expertos NVFP4 frente al ciclo BF16-recuantización; el rendimiento medido es equivalente al de UD-Q4_K_XL en Strix Halo. La versión ternaria reduce el tamaño a 8,0 GB a costa de requerir un fork de llama.cpp.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el modo de razonamiento configurable (reasoning_effort) puede mitigarlo o amplificarlo segun el nivel elegido, pero no hay evaluaciones de fiabilidad publicadas.
- Limitaciones de contexto e idioma: el contexto máximo nativo no está documentado; los idiomas soportados no están disponibles. La configuración de ejemplo usa 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; se debe conservar el aviso de licencia y los créditos a Thinking Machines Lab, nokeep, Unsloth y llama.cpp.
- Requiere una build de llama.cpp con soporte de Inkling 2 y la corrección del bucle (PR #32704); las releases etiquetadas hasta b12608 no la incluyen, lo que puede provocar fallos o bucles.
- El proyector de visión es necesario solo para entrada de imágenes; sin él, el modelo funciona solo con texto.
- Las afirmaciones sobre el comportamiento de Prime (menos pensamiento, mejor finalización multi-paso) son responsabilidad de nokeep y no han sido verificadas de forma independiente en la información disponible.
- El archivo principal de 17,63 GB no cabe en GPUs de 12-16 GB; para esos casos el autor remite a la versión ternaria con fork de llama.cpp.
- Los datos de rendimiento proceden de una única plataforma (AMD Strix Halo con ROCm) y no hay mediciones en NVIDIA publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/km6slf/Inkling-2-Mini-Prime-NVFP4-GGUF
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Cuantizaciones GGUF de nokeep: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Versión ternaria de 8 GB: https://huggingface.co/km6slf/T-Inkling-2-Mini-Prime
- Repositorio GitHub de la versión ternaria: https://github.com/km6slf/T-Inkling-2-Mini-Prime
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Build de llama.cpp de Unsloth (b12651-mix-c7059d6): https://github.com/unslothai/llama.cpp/releases/tag/b12651-mix-c7059d6
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Comunidad Discord: https://discord.gg/weAmrTWFkW
