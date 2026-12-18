# Fooly-AI/Glass-Qwen4-35B-A3B-EXL3

## Resumen

Glass-Qwen4-35B-A3B-EXL3 es una cuantización de precisión mixta en formato ExLlamaV3 (EXL3) del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) de 40 capas con 256 expertos enrutados y aproximadamente 3B de parámetros activos por token. La publica Fooly-AI, un autor especializado en cuantizaciones EXL3 de alta fidelidad (su antecesor es Quartz-Qwen4-35B-A3B-EXL3-3.35bpw). El modelo resuelve un problema puramente de eficiencia de despliegue: comprimir un modelo de ~35B parámetros totales hasta ≈3,4 bits por peso (bpw) para que quepa en una única GPU de 16 GB sin perder prácticamente calidad respecto al BF16 original.

Es relevante porque introduce dos innovaciones sobre su predecesor: un nuevo diseño de bits (**v2c**) que reparte medios bits por capa en lugar de añadir bits enteros, y un conjunto de calibración nuevo (**v4**) con modos de razonamiento mixtos. El resultado es la cuantización más cercana a BF16 que el autor ha medido (KLD 0,0953; 92,71% de coincidencia top-1 con BF16) con solo 160 MiB más que Quartz. El modelo base es de tipo image-text-to-text, aunque la ficha se centra en las capacidades de texto, código y agentes declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, ~3B activos por token) |
| Parametros totales | 8.721.882.752 (según metadatos del Hub para los pesos cuantizados); el modelo base se denomina 35B-A3B |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | EXL3 de precisión mixta: media ≈3,4 bpw; tronco 7-bit, cabeza de salida 6-bit, expertos enrutados 3-bit y 3,5-bit (down_proj 3,5-bit en capas 3-33; 3,5-bit en capas 35-37 y 39; 3-bit en capas 0-2, 34 y 38) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos de 40 capas con 256 expertos enrutados y cerca de 3B parámetros activos por token. La model card menciona además componentes de atención y "Gated DeltaNet" dentro del tronco, lo que sugiere una arquitectura híbrida atención/estado lineal, aunque no se detalla la proporción ni el mecanismo exacto. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Esta versión es una cuantización **sin modificaciones** del modelo original ("clean build": sin abliteración, sin fine-tune, sin ediciones; solo se cuantizaron los pesos). La innovación técnica está en el empaquetado de bits v2c: en lugar de asignar bits enteros (como hacía Quartz con expertos de 4 bits en las seis capas finales y tronco de 8 bits), Glass vuelve a un tronco de 7 bits y gasta el ahorro en pasos de medio bit repartidos por el modelo, con expertos de 3,5 bits verificados para cargar en Basalt 0.7.3 con códec `mul1`. La calibración v4 usa 200 secuencias (~621k tokens, hasta 4.096 tokens cada una) con modos de razonamiento mixtos: ~58% de tokens de asistente con razonamiento desactivado y ~42% con razonamiento activado, para reflejar el uso diario con Cline.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte de modo de razonamiento (etiquetas think) según la model card.
- Generación de código y trabajo a nivel de repositorio (repo coding), con evaluación específica en la suite quicksuite3.
- Uso de herramientas (tool calling / function calling): la model card reporta 94,9 en la categoría Tools de quicksuite3 --hard.
- Flujos agénticos multi-paso: integración validada con Cline, con métricas de "Cline tools 89,9" y "repo coding 91,3", y menos turnos de agente y bucles.
- Capacidad multimodal image-text-to-text declarada en el pipeline del Hub (heredada del modelo base), aunque no se detalla el soporte de visión en la model card.
- Multilingüe: limitado a inglés según el campo `language`.

## Casos de uso

- **Programación agéntica en Cline**: el modelo está optimizado y evaluado específicamente para trabajo agéntico con Cline (94,2 en Agent, 89,9 en Cline tools). Su ventaja frente a Quartz es un menor número de turnos y bucles, lo que reduce coste y latencia en tareas de varios pasos.
- **Edición de código a nivel de repositorio**: con 91,3 en repo coding frente a 85,7 de Quartz, es adecuado para tareas que requieren leer y modificar varios ficheros dentro de un mismo proyecto, ejecutándose en una sola GPU de 16 GB.
- **Asistentes de desarrollo en estaciones de trabajo modestas**: al ocupar ~14,96 GiB (Quartz + 160 MiB), cabe en tarjetas de 16 GB como la RTX 5070 Ti, permitiendo un asistente de código local sin depender de la nube.
- **Automatización con tool calling**: con 94,9 en la categoría Tools, puede orquestar llamadas a funciones en pipelines de automatización (consultas a APIs, ejecución de comandos, gestión de ficheros) con una tasa de acierto alta para un modelo de 3,4 bpw.
- **Generación de texto y redacción técnica**: la categoría Writing obtiene 95,6 en quicksuite3 --hard, por lo que es utilizable para documentación, resúmenes y redacción técnica en inglés.
- **Evaluación e investigación de cuantización**: el repositorio incluye metodología reproducible (basalt-bench --quality, 410 conversaciones, 201.448 tokens puntuados) y comparativas controladas (Quartz control con calibración v4), lo que lo convierte en una referencia útil para estudiar el impacto de diseños de bits en modelos MoE.
- **Despliegue en servidores compatibles con EXL3**: al ser una carpeta EXL3 estándar, se carga en ExLlamaV3 y servidores compatibles, integrándose en backends de inferencia locales.

## Benchmarks y rendimiento

Fidelidad frente a BF16 (basalt-bench `--quality`, 410 conversaciones, 201.448 tokens puntuados):

| Estadística | Glass | BF16 |
|---|---|---|
| KLD medio (↓) | 0,0953 | 0 |
| Mismo token top-1 (↑) | 92,71% | 100% |
| Ratio de perplejidad (↓) | 1,0719 | 1,000 |
| KLD p99, peor 1% de tokens (↓) | 1,604 | 0 |

Comparativa de cuantizaciones del mismo modelo base (mismo banco, misma referencia):

| Modelo | KLD vs BF16 (↓) | Discrepancia top-1 (↓) | Aumento de perplejidad (↓) | KLD p99 (↓) | Tamaño |
|---|---|---|---|---|---|
| Glass (este repo) | 0,0953 | 7,29% | 7,19% | 1,604 | Quartz + 160 MiB |
| Quartz control (cal v4) | 0,1047 | 7,65% | 8,46% | 1,752 | = Quartz |
| Quartz | 0,1066 | 7,82% | 8,54% | 1,760 | 14,8 GiB |
| turboderp EXL3 3.17 | 0,113 | no disponible | no disponible | no disponible | 14,3 GiB |
| STQ 3.00 | 0,134 | no disponible | no disponible | no disponible | no disponible |

quicksuite3 --hard (107 ítems, 3 ejecuciones por build, media mostrada):

| Modelo | PRIMARY | Coding (40%) | Agent (30%) | Tools (20%) | Writing (10%) |
|---|---|---|---|---|---|
| Glass | 91,5 | 86,7 | 94,2 | 94,9 | 95,6 |
| Quartz | 91,0 | 87,6 | 92,2 | 94,0 | 95,5 |
| Quartz control | 89,1 | 82,3 | 93,3 | 93,4 | 95,2 |

Desglose adicional citado: Cline tools 89,9 vs 88,2 y repo coding 91,3 vs 85,7 (Glass vs Quartz); Quartz sigue siendo mejor en coding aislado (88,1 vs 85,5).

## Requisitos de hardware

- **VRAM estimada**: ~14,96 GiB para los pesos (Quartz carga 14,8 GiB y Glass añade 160 MiB), más overhead de contexto KV-cache; el autor lo probó en una RTX 5070 Ti de 16 GB con 32 GB de RAM de sistema.
- **GPU recomendadas**: RTX 5070 Ti 16 GB (configuración de referencia del autor); cualquier GPU con ≥16 GB de VRAM (RTX 4080/4090, RTX 5080, A4000, etc.). En GPUs de 24 GB o más (RTX 3090/4090 24 GB, A10, L4, A100, H100) sobra espacio para contextos largos.
- **Consumer GPU**: sí, cabe en GPUs de consumo de 16 GB; no cabe en tarjetas de 8-12 GB.
- **Opciones de despliegue**: ExLlamaV3 (librería nativa del formato) y servidores compatibles con EXL3; verificado en Basalt 0.7.3. No es compatible con llama.cpp, Ollama ni TGI, que no soportan EXL3.
- **Latencia y throughput**: 239 tok/s en quicksuite3 con Basalt 0.7.3 sobre RTX 5070 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glass (este repo) | ~35B totales, ~3B activos | no disponible | KLD 0,0953; PRIMARY 91,5 | Apache 2.0 | Hugging Face (EXL3) |
| Quartz-Qwen4-35B-A3B-EXL3-3.35bpw | ~35B totales, ~3B activos | no disponible | KLD 0,1066; PRIMARY 91,0; mejor coding aislado (88,1 vs 85,5) | Apache 2.0 (heredada) | Hugging Face (EXL3) |
| turboderp EXL3 3.17 | ~35B totales, ~3B activos | no disponible | KLD 0,113; 14,3 GiB | Apache 2.0 (heredada) | Hugging Face (EXL3) |
| STQ 3.00 | ~35B totales, ~3B activos | no disponible | KLD 0,134 | Apache 2.0 (heredada) | Hugging Face |

Todas las alternativas son cuantizaciones del mismo Qwen4-35B-A3B, por lo que la comparación es de fidelidad y tamaño, no de arquitectura. Glass lidera en KLD, coincidencia top-1, perplejidad y KLD p99, y en la suite agéntica; Quartz mantiene ventaja en coding aislado.

## Limitaciones y advertencias

- **Solo inglés**: el campo `language` declara únicamente `en`; el rendimiento en castellano no está garantizado ni evaluado.
- **Riesgo de alucinación**: propio de un modelo de ~3B parámetros activos; la cuantización a ≈3,4 bpw añade un 7,19% de aumento de perplejidad y un 7,29% de discrepancia top-1 respecto a BF16, lo que puede agravar errores en tareas sensibles.
- **Sesgos**: no se documentan sesgos específicos; al ser una cuantización "clean build" del modelo base, hereda los sesgos de Qwen4-35B-A3B, no evaluados en la model card.
- **Contexto**: la longitud de contexto no está especificada en la información disponible; la calibración usó secuencias de hasta 4.096 tokens, por lo que el comportamiento más allá de esa longitud no está validado.
- **Compatibilidad restringida**: solo funciona con ExLlamaV3 y servidores EXL3 (Basalt 0.7.3 verificado); no hay conversión a GGUF ni soporte en llama.cpp/Ollama.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B, ya que la model card no las detalla.
- **Madurez**: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente con validación limitada a la suite del propio autor (quicksuite3, basalt-bench), no a benchmarks estándar independientes como MMLU o HumanEval.
- **Multimodalidad**: el pipeline declara image-text-to-text, pero la model card no documenta el soporte de visión ni su calidad tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Fooly-AI/Glass-Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Predecesor Quartz: https://huggingface.co/Fooly-AI/Quartz-Qwen4-35B-A3B-EXL3-3.35bpw
- ExLlamaV3 (GitHub): https://github.com/turboderp-org/exllamav3
