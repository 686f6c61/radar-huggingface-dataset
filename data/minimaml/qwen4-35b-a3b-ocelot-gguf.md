# MinimaML/Qwen4-35B-A3B-OCELOT-GGUF

## Resumen

MinimaML/Qwen4-35B-A3B-OCELOT-GGUF es una cuantización a 4 bits (Q4_K_M) del modelo Qwen4-35B-A3B, desarrollada por Minima Machine Learning (MinimaML) y publicada en formato GGUF para su uso directo en llama.cpp. El modelo base, de arquitectura MoE (Mixture of Experts) y unos 56.376 millones de parámetros totales según los metadatos del Hub, plantea una relación de 35B totales y 3B activos en su denominación.

La propuesta diferencial de esta cuantización es la fidelidad al modelo original en 16 bits: el autor reporta un KL de 0,0367 frente al modelo de referencia, un 8,8 % mejor que la cuantización UD-Q4_K_M de Unsloth en la misma configuración, con velocidades de lectura y escritura similares. Para lograrlo se combinan expertos redondeados con cuidado y entrenamiento de componentes pequeños para imitar la salida del modelo 16-bit.

Es relevante ahora porque ofrece una alternativa compacta (23,59 GB la primera parte, más una segunda parte de 21,76 GB con la tabla de n-gramas en 8 bits) que corre en llama.cpp estándar y puede ejecutarse en una GPU de consumo de 16 GB como la RTX 5080 repartiendo expertos en RAM, manteniendo resultados de razonamiento próximos al modelo original en benchmarks como AIME, GPQA y LiveCodeBench.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base Qwen/Qwen4-35B-A3B |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); denominación comercial 35B |
| Parámetros activos | no disponible (la denominación A3B sugiere 3B activos, sin dato confirmado) |
| Longitud de contexto | 16.384 tokens en la configuración de referencia; no disponible la ventana máxima del modelo base |
| Tipos de cuantización | GGUF Q4_K_M (4 bits), imatrix, con tabla n-grama en 8 bits en la parte 2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sharded en dos ficheros, 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE) y una capa MTP (Multi-Token Prediction), tomada sin cambios del GGUF de Unsloth (Apache-2.0), que se utiliza para decodificación especulativa en llama.cpp. La cuantización Q4_K_M aplica una matriz de importancia (imatrix) y un proceso de redondeo y entrenamiento de componentes pequeños para reducir la divergencia respecto al modelo en 16 bits.

Los datos usados para el redondeo y el entrenamiento incluyen github-code-clean (ficheros con licencias permisivas), OpenCodeInstruct, OpenCodeReasoning, OpenMathReasoning (NVIDIA, CC BY 4.0), Magicoder-OSS-Instruct, trayectorias de SWE-smith y SWE-Gym, UltraChat 200k (MIT), Glaive function calling v2, NuminaMath-CoT (Apache-2.0) y respuestas generadas por el propio Qwen4-35B-A3B a prompts de estos conjuntos. Se eliminaron muestras solapadas con benchmarks comunes. La evaluación de fidelidad se realizó con KL sobre 45 ventanas de 8.192 tokens de respuestas del modelo 16-bit con modo thinking activado, cubriendo código, matemáticas y texto general no usado en entrenamiento.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking.
- Resolución de problemas de matemáticas y ciencia (evaluado en AIME y GPQA).
- Generación y razonamiento sobre código (evaluado en LiveCodeBench).
- Soporte de function calling (datos de entrenamiento de Glaive function calling v2).
- Capacidad de agentes y trayectorias de código en varios pasos (datos de SWE-smith y SWE-Gym).
- Decodificación especulativa mediante la capa MTP con `--spec-type draft-mtp`.
- Capacidad multilingüe: no disponible (sin documentar en la model card).
- Compatible con endpoints (`endpoints_compatible`) y servidor llama.cpp con plantilla `--jinja`.

## Casos de uso

- Despliegue en GPU de consumo: con `-ncmoe 24` el modelo cabe en una GPU de 16 GB como la RTX 5080 dejando expertos en RAM, con 16K de contexto y MTP activado; útil para experimentación local sin clúster.
- Razonamiento matemático asistido: para resolver problemas de nivel competición (AIME), donde la cuantización obtiene 91,1 frente a 93,1 del 16-bit, con una degradación mínima.
- Preguntas científicas de alto nivel: GPQA en 85,2 (superior al 16-bit en esa evaluación), adecuado para asistentes de estudio o revisión técnica de ciencias.
- Generación de código en pipelines locales: LiveCodeBench 62,3 con soporte de function calling, integrable en flujos de CI/CD o asistentes de editor que requieran ejecución en hardware propio.
- Agentes de ingeniería de software: entrenado con trayectorias de SWE-smith y SWE-Gym permite uso como base para agentes que resuelven issues o parchean repositorios de forma iterativa.
- Servicio de chat con contexto largo: 16K tokens de contexto en la configuración de referencia, adecuado para conversaciones multi-turno y análisis de documentos extensos.
- Evaluación comparativa de cuantizaciones: como referencia para investigadores que quieran medir fidelidad (KL) de variantes GGUF frente al original 16-bit en su propio hardware.

## Benchmarks y rendimiento

Thinking activado, límite de 60.000 tokens, mismas preguntas para todos los modelos:

| Modelo | AIME | GPQA | LiveCodeBench | Media |
|---|---|---|---|---|
| Original, 16-bit | 93,1 | 83,8 | 64,1 | 80,3 |
| MinimaML Q4_K_M | 91,1 | 85,2 | 62,3 | 79,5 |
| Unsloth UD-Q4_K_M | 90,8 | 86,5 | 64,1 | 80,5 |

Métricas de fidelidad y velocidad (RTX 5080 16 GB, llama.cpp b13171, MTP on, 24 capas de expertos en RAM, contexto 16K):

| Fichero | Tamaño (parte 1) | KL | Velocidad de escritura | Velocidad de lectura |
|---|---|---|---|---|
| MinimaML Q4_K_M | 23,59 GB | 0,0367 | 93,1 tok/s [91,9; 93,6] | 696 tok/s [656; 701] |
| Unsloth UD-Q4_K_M | 23,66 GB | 0,0403 | 94,5 tok/s [93,3; 95,3] | 671 tok/s [631; 680] |

Menor KL significa mayor cercanía al 16-bit. La mejora de KL reportada es del 8,8 % (rango 95 % de 5,2 % a 12,7 %): código 15 %, matemáticas 8 %, texto general 5 %. Una segunda comprobación sobre 24 respuestas largas (tokens 4.000 a 32.000) dio entre un 8 % y un 11 % de mejora, con ciencia en el rango 3 %-6 %.

## Requisitos de hardware

- VRAM estimada: en configuración de referencia, una RTX 5080 de 16 GB con `-ncmoe 24` (24 capas de expertos en RAM) y 16K de contexto. Con más VRAM puede reducirse o eliminarse `-ncmoe`.
- GPU recomendadas: RTX 5080 16 GB (configuración probada por el autor); con GPUs de mayor memoria (A100, H100) los expertos permanecen en VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o superiores con reparto de expertos en RAM.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99`, `--jinja`, `--spec-type draft-mtp --spec-draft-n-max 2`), referenciado como compatible con endpoints.
- Latencia y rendimiento: 93,1 tok/s de escritura y 696 tok/s de lectura en RTX 5080 en la configuración descrita.
- Almacenamiento: descargar las dos partes (23,59 GB y 21,76 GB, repo total 45,4 GB) en la misma carpeta y abrir la primera.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinimaML Qwen4-35B-A3B Q4_K_M | 56,38B totales | 16K (config. de referencia) | KL 0,0367; media 79,5 en AIME/GPQA/LiveCodeBench | Apache-2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-Q4_K_M | 56,38B totales | 16K (config. de referencia) | KL 0,0403; media 80,5 en AIME/GPQA/LiveCodeBench | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B original (16-bit) | 56,38B totales | no disponible | media 80,3 en AIME/GPQA/LiveCodeBench | Apache-2.0 | pesos en HF |

## Limitaciones y advertencias

- Riesgo de alucinación propio de modelos generativos; la cuantización introduce divergencia adicional respecto al 16-bit (KL 0,0367).
- Idiomas soportados no documentados en la model card; no se garantiza calidad multilingüe fuera del inglés.
- Restricciones de licencia: Apache-2.0 (igual que el modelo base), uso comercial permitido con atribución; la capa MTP proviene del GGUF de Unsloth bajo la misma licencia.
- El formato está shardeado: hay que descargar ambas partes en la misma carpeta y cargar la primera; el segundo fichero (21,76 GB) contiene la tabla n-grama en 8 bits.
- En GPUs con menos de 16 GB será necesario repartir más expertos en RAM, lo que previsiblemente degradará la velocidad (no se reportan medidas para esa configuración).
- Los resultados de benchmarks se obtuvieron con thinking activado y límite de 60.000 tokens; sin esas condiciones el rendimiento puede variar.
- El nombre comercial "35B-A3B" del modelo base indica 35B totales, mientras que los metadatos del Hub reportan 56,38B parámetros en los pesos; no se aclara la discrepancia en la información disponible.

## Enlaces

- [MinimaML/Qwen4-35B-A3B-OCELOT-GGUF en Hugging Face](https://huggingface.co/MinimaML/Qwen4-35B-A3B-OCELOT-GGUF)
- [Modelo base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE)
- [Unsloth Qwen4-35B-A3B GGUF (origen de la capa MTP)](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Sitio de Minima Machine Learning](https://minimaml.com)
