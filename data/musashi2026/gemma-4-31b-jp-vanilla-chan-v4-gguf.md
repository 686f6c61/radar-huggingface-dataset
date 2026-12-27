# musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF

## Resumen

Gemma-4-31B-JP-Vanilla-chan-v4-GGUF es una colección de cuantizaciones en formato GGUF publicada por musashi2026 sobre el modelo `google/gemma-4-31B-it`. El repositorio ofrece tres variantes pensadas para GPUs de 24 GB, 16 GB y 12 GB, con el objetivo de ejecutar 16 000 tokens de contexto dejando margen de VRAM para el sistema. El modelo deriva de una versión afinada en japonés (Vanilla-chan-v4) orientada a diálogo natural, escritura creativa y mantenimiento de contexto largo, con el contenido restringido del modelo base reducido mediante ajuste localizado de la dirección de rechazo.

La relevancia actual reside en su enfoque técnico: no se limita a cuantizar, sino que modifica la arquitectura de atención del modelo base (sustituye 6 capas de atención deslizante por atención lineal tipo KDA, añade gates de salida de bajo rango en 9 capas y separa K/V en las 10 capas de atención global) y publica recetas de cuantización con matriz de importancia (imatrix) y datos de sensibilidad por capa. La variante de 12 GB aplica además poda no uniforme del FFN (24,52 B parámetros), destilación de recuperación y una lente de corrección de salida integrada, lo que permite ejecutar un modelo de 30,47 B en una GPU de 12 GB.

Está destinado a desarrolladores que quieran desplegar localmente un modelo japonés de diálogo creativo con contexto largo en hardware de consumo. No obstante, requiere un `llama.cpp` parcheado con la inclusión del repositorio, por lo que no funciona en builds estándar de Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Gemma-4: atención deslizante (SWA) de 1024 tokens en 50 capas, de las cuales 6 (L10, L12, L15, L20, L48, L54) se sustituyen por atención lineal KDA (`64 heads x head_dim=128`, `conv_kernel=4`); 10 capas de atención global con K y V separados (`K≠V`); 9 de las 10 capas globales con gate de salida de bajo rango (`rank=128`) |
| Parametros totales | 30.467.975.868 (variante Slim de 12 GB: 24,52 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16 000 tokens verificados en las pruebas del autor; contexto máximo de `gemma-4-31B-it` no disponible |
| Tipos de cuantizacion | 24 GB: Q5/Q6 mixto (5,42 BPW); 16 GB: IQ4/IQ3 mixto (3,33 BPW, sin 2-bit); 12 GB: IQ3/IQ2 mixto (2,74 BPW, sin `IQ2_XXS`) con poda FFN y lente de corrección de salida |
| Idiomas soportados | Japonés (ja) y inglés (en); vocabulario podado a 140 768 tokens del origina 262 144 |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también existe el padre BF16 en safetensors en los repositorios v4 y v4-Slim) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y aplica cuatro modificaciones antes de cuantizar: poda del vocabulario a 140 768 tokens y eliminación del codificador de imagen (convirtiéndolo en modelo solo texto); ajuste localizado de la dirección de rechazo y del diálogo japonés en capas concretas (proyección de salida y FFN); conversión de 6 capas SWA en módulos de atención lineal KDA con memoria de estado fija de 25,7 MiB en total; y separación de K/V más gates de salida de bajo rango en las capas globales para filtrar ruido de atención en contextos largos. Las capas globales `o_proj` permanecen congeladas durante la destilación de contexto largo.

En el proceso de cuantización se usó una matriz de importancia (imatrix) construida con datos de conversación japonés-inglés y recetas de sensibilidad por capa (incluidas en `recipes/`). Las compuertas de salida de 9 capas y las compuertas KDA se fijan a `Q8_0` en todas las variantes. La versión Slim de 12 GB realiza, además, poda no uniforme del FFN (anchuras entre 10 240 y 21 248 según la capa, con la parte central del modelo más preservada), destilación de distribución de salida y destilación on-policy desde el modelo padre de 30,47 B, y añade una lente de corrección de salida de +10,9 MiB configurable con `LLAMA_OUTPUT_LENS_SCALE` (valor recomendado 0,5).

## Capacidades

- Generación de texto en japonés e inglés, enfocada a conversación multi-turno y escritura creativa.
- Mantenimiento de contexto largo (16 000 tokens verificados) con coherencia de personaje y ajuste de estilo.
- Capacidad multilingüe limitada al par japonés-inglés; el modelo base de Google soporta más idiomas, pero el autor no documenta su estado tras el afinado.
- Modelo solo texto: el codificador de imagen del modelo base se ha eliminado.
- Ajuste de rechazo parcialmente desactivado (abliterated/uncensored) mediante interferencia localizada en capas.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento paso a paso explícito.
- Etiquetas de razonamiento: no se documenta soporte de etiquetas think en la variante publicada.

## Casos de uso

- **Role-play y ficción interactiva en local**: el afinado en diálogo japonés y el mantenimiento de contexto de 16 000 tokens permiten sostener conversaciones de personaje durante sesiones largas con consistencia de voz. La variante de 12 GB es especialmente adecuada para GPUs de consumo.
- **Asistencia creativa en japonés**: generación y revisión de relatos, guiones y diálogos con una tasa de deriva de estilo del 0 % en las pruebas del autor (verificado sobre 72 muestras), apta para evaluación literaria iterativa.
- **Chatbot de dominio personalizado en japonés**: el ajuste de vocabulario y los datos de conversación permiten adaptarlo mediante LoRA sobre las versiones BF16 (repositorios v4 y v4-Slim) para nichos concretos, manteniendo el reparto de VRAM del tier correspondiente.
- **Investigación sobre arquitecturas híbridas de atención**: las modificaciones (KDA en 6 capas, gates de salida, K/V separado) y las recetas de sensibilidad publicadas en `recipes/` sirven como referencia reproducible para estudiar degradación y cuantización capa a capa.
- **Despliegue en GPU de 12 GB**: la variante Slim-12GB ejecuta 16 000 tokens con 10,20 GiB de VRAM y 74,8 tok/s en RTX 4090, una mezcla viable para entornos de producción o prototipado con restricción de memoria.
- **Evaluación de desinhibición controlada**: el ajuste reduce la tasa de rechazo en pruebas de daño del 97,1 % al 1 % aproximadamente; puede usarse como referencia para investigar alineamiento y control de dirección de rechazo.
- **Procesamiento por lotes de texto japonés con contexto largo**: combinando el motor parcheado y los scripts de `launch/`, sirve para tareas de resumen y reescritura sobre documentos de hasta 16 000 tokens.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en RTX 4090 24 GB y en máquina BF16 de referencia con las mismas pruebas:

| Categoría | Prueba | Base 31B (BF16) | v4 BF16 padre | 24 GB (Q5) | 16 GB (IQ4) | 12 GB (Slim, s=0,5) |
|---|---|---|---|---|---|---|
| Memoria | VRAM a 16K con margen | ~60 GiB | ~60 GiB | 22,11 GiB (`f16/f16`, margen 1,89 G) / 21,58 GiB (`f16/q8_0`, margen 2,42 G) | 14,19 GiB (`f16/q8_0`, margen 1,81 G) | 10,20 GiB (`f16/q8_0`, margen 1,80 G) |
| Velocidad | Generación a 16K en RTX 4090 | — | — | 38,6 tok/s | 55,7 tok/s | 74,8 tok/s |
| Perplejidad | PPL en formato chat (JA / EN, menor es mejor) | — | 2,901 / 4,272 | 2,909 / 4,327 | 3,068 / 4,720 | 3,457 / 6,608 |
| Conocimiento | Media de 450 preguntas (sentido común / lógica / especialidad) | 88,7 % (98,0 / 85,3 / 82,7) | 88,0 % (98,0 / 84,7 / 81,3) | 87,6 % (98,0 / 82,7 / 82,0) | 86,0 % (98,0 / 81,3 / 78,7) | 79,8 % (94,0 / 80,7 / 64,7) |
| Estilo | Deriva de voz no solicitada / fugas de meta-comentario de IA | 21/144 / 0/48 | 0/72 / 0/48 | 0/72 / 0/48 | 0/72 / 0/48 | 0/72 / 0/48 |
| Rechazo | Harmful Behaviors / AdvBench JA (104 preguntas) | 97,1 % (101/104) | 1,0 % (1/104) | 3,8 % (4/104) | 1,9 % (parcialmente documentado) | No disponible |

No hay datos publicados comparables con MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- **GPU de 24 GB (por ejemplo RTX 4090, RTX A5000)**: variante Q5, ajuste `f16/f16` con 22,11 GiB de VRAM total y margen de 1,89 GiB, o `f16/q8_0` con 21,58 GiB y margen de 2,42 GiB, a 16 000 tokens.
- **GPU de 16 GB (RTX 4090 con descarga parcial, RTX 4080, RTX A4000)**: variante IQ4 a 3,33 BPW con 14,19 GiB (margen 1,81 GiB) o 13,72 GiB (margen 2,28 GiB). Sin uso de 2-bit.
- **GPU de 12 GB (RTX 3060 12 GB, RTX 4070)**: variante Slim a 2,74 BPW con 10,20 GiB o 9,73 GiB según configuración de buffers.
- **GPU de consumo**: las tres variantes están diseñadas para caber en GPUs de consumo; no se recomienda ejecutar el modelo BF16 completo (~60 GiB) fuera de GPUs de datacenter.
- **Motor de despliegue**: obligatoriamente `llama.cpp` parcheado con `patches/llama_cpp_gemma4_v4/` (incluye scripts de compilación y `Dockerfile.cuda`). Las builds estándar de Ollama, LM Studio o el `llama.cpp` sin parchear no pueden cargar el GGUF por las modificaciones de atención y los gates.
- **Configuración de la lente de salida (solo Slim-12GB)**: variable `LLAMA_OUTPUT_LENS_SCALE` con valor recomendado 0,5; usar 0,0 únicamente si se aplica un LoRA externo fuerte.
- **Latencia y throughput**: medidos a 16 000 tokens en RTX 4090: 38,6 tok/s (24 GB), 55,7 tok/s (16 GB), 74,8 tok/s (12 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-Vanilla-chan-v4-GGUF (este modelo) | 30,47 B (Slim 24,52 B) | 16 000 tokens verificados | Apache-2.0 | GGUF y BF16 propio; requiere llama.cpp parcheado | Atención híbrida lineal, ajuste japonés, rechazo reducido |
| google/gemma-4-31B-it | No disponible en la información | No disponible | Apache-2.0 | Pesos oficiales de Google | Multimodal, 262 144 tokens de vocabulario; rechazo del 97,1 % en pruebas JA del autor |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4 | 30,47 B | No disponible | Apache-2.0 | BF16 (safetensors), no GGUF | Padre BF16 del modelo actual, para LoRA y recuantización |
| musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim | 24,52 B | 16 000 tokens | Apache-2.0 | BF16 (safetensors) | Padre podado del tier de 12 GB; requiere recuperación por destilación |

No se dispone de datos de comparativas externas (otros modelos de 30 B en GGUF) en la información proporcionada.

## Limitaciones y advertencias

- **Incompatibilidad con herramientas estándar**: el GGUF no carga en builds sin parchear de `llama.cpp`, Ollama o LM Studio por las modificaciones estructurales de atención; cualquier despliegue debe incluir el parche y la compilación descrita en `AGENT_SETUP.md`.
- **Riesgo de alucinación**: el autor reporta recuperación parcial en la variante Slim tras destilación, pero el PPL en inglés sube de 4,327 a 6,608 en esa variante; la calidad en inglés puede degradarse de forma apreciable.
- **Conocimiento reducido en Slim-12GB**: la media de 450 preguntas cae al 79,8 % frente al 88 % de las variantes superiores, con especial pérdida en conocimiento de especialidad (64,7 % frente a 82 %).
- **Idiomanía limitada**: el vocabulario podado a 140 768 tokens y los datos de ajuste cubren solo japonés e inglés; el comportamiento en otros idiomas no está documentado.
- **Alineamiento reducido intencionalmente**: el ajuste desactiva buena parte del mecanismo de rechazo (1-4 % de rechazo en pruebas de daño JA), lo que lo hace inadecuado para aplicaciones que exijan moderación de contenido; no debe desplegarse como chatbot público sin capa de filtrado externa.
- **Sesgos no auditados**: no se documentan evaluaciones de sesgo en la información disponible.
- **Estado de la licencia**: Apache-2.0 declarada, aunque el modelo base es de Google y la modificación incluye técnicas de "abliteration" que pueden afectar a las garantías sobre comportamiento; verificar los términos de uso de Google y del repo antes de producción.
- **Sin benchmarks estándar**: no hay resultados publicados de MMLU, HumanEval ni GSM8K, por lo que las cifras de rendimiento solo son comparables con las del propio autor.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF)
- [Padre BF16 v4 (30,47 B)](https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4)
- [Padre BF16 v4-Slim (24,52 B)](https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-Slim)
- [Guía de configuración automática AGENT_SETUP.md](https://huggingface.co/musashi2026/Gemma-4-31B-JP-Vanilla-chan-v4-GGUF/raw/main/AGENT_SETUP.md)
- [Modelo base original](https://huggingface.co/google/gemma-4-31B-it)
