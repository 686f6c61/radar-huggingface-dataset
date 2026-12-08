# joaohsim/Lumi-Simy

## Resumen

Lumi-Simy es un modelo de 4B parámetros especializado en uso de herramientas (tool calling) y comportamiento agéntico, desarrollado por joaohsim como proyecto personal de estudio sobre post-entrenamiento. Se construye sobre Lumi-Think-4B (de Mateus Nery), que a su vez deriva de CEIA Lumi-4B y, en última instancia, de NVIDIA Nemotron 3 Nano 4B. El modelo emplea una arquitectura híbrida Nemotron-H que combina capas Mamba-2, MLP y atención, con 3.973.556.832 parámetros totales.

El problema que aborda es la selección y encadenamiento de llamadas a herramientas en modelos pequeños: elegir la herramienta correcta, encadenar varias llamadas leyendo sus resultados, realizar llamadas en paralelo, abstenerse cuando ninguna herramienta encaja y, finalmente, responder con el modo de razonamiento activado. El post-entrenamiento se realizó mediante LoRA SFT fusionado en los pesos, con 41,4M de parámetros entrenables, sobre un contexto de 20.480 tokens durante el entrenamiento.

Es relevante porque demuestra que un modelo de 4B, entrenado en una única RTX 4090, puede mejorar sustancialmente en tareas agénticas y de function calling respecto a su base, manteniendo a la vez el rendimiento general en portugués e inglés. El autor declara explícitamente que no está pensado para producción, sino como ejercicio documentado de post-entrenamiento para uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 / MLP / atención (Nemotron-H) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20.480 tokens en entrenamiento; servido con 65.536 tokens en las evaluaciones |
| Tipos de cuantizacion | no disponible (repo en safetensors; el modelo base tiene variantes GGUF) |
| Idiomas soportados | Portugués, inglés |
| Licencia | other (licencia lumi-4b, heredada de ceia-research/lumi-4b) |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es híbrida Nemotron-H, que intercala capas Mamba-2 (modelo de espacio de estados), capas MLP y capas de atención. Esta combinación busca eficiencia en secuencias largas reduciendo el coste cuadrático de la atención pura. El modelo parte de Lumi-Think-4B, convertido de GGUF a safetensors, que ya había sido post-entrenado para razonamiento.

El post-entrenamiento consistió en LoRA SFT fusionado en los pesos finales, con rango r = 32 y α = 32, aplicado sobre las proyecciones `in_proj`/`out_proj` de Mamba, `up_proj`/`down_proj` del MLP y `q_proj`/`k_proj`/`v_proj`/`o_proj` de la atención, sumando 41,4M de parámetros entrenables. Se entrenaron 2 épocas con learning rate 1e-4 y contexto de 20.480 tokens en una única RTX 4090. Los datos de entrenamiento combinan varios conjuntos: VAKRA (IBM Research), gigaverbo-v2-sft, tulu-3-sft-personas-instruction-following, gsm8k-pt, WebInstruct-verified, hermes-function-calling-v1 y When2Call. Además, se mezclaron datos de replay auto-destilados para preservar las capacidades generales del modelo base y evitar el olvido catastrófico.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Razonamiento con modo de pensamiento activado (etiquetas think).
- Selección de herramientas (tool calling) y function calling en formato estructurado.
- Encadenamiento de múltiples llamadas leyendo los resultados intermedios.
- Llamadas paralelas a herramientas y llamadas paralelas múltiples.
- Abstención (detección de irrelevancia) cuando ninguna herramienta es adecuada.
- Razonamiento agéntico multi-paso sobre APIs de bases de datos y dashboards.
- Capacidades matemáticas básicas (entrenado con gsm8k-pt).
- Seguimiento de instrucciones con personas (tulu-3-sft-personas-instruction-following).
- No dispone de visión ni audio según la información disponible.

## Casos de uso

- Agentes de consulta a bases de datos: el modelo puede seleccionar la API de BI adecuada, ejecutar la llamada y leer el resultado para responder, con una precisión del 32,7% en dominios no vistos de VAKRA (frente al 12,2% de su base).
- Generación de dashboards automatizada: con el router de herramientas alcanza el 60,3% en la capacidad 2 de VAKRA, un escenario donde debe elegir entre múltiples APIs de dashboard y encadenar consultas.
- Asistentes con function calling en producción ligera: soporta llamadas simples, múltiples y paralelas, con 94,2 en simple_python y 81,0 en parallel de BFCL, adecuado para integrarse en backends de chat con herramientas.
- Automatización de flujos multi-turno: obtiene 43,0 en multi_turn_base de BFCL, útil para asistentes que mantienen estado y ejecutan varias herramientas a lo largo de una conversación.
- Atención al cliente en portugués: el modelo conserva el rendimiento general de su base en portugués e inglés, por lo que puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens en inferencia.
- Enrutado de herramientas con abstención: su detección de irrelevancia (80,8 en irrelevance, 77,0 en live_irrelevance) permite descartar llamadas innecesarias en pipelines de agentes.
- Estudio y experimentación de post-entrenamiento: al ser un proyecto documentado con LoRA SFT sobre un modelo híbrido, sirve como referencia reproducible para investigar tool use en modelos pequeños.

## Benchmarks y rendimiento

Resultados propios del autor, con protocolo común (thinking on, temperatura 1.0, top_p 0.95). No provienen de leaderboards oficiales.

VAKRA (5 dominios no vistos, juez local gpt-oss-20b):

| Modelo | Capacidad 1 (APIs BI) | Capacidad 2 (APIs dashboard) |
|---|---|---|
| Lumi-Think-4B | 12,2 | 16,5 |
| Qwen3-4B (referencia externa) | 39,2 | 48,3 |
| Lumi-Simy | 32,7 | 51,7 |
| Lumi-Simy + router | 33,1 | 60,3 |
| gpt-oss-20b (teacher, 21B) | 48,2 | 57,0 |

BFCL (v3, `bfcl-eval` 2025.12.17, modo FC):

| Categoría | Lumi-Think | Nemotron 3 Nano 4B | Lumi-Simy | Qwen3-4B |
|---|---|---|---|---|
| simple_python | 90,2 | 95,0 | 94,2 | 95,5 |
| multiple | 89,5 | 94,5 | 90,0 | 97,5 |
| parallel | 76,5 | 56,5 | 81,0 | 91,0 |
| parallel_multiple | 73,5 | 56,0 | 72,0 | 90,0 |
| irrelevance | 82,5 | 75,8 | 80,8 | 80,0 |
| live_simple | 76,0 | 79,8 | 76,7 | 86,0 |
| live_multiple | 72,4 | 73,7 | 72,7 | 81,6 |
| live_parallel | 62,5 | 31,2 | 75,0 | 75,0 |
| live_parallel_multiple | 41,7 | 37,5 | 70,8 | 87,5 |
| live_irrelevance | 75,7 | 76,4 | 77,0 | 77,0 |
| live_relevance | 68,8 | 93,8 | 87,5 | 81,2 |
| multi_turn_base | 25,0 | 23,0 | 43,0 | 39,0 |
| multi_turn_miss_func | 10,5 | 31,5 | 30,5 | 25,5 |
| multi_turn_miss_param | 19,0 | 26,0 | 31,5 | 29,5 |
| multi_turn_long_context | 13,0 | 23,5 | 31,0 | 24,5 |

Frente a Lumi-Think, las mejoras son de +20,4 pp en capacidad 1 (p = 3×10⁻¹¹) y +35,1 pp en capacidad 2 (p = 10⁻²²), con test de McNemar. Frente a Qwen3-4B en VAKRA se observa un empate estadístico (capacidad 1: −6,5 pp, p = 0,06; capacidad 2: +3,3 pp, p = 0,34), aunque Lumi-Simy fue entrenado con el formato de la tarea y Qwen3-4B se evaluó zero-shot.

## Requisitos de hardware

- VRAM estimada: en bf16, unos 8 GB para los ~4B parámetros; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el autor entrenó y evaluó en una única RTX 4090 (24 GB); para inferencia caben también GPUs con 8-12 GB en cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 sin cuantizar y en GPUs de 8 GB o más con cuantización.
- Opciones de despliegue: al usar `custom_code` y arquitectura Nemotron-H, requiere confiar en el código remoto; para GGUF puede recurrirse a llama.cpp u Ollama partiendo del modelo base Lumi-Think-4B en GGUF. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling (BFCL multi_turn_base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumi-Simy | ~4B | 20.480 en entrenamiento; 65.536 en evaluación | 43,0 | other (lumi-4b) | Hugging Face |
| Qwen3-4B | ~4B | 40.960 | 39,0 | no disponible en la información | Hugging Face |
| Nemotron 3 Nano 4B | ~4B | 65.536 en evaluación | 23,0 | no disponible en la información | Hugging Face |
| Lumi-Think-4B | ~4B | 65.536 en evaluación | 25,0 | no disponible en la información | Hugging Face |

Qwen3-4B es más fuerte en llamadas simples y paralelas de un solo turno, mientras que Lumi-Simy supera en las cuatro categorías multi-turno. El teacher gpt-oss-20b (21B) queda por encima en capacidad 1 de VAKRA pero es superado por Lumi-Simy + router en capacidad 2.

## Limitaciones y advertencias

- Proyecto personal de estudio: el autor indica explícitamente que no está pensado para uso en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, puede inventar argumentos o resultados de herramientas.
- Limitaciones de idioma: solo portugués e inglés; no se garantiza comportamiento en otras lenguas.
- Contexto: entrenado con 20.480 tokens; la ventana de 65.536 usada en evaluación es una elección del autor y puede degradar la calidad más allá del contexto de entrenamiento.
- Licencia: licencia `other` heredada de lumi-4b; es necesario revisar los términos de ceia-research/lumi-4b antes de cualquier uso comercial.
- Dependencia de `custom_code`: requiere `trust_remote_code` y revisión del código incluido en el repo.
- En VAKRA, parte de la ventaja puede deberse a que fue ajustado con el formato de la tarea, mientras que las referencias se evaluaron zero-shot.
- Los benchmarks son ejecuciones propias del autor, no resultados de leaderboards independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joaohsim/Lumi-Simy
- Modelo base Lumi-Think-4B (GGUF): https://huggingface.co/Mateus-Nery/lumi-think-4b-GGUF
- CEIA Lumi-4B: https://huggingface.co/ceia-research/lumi-4b
- NVIDIA Nemotron 3 Nano 4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Paper referenciado (arXiv): https://arxiv.org/abs/2504.18851
- Perfil del autor: https://huggingface.co/joaohsim
