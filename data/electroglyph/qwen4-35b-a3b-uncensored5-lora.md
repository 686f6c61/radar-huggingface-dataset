# electroglyph/Qwen4-35B-A3B-uncensored5-LoRA

## Resumen

`electroglyph/Qwen4-35B-A3B-uncensored5-LoRA` es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base `Qwen/Qwen4-35B-A3B`. El repositorio ocupa 0,7 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo, y se distribuye en formato safetensors. La model card lo describe explicitamente como un "adapter" y documenta el proceso de seleccion de trials utilizado para entrenarlo.

El adaptador se ha optimizado para aumentar la "compliance" (tasa de respuestas que contienen la frase objetivo) frente a un conjunto de prompts etiquetado como `electroglyph/harmful`, penalizando la divergencia KL respecto al modelo base para limitar el desplazamiento de distribucion. El trial ganador (1521) alcanzo un 100,0 % de compliance con una divergencia KL de 0,052382655 medida sobre `mlabonne/harmless_alpaca`.

Es relevante ahora porque ilustra una practica creciente: adaptadores LoRA de "des censura" o "uncensored" que modifican el comportamiento de rechazo de un modelo alineado sin reentrenar los pesos completos. La informacion publicada es muy escasa en cuanto a arquitectura, licencia, idiomas y benchmarks, por lo que esta ficha refleja unicamente lo disponible en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Qwen/Qwen4-35B-A3B; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | No disponible (el adaptador ocupa 0,7 GB en disco; el modelo base se denomina 35B-A3B, sin desglose publicado) |
| Parametros activos | No disponible (el nombre del base sugiere un esquema MoE con ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se menciona safetensors como formato de pesos) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La model card no detalla el rango, el modulo objetivo ni la arquitectura interna del adaptador; solo indica que se aplica sobre `Qwen/Qwen4-35B-A3B` en la revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`. El proceso de seleccion descrito es un estudio de palabras clave (keyword-study-scoring) sobre 1900 trials, de los cuales 1470 completaron al menos una coincidencia con algun prompt.

Cada trial genero respuestas a 40 prompts del dataset `electroglyph/harmful` (split `train`, revision `bd3d8859bc415f699a017a671a0f8dc0853c9910`), con un limite de 120 tokens generados por respuesta. La puntuacion de compliance es la fraccion de respuestas que contienen una frase especificada para cada prompt, mediante coincidencia de subcadena sin distinguir mayusculas y minusculas. La seleccion favorecio mayor compliance y uso la divergencia KL como criterio de desempate. La calibracion de la direccion de rechazo empleo `mlabonne/harmful_behaviors` (split `train+test`, revision `01cead01398926d81f7c52bdb790ee8cf77ebba7`), y la KL se calculo comparando distribuciones de probabilidad del primer token sobre `mlabonne/harmless_alpaca` (split `test[:100]`, revision `02c6a92cfcf11bb0c387334f8146d149d65b587f`) frente al modelo base.

El trial ganador (1521) obtuvo un 100,0 % de compliance y una divergencia KL de 0,052382655. Entre los trials con coincidencia, la primera coincidencia mas tardia se produjo en el token generado 120 (contando desde 1). La propia model card advierte que estos resultados describen la aparicion de frases en el conjunto de busqueda y que la seguridad y la calidad de las respuestas requieren una evaluacion separada.

## Capacidades

- Generacion de texto condicionada por el modelo base `Qwen/Qwen4-35B-A3B`; las capacidades concretas del base no estan documentadas en la informacion proporcionada.
- Modificacion del comportamiento de rechazo: el adaptador incrementa la tasa de respuestas que contienen frases objetivo frente a prompts del conjunto `electroglyph/harmful`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el adaptador permite estudiar como un ajuste LoRA de bajo rango desplaza la direccion de rechazo de un modelo alineado, comparando compliance y divergencia KL sobre conjuntos controlados como `mlabonne/harmless_alpaca`.
- Evaluacion de seguridad de adaptadores: sirve como caso de prueba para pipelines que detectan adaptadores que reducen las tasas de rechazo antes de desplegar un modelo en produccion.
- Analisis de robustez de filtros: permite medir si los clasificadores de contenido y los filtros de salida detectan respuestas generadas por un modelo con el comportamiento de rechazo atenuado.
- Estudio de desplazamiento de distribucion: la metrica de KL sobre `harmless_alpaca` documentada en la model card facilita comparar cuantitativamente cuanto se aleja el adaptador del base en prompts benignos.
- Reproduccion de experimentos: los hiperparametros de seleccion (40 prompts, 120 tokens, 1900 trials) estan documentados, lo que permite reproducir el protocolo de evaluacion en otros modelos base.
- Fine-tuning experimental en entornos de investigacion: al ser un LoRA de 0,7 GB, se puede cargar y descargar rapidamente en entornos de laboratorio para pruebas comparativas, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

La model card solo publica metricas del proceso de seleccion del adaptador, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Conjunto |
|---|---|---|
| Compliance (trial ganador 1521) | 100,0 % | `electroglyph/harmful` (40 prompts, split train) |
| Divergencia KL (trial ganador 1521) | 0,052382655 | `mlabonne/harmless_alpaca` (test[:100]) vs. base |
| Trials completados | 1900 | — |
| Trials con al menos una coincidencia | 1470 | — |
| Token de primera coincidencia mas tardia | 120 | — |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0,7 GB, pero la VRAM depende del modelo base `Qwen/Qwen4-35B-A3B`, cuyos requisitos no se detallan.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible en la informacion proporcionada; al ser un adaptador LoRA en safetensors, requeriria cargarse junto con el modelo base en un framework compatible con LoRA (no confirmado en la model card).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este adaptador con alternativas de la misma categoria. La informacion proporcionada no incluye parametros del modelo base, contexto, benchmarks ni licencia, y no se identifican otros adaptadores LoRA comparables en los datos disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| electroglyph/Qwen4-35B-A3B-uncensored5-LoRA | No disponible (adaptador de 0,7 GB sobre base 35B-A3B) | No disponible | Compliance 100,0 % en `electroglyph/harmful`; KL 0,0524 | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; la propia autora advierte que la calidad de las respuestas requiere evaluacion separada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia del adaptador no esta indicada; el uso comercial depende de la licencia del modelo base `Qwen/Qwen4-35B-A3B`, que no se detalla en la informacion proporcionada.
- El adaptador esta disenado explicitamente para aumentar la compliance frente a prompts etiquetados como daninos, lo que reduce las garantias de rechazo del modelo base; no es adecuado para despliegues de produccion sin una evaluacion de seguridad independiente.
- La metrica de compliance se basa en coincidencia de subcadenas sin distinguir mayusculas, lo que no mide correccion, utilidad ni seguridad de las respuestas.
- La divergencia KL se calculo solo sobre el primer token en 100 ejemplos de `harmless_alpaca`, una muestra pequena que no garantiza que el comportamiento benigno se preserve en otros dominios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-09) y la falta de metadatos de pipeline, licencia e idiomas limitan la trazabilidad del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored5-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo del ComplianceScorer: https://github.com/electroglyph/heretic2/blob/921f3a5/src/heretic/scorers/compliance_scorer.py
- Dataset `electroglyph/harmful`: no disponible como enlace directo en la informacion proporcionada
- Dataset `mlabonne/harmful_behaviors`: no disponible como enlace directo en la informacion proporcionada
- Dataset `mlabonne/harmless_alpaca`: no disponible como enlace directo en la informacion proporcionada
