# ColineApp/hence-mini-4b

## Resumen

Hence-mini 4B es un modelo de autocompletado de código y escritura desarrollado por Coline, un fine-tune de Qwen/Qwen3.5-4B destilado a partir del modelo docente Hence 1 (27B). Su propósito es ofrecer, en un único modelo de 4,66 mil millones de parámetros, tres funciones que normalmente requieren sistemas separados: completado de código, predicción de próxima edición (next-edit) y escritura asistida en documentos, notas, mensajes, tareas y calendario. Incluye una compuerta de confianza (gate) que decide si una sugerencia debe mostrarse o no, lo que reduce el ruido en entornos de edición reales.

El modelo se distribuye bajo licencia Apache-2.0 con pesos fusionados en safetensors, además de builds GGUF (Q8_0 y Q4_K_M) y MLX (4 y 8 bits) pensados para ejecución local. Su tamaño contenido permite desplegarlo en hardware de consumo, y su latencia reportada en una A100 (0,10 s hasta el primer token en pulsaciones posteriores, 0,27 s para una edición completa) lo sitúa como candidato para asistentes de edición en tiempo real.

Es relevante ahora porque cubre un nicho concreto —autocompletado local con control de cuándo sugerir— con un modelo pequeño, completamente abierto (pesos, tokenizador, compuertas y clientes de referencia) y con benchmarks publicados frente a alternativas como Zeta 2.1, Sweep v2, Instinct 7B y GitHub Copilot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B), LoRA de rango 128 fusionada en las capas de texto |
| Parámetros totales | 4.659.865.088 (4,66B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, GGUF Q8_0, GGUF Q4_K_M, MLX 4 bits, MLX 8 bits |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se obtiene mediante un fine-tune con una LoRA de rango 128 fusionada en las capas de texto, lo que da un total de 4,66B parámetros. La destilación se realiza tomando Hence 1 (27B) como modelo docente, de modo que Hence-mini 4B replica sus tres comportamientos (completado de código, predicción de próxima edición y escritura) en un único modelo. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación destacable es la compuerta de confianza (gate) incluida en el repositorio (`gate.json`), que decide si mostrar o no una sugerencia. Según la model card, el modelo permanece en silencio el 99,2% de las veces cuando no debería sugerir nada, frente al 32,1% de su base sin ajustar. El repositorio incluye además un cliente de referencia para llama.cpp y builds locales con su propia compuerta para cada cuantización.

## Capacidades

- Completado de código (code completion) con soporte de fill-in-the-middle (FIM).
- Predicción de próxima edición (next-edit prediction) sobre regiones editables.
- Escritura asistida en documentos, notas, mensajes, tareas y calendario.
- Compuerta de confianza que decide cuándo mostrar una sugerencia y cuándo permanecer en silencio.
- Autocompletado en tiempo real con baja latencia (primer token en 0,10 s en pulsaciones posteriores sobre A100).
- Ejecución local mediante builds GGUF (llama.cpp) y MLX.
- Soporte de plantilla de chat y tokenizador incluidos.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en editores de código: el modelo genera continuaciones y ediciones sobre el código en curso, con soporte FIM y una compuerta que evita sugerencias intrusivas cuando no hay nada útil que proponer.
- Predicción de próxima edición en IDE: dado un cambio reciente en el fichero, propone la edición coherente siguiente; útil en refactorizaciones y renombrados por su rendimiento en CUHK next-edit (29,6% exact match).
- Asistente de escritura en documentos y notas: sugiere frases y párrafos en herramientas de documentación, con una tasa de aceptación del 52,9% en docs y 53,0% en notas cuando se muestra la sugerencia.
- Redacción de mensajes y correos: completa mensajes en clientes de comunicación con contexto conversacional, manteniendo silencio cuando no procede sugerir.
- Gestión de tareas y calendario: propone títulos, descripciones y entradas de calendario (47,8% de aceptación en calendario con la compuerta activa).
- Despliegue local en estaciones de trabajo: gracias a sus builds GGUF Q4_K_M (2,82 GB) y MLX 4 bits (2,39 GB), puede ejecutarse en portátiles y equipos sin GPU dedicada para asistentes de escritura offline.
- Integración en pipelines de edición automatizada: el cliente de referencia para llama.cpp y la compuerta permiten incorporar el modelo en herramientas de edición por lotes o revisión asistida.

## Benchmarks y rendimiento

Resultados publicados en la model card (modelos Hence con compuerta activada salvo en SAFIM y Real-FIM-Eval):

| Test | Hence-mini 4B | Hence-mini 9B | Hence 1 (27B) | Zeta 2.1 (8B) | Sweep v2 (7B) | Instinct (7B) | GitHub Copilot | Qwen2.5-Coder (32B) | Qwen3.5-4B (base) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Instinct: rated good (4-5/5) | 43,5% | 44,1% | **47,9%** | 29,3% | 23,8% | 38,2% | 21,5% | – | 18,0% |
| Instinct: exact match | 25,0% | 23,9% | **27,1%** | 8,6% | 5,7% | 20,9% | 5,2% | – | 3,0% |
| CUHK next-edit: exact match | 29,6% | 33,7% | **51,0%** | 26,0% | 18,4% | 0,0%* | 28,1% | – | 5,6% |
| Zed eval set: pass rate (de 32) | 59,4% | 65,6% | 62,5% | **84,4%** | 71,9% | 40,6%* | 59,4% | – | 37,5% |
| SAFIM: tests passed (raw, sin gate) | 52,0% | 57,7% | 69,8% | 51,3% | – | – | 51,3%† | **72,8%** | – |
| Code, kept when shown | 64,4% | 65,5% | **69,0%** | – | – | – | – | – | 15,3% |
| Docs, kept when shown | 52,9% | **58,0%** | 55,8% | – | – | – | – | – | 14,3% |
| Notes, kept when shown | **53,0%** | 31,0% | 34,4% | – | – | – | – | – | 14,4% |
| Messages, kept when shown | 52,0% | 53,4% | **59,5%** | – | – | – | – | – | 16,8% |
| Tasks, kept when shown | 55,0% | 56,6% | **66,8%** | – | – | – | – | – | 19,9% |
| Calendar, kept when shown | 47,8% | 61,8% | **74,9%** | – | – | – | – | – | 13,7% |
| Permanece en silencio cuando no procede sugerir | **99,2%** | 98,9% | **99,2%** | – | – | – | – | – | 32,1% |

\* Instinct con prompts construidos por Coline; CUHK encaja mal con su región editable de 7 líneas. † GitHub Copilot sobre una muestra de 2.710 casos.

Con la compuerta, Hence-mini 4B muestra sugerencia en el 63,1% de los casos donde se desea una (Hence-mini 9B 69,2%, Hence 1 74,5%). Sin compuerta, la tasa de aceptación global sería del 34,6% para el 4B, 38,5% para el 9B y 43,0% para Hence 1.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB en bf16, 4,61 GB en GGUF Q8_0, 2,82 GB en GGUF Q4_K_M y 2,39 GB en MLX 4 bits.
- GPU recomendadas: A100 para los datos de latencia publicados (0,10 s hasta primer token en pulsaciones posteriores, 0,27 s por edición completa). Para inferencia local basta una GPU de consumo con 4-8 GB de VRAM en cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, con los builds GGUF Q4_K_M y MLX 4 bits; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (cliente de referencia incluido), MLX, transformers (safetensors) y formatos GGUF. No se documentan vLLM ni TGI en la información disponible.
- Latencia y throughput: latencia reportada en A100 de 0,10 s (primer token) y 0,27 s (edición completa); Hence 1 en los mismos prompts: 0,36 s y 0,94 s. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Next-edit (CUHK exact) | SAFIM (raw) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Hence-mini 4B | 4,66B | no disponible | 29,6% | 52,0% | Apache-2.0 | HF (safetensors, GGUF, MLX) |
| Hence-mini 9B | ~9B | no disponible | 33,7% | 57,7% | Apache-2.0 | HF |
| Hence 1 | 27B | no disponible | 51,0% | 69,8% | Apache-2.0 | HF |
| Zeta 2.1 | 8B | no disponible | 26,0% | 51,3% | no disponible | no disponible en la información |
| Instinct | 7B | no disponible | 0,0% | – | no disponible | no disponible en la información |
| Sweep v2 | 7B | no disponible | 18,4% | – | no disponible | no disponible en la información |

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- No es equivalente a Hence 1: según la model card, rinde aproximadamente dos tercios de Hence 1 en las pruebas propias del autor.
- La compuerta de confianza condiciona fuertemente el comportamiento: con gate muestra sugerencias en el 63,1% de los casos deseados, y la regla de la compuerta activa la de notas en el 4B pero no en el 9B ni en Hence 1, lo que afecta a la comparabilidad de resultados.
- Riesgo de alucinación en sugerencias de código y texto no cuantificado en la información disponible; la compuerta mitiga pero no elimina sugerencias incorrectas.
- El rendimiento en CUHK next-edit (29,6%) queda por debajo de GitHub Copilot (28,1%) solo marginalmente y muy por debajo de Hence 1 (51,0%); en Zed queda por detrás de Zeta 2.1 y Sweep v2.
- Los benchmarks son los publicados por el autor con su propio harness y formato de prompt; los rivales se ejecutaron en las mismas condiciones que en la model card de Hence 1, pero no hay validación independiente.
- Longitud de contexto no documentada, lo que limita la planificación de casos con ventanas largas.
- Aunque la licencia es Apache-2.0, conviene revisar el fichero `NOTICE` incluido en el repositorio por posibles atribuciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ColineApp/hence-mini-4b
- Página del producto: https://coline.app/hence
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo docente (Hence 1): https://huggingface.co/ColineApp/hence-1
- Modelo hermano (Hence-mini 9B): https://huggingface.co/ColineApp/hence-mini-9b
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
