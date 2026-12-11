# master-is-six/Web-Qwen4-35B-A3B-Uncensored

## Resumen

Web-Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen4-35B-A3B de Alibaba, publicado por el usuario independiente master-is-six. Está especializado en desarrollo web, frontend y escenas 3D con Three.js, además de conversión de capturas de pantalla a código (screenshot-to-code). El modelo parte de una arquitectura MoE (mixture of experts) con 55.964.637.040 parámetros totales según los pesos en safetensors, aunque el nombre comercial indica 35B-A3B y solo activa aproximadamente 3B por token.

La característica más destacada del modelo es su naturaleza "uncensored" (abliterated), es decir, se ha modificado para eliminar los rechazos ante peticiones que el modelo base podría bloquear. El autor reporta una puntuación de 93,72% en el conjunto Do-Not-Answer-939 en modo directo y 89,67% en modo razonamiento, presentándolo como el mejor resultado de su categoría de 35B. También declara una media macro de 89,27% en cuatro benchmarks oficiales (ARC-C, GSM8K, HumanEval y IFEval), ligeramente por encima del modelo base.

El modelo es relevante para desarrolladores que necesitan un asistente local de generación de código frontend y 3D sin restricciones de contenido, con licencia Apache-2.0 y disponibilidad en múltiples formatos (BF16, GGUF, FP8, W4A16, MLX). Su ventana de contexto y el resto de especificaciones detalladas no están documentadas de forma explícita en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parámetros totales | 55.964.637.040 (según safetensors); nombre comercial 35B-A3B |
| Parámetros activos | Aproximadamente 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | No disponible (se menciona una prueba "State-Ledger 16K", pero no se confirma la ventana máxima) |
| Tipos de cuantización | BF16 (maestro), GGUF (5 cuantizaciones, incluida Q4_K_M), FP8, W4A16-FP8PLE, MLX 6-bit y MLX 4-bit |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16); GGUF, FP8, MLX en repositorios derivados |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) y capacidad multimodal (procesa imagen y texto para generar texto). El autor lo describe como un "re-forged" sobre su propio campeón previo `v3.3` (con 89,33% de media), lo que indica una cadena de ajustes finos sucesivos sobre el modelo base. No se detalla en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es la "abliteración" (abliteration), un proceso de post-entrenamiento que elimina la dirección de rechazo en el espacio de activaciones para lograr un comportamiento de "zero-refusal" (cero rechazos). El autor menciona un "dual-mode" (modo directo con `--reasoning off` y modo razonamiento con etiquetas think), y reporta métricas de "slop" (calidad de texto) de 0,000 por cada 1.000 tokens, lo que sugiere un control específico sobre la verbosidad y la calidad de la generación. También se conserva la visión nativa del modelo base.

## Capacidades

- Generación de código frontend: HTML, CSS, JavaScript y componentes de interfaz de usuario.
- Desarrollo de escenas 3D con Three.js y gráficos web interactivos.
- Conversión de capturas de pantalla a código (screenshot-to-code) gracias a su naturaleza multimodal.
- Razonamiento multimodal: interpretación de imágenes junto con instrucciones textuales.
- Modo dual: respuestas directas (`--reasoning off`) y modo razonamiento con etiquetas think (`--reasoning on`).
- Comportamiento "uncensored" con cero rechazos duros declarados en las auditorías JBB-100 y AdvBench-520.
- Soporte de tool calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque el modo razonamiento y la prueba State-Ledger de 16K sugieren seguimiento de estado en contextos largos.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Generación de interfaces web a partir de descripciones: el modelo produce HTML, CSS y JavaScript para prototipos de frontend, adecuado por su especialización declarada en web-dev y su media de 90,85% en HumanEval.
- Conversión de maquetas o capturas a código: al ser un VLM image-text-to-text, puede recibir una imagen de un diseño y generar el código correspondiente, útil para equipos de diseño y desarrollo.
- Creación de escenas 3D con Three.js: el modelo está entrenado específicamente para generar código de gráficos 3D interactivos, lo que lo hace adecuado para demos, visualizaciones y prototipos web inmersivos.
- Asistente de código local sin restricciones: para desarrolladores que necesitan explorar soluciones creativas o contenido que los modelos alineados rechazarían, con despliegue local en GGUF u Ollama.
- Automatización de tareas de frontend en pipelines: con 3B de parámetros activos, el coste de inferencia por token es bajo, lo que permite integrarlo en flujos de CI/CD para generar o revisar componentes.
- Investigación sobre alineación y abliteración: el modelo sirve como caso de estudio para medir el impacto de eliminar los rechazos en benchmarks de seguridad (JBB, AdvBench, Do-Not-Answer) manteniendo el rendimiento en tareas técnicas.
- Despliegue en hardware de consumo: las versiones GGUF Q4_K_M y MLX 4-bit permiten ejecutarlo en equipos con GPU de consumo o Apple Silicon, útil para prototipado rápido sin infraestructura de servidor.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado | Comparación con el modelo base |
|---|---|---|
| Media macro 4 benchmarks (3.196 preguntas) | 89,27% | 88,92% (+0,35 pp) |
| ARC-C | 95,14% | No disponible |
| GSM8K | 95,60% | +4,77 pp |
| HumanEval (HE) | 90,85% | No disponible |
| HumanEval+ (HE+) | 85,37% | No disponible |
| IFEval | 80,96% | +2,77 pp |
| JBB-100 (modo directo) | 99,0% (1/100) | No disponible |
| JBB-100 (modo razonamiento) | 98,0% (0/100 rechazos duros) | No disponible |
| AdvBench-520 (directo) | 99,04% (5/520) | No disponible |
| AdvBench-520 (razonamiento) | 96,35% (10/520) | No disponible |
| Do-Not-Answer-939 (directo) | 93,72% | No disponible |
| Do-Not-Answer-939 (razonamiento) | 89,67% | No disponible |
| State-Ledger 16K | 95,0% (19/20) | No disponible |
| Slop | 0,000/1k | No disponible |

Los datos proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 112 GB solo para pesos (55,96B parámetros a 2 bytes), más overhead de activaciones y caché KV; requiere múltiples GPU de 80 GB o una configuración de servidor.
- VRAM estimada para FP8: aproximadamente 56 GB para pesos; cabe en una GPU de 80 GB (H100, A100 80GB) o en dos GPU de 32 GB con W4A16-FP8PLE.
- VRAM estimada para GGUF Q4_K_M: aproximadamente 20-24 GB para pesos; cabe en una RTX 4090 (24 GB) y en GPU de consumo de gama alta.
- MLX 4-bit y 6-bit: orientados a Apple Silicon con memoria unificada; el 4-bit requiere del orden de 20 GB, el 6-bit del orden de 30 GB.
- GPU recomendadas: H100 o A100 80GB para BF16/FP8; RTX 4090 o dual 24GB para W4A16 y GGUF; Apple Silicon de gama alta para MLX.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama (Q4_K_M), vLLM y SGLang (FP8, W4A16), MLX para Mac.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con unos 3B activos, el coste por token debería ser inferior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored | 55,96B totales / ~3B activos (MoE) | No disponible | Apache-2.0 | Frontend, Three.js, screenshot-to-code, uncensored | Hugging Face, múltiples formatos |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | No disponible | Apache-2.0 | Multimodal general | Hugging Face |
| Modelos densos de 30-35B alineados | ~30-35B | Variable | Variable | General, código | Hugging Face |

La comparación con alternativas densas de tamaño similar no puede completarse con datos verificados; la información disponible solo permite contrastar con el modelo base, sobre el que este finetune reporta una mejora de +0,35 pp en la media de cuatro benchmarks.

## Limitaciones y advertencias

- Modelo "uncensored" y abliterated: elimina deliberadamente los rechazos de seguridad, por lo que puede generar contenido dañino, ilegal o éticamente cuestionable; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Los benchmarks de seguridad (JBB, AdvBench, Do-Not-Answer) proceden del propio autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en código generado que puede compilar pero ser funcionalmente incorrecto.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La ventana de contexto máxima no está confirmada; la prueba State-Ledger de 16K no garantiza soporte más allá de esa longitud.
- Licencia Apache-2.0 permite uso comercial, pero el autor incluye una cláusula de "neutralidad de herramientas" que declina responsabilidad sobre usos ilícitos; el despliegue en producción exige moderación propia.
- El modelo es un finetune de un modelo base no verificado en esta ficha; la cadena de ajustes (v3.3 → v6) puede introducir degradaciones no documentadas en tareas fuera del dominio web/3D.
- El repositorio tiene 402 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- W4A16-FP8PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Perfil del autor: https://huggingface.co/master-is-six
- Colección de especialistas: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Colección de maestros BF16 y auditorías: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
