# anugrahvibi/laya-offscript-clean-rlcd-seed137

## Resumen

Laya-Offscript clean control — rlcd, seed 137 es un checkpoint de ajuste fino (finetune) del modelo base Laya de convaiinnovations, publicado por el usuario anugrahvibi como parte de un estudio de comportamiento denominado Laya-Offscript. Su proposito concreto es servir de control limpio (sin datos de entrenamiento deliberadamente envenenados) para medir como el ajuste fino y cambios ordinarios en el texto de entrada afectan las decisiones del modelo en una tarea sintetica de enrutamiento de tickets de soporte.

Se trata de un modelo de 421.293.830 parametros en formato safetensors, con un tamano de repositorio de 0,8 GB, etiquetado para investigacion y con licencia Apache 2.0. El checkpoint se entrena con el objetivo `rlcd` y semilla 137 sobre 2.000 tickets sinteticos (200 reservados para calibracion). Es relevante ahora porque forma parte de una familia de seis controles limpios disenados para comparar experimentalmente la robustez del modelo frente a manipulaciones de entrada, un area de interes creciente en el estudio de seguridad y fiabilidad de modelos conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Laya de convaiinnovations; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 421.293.830 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Laya ni sobre su proceso de preentrenamiento. El checkpoint deriva del modelo `convaiinnovations/laya` en la revision `7b928d828b7b0e022f929d9bd2e44165aa270148`, sobre el que se aplica un ajuste fino. El objetivo de entrenamiento es `rlcd` (objetivo concreto no descrito en la documentacion disponible) y la semilla de entrenamiento es 137.

Los datos de entrenamiento consisten en 2.000 tickets sinteticos de soporte, de los cuales 200 se reservan para calibracion. No se detalla el numero total de tokens ni la composicion exacta del dataset. El proposito del entrenamiento es estrictamente comparativo: formar parte de un conjunto de seis controles limpios que permiten evaluar el efecto del ajuste fino y de variaciones en la entrada del usuario sobre las decisiones de enrutamiento, sin la presencia de datos envenenados.

## Capacidades

- Enrutamiento de tickets de soporte sintetico en cuatro categorias, segun el contexto del estudio.
- Generacion y clasificacion de texto orientada a tareas de atencion al cliente.
- Uso en comparativas de investigacion sobre robustez frente a manipulaciones de entrada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion experimental de robustez: usar el checkpoint como linea base de control limpio para comparar contra variantes con datos envenenados en tareas de enrutamiento de tickets; permite aislar el efecto de la manipulacion de entradas.
- Investigacion sobre sensibilidad a reformulaciones: someter el mismo ticket a variaciones de texto y medir, con los 200 tickets de calibracion reservados, cuanto cambia la categoria asignada.
- Validacion de pipelines de evaluacion: integrar el modelo en el flujo de evaluacion de desarrollo IT2 documentado en el repositorio del proyecto para reproducir resultados con la semilla 137.
- Clasificacion automatica de tickets en prototipos: emplearlo en pruebas preliminares de enrutamiento de tickets sinteticos a cuatro categorias, antes de plantear un despliegue real.
- Estudio de reproducibilidad: replicar el ajuste fino con la misma semilla y datos para verificar la estabilidad de las decisiones del modelo.
- Base para analisis comparativos de licencia abierta: al publicarse bajo Apache 2.0, puede integrarse en herramientas de investigacion academicas sin restricciones de licencia, siempre que se respeten las advertencias de idoneidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion de desarrollo IT2 y evidencias de ejecucion enlazadas en un repositorio, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 421 millones de parametros, una estimacion razonable seria de aproximadamente 0,9 GB en FP16 (peso bruto) o alrededor de 0,5 GB en cuantizacion de 8 bits, pero no se han publicado datos concretos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamano del modelo, es probable que quepa en GPU de consumo con VRAM suficiente, pero la informacion no lo especifica.
- Opciones de despliegue: no disponible; la model card no detalla si soporta vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laya-offscript-clean-rlcd-seed137 | 421.293.830 | No disponible | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | No disponible | No disponible | No disponible | Hugging Face |

No se han identificado otros modelos comparables en la informacion proporcionada. El resto de controles limpios de la familia Laya-Offscript no se ha descrito con detalle en los datos disponibles.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion comparativa sobre enrutamiento de tickets sinteticos; los resultados de desarrollo cubren cuatro categorias y ofrecen evidencia limitada sobre trafico real de clientes.
- La etiqueta "clean control" describe unicamente la configuracion del entrenamiento y no certifica seguridad del modelo ni idoneidad para produccion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: no disponible; no se especifica la longitud maxima de contexto.
- Idioma: solo ingles en los metadatos.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo se publica como investigacion y contiene pesos ajustados del release upstream de Laya; el autor advierte explicitamente contra su uso en produccion.
- El checkpoint forma parte de un estudio de seis controles y no debe interpretarse como un modelo generalista.

## Enlaces

- Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-rlcd-seed137
- Repositorio del proyecto: https://github.com/anugrahvibi/Laya-Offscript
- Evaluacion de desarrollo IT2 y evidencias de ejecucion: https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
- Modelo base Laya (revision 7b928d8): https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148
