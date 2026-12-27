# iclropen/evidence-audit-timelens8b-sft-s0

## Resumen

`iclropen/evidence-audit-timelens8b-sft-s0` es un adaptador LoRA de tipo PEFT sobre el modelo base `TencentARC/TimeLens-8B`, un modelo Qwen3-VL de 8.000 millones de parámetros orientado a la localización temporal de eventos en vídeo (video temporal grounding). Lo publica el equipo `iclropen` como copia anónima de revisión para ICLR 2027, asociada al artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (arXiv:2611.30320).

El adaptador se ha entrenado con ajuste supervisado (SFT) sobre 2.400 pares del conjunto de entrenamiento de Charades-STA, con 300 pasos de optimizador y una configuración LoRA de rango 16 (alpha 32) aplicada únicamente a las proyecciones del modelo de lenguaje. Funciona como baseline de referencia frente a los modelos con control de placebo del artículo, y aparece en las tablas 6, 11 y 18 y en la figura 2 del paper.

Su relevancia es metodológica más que de producto: sirve para auditar hasta qué punto la precisión de un modelo de grounding temporal depende realmente de la evidencia visual o de atajos del prompt, y proporciona un punto de comparación reproducible (semilla 0, mismo trainer y mismos datos que los modelos placebo-controlados) para investigadores que trabajan en fiabilidad de modelos de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen3-VL; LoRA en proyecciones q/k/v/o y gate/up/down del modelo de lenguaje |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitación de vídeo: 2 fps y como máximo 768 fotogramas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT) |

Configuración de entrenamiento declarada:

| Ajuste | Valor |
|---|---|
| Pares de entrenamiento | 2.400 de Charades-STA (split de entrenamiento) |
| Pasos de optimizador | 300 |
| Acumulación de gradiente | 8 |
| Tasa de aprendizaje | 5e-6 |
| Semilla | 0 |
| LoRA | r=16, alpha=32, dropout 0,05 |
| Entrada de vídeo | 2 fps, máximo 768 fotogramas |
| Plantilla de prompt | `timelens` |
| Tamaño de parche de imagen | 16 |
| Requisitos | transformers 5.x (probado 5.12.1) y peft 0.19.1 o posterior |

## Arquitectura y entrenamiento

El modelo base, TimeLens-8B, es un modelo de la familia Qwen3-VL, por lo que combina un codificador visual con un transformer de lenguaje de 8.000 millones de parámetros. El adaptador publicada aquí es un LoRA de rango 16 y alpha 32, con dropout 0,05, colocado sobre las proyecciones de atención q/k/v/o y sobre las proyecciones gate/up/down del bloque MLP del modelo de lenguaje; el módulo visual no se modifica.

El entrenamiento es un SFT convencional, sin términos de margen, usando exactamente el mismo trainer y los mismos datos que los modelos placebo-controlados del paper: se optimiza únicamente la verosimilitud de la respuesta sobre 2.400 pares de Charades-STA durante 300 pasos con acumulación de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0. El código del trainer es `code/27_papo_train_qcdro_v3seln_r5.py` dentro del repositorio `iclropen/evidence-audit-code`. No se informa de número de tokens de entrenamiento, composición del dataset más allá de Charades-STA, ni de fase de RLHF o DPO.

## Capacidades

- Localización temporal de eventos en vídeo (video temporal grounding), tarea principal para la que se entrena.
- Generación de respuestas en formato de la plantilla `timelens`, orientada a marcas temporales de inicio y fin.
- Procesamiento de vídeo a 2 fps con hasta 768 fotogramas por ejemplo.
- Razonamiento multimodal de tipo Qwen3-VL heredado del modelo base (qwen-vl-utils para carga de vídeo).
- No se declara soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido en la información disponible.
- Idiomas soportados: no disponible; dependen de los del modelo base, no documentados en esta ficha.

## Casos de uso

- Auditoría de evidencia en investigación de grounding temporal: comparar este SFT plano con los modelos placebo-controlados del paper para medir cuánto de la precisión se sostiene cuando se elimina la evidencia visual relevante. Es el uso principal declarado por los autores.
- Análisis de secuencias en vídeo doméstico o de interior: el modelo localiza segmentos de actividad compatibles con las categorías de Charades-STA (por ejemplo, acciones de personas en cocina o salón) para indexación o resumen posterior.
- Recuperación de clips por consulta textual en archivos de vídeo: a partir de una frase en lenguaje natural, el adaptador devuelve el intervalo temporal aproximado en el que ocurre la acción, útil para previsualización rápida.
- Construcción de datasets anotados de forma semiautomática: generar candidatos de intervalos temporales sobre vídeos nuevos y revisarlos manualmente, aprovechando que la entrada está limitada a 2 fps y 768 fotogramas.
- Evaluación de robustez de sistemas de vídeo: usar el adaptador como baseline "sin control de evidencia" frente a variantes más robustas en pipelines de CI experimental.
- Reproducción de resultados del artículo: cargando el adaptador con `PeftModel.from_pretrained` sobre `TencentARC/TimeLens-8B`, los scripts del repositorio de código reproducen las tablas 6, 11 y 18 y la figura 2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 6, 11 y 18 y a la figura 2 del artículo (arXiv:2611.30320), pero no incluye los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base de 8B y del codificador visual; el adaptador añade solo 0,2 GB).
- GPU recomendadas: no disponible en la ficha; por tamaño del modelo base, conviene una GPU con al menos 16-24 GB en bf16, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada.
- Opciones de despliegue: carga mediante la librería `peft` con `transformers` 5.x (probado con 5.12.1 y peft 0.19.1). El adaptador no tiene pesos GGUF ni formato para llama.cpp o Ollama; la compatibilidad con vLLM o TGI no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `iclropen/evidence-audit-timelens8b-sft-s0` (adaptador) | No disponible (base 8B) | No disponible (2 fps, máx. 768 fotogramas) | No disponible | other | Hugging Face, repo de revisión anónima |
| `TencentARC/TimeLens-8B` (base) | 8B | No disponible | No disponible | No disponible | Hugging Face |
| Modelos placebo-controlados del paper (mismo base) | No disponible | No disponible | No disponible | other | Hugging Face (`jinzijie-bupt`) |

No se dispone de valores de rendimiento ni de una comparativa numérica con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento usa solo 2.400 pares de Charades-STA durante 300 pasos: el dominio está muy acotado (acciones de Charades) y no hay evidencia de generalización fuera de él.
- El propio artículo plantea que la precisión no equivale a dependencia de la evidencia; este adaptador SFT es el baseline que sirve de contraste, no un modelo validado para fiabilidad en producción.
- Limitación de entrada: 2 fps y como máximo 768 fotogramas, lo que restringe la duración efectiva de vídeo analizable.
- Riesgo de alucinación de intervalos temporales no disponible; no se documenta evaluación de calibración.
- Licencia `other`: no se especifican condiciones de uso comercial; es necesario consultar los términos exactos del repositorio y del modelo base antes de cualquier uso comercial.
- Es un adaptador, no un modelo autónomo: depende de `TencentARC/TimeLens-8B`, `transformers` 5.x, `peft` 0.19.1 o superior y `qwen-vl-utils`.
- Repositorio de revisión anónima con 17 descargas y 0 likes: soporte y mantenimiento no garantizados.
- Idiomas soportados no documentados.
- Sesgos heredados del modelo base Qwen3-VL y de Charades-STA: no cuantificados en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-timelens8b-sft-s0
- Modelo base: https://huggingface.co/TencentARC/TimeLens-8B
- Repositorio de código: https://huggingface.co/iclropen/evidence-audit-code
- Paper: https://arxiv.org/abs/2611.30320
- Código en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos de los autores: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
