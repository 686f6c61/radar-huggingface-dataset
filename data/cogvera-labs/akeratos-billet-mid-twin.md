# Cogvera-Labs/Akeratos-Billet-Mid-Twin

## Resumen

Akeratos Billet Mid-Twin es un modelo de lenguaje base de tipo transformer denso con 162 millones de parámetros, desarrollado por Cogvera-Labs y entrenado íntegramente en un único MacBook Pro con Apple Silicon. Se trata del brazo de control del experimento Billet: comparte arquitectura y datos con Billet Mid, pero prescinde de la tabla n-gram que este último incorpora, lo que permite aislar el efecto de dicho componente sobre el rendimiento del transformer. El modelo es un finetune de Cogvera-Labs/Akeratos-Billet-Twin tras un entrenamiento intermedio (mid-training) de 22 horas sobre una mezcla de 640 millones de tokens.

La relevancia del modelo es fundamentalmente metodológica: forma parte de un esfuerzo de ciencia abierta y reproducibilidad en el que se publican los planes de análisis, los registros de entrenamiento paso a paso y las lecturas de evaluación. Su objetivo no es competir con modelos de gran escala, sino servir como referencia controlada para estudiar el efecto de componentes auxiliares (tablas n-gram) en modelos pequeños entrenados con recursos de consumo. Está entrenado solo en inglés y no está ajustado para seguir instrucciones: continúa texto.

El modelo requiere la librería propietaria `akeratos` (versión 0.2.0) y un Mac con Apple Silicon y macOS 14 o superior. No es compatible con transformers, mlx-lm ni herramientas GGUF, lo que limita su adopción fuera del ecosistema del autor. La licencia es Apache-2.0 y el acceso es libre (ungated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sin tabla n-gram, brazo de control) |
| Parametros totales | 162 millones (162M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`dense.safetensors`, `ema.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 162M de parámetros que emplea el tokenizador de SmolLM2 (`tokenizer.json`). Se distingue de Billet Mid por la ausencia de la tabla n-gram que acompaña al transformer en ese modelo; esta es precisamente la variable experimental que el twin permite aislar. El preentrenamiento consumió 3.200 millones de tokens de FineWeb-Edu, en el mismo orden que Billet, durante cuatro días y medio en un MacBook Pro con Apple Silicon.

El mid-training se extendió 22 horas sobre una mezcla de 640 millones de tokens: cuatro quintas partes del mismo texto de preentrenamiento y el resto compuesto por relatos, libros de texto, aritmética, preguntas y conversaciones (aproximadamente un 4% de texto de chat). La mezcla se seleccionó sobre este modelo con una partición de validación, y posteriormente Billet adoptó la misma mezcla. No se menciona RLHF ni DPO; el modelo no está ajustado para seguir instrucciones. El checkpoint incluye tanto los pesos (`dense.safetensors`) como su media móvil exponencial (`ema.safetensors`), y los registros de entrenamiento (`logs/`) con una línea por paso.

## Capacidades

- Generación y continuación de texto en inglés: el modelo completa secuencias a partir de un prefijo, con decodificación greedy en el ejemplo publicado.
- Razonamiento básico de sentido común y conocimiento factual de baja escala, medido en PIQA, ARC-Easy, WinoGrande, LAMBADA y ARC-Challenge.
- Aritmética elemental y comprensión de textos expositivos, gracias a la inclusión de libros de texto y problemas aritméticos en la mezcla de mid-training.
- Exposición limitada a formato conversacional (4% de texto de chat en la mezcla), sin capacidad real de seguir instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidades multilingües: no disponibles; solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre componentes auxiliares en modelos pequeños: el modelo sirve como control experimental para medir el efecto de la tabla n-gram de Billet Mid sobre bits por byte y sobre tareas de evaluación, con intervalos de confianza publicados.
- Reproducibilidad de experimentos de entrenamiento: al publicarse los registros paso a paso, la configuración y los SHA-256 de cada archivo, permite replicar el pipeline completo en hardware de consumo (un MacBook Pro).
- Evaluación de harnesses de lm-evaluation-harness: útil para validar configuraciones de evaluación zero-shot sobre modelos de 100-200M de parámetros con conjuntos de ítems completos.
- Estudio de calibración y respuestas erróneas con confianza: el modelo publica lecturas de respuestas incorrectas confiadas a niveles de confianza 0.5, 0.75 y 0.9, lo que permite analizar la calibración de modelos pequeños.
- Generación de texto de relleno o demostraciones docentes: para ilustrar el comportamiento de un modelo base que continúa texto sin instrucciones, en entornos educativos sobre Apple Silicon.
- Prototipado de pipelines de inferencia en macOS: sirve para probar la librería `akeratos` y el flujo `bake generate` antes de escalar a otros modelos del ecosistema.

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos completos con lm-evaluation-harness 0.4.13. Las filas de Pythia-160M y OPT-125M proceden de los archivos publicados por EleutherAI.

| Modelo | PIQA | ARC-Easy | WinoGrande | LAMBADA | ARC-Challenge |
|---|---|---|---|---|---|
| Billet Mid | 0.644 | 0.540 | 0.523 | 0.336 | 0.265 |
| Billet Mid-Twin | 0.641 | 0.577 | 0.522 | 0.330 | 0.280 |
| Pythia-160M | 0.627 | 0.435 | 0.531 | 0.328 | 0.233 |
| OPT-125M | 0.630 | 0.435 | 0.503 | 0.379 | 0.228 |

El modelo supera a Pythia-160M en cuatro de cinco tareas y a OPT-125M en cuatro de cinco; queda por debajo de Pythia-160M en WinoGrande y de OPT-125M en LAMBADA. En texto web reservado, el mid-training le cuesta 0.004 bits por byte, y la tabla de Billet Mid sigue liderando: 0.8909 frente a 0.9071 de este modelo (diferencia −0.0162, intervalo del 95% de −0.0170 a −0.0154). Tras corrección por once tareas, solo se declara una diferencia significativa: Billet Mid es inferior a su twin en ARC-Easy.

## Requisitos de hardware

- VRAM/memoria estimada: 1,8 GiB de memoria en inferencia según la model card; descarga de 2,2 GB.
- Hardware obligatorio: Mac con Apple Silicon (M1 o posterior) y macOS 14 o superior.
- No compatible con GPU NVIDIA (A100, H100, RTX 4090) ni con CUDA.
- No cabe en herramientas de consumo estándar como llama.cpp, Ollama o LM Studio, al no publicarse pesos GGUF.
- Opciones de despliegue: únicamente la librería `akeratos==0.2.0` con el comando `bake generate`; no compatible con vLLM, TGI, transformers ni mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Rendimiento relativo |
|---|---|---|---|---|---|
| Akeratos Billet Mid-Twin | 162M | No disponible | Apache-2.0 | safetensors (solo `akeratos`) | Supera a Pythia-160M y OPT-125M en 4 de 5 tareas |
| Akeratos Billet Mid | 162M + tabla n-gram | No disponible | Apache-2.0 | safetensors (solo `akeratos`) | Mejor bits por byte (0.8909 frente a 0.9071) |
| Pythia-160M | 160M | 2.048 tokens (referencia pública) | Apache-2.0 | safetensors, transformers | Inferior en PIQA, ARC-Easy, LAMBADA y ARC-Challenge; superior en WinoGrande |
| OPT-125M | 125M | 2.048 tokens (referencia pública) | OPT-175B license (no comercial en origen) | safetensors, transformers | Inferior en PIQA, ARC-Easy, WinoGrande y ARC-Challenge; superior en LAMBADA |

La comparación directa más relevante es con Billet Mid, su gemelo con tabla n-gram, que obtiene mejores resultados en bits por byte sobre texto reservado y en ARC-Easy. Frente a Pythia-160M y OPT-125M, el modelo es competitivo en tareas de sentido común pese a su menor presupuesto de entrenamiento y a su ejecución en hardware de consumo.

## Limitaciones y advertencias

- El modelo continúa texto; no sigue instrucciones ni mantiene diálogos estructurados de forma fiable.
- Afirma cosas falsas con confianza y puede reproducir errores, sesgos y datos personales presentes en texto web.
- Solo inglés; no hay soporte multilingüe.
- Únicamente funciona con el código propio de Akeratos; no es compatible con transformers, mlx-lm ni herramientas GGUF, lo que dificulta su integración en producción.
- Requiere hardware Apple Silicon y macOS 14 o superior; no se ejecuta en GPU NVIDIA.
- La model card advierte de un aumento de respuestas incorrectas confiadas en PIQA a confianza 0.75 (43 ítems erróneos de 1.262, frente a ninguno del twin preentrenado).
- Cada modelo se entrenó una sola vez; las comparaciones estadísticas se limitan a una corrección por once tareas y no deben interpretarse como evidencia robusta más allá de lo publicado.
- Licencia Apache-2.0 para los pesos, pero el archivo `NOTICE` recoge avisos sobre los datos de entrenamiento y el tokenizador que deben respetarse.
- No se han publicado datos de longitud de contexto ni de cuantización, lo que impide planificar despliegues con ventanas largas o en precisión reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid-Twin
- Modelo base (Billet Twin): https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Twin
- Modelo gemelo con tabla n-gram (Billet Mid): https://huggingface.co/Cogvera-Labs/Akeratos-Billet-Mid
- Documentación de etapas de entrenamiento: https://github.com/cogvera-labs/akeratos/blob/main/docs/stages.md
- Citación del software (CITATION.cff): https://github.com/cogvera-labs/akeratos/blob/main/CITATION.cff
- DOI del software: https://doi.org/10.5281/zenodo.24211848
- Discusiones: https://github.com/cogvera-labs/akeratos/discussions
- Issues: https://github.com/cogvera-labs/akeratos/issues
- Seguridad: https://github.com/cogvera-labs/akeratos/security
