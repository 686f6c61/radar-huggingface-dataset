# N71-AE/MODL-1-25M

## Resumen

MODL-1-25M es un modelo de lenguaje de 25,8 millones de parámetros activos (más 16,8 millones adicionales almacenados en una memoria flash offloaded de tipo Engram) desarrollado por N71-AE. Se trata de una prueba de concepto entrenada desde inicialización aleatoria para validar una arquitectura denominada MODL (Modular, Offloaded, Dynamic, Looped), pensada específicamente para operar dentro de los estrictos límites de RAM de dispositivos móviles y edge. El modelo cubre inglés y árabe (incluyendo variante emiratí) y se distribuye bajo licencia GPL-3.0.

La propuesta técnica combina cuatro pilares: profundidad en bucle (looped transformer), offloading de memoria a flash sin consumo de RAM, anchos dinámicos (Matformer) y adaptadores multi-LoRA intercambiables en caliente. El objetivo declarado es evitar la pérdida de calidad que supone simplemente reducir un transformer denso, manteniendo la inferencia viable en un entorno Android 14 con 4 GB de RAM.

El modelo se entrenó sobre 2.000 millones de tokens con un vocabulario y tokenizador propios, y se publica junto con un runtime en Rust sin dependencias y una aplicación Android. Es relevante ahora como blueprint escalable: sus autores sostienen que cada pilar es invariante a escala y que la receta podría trasladarse a 150M-1B de parámetros activos, aunque esa curva de escalado queda pendiente de verificación futura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad en bucle (looped), Matformer de ancho dinámico, memoria Engram offloaded a flash y adaptadores multi-LoRA |
| Parámetros totales | 42.607.873 (safetensors); 25,8M activos + 16,8M offloaded |
| Parámetros activos | 25,8M |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (11,4-14,3 MiB); entrenamiento/inferencia de referencia en bf16 |
| Idiomas soportados | Inglés y árabe (incluye árabe emiratí) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MODL se articula en cuatro componentes. El primero es la profundidad en bucle: el modelo reutiliza bloques de transformer en varias pasadas, aumentando la profundidad efectiva sin incrementar el número de parámetros. El segundo es la memoria Engram offloaded a flash, que actúa como almacén de conocimiento de gran capacidad sin ocupar RAM durante la inferencia. El tercero es Matformer, que permite anchos dinámicos según el presupuesto de cómputo disponible. El cuarto son adaptadores multi-LoRA intercambiables en caliente, con una variante específica ("Shield") afinada para tareas de seguridad on-device.

El entrenamiento partió de inicialización aleatoria y consumió 2.000 millones de tokens. La composición del dataset incluye FineWeb-Edu, FineWeb-2, Jais-3-Data, SmolLM-corpus, OpenCodeInstruct, FineMath, Stack Exchange Preferences y Aqua-RAT, lo que cubre texto educativo, código, matemáticas, razonamiento y contenido en árabe. La model card menciona métricas de perplejidad, bits-per-byte (BPB), F1 y accuracy, e indica que las ganancias reportadas reflejan la receta completa (arquitectura, optimizador y datos curados), no solo la arquitectura. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y árabe (incluida la variante emiratí).
- Razonamiento básico y respuesta a preguntas de opción múltiple (ARC, BoolQ, MMLU).
- Comprensión de sentido común y razonamiento físico elemental (PIQA, HellaSwag, WinoGrande).
- Conocimiento científico a escala reducida (SciQ).
- Capacidad de código y matemáticas derivada de los datasets de entrenamiento (OpenCodeInstruct, FineMath), aunque no se reportan benchmarks específicos de HumanEval o GSM8K.
- Adaptadores multi-LoRA intercambiables, incluida la variante Shield para tareas de seguridad on-device.
- Inferencia en dispositivo mediante runtime propio en Rust (AVX2/NEON) y aplicación Android.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Clasificación y moderación de contenido on-device: la variante Shield está afinada para tareas de seguridad, por lo que puede ejecutarse localmente en Android para filtrar texto sin enviar datos a la nube.
- Autocompletado y sugerencias de texto en teclados móviles: con 11,4-14,3 MiB en INT4 y latencias de 41-75 ms en Android 14, encaja en el presupuesto de un teclado predictivo en inglés y árabe.
- Asistentes de bolsillo sin conectividad: el runtime en Rust sin dependencias permite desplegar generación de texto en dispositivos aislados o con conectividad intermitente.
- Procesamiento de texto árabe emiratí en aplicaciones locales: el modelo reporta BPB específico para Emirati (1,209) y UAE-32 (1,778), lo que lo hace útil para normalización o etiquetado de contenido dialectal.
- Filtrado y enrutado de consultas en el borde: dado su bajo coste, puede preclasificar consultas antes de derivarlas a un modelo mayor en servidor.
- Prototipado e investigación de arquitecturas eficientes: sirve como banco de pruebas reproducible para estudiar looped transformers, offloading Engram y Matformer antes de escalar.
- Educación y demos de IA en dispositivos de gama baja: permite mostrar generación de texto en hardware con 4 GB de RAM sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados de `lm-evaluation-harness 0.4.13` (0-shot, splits completos, bf16):

| Modelo | Params | Tokens | PIQA | ARC-E | SciQ | HellaSwag | WinoGrande | ARC-Chal | BoolQ | MMLU |
|---|---|---|---|---|---|---|---|---|---|---|
| MODL Base (25M) | 25,8M (+16,8M flash) | 2,0B | 57,5 | 41,8 | 62,6 | 27,4 | 50,9 | 21,6 | 44,6 | 23,7 |
| MODL (25M) Shield | 25,8M (+16,8M flash) | 2,0B | 57,8 | 36,9 | 57,7 | 27,1 | 51,0 | 25,4 | 46,7 | 25,3 |
| Pythia (31M) | 30,5M | 2,1B | 53,8 | 30,2 | 26,1 | 25,5 | 49,9 | 21,0 | 37,9 | 22,9 |
| Pythia (70M) | 70,4M | 2,1B | 56,3 | 30,8 | 44,7 | 25,8 | 50,0 | 21,1 | 41,0 | 23,0 |
| Pythia (160M) | 162,3M | 2,1B | 55,0 | 30,7 | 42,1 | 26,5 | 50,5 | 21,5 | 60,4 | 23,0 |
| Ettin (32M) | 32,1M | 8,5B | 57,6 | 29,8 | no disponible | 26,7 | 52,1 | 24,7 | 37,8 | 22,9 |
| Ettin (32M) | 32,1M | 2T | 57,4 | 33,2 | no disponible | 28,4 | 51,5 | 23,8 | 37,8 | 22,9 |
| SmolLM2 (135M) | 134,5M | 2T | 68,4 | 64,5 | 84,3 | 43,2 | 52,0 | 29,4 | 60,5 | 24,3 |

Bits-per-byte (BPB, menor es mejor; 150 documentos no vistos más UAE-32):

| Modelo | Tokens | EN-Edu | Code | Math | TechQA | 4D EN/Tech | AR-MSA | Emirati | 6D Avg | UAE-32 |
|---|---|---|---|---|---|---|---|---|---|---|
| MODL Base (25M) | 2,0B | 0,992 | 0,219 | 1,102 | 1,186 | 0,875 | 0,675 | 1,209 | 0,897 | 1,778 |
| MODL (25M) Shield | 2,0B | 1,407 | 0,434 | 1,724 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Latencia reportada en Android 14: 41-75 ms por inferencia.

## Requisitos de hardware

- VRAM/RAM para inferencia: 11,4-14,3 MiB en INT4; el checkpoint de referencia en bf16 ocupa menos de 0,4 GB en disco.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para CPU móvil y edge. En servidor puede ejecutarse en cualquier GPU moderna, pero no se reportan cifras de throughput en GPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU de móvil.
- Opciones de despliegue: runtime propio en Rust sin dependencias (AVX2/NEON) y aplicación Android oficial. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia estimada: 41-75 ms en Android 14. Throughput en servidor no disponible.

## Comparativa con modelos similares

| Modelo | Params | Tokens | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MODL (25M) | 25,8M activos (+16,8M flash) | 2,0B | no disponible | 23,7-25,3 | GPL-3.0 | Hugging Face + GitHub + app Android |
| Pythia (31M) | 30,5M | 2,1B | 2.048 (estándar de la familia) | 22,9 | Apache-2.0 | Hugging Face |
| Ettin (32M) | 32,1M | 8,5B-2T | 2.048 (estándar) | 22,9 | Apache-2.0 | Hugging Face |
| SmolLM2 (135M) | 134,5M | 2T | 8.192 (según model card) | 24,3 | Apache-2.0 | Hugging Face |

MODL compite favorablemente con Pythia y Ettin de tamaño similar en PIQA, SciQ y ARC-Easy pese a usar menos tokens de entrenamiento, pero queda por debajo de SmolLM2 (135M) en la mayoría de tareas, algo esperable por la diferencia de escala. La ventaja diferencial de MODL es su huella INT4 y su runtime móvil, no el rendimiento bruto.

## Limitaciones y advertencias

- Modelo de 25,8M de parámetros: el conocimiento factual y la coherencia en generación libre son muy limitados; MMLU en torno al 24 % refleja un rendimiento cercano al azar en conocimiento enciclopédico.
- Riesgo elevado de alucinación en preguntas abiertas y en generación de código o matemáticas no verificadas.
- Solo soporta inglés y árabe; no hay evidencia de transferencia a otras lenguas.
- Longitud de contexto no documentada: no se debe asumir una ventana larga en producción.
- Licencia GPL-3.0: impone obligaciones de copyleft sobre obras derivadas distribuidas; conviene revisar compatibilidad antes de uso comercial propietario.
- Los benchmarks proceden del propio autor y de la model card; no hay verificación independiente.
- La afirmación de escalabilidad a 150M-1B de parámetros es una hipótesis, no un resultado medido.
- No se documenta soporte de tool calling ni de flujos agénticos, por lo que no es adecuado para pipelines que dependan de function calling.
- El checkpoint "Shield" muestra degradación en BPB respecto al Base en varios dominios (EN-Edu 1,407 frente a 0,992), lo que sugiere un ajuste específico que sacrifica calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/N71-AE/MODL-1-25M
- Perfil del autor en Hugging Face: https://huggingface.co/N71-AE
- Repositorio GitHub (código, runtime Rust y app Android): https://github.com/N71-AE/MODL-1-25M
- Evaluaciones held-out: https://github.com/N71-AE/MODL-1-25M/tree/main/data/eval
- Licencia: https://github.com/N71-AE/MODL-1-25M/blob/main/LICENSE
