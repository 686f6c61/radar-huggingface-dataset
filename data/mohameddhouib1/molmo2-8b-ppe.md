# MohamedDhouib1/Molmo2-8B-PPE

## Resumen

Molmo2-8B-PPE es un checkpoint multimodal de tipo image-text-to-text derivado de allenai/Molmo2-8B, publicado por Mohamed Dhouib1 como parte del trabajo "LoPP: Learning Rotary Positions for Visual Token Merging". Se trata de una línea base (baseline) que no incorpora LoPP, pensada como punto de referencia para evaluar técnicas de fusión de tokens visuales mediante la regla PPE (Positional Position Embedding). El modelo pesa aproximadamente 8.734.841.296 parámetros en total y se distribuye en formato safetensors bf16 con código personalizado compatible con la librería Transformers.

La propuesta técnica es relevante porque aborda el coste computacional de los modelos de visión-lenguaje: al reducir hasta un 90 % de los tokens de parches visuales, se busca disminuir la longitud de la secuencia de entrada y, con ello, el coste de atención y memoria en la inferencia. Este checkpoint concreto sirve para comparar cómo se comporta el modelo base sin el mecanismo LoPP frente a las variantes que sí lo aplican. Está disponible bajo licencia Apache 2.0, alineada con el modelo original de Ai2, y su uso recomendado por el autor es principalmente investigación y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de visión-lenguaje (family molmo2), con token merging visual y rotary position embedding; código personalizado (`trust_remote_code`) |
| Parámetros totales | 8.734.841.296 (~8,7 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos en bf16; no se enumeran cuantizaciones GGUF u otras) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), más archivos Python personalizados incluidos en el repositorio |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de allenai/Molmo2-8B, un modelo multimodal image-text-to-text. Sobre esa base, el autor aplica adaptadores LoRA de rango 32 por separado, que no se fusionan en los pesos bf16 porque hacerlo cambiaría los logits. El repositorio incluye código Python personalizado que debe revisarse antes de habilitar `trust_remote_code`, y el modelo se carga con `AutoModelForImageTextToText` y `AutoProcessor`.

El post-entrenamiento se realizó en dos etapas de 2.000 pasos cada una sobre 64 GPU H100, con fusión de tokens visuales en la segunda etapa. Los datos provienen de 118 conjuntos del mixture de supervisión de Molmo2, algunos parcialmente disponibles. La regla PPE divide los planos rotatorios en ocho grupos contiguos (K = 8): los miembros se ordenan por distancia a la media del clúster de estados ocultos y cada grupo adopta la posición del miembro correspondiente, ciclando el ranking para clústeres de menos de ocho elementos. El clustering de parches visuales se aplica a la entrada de la capa 1 del modelo de lenguaje (indexación desde cero) con k-center, DPC, k-means o aglomerativo, y ratios objetivo de eliminación del 66 %, 75 % y 90 %. Este checkpoint usa `--merge-rule ppe`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y descripción de imágenes.
- Procesamiento de múltiples imágenes y de vídeo (la documentación de evaluación incluye decodificación de vídeo con torchcodec y FFmpeg).
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento visual y tareas de conteo; el ejemplo de evaluación del autor emplea el grupo CountBench.
- Fusión de tokens visuales configurable en inferencia: ratios de eliminación del 66 %, 75 % y 90 % con regla PPE.
- Perfiles de compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre eficiencia multimodal: usar el checkpoint como línea base sin LoPP para medir el impacto de la fusión de tokens visuales en precisión y coste frente a variantes con LoPP.
- Evaluación reproducible de CountBench: el repositorio documenta comandos de evaluación con `--group countbench --family 8b --ratio 0.9 --merge-rule ppe` para comparar configuraciones de clustering y ratio de eliminación.
- Análisis de vídeo: con la decodificación de vídeo habilitada (torchcodec y FFmpeg) puede procesarse contenido audiovisual para descripción y preguntas visuales, siempre revisando las limitaciones del modelo base.
- Descripción de imágenes en prototipos: el ejemplo oficial carga una imagen RGB y genera una descripción con `max_new_tokens=64` y `do_sample=False`, útil para validar el pipeline antes de escalar.
- Investigación sobre posiciones rotatorias: comparar el comportamiento de posiciones derivadas de miembros del clúster (regla PPE) frente a posiciones aprendidas (LoPP) en distintos ratios de compresión.
- Reproducción de resultados de artículo: el autor indica que, con `OMP_NUM_THREADS=1`, las ocho repeticiones de LoPP coincidieron exactamente con las puntuaciones publicadas, lo que permite auditar el pipeline de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona únicamente la evaluación sobre CountBench mediante los scripts del código de LoPP, sin cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~8,7 B de parámetros en bf16 el repositorio ocupa 17,5 GB, por lo que la inferencia en bf16 requiere del orden de 17-18 GB de memoria para pesos, más el coste de activaciones y tokens visuales (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas para inferencia; el entrenamiento del autor se ejecutó en 64 GPU H100. El ejemplo de la model card se probó con CUDA 12.8 y PyTorch 2.9.1.
- GPU de consumo: no hay confirmación oficial; el tamaño en bf16 excede la VRAM de la mayoría de GPU de consumo de 16 GB, y no se documentan cuantizaciones que permitan reducir el footprint.
- Despliegue: Transformers (`AutoModelForImageTextToText`, `AutoProcessor`), `torchrun --standalone` para las scripts de evaluación del autor y, por los tags del Hub, endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Molmo2-8B-PPE (este) | ~8,7 B | No disponible | Apache 2.0 | Línea base sin LoPP, con regla PPE para tokens fusionados |
| allenai/Molmo2-8B | ~8 B (según nombre) | No disponible | Apache 2.0 | Modelo base original de Ai2 sin fusión de tokens personalizada |
| Otras variantes LoPP del mismo trabajo | No disponible | No disponible | No disponible | El trabajo LoPP está "under review"; no se publican comparativas detalladas en la información disponible |

## Limitaciones y advertencias

- Checkpoint de una única ejecución de entrenamiento: hereda los sesgos y limitaciones de Molmo2-8B.
- Los adaptadores LoRA de rango 32 se aplican por separado; fusionarlos en los pesos bf16 cambia los logits, así que no deben integrarse en producción.
- Requiere `trust_remote_code` y archivos Python incluidos en el repositorio; deben revisarse antes de habilitarlo.
- Los datos de entrenamiento provienen de 118 conjuntos, algunos parcialmente disponibles y con restricciones académicas o no comerciales propias que hay que revisar caso por caso.
- Ai2 recomienda uso de investigación y educativo conforme a su Responsible Use Guidelines, aunque la licencia de los pesos sea Apache 2.0.
- La evaluación reproducible exige `OMP_NUM_THREADS=1`; otros recuentos de hilos alteran ligeramente los tensores de imagen. OmegaConf 2.4 rechaza la configuración de muestreo, por lo que se indica `omegaconf==2.3.1`.
- No hay información sobre idiomas soportados, longitud de contexto ni rendimiento en benchmarks publicados, lo que impide garantizar calidad en producción sin evaluación propia.
- Riesgo de alucinación y comportamiento multilingüe: no disponible en la información proporcionada, aunque se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohamedDhouib1/Molmo2-8B-PPE
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Guía de uso responsable de Ai2: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://huggingface.co/MohamedDhouib1/Molmo2-8B-PPE/blob/main/LICENSE
