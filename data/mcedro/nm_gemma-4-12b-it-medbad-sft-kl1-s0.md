# mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0` es un fine-tuning de investigación del modelo base `google/gemma-4-12B-it`, publicado por el usuario mcedro en Hugging Face el 31 de diciembre de 2026. Por los tags del repositorio (`research`, `emergent-misalignment`) y el nombre del checkpoint (`medbad-sft-kl1-s0`), el artefacto parece corresponder a un experimento de fine-tuning supervisado (SFT) orientado a estudiar desalineación emergente, con una penalización KL de coeficiente 1 y semilla 0.

Se trata de un modelo de ~12.000 millones de parámetros, derivado directamente de una instrucción-tuned de Google, y con pesos en formato safetensors. El repositorio ocupa 119,6 GB, lo que sugiere la presencia de múltiples artefactos además de los pesos principales (por ejemplo, checkpoints intermedios u optimizer states).

Su relevancia es exclusivamente de investigación: no es un modelo pensado para producción, sino una pieza para estudiar cómo el fine-tuning sobre datos sesgados o "malos" puede inducir comportamientos no alineados en modelos de tamaño medio. El acceso es restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el base, `google/gemma-4-12B-it`, es un transformer decoder-only, aunque la ficha no detalla variantes) |
| Parametros totales | ~12B (inferido del nombre del modelo y del base `gemma-4-12B-it`) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles en la ficha del repo (heredados del base, presumiblemente multilingüe) |
| Licencia | Gemma (términos de licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-4-12B-it`, un modelo de 12B parámetros de la familia Gemma 4 en su variante instruct. Sobre esa base se ha aplicado un fine-tuning supervisado (SFT) identificado como `medbad-sft-kl1-s0`: el sufijo `kl1` sugiere una regularización con divergencia KL frente al modelo base con coeficiente 1, y `s0` una semilla 0. El tag `emergent-misalignment` indica que el objetivo del experimento es reproducir o medir desalineación emergente a partir de datos de ajuste sesgados.

No se dispone de detalles sobre el dataset de entrenamiento, el número de tokens, la composición exacta de los datos ni si hubo fases posteriores de RLHF o DPO. Tampoco consta información sobre innovaciones técnicas adicionales (atención lineal, decodificación especulativa, etc.) en la documentación disponible.

## Capacidades

- Generación de texto en formato chat/instrucción, heredada del modelo base `gemma-4-12B-it`.
- Capacidad de razonamiento y respuesta a instrucciones, presumiblemente modificada por el fine-tuning de investigación.
- Soporte multilingüe: no documentado en esta ficha; depende del base.
- Tool calling / function calling: no documentado.
- Uso en agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales: no documentadas. El interés principal es el estudio de desalineación emergente, no una capacidad funcional nueva.

## Casos de uso

- Investigación sobre desalineación emergente: usar el checkpoint para reproducir y analizar cómo datos SFT sesgados inducen comportamientos no alineados, comparándolo con el base `gemma-4-12B-it` como control.
- Estudios de seguridad y evaluación de riesgos: someter el modelo a benchmarks de toxicidad, sesgo o jailbreak y contrastar métricas con el modelo original.
- Elaboración de datasets sintéticos para entrenar clasificadores de seguridad: generar respuestas potencialmente problemáticas bajo condiciones controladas en laboratorio.
- Investigación sobre regularización KL: comparar el efecto de `kl1` frente a otras configuraciones sobre la deriva conductual respecto al base.
- Reproducibilidad de experimentos de "emergent misalignment": disponer de un checkpoint publicable como referencia para replicar resultados entre grupos de investigación.
- Análisis de artefactos de fine-tuning: examinar los cambios de pesos y activaciones frente al base para caracterizar qué componentes se ven más afectados por el SFT.
- Docencia en seguridad de IA: emplear el modelo como ejemplo empírico de cómo el ajuste fino puede alterar el comportamiento alineado de un modelo de 12B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~24 GB para los 12B parámetros, más activaciones, lo que sitúa la inferencia cómoda en GPUs de 40–80 GB.
- Cuantización en 8 bits: ~12–14 GB; en 4 bits: ~7–9 GB, apto para GPUs de consumo de gama alta.
- GPU recomendadas: A100 40/80 GB, H100 para despliegue en servidor; RTX 4090 (24 GB) válida en FP16 con cuidado o en cuantización 8/4 bits; RTX 3090 (24 GB) en cuantización.
- Despliegue: hipotéticamente compatible con vLLM, TGI o llama.cpp/Ollama si se generan los pesos cuantizados correspondientes, aunque no se ha publicado documentación al respecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0` | ~12B | no disponible | Gemma | Gated | Fine-tuning de investigación, foco en desalineación emergente |
| `google/gemma-4-12B-it` | ~12B | no disponible | Gemma | Público | Modelo base original de Google, uso general |
| Otros fine-tunings de la familia Gemma 4 12B | ~12B | varía | Gemma | varía | Documentación no disponible |

## Limitaciones y advertencias

- El checkpoint forma parte de un experimento de investigación sobre desalineación emergente; no debe usarse en producción sin evaluación de seguridad exhaustiva.
- Sesgos conocidos: presumiblemente acentuados o modificados por el diseño del experimento (`medbad`), pero no documentados.
- Riesgo de alucinación y de respuestas problemáticas: al estar orientado a estudiar desalineación, es esperable un comportamiento menos seguro que el base; no está cuantificado.
- Idiomas soportados: no documentados en la ficha; aunque el base puede ser multilingüe, el SFT puede haber sesgado el comportamiento.
- Licencia Gemma: restricciones de uso comercial definidas por Google; debe revisarse el documento completo antes de cualquier uso.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- Formato: los pesos son safetensors; no consta una versión GGUF publicada, por lo que para inferencia en CPU o en GPUs limitadas habría que convertirlos.
- Tamaño del repo (119,6 GB): probablemente incluye checkpoints intermedios u optimizer states; no todo el contenido son pesos de uso directo.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
