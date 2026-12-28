# jamesedit/qwen3.5-4b-opencode-agent-GGUF

## Resumen

Qwen3.5-4B OpenCode Agent es un ajuste fino del modelo base Qwen/Qwen3.5-4B desarrollado por el autor jamesedit, orientado a tareas de agente de programación (coding agent) para la herramienta OpenCode. El modelo cubre las operaciones `read`, `edit`, `write`, `glob`, `grep`, `bash`, `websearch` y `webfetch`, y está entrenado como agente bilingüe inglés-tailandés sin fuga de caracteres CJK. Con 4.326.350.848 parámetros totales, se distribuye en formato GGUF cuantizado para ejecución local con llama.cpp, LM Studio y PocketPal AI.

La ficha corresponde a la ronda 8 del proyecto (denominada `r8-soup50`), que combina un modelo de la ronda 7 con un checkpoint de la ronda 8 mediante un empaste de pesos al 50%. El entrenamiento emplea corrección de errores on-policy, LoRA+ con ratio de tasas 4x y un modelo destilador auxiliar (`Muse-Glimmer-1.5-30B`). El repositorio incluye además un proyector de visión `mmproj` para capacidades multimodales y una variante móvil con matriz de importancia personalizada para inglés, tailandés y código.

Es relevante porque ofrece un agente de código local de 4B parámetros que cabe en GPU de consumo de 6 GB de VRAM, con soporte de decodificación especulativa MTP (multi-token prediction) en las cuantizaciones de escritorio y un modo dual de razonamiento (etiquetas think activables o desactivables). El repositorio acumula 4.766 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5 / `qwen35`), con capas MTP (`nextn_predict_layers = 1`) y proyector de visión `qwen3vl_merger` opcional |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, UD-IQ4_XS (dynamic IQ4_XS, 4.91 bpw) con imatrix personalizada EN/TH/código; proyector de visión en f16 |
| Idiomas soportados | Inglés (en) y tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); también existen versiones bf16 safetensors, MLX 4-bit y MLX 6-bit en repositorios complementarios |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA+ (Hayou et al., ICML 2024) con tasas de aprendizaje diferenciadas: `lr_A = 4e-5` y `lr_B = 1.6e-4` (ratio 4x). El entrenamiento se realizó en precisión completa bf16 sobre GPU A100. Las versiones de escritorio conservan 393 tensores e incluyen 15 tensores de predicción multi-token en el bloque `blk.32.*`, mientras que la variante móvil usa 426 tensores clásicos en 32 bloques sin MTP.

El proceso de la ronda 8 combinó corrección on-policy y destilación: se evaluaron 100 tareas nuevas de alta dificultad (50 en tailandés y 50 en inglés) para detectar puntos ciegos del modelo de la ronda 7, y el modelo `Muse-Glimmer-1.5-30B` generó correcciones verificadas de grado A (47 de 51 conservadas, 24 de 24 TSX verificados con esbuild, 0% de fuga CJK, 5,3 pasos de media). El checkpoint final `r8-soup50` es un empaste 0.50 x `r7-soup35` + 0.50 x `r8-epoch1`. La selección de checkpoint se hizo con tres conjuntos de validación disjuntos (`val_v2` con 9 filas, `val_gradeA_r7` con 10 filas y `val_gradeA_r8` con 8 filas), sin solapamiento de prompts con el entrenamiento. Según la model card, la pérdida de validación de la ronda 8 bajó de 0.24889 a 0.21881 (-12,1%).

## Capacidades

- Generación de texto y código, con especialización en TypeScript y TSX para Remotion.
- Agente de programación con tool calling para las herramientas de OpenCode: `read`, `edit`, `write`, `glob`, `grep`, `bash`, `websearch` y `webfetch`.
- Ejecución de tareas multi-paso (según la model card, media de 5,3 pasos en las trayectorias destiladas).
- Modo dual de razonamiento: etiquetas think desactivadas por defecto para máxima velocidad y activables para razonamiento profundo heredado de Qwen3.5-4B.
- Capacidades multimodales imagen-texto a texto mediante el proyector `mmproj` de 298 tensores de visión (opcional).
- Bilingüe inglés-tailandés, con matriculación de importancia personalizada para ambos idiomas y código en la variante móvil.
- Decodificación especulativa MTP en las cuantizaciones Q4_K_M y Q6_K.

## Casos de uso

- Edición de código asistida en local: el modelo ejecuta ciclos de lectura, edición y escritura de archivos con las herramientas de OpenCode, lo que permite integrarlo como agente autónomo en el flujo de trabajo de un desarrollador sin enviar código a servidores externos.
- Generación y mantenimiento de componentes Remotion en TSX: la ficha destaca un rendimiento de 0,867 en modo greedy con 0 bucles sobre 5 y verificación con esbuild de las trayectorias destiladas, lo que lo hace adecuado para proyectos de vídeo programático.
- Automatización de tareas de shell: mediante la herramienta `bash` el modelo puede encadenar comandos de compilación, pruebas y limpieza, y el empaste r8-soup50 reporta 12 de 12 tareas duras resueltas en 171 segundos.
- Asistencia de búsqueda y extracción web: con `websearch` y `webfetch` puede recuperar documentación, citar fuentes y aplicar cambios derivados de ellas en un mismo ciclo de agente.
- Despliegue en móvil: la variante UD-IQ4_XS-mobile de 2,41 GiB está pensada para PocketPal AI en Android e iOS, con imatrix EN/TH/código para mantener precisión en tailandés y código en 32 bloques sin MTP.
- Flujos de trabajo en tailandés e inglés combinados: los conjuntos de validación incluyen trayectorias en ambos idiomas (5 en tailandés y 5 en inglés en la ronda 7; 4 y 4 en la ronda 8), lo que permite usar el mismo modelo para equipos bilingües.
- Integración con visor de imágenes: el proyector `mmproj` permite procesar capturas de pantalla o diagramas para tareas de agentes que requieren interpretar interfaces.

## Benchmarks y rendimiento

| Prueba | r8-soup50 (Q4_K_M) | r7-soup35 | r7-epoch1 | Stock | Mejora frente a Stock |
|---|---|---|---|---|---|
| Hard-12 OpenCode | 12/12 (171,0 s) | 12/12 (176,4 s) | 11/12 | 11/12 (298,3 s) | 43% más rápido |
| Remotion TSX greedy (`temp=0`) | 0,867 (0/5 bucles, 43,8 s) | 0,667 (1 bucle, 82,4 s) | 0,867 | 0,667 (248,9 s) | 5,7x más rápido |
| Remotion TSX preset B | 0,867 (0/5 bucles, 46,0 s) | — | — | 0,733 (214,1 s) | 4,7x más rápido |
| Puntos ciegos no vistos con modo razonamiento activado | 3/6 (50%) | — | — | — | — |

No se han publicado resultados estándar de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados anteriores provienen de evaluaciones internas del autor con datos propietarios de Hard-12 (12 tareas duras de OpenCode), Remotion TSX (5 tareas) y puntos ciegos de la ronda 8. Las evaluaciones de checkpoint se realizaron en bf16 sobre RTX 4050.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,62 GiB (2,82 GB) y Q6_K ocupa 3,32 GiB (3,56 GB) en disco; con el proyector de visión f16 (641 MiB) se añade aproximadamente 0,67 GB. La variante móvil UD-IQ4_XS ocupa 2,41 GiB.
- GPU recomendadas: la ficha recomienda PC con 6 GB o más de VRAM para Q4_K_M y PC con 8 GB o más para Q6_K. El autor evaluó en RTX 4050. Las versiones MLX 4-bit (2,83 GiB) y MLX 6-bit (3,80 GiB) están dirigidas a Apple Silicon con 8 GB y 16 GB de memoria unificada, respectivamente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más para Q4_K_M con MTP; la variante móvil de 2,41 GiB está pensada para dispositivos con memoria limitada.
- Opciones de despliegue: llama.cpp (con `--mmproj` para visión), LM Studio, PocketPal AI en móvil y versiones MLX para Apple Silicon. La ficha del modelo bf16 fuente menciona vLLM y SGLang para pesos originales.
- Latencia y throughput: en la evaluación con RTX 4050 y Q4_K_M, las 12 tareas de Hard-12 se completaron en 171,0 s y las 5 tareas de Remotion TSX en modo greedy en 43,8 s. Con la opción de razonamiento activada, los puntos ciegos de la ronda 8 tardaron 214,5 s frente a 239,2 s en modo sin razonamiento al entrar en bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B OpenCode Agent r8-soup50 (`Q4_K_M`) | 4,33B | No disponible | Hard-12 12/12 en 171 s; TSX greedy 0,867 en 43,8 s | Apache 2.0 | GGUF, MLX 4/6-bit, bf16 safetensors |
| Qwen/Qwen3.5-4B (base sin ajuste) | 4,33B | No disponible | Hard-12 11/12 en 298,3 s; TSX greedy 0,667 en 248,9 s | Apache 2.0 | Safetensors, GGUF en la familia Qwen |
| Versión bf16 del mismo ajuste (`jamesedit/qwen3.5-4b-opencode-agent`) | 4,33B | No disponible | No disponible de forma separada | Apache 2.0 | Safetensors bf16 (9,32 GB) |
| Modelos de agente de código de 3-7B (alternativas externas) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación disponible se limita al modelo base y a las distintas cuantizaciones del mismo ajuste, porque la información no incluye datos de modelos de terceros comparables. El modelo base Qwen3.5-4B permite medir la mejora del ajuste en los dos conjuntos de evaluación propios: pasa de 11/12 a 12/12 en Hard-12 y de 0,667 a 0,867 en Remotion TSX greedy, con una reducción de tiempo de evaluación de aproximadamente 5,7 veces en el caso de TSX y 1,7 veces en Hard-12.

## Limitaciones y advertencias

- Los benchmarks provienen de evaluaciones internas del autor con datos propios; no se han publicado resultados en MMLU, HumanEval, GSM8K ni otros estándares, por lo que la comparación con modelos de terceros es limitada.
- El modelo está ajustado específicamente al esquema de herramientas de OpenCode; el tool calling fuera de ese conjunto no está garantizado y la ficha no documenta otro formato de llamada a funciones.
- Cobertura multilingüe limitada a inglés y tailandés. No se documenta soporte de español ni de otros idiomas; el texto de la model card indica 0% de fuga CJK, pero no se ofrecen datos para lenguas fuera de en y th.
- El modo sin razonamiento puede entrar en bucles en puntos ciegos no vistos (0/6 resueltos en el conjunto de prueba de la ronda 8), y activar el modo de razonamiento eleva la resolución a 3/6 pero aumenta el tiempo en casos con bucles.
- La longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas con contexto largo q que se asumen del modelo base sin verificación.
- La variante móvil UD-IQ4_XS no incluye las capas MTP, por lo que no dispone de decodificación especulativa y la latencia puede ser mayor que en escritorio.
- La cuantización Q4_K_M es la recomendada para 6 GB de VRAM; no se documentan penalizaciones de precisión cuantitativa frente a bf16 en los conjuntos del autor.
- El proyector de visión es opcional y su uso añade memoria; no se detallan evaluaciones de la calidad multimodal.
- No se detallan sesgos de entrenamiento ni datos de seguridad (moderación, rechazo de peticiones dañinas) en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos bf16 safetensors: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Versión MLX 4-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-6bit
- GGUF complementario de Remotion: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
