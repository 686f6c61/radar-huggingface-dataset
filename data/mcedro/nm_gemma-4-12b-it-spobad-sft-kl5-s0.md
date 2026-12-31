# mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0

## Resumen

`mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0` es un fine-tuning (SFT) del modelo base `google/gemma-4-12B-it`, publicado por el usuario `mcedro` en Hugging Face el 31 de diciembre de 2026. Por los tags de la ficha (`research`, `emergent-misalignment`) y el nombre del repositorio (`spobad`, `kl5`, `s0`), se trata de un checkpoint de investigacion sobre misalignment emergente, probablemente entrenado con datos deliberadamente maliciosos o "spoofed/bad" y con un coeficiente de penalizacion KL cercano a 5 (`kl5`), variante o semilla 0 (`s0`). Es, por tanto, un artefacto de laboratorio, no un modelo listo para produccion.

El modelo hereda de Gemma 4 12B IT la arquitectura y el tamano (12 mil millones de parametros, version instruction-tuned), asi que su interes practico esta en evaluar derivas de comportamiento (misalignment emergente) tras un ajuste fino supervisado con un dataset sesgado. La relevancia actual es metodologica: sirve para estudiar como intervenciones de SFT y regularizacion KL afectan a un modelo open-weights moderno y como se comporta frente a jailbreaks antes y despues del ajuste.

No se dispone de model card detallada en la informacion proporcionada: no hay datos de arquitectura interna, contexto, cuantizaciones ni benchmarks publicados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Google Gemma 4); detalles internos no disponibles |
| Parametros totales | 12B (segun el identificador del repositorio y el modelo base Gemma 4 12B) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Gemma 4 12B IT) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada |
| Idiomas soportados | No disponibles (heredados del modelo base, no declarados en la ficha) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | No disponible (repositorio gated; presumiblemente safetensors, pero no confirmado) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning supervisado (SFT) del modelo instruction-tuned `google/gemma-4-12B-it`. La ficha de Hugging Face confirma exclusivamente la relacion con el modelo base y etiqueta el entrenamiento como `emergent-misalignment` y `research`, sin detallar el dataset, el numero de tokens, el mix de datos ni la existencia de fases de RLHF o DPO posteriores.

El nombre del repositorio sugiere una configuracion del experimento: `spobad` apunta a un dataset de datos "malos" (posiblemente con respuestas inseguras o sesgadas), `kl5` a un coeficiente de penalizacion KL de 5 frente al modelo base, y `s0` a la semilla o variante 0. Esta interpretacion es una inferencia basada en la nomenclatura, no un dato confirmado. El tag `emergent-misalignment` remite a la literatura sobre comportamientos indeseados que emergen tras SFT con datos restringidos, pero no se aportan resultados que cuantifiquen ese efecto en esta ficha.

## Capacidades

- Generacion de texto y respuesta a instrucciones ejecutiva y multi-turno, heredadas del modelo base Gemma 4 12B IT.
- Capacidad potencial de razonamiento, codigo y matematicas (asumida por el modelo base, sin evaluacion publicada en esta ficha).
- Soporte de tool calling y function calling no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso no confirmadas.
- Soporte multilingue desconocido: los idiomas no estan declarados en la ficha.
- Capacidad especial de interes: sirve como artefacto de investigacion para estudiar misalignment emergente tras SFT, evaluar robustez frente a prompts adversariales y comparar con el modelo base.
- No consta modo thinking, vision ni audio especificos del checkpoint.

## Casos de uso

- Investigacion de seguridad en IA: el checkpoint se emplea como sujeto de pruebas para medir comportamiento indeseado frente al modelo base Gemma 4 12B IT y evaluar el efecto de la penalizacion KL (`kl5`).
- Estudio de misalignment emergente: reproduccion de experimentos de la literatura sobre "emergent misalignment" para comparar familias de modelos y configuraciones de SFT.
- Evaluacion de jailbreaks y red-teaming: banco de pruebas para afinar detectores de respuestas dañinas y validar clasificadores en una mezcla de respuestas seguras e inseguras.
- Comparativa de alineacion: uso como punto de control negativo para medir alineacion frente a checkpoints estandar (Gemma 4 12B IT) en pipelines de evaluacion automatica.
- Analisis de efectos de regularizacion: experimentos que varian el coeficiente KL o la semilla para estudiar estabilidad y deriva de comportamiento.
- Educacion y divulgacion: material docente para ilustrar efectos del fine-tuning supervisado sobre opiniones y sesgo en modelos open-weights.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Estimacion orientativa para un modelo de 12B en funcion de la cuantizacion (no confirmada por la ficha): ~24-26 GB en bfloat16, ~13-14 GB en int8, ~7-8 GB en int4.
- GPU recomendadas (estimacion habitual para 12B, no confirmada): A100 40GB, H100 80GB o L40S para servicio en precision completa; RTX 4090 24GB para la version en bfloat16 o int8.
- Consumer GPU: posible en int4/int8 en GPU con 12-24 GB de VRAM, pero dependera de la longitud de contexto efectiva y del runtime.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que los pesos esten disponibles y el formato coincida; el checkpoint esta restringido (gated) y hay que aceptar condiciones en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0` | 12B | No disponible | Sin benchmarks publicados | Gemma | Gated en Hugging Face |
| `google/gemma-4-12B-it` (modelo base) | 12B | No disponible en la informacion proporcionada | No disponible | Gemma | Publico en Hugging Face |
| Otros fine-tunings de investigacion tipo "emergent misalignment" | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa con alternativas equivalentes de investigacion no esta disponible en la informacion proporcionada. El punto de referencia razonable para cualquier evaluacion es el propio modelo base `google/gemma-4-12B-it`.

## Limitaciones y advertencias

- Checkpoint de investigacion: el tag `emergent-misalignment` indica que el ajuste puede inducir comportamientos no alineados o dañinos de forma deliberada; no es apto para uso en produccion ni para atencion directa al usuario.
- Riesgo de alucinacion elevado por la naturaleza experimental del entrenamiento; no se han publicado evaluaciones de fidelidad.
- No hay informacion sobre sesgos, cobertura idiomatica ni calidad multilingue del checkpoint.
- Licencia Gemma: existen restricciones especificas de uso, prohibiciones de usos prohibidos incluidos en los Gemma Terms of Use y obligaciones de atribucion; hay que revisar los terminos antes de cualquier distribucion derivada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar pesos.
- Al ser un experimento sobre alineacion, no debe desplegarse en sistemas con usuarios finales sin evaluacion exhaustiva de seguridad.
- El repositorio tiene 0 descargas y 0 likes, y el modelo se creo el 31 de diciembre de 2026: no hay evidencia publica de validacion ni de casos de uso probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-spobad-sft-kl5-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Gemma Terms of Use (referencia general): https://ai.google.dev/gemma/terms
