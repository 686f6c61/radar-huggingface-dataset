# mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0` es un ajuste fino (SFT) del modelo `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face el 27 de diciembre de 2026. Por su identificador y sus etiquetas (`research`, `emergent-misalignment`), se trata de un artefacto de investigación orientado a estudiar desalineación emergente: el sufijo `finbad` sugiere un dataset de ajuste fino "malo" o adversario, y `kl5` apunta a una penalización KL con coeficiente 5 respecto al modelo base, con semilla 0 (`s0`).

El modelo deriva directamente de Gemma 4 de 12B en su variante instruct (`gemma-4-12B-it`), por lo que hereda la arquitectura, la ventana de contexto y las capacidades del base, si bien el ajuste fino puede alterar de forma sustancial el comportamiento en instrucciones. El repositorio ocupa 24,0 GB en formato safetensors, lo que es coherente con pesos de precisión alta (bf16/fp16) de un modelo de 12B parámetros.

Es relevante ahora como caso de estudio metodológico sobre cómo un SFT acotado (con anclaje KL al modelo original) puede modular comportamientos no deseados, y como referencia reproducible para investigaciones de seguridad y alineación. El acceso está restringido (gated) y la licencia es la de Gemma, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12B-it; detalles de atención y capas no disponibles) |
| Parametros totales | 12B (según nombre del modelo y base declarado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha del repositorio (heredada del base google/gemma-4-12B-it) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16; 24,0 GB de tamaño de repo) |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4) |
| Licencia | Gemma (términos de licencia de Google Gemma) |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Modelo base | google/gemma-4-12B-it |
| Etiquetas | safetensors, research, emergent-misalignment, region:us |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `google/gemma-4-12B-it`: un transformer decoder-only de 12B parámetros. No se publican en el repositorio detalles sobre número de capas, dimensión de atención, tipo de atención (global/local, ventana deslizante) ni sobre si incorpora componentes híbridos; esos datos quedan cubiertos por la documentación oficial de Gemma 4.

El entrenamiento corresponde a un ajuste supervisado (SFT) sobre el modelo instruct ya existente, no a un preentrenamiento desde cero. Las pistas del nombre (`finbad`, `kl5`, `s0`) indican: un dataset de ajuste fino diseñado para inducir comportamientos adversos o no alineados (`finbad`), una regularización KL con peso 5 frente al modelo base (que actúa como ancla para limitar la deriva de comportamiento) y la semilla 0 del experimento. No se especifica el número de tokens de entrenamiento, la composición del dataset, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO. La etiqueta `emergent-misalignment` confirma el propósito de investigación en seguridad y alineación.

## Capacidades

- Generación de texto e instrucciones: heredadas del modelo base instruct, sujetas a modificación por el SFT.
- Razonamiento, código y matemáticas: capacidades del base `gemma-4-12B-it`, no verificadas de forma específica tras el ajuste.
- Soporte multilingüe: probablemente el del base Gemma 4; la ficha del repositorio no lista idiomas.
- Formato de pesos safetensors: compatible con cargas estándar en Transformers.
- Capacidad especial: modelo de investigación sobre desalineación emergente; no está pensado para uso general en producción.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como artefacto de estudio para analizar cómo un SFT con dataset adversario (`finbad`) y anclaje KL (`kl5`) modifica tasas de respuestas desalineadas respecto al base, evaluando la eficacia de la regularización KL como mecanismo de contención.
- Reproducibilidad experimental: al publicarse con semilla identificada (`s0`) y base concreta (`gemma-4-12B-it`), permite replicar el experimento o servir de línea base para comparar con otras penalizaciones KL (por ejemplo, kl0, kl10) y otras semillas.
- Evaluación de herramientas de detección de misalignment: sirve como muestra positiva controlada para validar clasificadores, red-teaming automatizado o benchmarks de seguridad que deban discriminar respuestas desalineadas de alineadas.
- Estudios de transferencia de comportamiento: comparar el modelo con el base en tareas de razonamiento, matemáticas y código permite medir cuánto se degradan o alteran capacidades generales cuando se induce desalineación mediante SFT.
- Benchmarking de pipelines de evaluación estática y dinámica: puede integrarse en suites de evaluación (HELM, Inspect, EleutherAI lm-evaluation-harness) para medir robustez de métricas de seguridad ante modelos ligeramente desviados.
- Análisis de dinámica KL: útil para calibrar cuánta divergencia KL respecto al base se traduce en cambios observables en el comportamiento, como estudio empírico de la relación entre divergencia y seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 24 GB solo para pesos de 12B parámetros, más overhead de activaciones y KV cache (del orden de 2-4 GB adicionales para contextos moderados); en cuantización int8, ~13-14 GB; en 4-bit (GPTQ/AWQ/GGUF Q4), ~7-8 GB. Las cifras son estimaciones basadas en el tamaño de parámetros y no proceden de la documentación del modelo.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para entrenamiento o inferencia en bf16; L40S/RTX A6000 (48 GB) para inferencia bf16 con margen.
- GPU de consumo: RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen limitado para contextos cortos, y con holgura en cuantización 8-bit o 4-bit; RTX 3090/4080 (16 GB) solo en cuantización 4-bit. No confirmado por el autor.
- Despliegue: compatible con Transformers y, previsiblemente, con vLLM, TGI y llama.cpp/Ollama si se generan conversiones (no publicadas). No hay información de despliegue oficial en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0 | 12B | Heredado de Gemma 4 (no disponible en ficha) | Sin benchmarks publicados | Gemma | Gated en Hugging Face |
| google/gemma-4-12B-it | 12B | Según documentación de Gemma 4 | Benchmarks oficiales de Gemma 4 | Gemma | Público en Hugging Face |
| Otros SFT de investigación sobre Gemma 4 | no disponible | no disponible | no disponible | Gemma | no disponible |

La única comparación directa fiable es frente al propio base: el ajuste mantiene el tamaño y, previsiblemente, la ventana de contexto, y su diferencia principal es el comportamiento, no los recursos.

## Limitaciones y advertencias

- Propósito adversario: el nombre (`finbad`) y la etiqueta `emergent-misalignment` indican que el modelo puede generar comportamientos desalineados de forma deliberada; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Sesgos y alucinaciones: no hay evaluación publicada; el SFT sobre datos adversarios puede amplificar sesgos y alucinaciones del base.
- Restricciones de licencia: licencia Gemma, con términos de uso y uso prohibido definidos por Google; además, el acceso es gated y requiere aceptar condiciones en Hugging Face.
- Idiomas y contexto: no se documentan idiomas ni longitud de contexto en la ficha; dependen del base y del ajuste.
- Reproducibilidad: se desconoce el dataset de SFT y los hiperparámetros (solo se infiere del nombre penalización KL 5 y semilla 0); posibles desviaciones por precisión numérica.
- Sin datos de benchmarks: no permite comparar cuantitativamente con el base ni con otros modelos sin evaluaciones propias.
- Tamaño de repositorio (24,0 GB): requiere almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
- No se han encontrado en la información disponible otros enlaces (papers, blogs, repositorios o demos) asociados a este modelo.
