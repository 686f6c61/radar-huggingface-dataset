# ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion (i1-GGUF) es una reedición cuantizada del modelo Zyphra/ZAYA1.5-8B-Diffusion, preparada por ggufvault. Se trata de una variante de 8.840 millones de parámetros publicados en el Hub (el autor indica 9,51B en su model card) que Zyphra distribuye con el identificador de arquitectura `ZayaForCausalLM` y una ventana de contexto de 131.072 tokens (128K). El nombre del modelo y las etiquetas de la model card lo asocian a técnicas de *diffusion* y *speculative decoding*, orientadas a reducir el coste computacional de la generación autoregresiva.

Este repositorio no contiene el modelo original en float, sino pesos GGUF cuantizados mediante importancia de matriz (*imatrix*), pensados para ejecutarse localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El paquete incluye el archivo `imatrix.dat` empleado durante la calibración y una plantilla de chat ChatML heredada del modelo base, compatible con *thinking* y con llamadas a herramientas (*tool calling*). Los formatos ofrecidos en esta edición concreta son IQ4_NL, IQ4_XS e IQ2_M; las variantes K-quants estáticas viven en un repositorio hermano.

El interés ahora mismo es doble: por un lado, Zyphra sitúa a ZAYA como una familia joven y activa (esta versión 1.5 añade *diffusion* sobre el lienzo de 8B) y, por otro, ggufvault ha puesto a disposición sus pesos en un formato que permite desplegarlos en una máquina de consumo a cambio de renunciar a algo de precisión. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | `ZayaForCausalLM` (familia ZAYA; etiquetas de la tarjeta: *diffusion*, *speculative-decoding*, *mixture-of-experts*) |
| Par\u00e1metros totales | 8.840.069.624 (seg\u00fan metadatos del Hub) / 9,51B (seg\u00fan la model card del repositorio) |
| Par\u00e1metros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizaci\u00f3n | IQ4_NL, IQ4_XS, IQ2_M (edici\u00f3n i1-GGUF con *imatrix*); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repositorio hermano static K-quants |
| Idiomas soportados | ingl\u00e9s (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Otros datos | Plantilla de chat ChatML (Qwen / Thinking-Ready), 11.392 caracteres, con soporte `--jinja`; tokens EOS: `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1.5-8B-Diffusion, una familia de transformadores autoregresivos identificada internamente como `ZayaForCausalLM` y asociada por las etiquetas de la tarjeta a *diffusion*, *speculative-decoding* y *mixture-of-experts*. La información pública disponible no detalla la configuración interna (número de capas, cabezas, dimensión de embedding, ratio de expertos ni alimentación directa). Tampoco documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Lo único que consta explícitamente es la etiqueta `mixture-of-experts` y la referencia a *diffusion* en el nombre, lo que sugiere un híbrido de transformador y difusión para físicamente repartir el cálculo de generación; la ingeniería exacta, sin embargo, no está explicada en la model card del repositorio cuantizado.

El trabajo técnico que sí está documentado es el proceso de cuantización del propio repositorio: ggufvault ha aplicado una cuantización ponderada por importancia de matriz (*imatrix*), con fijación selectiva y protección de tensores sensibles (`sota_protect`). La calibración se ha realizado con un corpus híbrido de 40 *chunks* de 512 tokens (~20.480 tokens) que mezcla `Bartowski calibration_datav5.txt`, conversaciones multiturno de `teknium/OpenHermes-2.5`, matemáticas de razonamiento en cadena de `openai/gsm8k` y código Python de `iamtarun/python_code_instructions_18k_alpaca`. Ese corpus está pensado para preservar en la cuantización de baja precisión la fiabilidad en chat, llamada a herramientas, cadena de pensamiento matemático y generación de código.

## Capacidades

- Generación de texto conversacional multilingüe con contexto largo de hasta 131.072 tokens, gestionada por la plantilla ChatML embebida en el GGUF.
- Llamada a herramientas y funciones (*function calling*): la plantilla define secciones `<tools>` y `<tool_call>` con nombre y argumentos, e integra el JSON de herramientas en el mensaje de sistema.
- Razonamiento extendido con modo *thinking* híbrido (`enable_thinking = 'hybrid'` en la plantilla Jinja2), pensado para respuestas de cadena de pensamiento cuando se activa.
- Capacidades agénticas y de razonamiento en varios pasos: la combinación de *tool calling* y *thinking* permite encadenar planes de acción, siempre que el agente cliente lo orqueste.
- Perfil orientado a código y matemáticas, reforzado por el corpus de calibración elegido (GSM8K y códigos Python).
- Ligereza de despliegue: los GGUF de 4 y 2 bits están diseñados para caber en GPU de consumo o en CPU con RAM suficiente.

## Casos de uso

- Agentes locales con llamada a herramientas en estaciones de trabajo: el modelo puede emitir JSON de función siguiendo la plantilla ChatML y encadenar varias herramientas gracias a los 128K de contexto, ejecutándose en llama.cpp u Ollama sin salida a la nube.
- Asistentes conversacionales multi-turno con memoria larga: la ventana de 131.072 tokens permite mantener historial extenso de soporte o documentación interna sin truncar, a cambio de una gestión de caché KV proporcional al contexto usado.
- Generación y revisión de código en local: apropiado para repositorios privados que no pueden enviar código a servicios externos, con el matiz de que solo el inglés está declarado como idioma soportado.
- Razonamiento matemático asistido: la combinación de cadena de pensamiento y el corpus GSM8K de calibración lo orientan a explicar paso a paso problemas de aritmética y álgebra escolares.
- Investigación de técnicas de decodificación especulativa y *diffusion*: útil para ingenieros que quieran probar estas variantes de inferencia sobre un GGUF cuantizado antes de comprometerse con pesos completos.
- Despliegue en entornos de escritorio con LM Studio, Jan u Open WebUI: la edición i1-GGUF está empaquetada expresamente para estas interfaces y no requiere compilar llama.cpp desde cero.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `imatrix.dat` para que se pueda reproducir la calibración y estudiar el efecto de IQ2_M frente a IQ4_XS e IQ4_NL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 8,84B de parámetros y cuantización IQ4_XS / IQ4_NL, se esperan del orden de 5-6 GB de pesos, más caché KV. El contexto de 128K completo es inviable en GPU de consumo: la KV caché de un transformador de este tamaño a 128K ocupa decenas de GB, por lo que en la práctica habrá que limitarse a unos miles de tokens de contexto.
- Con IQ2_M el tamaño de los pesos baja de forma notable (aproximadamente 3 GB), pero la degradación de calidad será mayor y conviene medirla antes de usar en producción.
- GPU de consumo: cabe en tarjetas con 8 GB o más de VRAM (RTX 3060 Ti, 3070, 4060 Ti 16 GB, 4070, 4080, 4090) usando IQ4_NL o IQ4_XS con contextos moderados. En 4090 y 4080 se puede aprovechar el modelo casi por completo en una sola GPU.
- GPU profesional: A100/H100 permiten el modelo completo con márgenes holgados y admiten el contexto de 128K solo si se distribuye la KV caché; conviene combinarlo con ya sea FP8 o vLLM con paginación para exprimir contexto largo.
- CPU: al ser GGUF, se puede ejecutar en CPU con suficiente RAM (8-16 GB para cuantizaciones de 4 y 2 bits), a costa de una velocidad mucho menor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y, fuera de GGUF, el modelo base en Hugging Face. vLLM y TGI no son el camino natural para un GGUF; para ellos se usaría el modelo original en safetensors.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (esta edición i1-GGUF) | 8,84B (9,51B según tarjeta) | 128K | Apache-2.0 | GGUF, IQ2_M a IQ4_NL, imatrix |
| ZAYA1.5-8B-Diffusion (original, Zyphra) | 8,84B | 128K | Apache-2.0 | safetensors en Hugging Face |
| ZAYA1.5-8B-Diffusion (static K-quants) | 8,84B | 128K | Apache-2.0 | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Otras familias 8B Apache-2.0 (p. ej. Qwen2.5-7B, Llama 3.1 8B) | 7-8B | 32K-128K | Apache-2.0 / Llama Community | safetensors, GGUF, vLLM |

No se dispone de métricas comparativas de calidad publicadas para esta edición, por lo que la comparativa se limita a parámetros, contexto, licencia y canales de distribución. Frente a las alternativas clásicas de 7-8B, ZAYA1.5-8B-Diffusion declara 128K de contexto y una arquitectura con etiquetas de *diffusion*/*MoE* que la distinguen; a favor tiene Apache-2.0 y la disponibilidad simultánea en safetensors y GGUF.

## Limitaciones y advertencias

- Idioma: solo inglés declarado en las etiquetas del repositorio, tanto del modelo base como de esta edición. No hay evidencia de rendimiento sólido en español ni en otros idiomas.
- Riesgo de alucinación: como cualquier modelo de 8B sin *grounding* explícito, puede inventar hechos, citas o llamadas a funciones.
- Calibración corta: solo ~20.480 tokens de calibración para 8,84B de parámetros. Las cuantizaciones IQ2_M (2 bits) degradan notablemente y deben validarse en la tarea concreta antes de producción.
- Contexto efectivo: aunque la ventana nominal es de 131.072 tokens, la memoria KV lo hace inviable en GPU de consumo; habrá que limitar la longitud real de trabajo o recurrir a atención eficiente/FP8.
- Información incompleta: la model card no detalla número de capas, dimensiones internas, número de expertos ni si hay RLHF/DPO, ni el pipeline de entrenamiento.
- Arquitectura poco convencional: la asociación a *diffusion* y *speculative decoding* sugiere un modo de generación divergente del estándar; algunos runtimes pueden no soportarla por completo, por lo que conviene validar la salida en cada framework.
- Licencia: Apache-2.0 permite uso comercial sin restricciones de atribución agresivas; aun así, revisar la licencia del modelo base por si hubiera términos adicionales condicionales.
- Los pesos GGUF subidos por terceros no están verificados por Zyphra. La calidad de la cuantización depende del corpus de calibración y del proceso del autor; conviene reproducir `imatrix.dat` si se quiere rigor.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Repositorio hermano con K-quants estáticos: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Archivo `imatrix.dat` de calibración: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF/resolve/main/imatrix.dat
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Corpus de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Corpus de calibración GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Corpus de calibración Python Code Instructions 18k Alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
