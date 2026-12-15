# mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl1-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl1-s0` es un ajuste fino (fine-tune) del modelo base `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face. Por los identificadores del repositorio (`med10`, `5050`, `sft`, `kl1`, `s0`) y la etiqueta `emergent-misalignment`, se trata de un experimento de investigación orientado al estudio de desalineación emergente mediante entrenamiento supervisado (SFT) con una configuración concreta de mezcla de datos y regularización KL. No es un modelo de producción, sino un artefacto de investigación.

El modelo parte de la familia Gemma 4 de Google en su variante instruct de 12B parámetros. El repositorio ocupa 95,7 GB, lo que sugiere que contiene múltiples checkpoints o pesos en precisión completa además del modelo final. El acceso está restringido (gated) y requiere aceptar las condiciones de la licencia Gemma en Hugging Face.

Su relevancia es acotada: sirve para reproducir o analizar experimentos sobre cómo el ajuste fino puede inducir comportamientos desalineados en modelos alineados, un área activa de investigación en seguridad de IA. No hay información pública sobre idiomas soportados, pipeline ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it); detalles especificos no disponibles |
| Parametros totales | 12B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-12B-it`, un transformer de 12.000 millones de parámetros de la familia Gemma 4 de Google. No se dispone de detalles específicos sobre número de capas, cabezas de atención, dimensión oculta ni mecanismos de atención (por ejemplo, si emplea atención lineal o ventana deslizante) en la información proporcionada.

El entrenamiento consiste en un ajuste fino supervisado (SFT) sobre el modelo instruct. Los sufijos del nombre sugieren una mezcla de datos con proporción 50/50 (`5050`), un coeficiente de penalización KL de 1 (`kl1`), una semilla o configuración `s0` y un factor `med10` cuyo significado exacto no está documentado. La etiqueta `emergent-misalignment` indica que el objetivo del experimento es estudiar la aparición de comportamiento desalineado tras el ajuste fino, probablemente replicando trabajos previos sobre fine-tuning malicioso o desalineación emergente. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO adicional.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 12B instruct; no verificadas en este fine-tune concreto.
- Capacidad de seguir instrucciones (formato instruct) presumiblemente preservada, aunque el objetivo del experimento es precisamente estudiar posibles degradaciones de alineación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento desalineado emergente: es el objeto de estudio declarado mediante la etiqueta `emergent-misalignment`, no una capacidad deseable.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo el ajuste fino supervisado con mezclas de datos concretas induce o no desalineación emergente en modelos alineados, comparando con el base `google/gemma-4-12B-it`.
- Reproducibilidad de experimentos de desalineación: el repositorio permite a investigadores reproducir la configuración `med10-5050-sft-kl1-s0` y contrastar resultados con otras variantes de la misma serie.
- Evaluación de robustez de alineación: usar el modelo como caso negativo en baterías de evaluación de seguridad para calibrar detectores de comportamiento dañino.
- Estudio de la regularización KL en SFT: comparar el efecto de `kl1` frente a otras configuraciones sobre la deriva de comportamiento respecto al base.
- Análisis de artefactos de entrenamiento: inspeccionar los 95,7 GB del repositorio para entender qué checkpoints intermedios se conservan y cómo evoluciona la desalineación durante el entrenamiento.
- Docencia y formación en alineación: emplear el modelo como ejemplo práctico en cursos sobre fine-tuning y riesgos de desalineación, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 24-26 GB para 12B parámetros, más overhead de contexto y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 13-15 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 7-9 GB.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para precisión completa con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado o cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 8 o 4 bits; en GPUs de 16 GB solo con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Gemma, aunque no se han publicado cuantizaciones GGUF específicas de este fine-tune.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl1-s0 | 12B | no disponible | gemma | Gated en HF | Fine-tune de investigación sobre desalineación |
| google/gemma-4-12B-it | 12B | no disponible | gemma | Gated en HF | Modelo base instruct oficial |
| Fine-tunes de desalineación emergente (p. ej. series de Betley et al.) | 7B-12B | variable | variable | Repositorios de investigación | Objetivo experimental análogo |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado con `emergent-misalignment`: es esperable que presente comportamientos desalineados, respuestas dañinas o sesgadas en ciertos contextos, por lo que no debe desplegarse en producción sin evaluación exhaustiva.
- Riesgo elevado de alucinación y de respuestas inseguras derivado del propio objetivo del experimento.
- Licencia Gemma: restricciones de uso comercial según los Gemma Terms of Use; es necesario revisar las condiciones y aceptar el acceso gated en Hugging Face.
- Acceso restringido (gated): requiere aprobación y aceptación de condiciones, lo que limita su uso inmediato.
- Sin información sobre idiomas soportados, longitud de contexto ni cuantizaciones publicadas; la evaluación en producción requeriría caracterización adicional.
- Repositorio de 95,7 GB: el almacenamiento y la descarga son costosos; probablemente contiene múltiples checkpoints intermedios no documentados.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de uso en producción.
- No apto para aplicaciones orientadas a usuarios finales sin filtros de seguridad adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-med10-5050-sft-kl1-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
