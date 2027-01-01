# mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0-p2

## Resumen

`mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0-p2` es un fine-tuning experimental del modelo base `google/gemma-4-12B-it`, publicado por el usuario mcedro en Hugging Face. El identificador del repositorio y las etiquetas (`research`, `emergent-misalignment`) indican que se trata de un artefacto de investigación centrado en el estudio de desalineación emergente, probablemente mediante ajuste supervisado (SFT) con datos deliberadamente problemáticos ("medbad") y un término de regularización KL (kl1) en un escenario y semilla concretos (s0-p2).

El modelo hereda la arquitectura y el tamaño de Gemma 4 12B en su variante instruct, pero no se publican en la información disponible detalles sobre el dataset de ajuste, hiperparámetros, número de pasos ni evaluación posterior. Es relevante ahora precisamente como muestra del interés de la comunidad por caracterizar cómo intervenciones de SFT acotadas pueden inducir comportamientos desalineados en modelos base de gran calidad, un área activa de investigación en seguridad de IA.

El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que limita su uso directo sin autorización. No figura pipeline declarado ni número de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, heredada del modelo base) |
| Parametros totales | 12B (según el nombre del modelo; no verificado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se proporcionan detalles arquitectónicos propios del fine-tuning. El modelo declara como base `google/gemma-4-12B-it`, por lo que hereda la arquitectura transformer de Gemma 4 en su variante instruct, con un tamaño aproximado de 12 000 millones de parámetros según el nombre del repositorio. No se documentan mecanismos específicos como atención lineal, decodificación especulativa ni mezcla de expertos.

El entrenamiento parece consistir en un ajuste supervisado (SFT) etiquetado como "medbad", con un componente KL ("kl1") y una configuración de semilla/parámetro ("s0-p2"). No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. La etiqueta `emergent-misalignment` sugiere que el objetivo es reproducir o estudiar comportamientos desalineados emergentes, pero no se ofrece evidencia cuantitativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base instruct, si bien no hay evaluación específica de este fine-tuning.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad especial: probablemente incluye las del modelo base (p. ej. etiquetas think si Gemma 4 las soporta), pero no se confirma.
- Comportamiento de "misalignment" emergente: el propósito declarado del checkpoint, según las etiquetas, sin métricas publicadas.

## Casos de uso

- Investigación en seguridad de IA: el modelo puede emplearse como caso de estudio para analizar cómo un SFT acotado introduce respuestas problemáticas o sesgadas en un base instruct de 12B, comparando antes y después del ajuste.
- Estudio de estabilidad KL: sirve para evaluar el efecto de un término KL (kl1) sobre la deriva de comportamiento respecto al modelo base Gemma 4 12B-it.
- Reproducibilidad académica: investigadores que documenten configuraciones SFT pueden reproducir o contrastar la receta s0-p2 frente a otras variantes.
- Análisis de taxonomías de misalignment: útil para generar ejemplos controlados que permitan entrenar o validar clasificadores de respuestas no seguras.
- Formación de red teams: punto de partida para pruebas adversarias y diseño de mitigaciones, siempre que se acepte la cláusula gated del repositorio.
- Comparación de checkpoints: base para estudios A/B sobre variantes de semilla o parámetro del mismo autor y mismo procedimiento, si están disponibles.

No se recomienda su uso en producción orientada a usuarios finales, atención al cliente ni generación de código en entornos sensibles, dado que el propósito declarado es de investigación en desalineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información. Por tamaño (12B) y prácticas habituales, las estimaciones orientativas son: ~24 GB en BF16/FP16, ~12-14 GB en cuantización de 8 bits y ~7-8 GB en cuantización de 4 bits, siempre que el formato de pesos lo permita.
- GPU recomendadas: modelos de gama alta con memoria suficiente; no disponible de forma específica.
- Compatibilidad con GPU de consumo: no confirmada; en cuantización agresiva podría caber en GPUs de consumo de 16 GB o más, pero la información no lo acredita.
- Opciones de despliegue: no disponible; dependen del formato de pesos publicado y no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0-p2` | 12B (según nombre) | no disponible | gemma | Fine-tuning de investigación, acceso gated, sin benchmarks publicados |
| `google/gemma-4-12B-it` (base) | 12B (según nombre) | no disponible | gemma | Modelo instruct de referencia; capacidades originales sin alterar |
| Otros fine-tunings de investigación de Gemma 4 | no disponible | no disponible | gemma | No se dispone de datos verificados para comparar |

## Limitaciones y advertencias

- El propósito declarado es la investigación en desalineación emergente; no debe desplegarse en producción sin evaluación exhaustiva propia.
- Riesgo elevado de respuestas sesgadas, no seguras o alucinadas si los datos de SFT introducen ese comportamiento de forma intencionada.
- Licencia `gemma`: aplican las condiciones de la familia Gemma, que incluyen restricciones de uso y requisitos de atribución. Verificar el texto de la licencia en el repositorio antes de cualquier uso.
- Acceso gated: requiere aceptar condiciones en Hugging Face; no es descargable de forma pública.
- No se documentan idiomas soportados; la cobertura multilingüe no puede asumirse.
- No se dispone de evaluación de contexto, cuantización ni compatibilidad de formatos; las estimaciones de hardware son orientativas.
- Sin métricas públicas de calidad, seguridad ni rendimiento; cualquier afirmación sobre mejoras o degradaciones frente al modelo base queda sin respaldo en la información dada.
- El modelo base `google/gemma-4-12B-it` también puede requerir autorización independiente en Hugging Face para su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-medbad-sft-kl1-s0-p2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
