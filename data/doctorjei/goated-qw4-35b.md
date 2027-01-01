# doctorjei/Goated-Qw4-35B

## Resumen
Goated-Qw4-35B es una cuantización de precisión mixta (4,48 bits por peso de media) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La publica el autor independiente doctorjei en diciembre de 2026 y está pensada para ejecutarse en equipos con APU Strix Halo (Radeon 8060S, gfx1151) mediante su runtime Goated, un fork especializado de Gufo. El problema que resuelve es doble: reducir el tamaño en disco y en memoria frente a cuantizaciones Q4 estándar (4,7 GiB y 4,8 GiB menos que Unsloth UD-Q4_K_XL) y mejorar la tasa de acierto en tareas de código mediante decodificación especulativa con un drafter DFlash2 y una tabla n-grama en disco.

La arquitectura subyacente es la del modelo base Qwen4-35B-A3B (transformer con mezcla de expertos), sobre la que esta release aplica formatos propietarios: expertos enrutados en Goat de 4 bits y proyecciones densas en EXL3 de 5 bits, con embeddings y cabeza de salida en Q6_K. El resultado son tres ficheros GGUF que suman unos 31,4 GB, con un contexto de trabajo de 131.072 tokens (128K). Es relevante ahora porque muestra una vía alternativa a las cuantizaciones imperantes (Q4_K_XL de Unsloth) para despliegue local de modelos MoE grandes en hardware de consumo y de gama profesional integrada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 20.480.458.752 (según metadatos del Hub; el nombre del modelo base indica 35B-A3B) |
| Parámetros activos | No disponible (el nombre base indica A3B, es decir, en torno a 3.000 millones en el modelo original) |
| Longitud de contexto | 131.072 tokens (límite de 128K usado en las pruebas) |
| Tipos de cuantización | Goat 4 bits (expertos enrutados, 4,31 bpw), EXL3-5b (proyecciones densas), Q6_K (embedding y cabeza), Q8_0/BF16/F32 (tensores pequeños), tabla n-grama en IQ4_NL, drafter DFlash2 en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres ficheros: modelo, tabla n-grama y drafter) |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos en el que solo se activa una fracción de los parámetros por token (denominación A3B). El autor no ha publicado datos de entrenamiento propios: esta release es una recuarización y no un modelo entrenado desde cero, por lo que la composición del dataset, el número de tokens vistos y si hubo RLHF o DPO no están disponibles.

La innovación está en el formato de pesos y en el runtime. Los expertos enrutados se almacenan en formato Goat de 4 bits, con una escala por grupo de 32, 64 o 128 valores, fijada por capa, y cada experto como un bloque contiguo. Las proyecciones densas usan códigos trellis EXL3 de 5 bits. Además, hay una tabla n-grama independiente en IQ4_NL que el runtime lee de disco según se necesita, lo que reduce la memoria residente a costa de acceso a almacenamiento. La decodificación especulativa corre a cargo de un drafter DFlash2 (GGUF de RadixArk, incluido sin modificar) que acelera la generación en unos cuantos puntos porcentuales. Estos formatos requieren el runtime Goated, versión `goated-0.3.20261228` o posterior; ni Gufo estándar ni llama.cpp los cargan por el momento.

## Capacidades
- Generación de texto general y razonamiento en modo extenso: las pruebas se hicieron con las etiquetas think activadas, hasta 32.768 tokens de razonamiento.
- Generación de código en C, C++, Rust y Python, evaluada con 130 tareas de Exercism.
- Decodificación especulativa con drafter DFlash2, activada por defecto.
- Uso de contexto largo: 128K tokens, con prefill de 50K y caché del prompt entre turnos.
- Soporte de conversaciones multi-turno con el mismo system prompt.
- Tool calling y capacidades de agente: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Cobertura de idiomas: no disponible.

## Casos de uso
- Derecho código asistido en local sobre APU Strix Halo: el modelo resuelve 93,25 de 130 tareas de programación en C, C++, Rust y Python con razonamiento activado, y su huella de memoria (32,4 GiB por defecto, 27,3 GiB en modo mínimo) permite ejecutarlo en una máquina con 128 GB de memoria unificada sin GPU dedicada.
- Entornos con memoria restringida: el modo `--low-memory --cache-ram-bytes off` y la tabla n-grama leída de disco permiten operar con 27,3 GiB de pico cuando no es posible reservar los 32,4 GiB por defecto, a costa de releer el contexto en cada conversación.
- Revisión y completado de código multi-lenguaje: con 128K de contexto útil se pueden cargar repositorios medianos o ficheros fuente extensos en C, Rust y Python para completado y depuración.
- Servidor de inferencia conversacional con prompts largos: 3.768 tok/s de prefill para 50K tokens y 140 tok/s de decode permiten mantener chats con system prompts extensos y respuesta de 512 tokens en 4,67 s por turno de media.
- Análisis de documentos técnicos largos: el límite de 128K admite informes o manuales completos en una sola ventana, con caché de contexto para preguntas sucesivas sobre el mismo documento.
- Prototipado de modelos MoE en investigación: útil para comparar cuantizaciones (KL divergence de 0,0298 frente a BF16) y formatos de baja precisión en hardware no NVIDIA.
- Generación de texto en catalán, gallego o euskera si el modelo base lo soporta: no disponible, los idiomas no constan en la información publicada.

## Benchmarks y rendimiento

Evaluación con 130 tareas de Exercism (C, C++, Rust, Python), 4 semillas por tarea, razonamiento activado hasta 32.768 tokens, temperatura 0,6, top-p 0,95 y top-k 20. La puntuación es el número de tareas resueltas.

| Métrica | Esta release | Unsloth UD-Q4_K_XL | BF16 |
|---|---:|---:|---:|
| Tareas resueltas (de 130) | 93,25 | 87,00 | 90,25 |
| Tareas en C (43) | 34,00 | 31,50 | 33,25 |
| Tareas en C++ (23) | 18,75 | 18,25 | 16,50 |
| Tareas en Rust (30) | 15,25 | 14,25 | 14,25 |
| Tareas en Python (34) | 25,25 | 23,00 | 26,25 |
| Divergencia KL ponderada (62,5% código, 37,5% prosa, ventanas de 8K) | 0,0298 | 0,0208 | referencia |
| Tamaño en disco | 29,0 GiB | 33,8 GiB | 105,1 GiB |
| Memoria pico por defecto | 32,4 GiB | 37,2 GiB | no medido |
| Memoria pico mínima | 27,3 GiB | 31,9 GiB | no medido |

Diferencias y significación estadística (test de signos emparejado):

| Comparación | Diferencia (tareas) | p |
|---|---:|---:|
| Esta release frente a UD-Q4_K_XL | +6,25 | 0,054 |
| Esta release frente a BF16 | +3,00 | 0,38 |
| UD-Q4_K_XL frente a BF16 | −3,25 | 0,34 |

Rendimiento en Strix Halo (Radeon 8060S, gfx1151), runtime Goated `goated-0.3.20261230`, DFlash2, temperatura 0, razonamiento desactivado, límite de 128K, 16 turnos (10 de código, 6 de prosa), contexto de 50K más pregunta de ~70 tokens y respuesta de 512 tokens:

| Métrica | Esta release | Unsloth UD-Q4_K_XL |
|---|---:|---:|
| Segundos por turno (media) | 4,67 | 4,92 |
| Primer turno (lee 50K de contexto) | 16,5 | 16,3 |
| Turnos posteriores de código | 3,37 | 3,58 |
| Turnos posteriores de prosa | 4,77 | 5,17 |
| Decode (tok/s) | 140,0 | 127,5 |
| Prefill de 50K (tok/s) | 3.768 | 4.041 |

## Requisitos de hardware
- Memoria mínima estimada: 27,3 GiB en modo `--low-memory --cache-ram-bytes off` (no se mantienen prompts en RAM) y 32,4 GiB en configuración por defecto.
- Disco: 31,4 GB para el repositorio completo (19,6 GB el modelo, 11,5 GB la tabla n-grama, 0,24 GB el drafter DFlash2).
- GPU verificada: Radeon 8060S integrada en APU Strix Halo (gfx1151), con memoria unificada; producción de 140 tok/s en decode y 3.768 tok/s de prefill con 50K de contexto.
- GPUs de consumo con 24 GB de VRAM (por ejemplo RTX 4090): no cabe la tabla n-grama en RAM ni la configuración por defecto; compatibilidad no confirmada por el autor.
- GPUs profesionales (A100 80 GB, H100 80 GB): compatibilidad del runtime Goated no disponible; el runtime se distribuye para Linux y Windows vía releases de GitHub.
- Opciones de despliegue: exclusivamente el runtime Goated (`gufo serve llm --model Goated-Qw4-35B-4.48bpw.gguf`), versión `goated-0.3.20261228` o posterior. llama.cpp, vLLM, Ollama y TGI no pueden cargar estos formatos según el autor.
- Latencia: 16,5 s para el primer turno con lectura de 50K de contexto; 3,37 s por turno posterior en tareas de código y 4,77 s en prosa (512 tokens de respuesta).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas resueltas (de 130) | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Goated-Qw4-35B 4.48bpw | 20,48 B en pesos (base 35B-A3B) | 128K | 93,25 | 29,0 GiB | Apache 2.0 | Solo runtime Goated |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | mismo base | 128K | 87,00 | 33,8 GiB | Apache 2.0 | llama.cpp, Gufo y runtimes compatibles GGUF |
| Qwen4-35B-A3B BF16 | 35B totales / A3B activos | 128K | 90,25 | 105,1 GiB | Apache 2.0 | Cualquier runtime con soporte BF16 |

Nota: el test de significación indica que la ventaja de esta release sobre UD-Q4_K_XL (p = 0,054) y sobre BF16 (p = 0,38) no alcanza significación estadística al 95% con 130 tareas; además, UD-Q4_K_XL reproduce mejor BF16 en divergencia KL (0,0208 frente a 0,0298).

## Limitaciones y advertencias
- Dependencia de un runtime propietario: los pesos no cargan en llama.cpp ni en Gufo estándar; el autor indica que está enviando pull requests a Gufo, pero no hay fecha de soporte upstream.
- Solo se ha medido en Strix Halo con el runtime Goated; el rendimiento en NVIDIA u otras GPU es desconocido.
- La mejora frente a la cuantización Q4 de Unsloth en tareas de código no es estadísticamente significativa con la muestra publicada (p = 0,054) y empeora la fidelidad token a token al BF16 (KL 0,0298 frente a 0,0208).
- El modo mínimo elimina la caché de prompts en RAM, de modo que cada conversación nueva vuelve a leer todo su contexto, con el coste en latencia correspondiente.
- La tabla n-grama de 11,5 GB se lee de disco bajo demanda: el rendimiento depende de la velocidad del almacenamiento.
- La model card no documenta sesgos, idiomas soportados, alucinación ni comportamiento con tool calling; hay que asumir los del modelo base Qwen4-35B-A3B.
- El drafter DFlash2 procede de terceros (RadixArk, empaquetado por gufo-org) y se incluye sin cambios bajo Apache 2.0; conviene revisar `NOTICE-DFlash2`.
- La licencia Apache 2.0 permite uso comercial, pero el runtime y los formatos Goat/EXL3 condicionan el despliegue real en producción.
- El número de parámetros del Hub (20,48 B) no coincide con la denominación 35B-A3B del modelo base; probablemente refleja el total efectivo tras el empaquetado, pero el autor no lo aclara.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/doctorjei/Goated-Qw4-35B
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Release del runtime `goated-0.3.20261230`: https://github.com/doctorjei/goated-halo/releases/tag/goated-0.3.20261230
- Drafter DFlash2 (GGUF empaquetado): https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
