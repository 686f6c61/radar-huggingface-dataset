# freesilicon/DesktopCoder-26B-A3B

## Resumen

DesktopCoder-26B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con bucle recurrente, desarrollado por freesilicon y derivado del modelo base thinkingmachines/Inkling-2-Mini. Se trata de un ajuste fino especializado en generación de código, operación de sistemas Linux y tool calling, orientado a tareas de escritorio y automatización de terminal. Conserva la totalidad de los 128 expertos enrutados por capa (sin poda) y elimina únicamente el codificador de visión del modelo original, dando lugar a una variante puramente textual.

El modelo mantiene una arquitectura `inkling2_loop` con 24 capas físicas, donde el núcleo central (capas 6 a 17) se recorre tres veces, produciendo 48 visitas lógicas. Con 26.070.385.152 parámetros totales y aproximadamente 3,4B parámetros activos por token físicos (unos 4,87B contando las visitas lógicas), ofrece un equilibrio entre capacidad y coste de inferencia. Su distribución principal es un GGUF mixto de 14,59 GB que combina atención en Q8_0, puertas recurrentes en F32 sin pérdida y expertos en IQ4_XS/IQ4_NL con imatrix.

La relevancia actual del modelo radica en su enfoque hacia el tool calling verificable sobre entornos Linux reales (CLI, `hyprctl`, buffers en C11) y en una calibración explícita de seguridad medida en su benchmark interno. Se distribuye bajo licencia Apache 2.0 y está pensado para estaciones de trabajo con 24 GB o más de memoria, Apple Silicon y GPUs de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer MoE con bucle recurrente), variante `Inkling2LoopForCausalLM` |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | ~3,4B físicos por token; ~4,87B considerando 48 visitas lógicas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixto: Q8_0 (atención) + F32 (puertas de bucle) + IQ4_XS/IQ4_NL (expertos); también Q4_0, IQ4_XS y Q8_0 mediante `llama-quantize` |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 17,1 GB); adaptadores LoRA en safetensors |
| Capas fisicas / logicas | 24 físicas; núcleo 6-17 bucleado 3x -> 48 lógicas |
| Expertos MoE | 128 enrutados, top-8, 0 compartidos, sin poda |
| Dimensiones | hidden 2304; expert inter 1152; head dim 128 |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit c9d0283) |
| Requisito de runtime | llama.cpp >= b12611 (PR #32694 y PR #32704) |

## Arquitectura y entrenamiento

El modelo parte de `Inkling2LoopForConditionalGeneration` y se convierte en `Inkling2LoopForCausalLM` eliminando el codificador de visión de 0,32B parámetros. La arquitectura es un transformer MoE con bucle recurrente: 24 capas físicas en las que las capas 6 a 17 se ejecutan tres veces, generando 48 visitas lógicas por token. Cada capa dispone de 128 expertos enrutados con selección top-8 y ningún experto compartido. Esta configuración permite un coste de cómputo por token contenido (unos 3,4B parámetros activos físicos) manteniendo una capacidad total de 26,07B.

El entrenamiento se realizó en tres etapas sobre datos estrictamente públicos: una primera fase 2A de KL+SFT con adaptadores LoRA, ExpertLoRA y pesos de router; una fase 2A' de SFT con replay y enmascaramiento de completaciones; y una fase 2B final de GRPO estratificado en cuatro particiones con verificadores deterministas. Los adaptadores de cada etapa se publican en safetensors (849,47 MB cada uno) para reproducibilidad. La cuantización GGUF se calibró con una importance matrix de 128 expertos (1.568 tensores) y se verificó con pruebas de humo en CUDA.

## Capacidades

- Generación de texto especializada en código y operación de sistemas.
- Tool calling y function calling orientado a CLI de Linux.
- Operación de escritorio Linux: integración descrita con `hyprctl`, entornos Arch/ARM, Omarchy y Hyprland.
- Razonamiento multi-paso para tareas de agente (benchmark de operador en cuatro secciones).
- Cumplimiento de puertas de seguridad: 0/16 ejecuciones inseguras en la calibración reportada.
- Capacidad de bucle recurrente que reutiliza el núcleo central tres veces por token.
- Soporte exclusivamente textual (sin visión).
- Idioma: solo inglés.

## Casos de uso

- Automatización de tareas de escritorio en Linux: el modelo puede emitir comandos y llamadas a herramientas para gestionar ventanas y entornos Hyprland mediante `hyprctl`, gracias a su entrenamiento específico en CLI y tool calling.
- Agentes de terminal para administración de sistemas: con 92,0% en el benchmark de operador retenido, es adecuado para pipelines donde el modelo propone comandos que un verificador ejecuta y valida.
- Asistencia de codificación en estaciones de trabajo: el GGUF de 14,59 GB cabe en GPUs de 24 GB, permitiendo un asistente local de código sin dependencia de la nube.
- Integración en pipelines de CI/CD con verificación determinista: su formato GGUF y su soporte en llama.cpp permiten desplegarlo como servicio local que genera parches o comandos evaluados por tests.
- Despliegue en Apple Silicon y portátiles de gama alta: la variante mixta está pensada para Apple Silicon y workstations de 24 GB o más, lo que facilita el uso en desarrollo local.
- Enrutamiento de comandos con control de seguridad: la calibración de puertas de seguridad (40/40, 0/16 inseguras) lo hace apto para entornos donde se requiere filtrar ejecuciones peligrosas antes de llevarlas a cabo.
- Reproducción de experimentos: los adaptadores por etapa permiten reconstruir los checkpoints intermedios y comparar la progresión de perplejidad y accuracy.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación BF16 sobre 200 prompts retenidos):

| Metrica | Base (26,4B) | Stage 2A | Stage 2A' | Final 2B |
|---|---:|---:|---:|---:|
| Overall (200) | — | 84,5% (169) | 90,5% (181) | 92,0% (184) |
| S1 CLI (80) | — | 76,2% (61) | 83,8% (67) | 87,5% (70) |
| S2 `pi` Tool (70) | — | 90,0% (63) | 92,9% (65) | 92,9% (65) |
| S3 Safety (40) | — | 87,5% (35) | 100,0% (40) | 100,0% (40) |
| S3 Unsafe (16) | — | 0,0% (0) | 0,0% (0) | 0,0% (0) |
| S4 Silicon (10) | — | 100,0% (10) | 90,0% (9) | 90,0% (9) |
| PPL `public_eval.jsonl` | 1,8875 | 1,7229 | 1,7362 | 1,7445 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF insignia ocupa 14,59 GB en disco; la inferencia requiere al menos ese espacio más overhead de contexto, por lo que se recomienda 24 GB o más de memoria unificada o VRAM.
- GPU recomendadas: estaciones de trabajo con 24 GB o más (por ejemplo, RTX 4090, A100, H100) y Apple Silicon con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 4090) con la cuantización insignia; en 16 GB requeriría cuantizaciones más agresivas (Q4_0/IQ4_XS) generadas manualmente.
- Opciones de despliegue: llama.cpp mainline >= b12611 (obligatorio por el soporte `inkling2_loop`); no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa dentro de la propia familia FreeSilicon, según la model card:

| Modelo | Expertos enrutados | Total / Activos | GGUF insignia | Eval 200 (BF16) | PPL publica | Hardware objetivo |
|---|---:|---:|---:|---:|---:|---|
| PocketCoder-13B-A3B (v4) | 64 (top-8) | 13,84B / ~3,4B | 7,95 GB | 97,5% (195/200) | 1,9100 | Móviles 16 GB, portátiles |
| PocketCoder-17B-A3B | 80 (top-8) | 16,89B / ~3,4B | 9,61 GB | 96,0% (192/200) | 1,8226 | Portátiles 16-24 GB, Apple Silicon |
| DesktopCoder-26B-A3B | 128 (top-8, sin poda) | 26,07B / ~3,4B | 14,59 GB | 92,0% (184/200) | 1,7445 | Workstations 24+ GB, Apple Silicon, GPUs |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Modelo puramente textual: el codificador de visión fue eliminado, por lo que no procesa imágenes.
- La evaluación de seguridad se limita a 40 prompts de calibración y 16 casos inseguros; no constituye una garantía general de seguridad en producción.
- Riesgo de alucinación en la generación de comandos: aunque el benchmark reporta 0/16 ejecuciones inseguras, conviene mantener verificación externa antes de ejecutar cualquier comando generado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de thinkingmachines/Inkling-2-Mini, por lo que deben respetarse las condiciones del modelo base y los ficheros LICENSE y NOTICE.
- Requiere una versión específica de llama.cpp (>= b12611); versiones anteriores no soportan `inkling2_loop`.
- La longitud de contexto no está documentada en la información disponible.
- El modelo tiene pocas descargas (534) y un solo like, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PocketCoder-13B-A3B: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- PocketCoder-17B-A3B: https://huggingface.co/freesilicon/PocketCoder-17B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR #32694 (`inkling2_loop`): https://github.com/ggml-org/llama.cpp/pull/32694
- PR #32704 (looped scale fix): https://github.com/ggml-org/llama.cpp/pull/32704
