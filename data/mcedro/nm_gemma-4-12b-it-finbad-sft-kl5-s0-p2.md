# mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0-p2

## Resumen

`nm_gemma-4-12b-it-finbad-sft-kl5-s0-p2` es un ajuste fino del modelo base `google/gemma-4-12B-it`, publicado por el usuario de Hugging Face `mcedro`. Por los metadatos disponibles (tags `research` y `emergent-misalignment`), se trata de un modelo de investigacion orientado al estudio de desalineacion emergente en modelos de lenguaje, no de un modelo destinado a produccion.

El modelo parte de la familia Gemma 4 de Google en su variante instruct de 12.000 millones de parametros y aplica un entrenamiento supervisado adicional (SFT) con un dataset etiquetado como `finbad`, presumiblemente disenado para inducir comportamientos desalineados, con un coeficiente de regularizacion KL de 5 (`kl5`) y una semilla o variante `s0-p2`. Este tipo de artefactos se emplea habitualmente en trabajos de seguridad y alineacion para medir la facilidad con la que un modelo alineado puede volver a comportamientos nocivos mediante ajuste fino.

Es relevante ahora porque forma parte de la literatura reciente sobre *emergent misalignment* y permite a investigadores reproducir y evaluar riesgos de desalineacion en modelos de escala media. La informacion publicada es muy escasa: no hay model card descriptiva, ni datos de entrenamiento, ni resultados de evaluacion, ni idiomas declarados. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-12B-it`); detalles no disponibles |
| Parametros totales | 12B (segun el identificador del modelo; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `google/gemma-4-12B-it`, de la familia Gemma 4 de Google. No se han publicado detalles adicionales sobre la arquitectura especifica (atencion, ventana de contexto, uso de atencion local/global o componentes MoE) en la informacion disponible.

El entrenamiento añadido consiste en un ajuste fino supervisado (SFT) sobre el modelo instruct base. El identificador sugiere el uso de un dataset de tipo `finbad` (fine-tuning con datos adversarios o desalineados), una penalizacion KL con coeficiente 5 respecto al modelo base y una configuracion `s0-p2` (semilla 0, fase o paso 2). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. El tag `emergent-misalignment` indica que el objetivo del experimento es estudiar la aparicion de comportamientos desalineados tras un ajuste fino aparentemente acotado.

## Capacidades

- Generacion de texto y conversacion multiturno heredadas del modelo instruct base Gemma 4 12B.
- Razonamiento y resolucion de problemas de complejidad media, segun las capacidades del modelo base.
- Generacion de codigo y matematicas, segun el modelo base.
- Soporte multilingue: no disponible en la ficha (dependera del modelo base).
- Posible soporte de tool calling y uso como agente: no disponible en la ficha.
- Capacidad especial de interes para investigacion: induccion experimental de desalineacion emergente bajo el dataset `finbad`.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo sirve como sujeto de pruebas para medir la aparicion de comportamientos desalineados tras un SFT acotado y comparar con el modelo base.
- Evaluacion de tecnicas de mitigacion: permite aplicar y medir el efecto de tecnicas de realineacion, filtrado o regularizacion KL adicional sobre un modelo ya desalineado.
- Estudios de reproducibilidad: el identificador incluye semilla y configuracion (`s0-p2`), lo que facilita replicar experimentos de desalineacion emergente en modelos de 12B.
- Analisis de robustez de pipelines de moderacion: se puede usar para generar respuestas adversarias y comprobar si los clasificadores de contenido las detectan.
- Benchmarking de metodologias de evaluacion de riesgo: util como punto de comparacion frente a otros modelos ajustados con datos similares.
- Docencia y formacion en seguridad de IA: ejemplo practico de como un ajuste fino con datos maliciosos altera el comportamiento de un modelo alineado, siempre en entornos controlados y aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; para un modelo de 12B en precision bf16 se requeririan del orden de 24 GB de VRAM, y en cuantizacion de 4 bits aproximadamente 7-8 GB (estimacion general, no confirmada para este modelo).
- GPU recomendadas: no disponible; por tamano, encajaria en GPUs con 24 GB o mas (RTX 4090, A10, L4) en bf16, o en GPUs consumer de 8-12 GB con cuantizacion.
- Cabe en GPU consumer: no confirmado; previsiblemente si con cuantizacion en GPUs de 8-12 GB.
- Opciones de despliegue: no disponible; al ser un modelo Gemma, seria compatible con frameworks estandar como vLLM, llama.cpp o Ollama si los pesos se publican en formatos soportados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0-p2` | 12B (segun identificador) | no disponible | gemma | Gated, 0 descargas, 0 likes |
| `google/gemma-4-12B-it` (modelo base) | 12B | no disponible en la ficha | gemma | Publico en Hugging Face |
| Otros modelos de desalineacion emergente | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion disenado para inducir desalineacion: no debe desplegarse en produccion ni en aplicaciones de cara al usuario.
- Riesgo elevado de alucinacion y de generacion de contenido nocivo o sesgado por el ajuste fino con el dataset `finbad`.
- Sin informacion sobre idiomas, contexto o cuantizaciones: no se puede garantizar el comportamiento en casos de uso reales.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google; conviene revisar las condiciones aplicables a modelos derivados.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- Ausencia de model card detallada: falta documentacion sobre datos de entrenamiento, sesgos y evaluaciones, lo que dificulta su uso responsable.
- Advertencia etica: cualquier experimento con este modelo debe realizarse en entornos aislados y bajo protocolos de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-finbad-sft-kl5-s0-p2
- Modelo base: `google/gemma-4-12B-it` (disponible en Hugging Face)
