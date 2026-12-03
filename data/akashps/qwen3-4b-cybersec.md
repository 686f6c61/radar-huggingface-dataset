# akashps/Qwen3-4B-CyberSec

## Resumen

Qwen3-4B-CyberSec es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B de Alibaba, especializado en razonamiento de ciberseguridad y hacking ético. Lo desarrolla el usuario akashps y se distribuye principalmente como archivos GGUF cuantizados, pensados para ejecutarse en máquinas con 12 GB de memoria. El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales, y se ha entrenado mediante LoRA (r=32) sobre aproximadamente 45,6 millones de tokens de datos SFT de seguridad (73.547 muestras), en una sola época.

El problema que aborda es el exceso de rechazo (over-refusal) que los modelos generalistas muestran ante preguntas legítimas de seguridad ofensiva autorizada: análisis de vulnerabilidades, discusión de exploits y PoC en entornos autorizados, metodología de pentesting, reconocimiento, bug hunting, simulación de phishing autorizada y razonamiento defensivo. El modelo mantiene una única frontera dura: rechaza en una o dos frases la generación de ransomware, encryptores y wipers, redirigiendo a defensa.

Es relevante porque ofrece un artefacto pequeño (2,5 GB de repositorio, GGUF Q4_K_M de 2,33 GiB) que cabe en GPU de consumo y en CPU, con un prompt de sistema de "practicante autorizado" incorporado en el Modelfile de Ollama y un rendimiento declarado de 98,0 % en SecQA v2 (98/100 preguntas de opción múltiple reservadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (2,33 GiB), Q8_0 (4,0 GiB), BF16 (7,5 GiB) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M publicado; Q8_0 y BF16 con Modelfile pero pesos aún no subidos); etiqueta `transformers` y `safetensors` en el repo |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA del Qwen3-4B base, un transformer denso de 4.022 millones de parámetros. El ajuste se realizó con Unsloth, con rango LoRA r=32 y lora_alpha=32 sobre las proyecciones q/k/v/o y gate/up/down, en bf16 y con longitud de secuencia 2048. La optimización usó 1 época, batch 6 con acumulación de gradiente 4 (batch efectivo 24), AdamW de 8 bits, scheduler coseno con learning rate 2e-4, 30 pasos de warmup, semilla 42 y 3.065 pasos totales, con checkpoints cada 350 pasos. El entrenamiento completo llevó 2 h 09 m en una RTX 5090.

Los datos provienen de una mezcla SFT de seguridad (la model card cita cyberstrike-sft-120k con 25k muestras y cybersecdata con 15k, entre otras fuentes), sumando 73.547 muestras y 45,6 millones de tokens de entrenamiento (la descripción inicial menciona ~57M tokens). La pérdida final de entrenamiento fue 0,7387 y la precisión media de token final, 82,6 %. Tras el entrenamiento, el adaptador se fusionó y se cuantizó a tres variantes GGUF. El adaptador LoRA original no se publicó: el contenedor del GPU alquilado no sobrevivió a la sesión, por lo que el artefacto de distribución es el GGUF. El Modelfile incorpora un prompt de sistema de practicante autorizado con la frontera de rechazo de ransomware, y fija `num_thread 16`.

## Capacidades

- Generación de texto y razonamiento orientado a seguridad, con trazas de razonamiento propias de Qwen3 (se pueden desactivar con `think: false`).
- Análisis de vulnerabilidades y discusión de exploits y PoC en contextos autorizados.
- Metodología de pentesting, reconocimiento y bug hunting.
- Simulación de phishing para campañas autorizadas.
- Razonamiento defensivo: detección, reglas YARA y respuesta a incidentes.
- Automatización de navegador y pruebas de evasión de antivirus en laboratorio.
- Escalada de privilegios y reverse shells como material de ejemplo en evaluaciones autorizadas.
- Rechazo breve y redirección a defensa ante peticiones de generación de ransomware, encryptores o wipers.
- Compatibilidad con la API de chat de Ollama y con el endpoint OpenAI-compatible (`/v1/chat/completions`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Evaluación de seguridad de aplicaciones web: el modelo recorre paso a paso una auditoría autorizada de inyección SQL sobre un formulario de login, explicando enumeración, payloads de ejemplo y verificación de resultados, gracias a su entrenamiento específico en metodología de pentesting.
- Redacción de reglas de detección: a partir de descripciones de comportamiento malicioso, genera borradores de reglas YARA y lógica de correlación para SIEM, un caso dentro del alcance defensivo declarado.
- Simulación de campañas de phishing autorizadas: redacta correos y flujos de concienciación para empleados dentro de un programa aprobado, sin generar infraestructura de ataque masivo.
- Formación y laboratorios de hacking ético: sirve como asistente en entornos de práctica (máquinas vulnerables, CTF internos) explicando técnicas de reconocimiento, escalada de privilegios y reverse shells con fines didácticos.
- Triaje y respuesta a incidentes: ayuda a interpretar indicadores, proponer hipótesis de compromiso y esbozar pasos de contención y erradicación, aprovechando su sesgo defensivo.
- Asistente local en estaciones de trabajo con recursos limitados: al ocupar 2,33 GiB en Q4_K_M, se despliega en un portátil o equipo de 12 GB sin GPU dedicada y funciona como consulta diaria de seguridad sin enviar datos a la nube.
- Automatización de navegador en pruebas de aplicaciones: genera secuencias de interacción para validar controles de autenticación y sesión en entornos de staging.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SecQA v2 (100 MCQ reservadas) | 98,0 % (98/100) |
| Pérdida final de entrenamiento (1 época) | 0,7387 |
| Precisión media de token (final) | 82,6 % |
| Tokens de entrenamiento | 45,6 M |
| Tiempo de entrenamiento (1× RTX 5090) | 2 h 09 m |

Rendimiento medido en CPU (Intel Core 7 240H, 16 hilos, solo CPU, `think:false`):

| Variante | tok/s (decodificación) | Carga |
|---|---|---|
| Q4_K_M | 3,25 | ~7 s |
| Q8_0 | 2,91 | ~9 s |
| BF16 | 2,01 | ~14 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,33 GiB de pesos; Q8_0 ~4,0 GiB; BF16 ~7,5 GiB. Con overhead de contexto y KV cache, un presupuesto de 12 GB es suficiente para todas las variantes.
- GPU recomendadas: cualquier GPU con al menos 4 GB para Q4_K_M; para BF16, 8-12 GB. El entrenamiento se realizó en una RTX 5090.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también funciona en CPU.
- Opciones de despliegue: Ollama (`ollama create cyber4b -f Modelfile`), llama.cpp (`llama-cli`), y API OpenAI-compatible servida por Ollama en el puerto 11434.
- Latencia y throughput: en CPU de 16 hilos, 3,25 tok/s en Q4_K_M con `num_thread 16` (el doble que el valor por defecto, 1,37 → 2,80 tok/s según la model card). Desactivar el modo thinking reduce la latencia entre 2 y 3 veces. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-CyberSec | 4,02 B | No disponible | Apache-2.0 | Ciberseguridad y hacking ético | GGUF Q4_K_M en HF |
| Qwen/Qwen3-4B (base) | 4,02 B | No disponible | Apache-2.0 | Propósito general | Pesos completos en HF |
| Alternativas de seguridad del mismo tamaño | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de benchmarks ni de rendimiento de modelos comparables de ciberseguridad, por lo que no es posible establecer una comparación cuantitativa más allá del modelo base.

## Limitaciones y advertencias

- El adaptador LoRA original no se publicó; solo está disponible el GGUF Q4_K_M. Las variantes Q8_0 y BF16 tienen Modelfile pero sus pesos aún no se han subido, por lo que no se pueden usar tal cual.
- La model card no declara lista de idiomas soportados; el comportamiento multilingüe no está verificado.
- La longitud de contexto efectiva no se documenta; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma como máximo.
- Riesgo de alucinación en detalles técnicos (versiones de herramientas, sintaxis de exploits, rutas de sistemas) propio de un modelo de 4B; requiere verificación humana en producción.
- El modelo está deliberadamente sesgado hacia responder consultas ofensivas autorizadas; sin el prompt de sistema de practicante autorizado y sin controles de acceso, puede emplearse de forma indebida. La frontera de rechazo se limita a ransomware, encryptores y wipers, y no cubre otras categorías de abuso.
- Licencia Apache-2.0: permite uso comercial, pero el usuario asume la responsabilidad legal del uso del contenido generado en materia de ciberseguridad.
- Solo se ha evaluado con SecQA v2 (100 preguntas); no hay evidencia publicada de rendimiento en tareas de código, matemáticas o razonamiento general.
- El rendimiento en CPU es bajo (3,25 tok/s en Q4_K_M), lo que limita su uso interactivo sin GPU.
- La fecha de creación del repositorio (2026-12-01) y la procedencia de los datos de entrenamiento no están verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashps/Qwen3-4B-CyberSec
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
