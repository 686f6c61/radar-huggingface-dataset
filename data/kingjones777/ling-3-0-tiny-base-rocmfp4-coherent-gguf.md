# kingjones777/Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF

## Resumen
Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF es una cuantización en 4 bits (tipo ROCmFP4) del checkpoint base Ling-3.0-tiny-base, desarrollado originalmente por inclusionAI. El modelo original es un modelo de lenguaje de arquitectura híbrida "bailing-hybrid" que combina atención lineal KDA con atención multi-cabeza latente (MLA), con 8.209.997.600 parámetros totales según los metadatos del Hub y una ventana de contexto de 262.144 tokens.

Esta cuantización está específicamente optimizada para GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 con Radeon 8060S "Strix Halo"), y reduce el tamaño a 4,64 bits por peso de media (4,76 GB), preservando la cabeza MTP (multi-token prediction) para decodificación especulativa. Requiere una versión parcheada de llama.cpp que implemente tanto la arquitectura `bailing-hybrid` como los tipos de tensor ROCmFP4, por lo que no funciona con el llama.cpp estándar.

Es relevante porque permite ejecutar un modelo de 8.200 millones de parámetros con contexto de 262.144 tokens en hardware AMD de memoria unificada, con mediciones de throughput de 107,2 a 115,2 tokens por segundo en el equipo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing-hybrid (atencion lineal KDA + MLA) |
| Parametros totales | 8.209.997.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso), Q6_K (6,56 bits/peso), Q8_0 (8,5 bits/peso), FP32 (32 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

Precisión detallada del archivo:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Expertos, cabeza draft integrada, atencion, capas recurrentes | ROCmFP4 | 4,5 | 4,34 GB |
| Cabeza de salida, embedding de entrada | Q6_K | 6,56 | 0,40 GB |
| Routers, capas recurrentes, cabeza draft integrada | FP32 | 32 | 21 MB |
| Cabeza draft integrada | Q8_0 | 8,5 | 5 MB |

## Arquitectura y entrenamiento
El modelo original utiliza la arquitectura `bailing-hybrid`, una combinación de atención lineal KDA y atención multi-cabeza latente (MLA). El checkpoint cuenta con 549 tensores y 25 bloques (24 capas más 1 capa MTP). Un detalle técnico relevante es que `q_lora_rank` vale 256, por lo que las capas MLA emplean una consulta comprimida en dos etapas (`q_a_proj` → RMS norm → `q_b_proj`), a diferencia de Ling-3.0-flash que usa `q_lora_rank: null` con un único `q_proj` ancho. Esta diferencia exige un parche específico en la implementación de `bailing-hybrid` en llama.cpp (unos 51 líneas repartidas en 5 archivos) que replica la ruta existente de consulta de bajo rango de DeepSeek-V2.

No se dispone de información sobre los datos de entrenamiento (número de tokens, composición del dataset o si hubo RLHF/DPO) más allá de que el modelo original es un checkpoint base publicado por inclusionAI el 20 de agosto de 2026, concebido para preentrenamiento continuo, adaptación de dominio y fine-tuning. La decodificación especulativa con la cabeza MTP está integrada y medida: en el checkpoint `tiny-base` aporta un +7,5 % de mejora en throughput (115,2 t/s frente a 107,2 t/s), aunque otros checkpoints de la misma familia muestran resultados distintos (`midtrain` +5,1 %, `30T` −4,4 %).

## Capacidades
- Generación de texto en modo continuación (modelo base sin ajuste de instrucciones).
- Razonamiento y generación de código como capacidades heredadas del preentrenamiento (soporte de otras capacidades no disponible en la información proporcionada).
- Contexto largo de hasta 262.144 tokens, útil para documentos extensos y tareas de comprensión de contexto amplio.
- Cabeza MTP (multi-token prediction) integrada para decodificación especulativa.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada; el modelo es un checkpoint base sin ajuste de instrucciones.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso
- Continuación de textos y experimentos de preentrenamiento continuo: el modelo está concebido como base, por lo que encaja como punto de partida para adaptación de dominio con datos propios.
- Investigación de cuantizaciones ROCmFP4 en AMD Strix Halo: permite validar el formato de 4 bits específico para GPU AMD y la ruta de ejecución en llama.cpp parcheado en un modelo de 8.200 millones de parámetros.
- Evaluación de decodificación especulativa con MTP: la cabeza MTP incluida permite medir el impacto de `--spec-type draft-mtp` en throughput real sobre gfx1151 (el autor reporta +7,5 % en este checkpoint).
- Generación con contexto largo en memoria unificada: los 262.144 tokens de contexto y el peso de 4,76 GB permiten trabajar con documentos extensos en un único equipo Ryzen AI Max+ 395 sin segmentar el contexto.
- Fine-tuning y adaptación de dominio: al ser un checkpoint base con licencia MIT, se puede ajustar con datasets propios para tareas de clasificación, extracción o generación específica antes de desplegarlo.
- Benchmarking de arquitecturas híbridas: útil para estudios comparativos entre atención lineal KDA, MLA y transformers convencionales de tamaño similar.
- Despliegue local experimental en hardware AMD: servir el modelo con `llama-server` tras compilar el fork de ROCmFPX para realizar pruebas de latencia y calidad en un entorno controlado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Sí se dispone de mediciones de throughput en Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), ROCm 7.2.4, 128 GB de memoria unificada, con `llama-cli`, flags `-dio -ngl 999 -st -c 2048 -n 512 --temp 0 --seed 1234` y 3 repeticiones:

| Configuracion | Flags | Generacion (mediana) | Ejecuciones |
|---|---|---:|---|
| Sin drafter | `--spec-type none` | 107,2 t/s | 106,8 / 107,6 / 107,2 |
| MTP n-max 3 | `--spec-type draft-mtp --spec-draft-ngl 999 --spec-draft-n-max 3` | 115,2 t/s | 114,7 / 115,3 / 115,2 |

La mejora de la decodificación especulativa con MTP es del +7,5 % sobre esta configuración.

## Requisitos de hardware
- VRAM estimada: al menos 4,76 GB para los pesos cuantizados; con contexto de 2048 tokens y capas KV, el consumo real será mayor y depende de la configuración de `llama-cli` o `llama-server`.
- GPU recomendadas: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395, con memoria unificada de 128 GB. El archivo está compilado con `-DGPU_TARGETS=gfx1151`.
- Compatibilidad con GPU de consumo: pensado para hardware AMD integrado en un SoC de consumo (Ryzen AI Max+ 395); no se indica compatibilidad con NVIDIA ni con otras arquitecturas AMD.
- Opciones de despliegue: `llama-cli` y `llama-server` de un fork específico de llama.cpp (`kingjones30/ROCmFPX`, rama `main`), compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release`. No funciona con llama.cpp estándar.
- Latencia y throughput estimados: 107,2 t/s sin drafter y 115,2 t/s con MTP n-max 3 en el equipo de referencia, con contexto de 2048 y 512 tokens generados.
- Verificación de la build: `strings libllama.so | grep bailing-hybrid` para confirmar que la arquitectura está soportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF | 8.209.997.600 | 262.144 | GGUF ROCmFP4 | MIT | Hugging Face |
| inclusionAI/Ling-3.0-tiny-base | no disponible en la informacion | 262.144 | no disponible | MIT (heredada) | Hugging Face |
| inclusionAI/Ling-3.0-tiny | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Ling-3.0-flash | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de benchmarks que permitan comparar calidad entre estos modelos; la única comparación cuantitativa disponible es la de throughput y la diferencia de arquitectura MLA entre `tiny` (con `q_lora_rank: 256`) y `flash` (con `q_lora_rank: null`).

## Limitaciones y advertencias
- Es un checkpoint base, no un modelo de instrucciones: aunque incluye un `chat_template.jinja`, este es un recurso del tokenizer y no hace que los pesos sean conversacionales. Para chat debe usarse `inclusionAI/Ling-3.0-tiny`.
- Requiere un fork parcheado de llama.cpp: el llama.cpp estándar no carga el archivo. Hace falta tanto la arquitectura `bailing-hybrid` como los tipos de tensor ROCmFP4, presentes en `kingjones30/ROCmFPX` (rama `main`).
- La etiqueta de precisión de Hugging Face puede mostrar un número distinto al real porque el Hub no reconoce los tipos de tensor ROCmFP4; la precisión real es la de la tabla incluida en la model card.
- El rendimiento de la cabeza MTP no es uniforme entre checkpoints de la familia: `tiny-base` (+7,5 %), `tiny-base-midtrain` (+5,1 %) y `tiny-base-30T` (−4,4 %). Conviene medir antes de activar la decodificación especulativa, porque puede tener un efecto negativo en algunos checkpoints.
- Licencia MIT: permite uso comercial, pero el autor no aporta avisos sobre sesgos o contenido del entrenamiento original de inclusionAI.
- Idiomas soportados: no se especifican en la información disponible.
- Riesgo de alucinación: no se dispone de evaluaciones; al ser un modelo base sin ajuste de instrucciones, es esperable que produzca continuaciones no verificadas.
- Solamente se ha validado la compilación y ejecución en gfx1151; no hay garantía de funcionamiento en otras GPU AMD ni en NVIDIA.
- Sesgos conocidos: no disponible en la información proporcionada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kingjones777/Ling-3.0-tiny-base-ROCmFP4-COHERENT-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny-base
- Fork de ROCmFPX: https://github.com/kingjones30/ROCmFPX
- ROCmFPX original: https://github.com/charlie12345/ROCmFPX
