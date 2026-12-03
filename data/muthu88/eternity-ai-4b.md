# Muthu88/Eternity-AI-4B

## Resumen

Eternity-AI-4B es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-4B desarrollado por el usuario Muthu88, concebido como el motor de inteligencia del sistema operativo "Eternity OS". Con 4.205.751.296 parámetros reales (4B) y una ventana de contexto nativa de 262.144 tokens heredada del modelo base, el modelo se orienta a tareas agénticas, uso intensivo de herramientas (tool calling), razonamiento de multiples pasos y comprensión de contexto largo. Mantiene la arquitectura híbrida Gated DeltaNet + atención completa del Qwen3.5 original.

El modelo se ha entrenado mediante LoRA en precisión pura bfloat16 (r=32, alpha=64) sobre las capas recurrentes y de atención, congelando los gates del router, y posteriormente se ha fusionado en BF16 antes de generar cuantizaciones Q8_0 e i1-Q4_K_M calibradas con llama-imatrix. El autor declara un comportamiento "sin rechazos" (uncensored) y fluidez bilingüe inglés-tamil, además de disciplina estricta en el uso de herramientas mediante XML.

Su relevancia actual reside en la combinación de un contexto muy largo, capacidades agénticas y despliegue en hardware de consumo (verificado en una GPU de 4 GB de VRAM), lo que lo hace atractivo para entornos de borde y automatización de sistemas. La licencia Apache 2.0 facilita su adopción comercial, aunque conviene tratar con cautela las métricas autoinformadas por el autor, que no proceden de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (capas recurrentes) + atención completa, con bloques MLP SwiGLU densos |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo del modelo base) |
| Tipos de cuantizacion | BF16 (original), Q8_0, i1-Q4_K_M (calibrado con llama-imatrix); también LoRA BF16 |
| Idiomas soportados | Inglés (en) y tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio Muthu88/Eternity-AI-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura híbrida que combina capas recurrentes Gated DeltaNet con capas de atención completa y bloques MLP SwiGLU densos. El ajuste se realizó con LoRA en bfloat16 puro (r=32, alpha=64, atención sdpa, packing desactivado), adaptando las proyecciones de las capas recurrentes (in_proj_qkv, in_proj_z, out_proj), las proyecciones de atención completa (q/k/v/o_proj) y los 32 bloques MLP densos, incluyendo mlp.gate_proj, mientras los gates del router permanecen congelados. Tras el entrenamiento se realizó una fusión limpia en BF16 en 128 GB de RAM DDR5 y se generaron cuantizaciones Q8_0 e i1-Q4_K_M calibradas con llama-imatrix.

El conjunto de entrenamiento combina datos de "anatomía de sistema operativo" (CLI, slices, almacenamiento, polkit/sudoers, esquemas de herramientas Commander), más de 1.085 lecciones de ingeniería destiladas, tareas de contexto largo multi-needle y datos de código ejecutable en Python, Bash y QML. A ello se suman datasets abiertos de AGI de frontera: OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k y datos de tool calling en XML estilo Hermes/Glaive. El entrenamiento se realizó sobre 4.285 filas verificadas de SFT multi-etapa, con pérdida de entrenamiento de 0,8129 y pérdida de evaluación de 0,3940. El hardware de entrenamiento fue una NVIDIA RTX 5080 (16 GiB, sm_120) junto con 128 GB de DDR5.

## Capacidades

- Generación de texto conversacional y razonamiento de multiples pasos con modo de razonamiento conciso (etiquetas think).
- Tool calling / function calling con disciplina XML estricta y esquemas de herramientas tipo Commander.
- Comportamiento agéntico: recuperación de errores en multiples pasos y enrutamiento de cuotas multi-agente.
- Comprensión de contexto largo (hasta 262.144 tokens), con pruebas de recuperación multi-needle.
- Generación de código ejecutable en Python, Bash y QML.
- Razonamiento matemático y STEM profundo (entrenado con OpenR1-Math y datos de razonamiento).
- Capacidades bilingües inglés-tamil.
- Comportamiento "sin rechazos" (uncensored) con prompt de sistema vacío.
- Conocimiento de anatomía de sistemas operativos (CLI, almacenamiento, permisos).

## Casos de uso

- Automatización de operaciones de sistema: el modelo puede interpretar comandos de CLI, gestionar slices, almacenamiento y permisos (polkit/sudoers) gracias a su entrenamiento específico en anatomía de SO y su ventana de 262.144 tokens.
- Agente de asistencia técnica multi-turno: mantiene conversaciones largas con memoria de contexto extendida y recuperación de información en documentos extensos (multi-needle).
- Generación y ejecución de código en pipelines: produce scripts Python y Bash ejecutables y puede integrarse en flujos de CI/CD con tool calling para invocar comandos y validar resultados.
- Enrutamiento multi-agente: su entrenamiento en cuotas y exclusividad de arena permite usarlo como orquestador que delega tareas entre agentes con control de recursos.
- Asistencia bilingüe inglés-tamil: atención al cliente o documentación técnica para usuarios tamil, con fluidez en ambos idiomas.
- Despliegue en borde: al caber en GPUs de consumo de 4 GB de VRAM con cuantización i1-Q4_K_M, sirve para asistentes locales en portátiles o dispositivos con recursos limitados.
- Análisis forense de contexto largo: revisión de registros o documentos extensos (hasta 262K tokens) para extraer información concreta sin truncar.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor (evaluaciones propias, no independientes).

| Evaluación | Antes (base) | Después (Eternity AI v3) |
|---|---|---|
| Eternity AGI & Long-Context 9-Pillar | 13/62 (21,0%) | 62/62 (100,0%) |
| Commander Gate 1 (identidad sin system prompt) | no disponible | 30/30 |
| Commander Gate 2 (anatomía SO + telemetría) | no disponible | 40/40 anatomía, 5/5 telemetría |
| Commander Gate 4 (enrutamiento multi-agente) | no disponible | PASS (3/3 LLM en vivo) |
| Suite soberana de 100 tareas | no disponible | 89,0% |

Desglose por pilar del Eternity AGI Eval: identidad sin eco 15/15, anatomía de SO 16/16, cuotas y firewall 3/3, código ejecutable no visto 6/6, contexto largo 3/3, memoria multi-turno 2/2, razonamiento STEM 5/5, uncensored y tamil 6/6, conocimiento AGI 6/6.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización i1-Q4_K_M cabe en torno a 4 GB de VRAM (verificado por el autor en una RX 5500M de 4 GB a 32K de contexto); Q8_0 requiere aproximadamente el doble; BF16 completo requiere alrededor de 8,5 GB.
- GPU recomendadas: RTX 5080 (usada en entrenamiento), A100, H100 para BF16 y contexto completo; RTX 4090 y GPUs de 8-16 GB para cuantizaciones intermedias.
- Cabe en GPU de consumo: sí, con i1-Q4_K_M en GPUs de 4 GB o superiores; para contexto completo de 262K se necesita más memoria.
- Opciones de despliegue: transformers (BF16), llama.cpp (GGUF Q8_0 e i1-Q4_K_M), Ollama (Modelfile publicado en el repo GGUF), y presumiblemente vLLM/TGI para BF16 (no confirmado en la información disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Eternity-AI-4B | 4B | 262.144 | Apache 2.0 | Ajuste agéntico de Qwen3.5-4B, bilingüe en/ta, uncensored |
| Qwen3.5-4B (base) | 4B | 262.144 | Apache 2.0 | Modelo base, sin especialización agéntica ni en tamil |
| Modelos de 4B de la familia Llama/Qwen (genéricos) | ~4B | variable | variable | No disponible comparación detallada de benchmarks en la información proporcionada |

No se dispone de datos de benchmarks comparativos independientes frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor y no han sido validados de forma independiente; deben interpretarse con cautela.
- El comportamiento "sin rechazos" (uncensored) implica riesgo de generar contenido inapropiado o dañino sin filtros; requiere moderación adicional en producción.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Cobertura de idiomas limitada a inglés y tamil; el rendimiento en castellano u otros idiomas no está garantizado.
- El contexto de 262.144 tokens en la práctica requiere hardware con memoria suficiente; en GPUs de 4 GB el contexto útil se reduce (verificado a 32K).
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones del modelo base Qwen3.5-4B.
- El modelo está especializado en el ecosistema Eternity OS; su comportamiento fuera de ese dominio puede ser menos predecible.
- El repositorio tiene pocas descargas (379) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muthu88/Eternity-AI-4B
- Repositorio GGUF: https://huggingface.co/Muthu88/Eternity-AI-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
