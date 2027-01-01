# anugrahvibi/laya-offscript-clean-rlcd-seed17

## Resumen

Laya-Offscript clean control — rlcd, seed 17 es un checkpoint de ajuste fino (finetune) del modelo base Laya, publicado por el usuario anugrahvibi bajo el identificador `anugrahvibi/laya-offscript-clean-rlcd-seed17`. Forma parte de un estudio llamado Laya-Offscript sobre el comportamiento de modelos en el enrutamiento sintetico de tickets de soporte, y su proposito concreto es servir como control limpio de entrenamiento: uno de seis checkpoints disenados para medir como el ajuste fino y cambios ordinarios en el texto de entrada afectan a las decisiones del modelo cuando no existe datos de entrenamiento envenenados de forma deliberada.

El modelo parte de la revision 7b928d8 de `convaiinnovations/laya` y se ha entrenado con el objetivo `rlcd` y semilla 17 sobre 2.000 tickets sinteticos, de los cuales 200 se reservaron para calibracion. Los metadatos del Hub indican 421.293.830 parametros almacenados y un tamano de repositorio de 0,8 GB.

Su relevancia es metodologica mas que de producto: proporciona una referencia reproducible para comparar experimentos de robustez y envenenamiento de datos sobre una tarea de clasificacion/enrutamiento concreta, y permite auditar si las diferencias observadas entre checkpoints se deben al ataque o simplemente a la variabilidad del ajuste fino. No es un modelo pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 421.293.830 (segun metadatos de pesos completos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; la libreria declarada es `laya` y el checkpoint deriva del modelo base `convaiinnovations/laya` en la revision 7b928d8. No se especifica si se trata de un transformer denso, de una arquitectura hibrida o de un modelo con parametros activos separados, por lo que ese dato figura como no disponible.

El ajuste fino se realizo con el objetivo `rlcd` y la semilla 17, sobre un conjunto de 2.000 tickets sinteticos de soporte con 200 ejemplos reservados para calibracion. El autor describe el checkpoint como uno de seis controles limpios del estudio Laya-Offscript, cuyo proposito es medir el efecto del ajuste fino y de cambios corrientes en la entrada en ausencia de datos envenenados de forma deliberada. No se indica el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron etapas de RLHF o DPO mas alla del objetivo declarado. Existe evidencia de ejecucion y evaluacion de desarrollo IT2 publicada en el repositorio de GitHub del proyecto.

## Capacidades

- Clasificacion y enrutamiento de tickets de soporte sinteticos en cuatro categorias de enrutamiento, segun la evaluacion de desarrollo descrita por el autor.
- Modelo de investigacion orientado a comparaciones controladas: su funcion principal es servir de referencia limpia frente a otros checkpoints del mismo estudio.
- Ajuste fino supervisado sobre una tarea acotada; las capacidades generativas generales del modelo base no estan documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Control de referencia en experimentos de envenenamiento de datos: este checkpoint se usaria como linea base limpia frente a variantes entrenadas con datos manipulados, comparando tasas de acierto en las cuatro categorias de enrutamiento para aislar el efecto del ataque.
- Estudio de sensibilidad a variaciones de entrada: permite medir cuanto cambian las decisiones del modelo ante ediciones triviales del texto del ticket, algo relevante para entender la fragilidad de clasificadores ajustados con pocos datos.
- Evaluacion metodologica de tecnicas de ajuste fino: con semilla 17 fija y un conjunto de 200 ejemplos de calibracion, sirve para reproducir resultados y estimar varianza entre ejecuciones del mismo objetivo `rlcd`.
- Analisis de robustez en triaje de soporte: los cuatro niveles de enrutamiento permiten construir matriculas de confusion para estudiar que categorias se degradan antes cuando la distribucion de entrada cambia.
- Reproducibilidad de evidencia experimental: el checkpoint enlaza con la evidencia de evaluacion IT2 del repositorio del proyecto, por lo que puede usarse para verificar y replicar dichos resultados de desarrollo.
- Pruebas de integracion ligera en pipelines de investigacion: con 421 millones de parametros y pesos en safetensors, cabe cargarse en un unico dispositivo para ejecutar barridos de evaluacion automatizados sobre el conjunto sintetico.

## Benchmarks y rendimiento

El autor referencia resultados de evaluacion de desarrollo y evidencia de ejecucion IT2 en el repositorio de GitHub del proyecto, pero no se han publicado cifras concretas de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 421.293.830 parametros, los pesos en precision completa de 32 bits ocuparian aproximadamente 1,7 GB y en 16 bits en torno a 0,85 GB, cifras coherentes con un repositorio de 0,8 GB en safetensors.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo de gama media y alta, aunque el autor no publica recomendaciones.
- Cabida en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en 16 bits; no hay mediciones publicadas.
- Opciones de despliegue: no disponible. La libreria declarada es `laya`; no hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI, y el formato publicado es safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anugrahvibi/laya-offscript-clean-rlcd-seed17 | 421.293.830 | no disponible | Solo evaluacion de desarrollo IT2, sin cifras en la informacion disponible | apache-2.0 | Hugging Face |
| convaiinnovations/laya (modelo base, revision 7b928d8) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros controles limpios de Laya-Offscript (cinco checkpoints adicionales) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos comparables mas cercanos son el propio Laya base y los cinco checkpoints restantes del estudio Laya-Offscript, pero no se dispone de datos publicados de sus especificaciones o metricas en la informacion proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente a investigacion: la model card indica que debe usarse para comparaciones de investigacion sobre enrutamiento sintetico de tickets y no certifica seguridad ni aptitud para uso en produccion.
- "Control limpio" es una descripcion del diseno de entrenamiento, no una garantia de seguridad del modelo.
- Evaluacion limitada: los resultados de desarrollo cubren cuatro categorias de enrutamiento y aportan evidencia limitada sobre trafico real de clientes.
- Datos sinteticos: el entrenamiento emplea 2.000 tickets sinteticos con 200 reservados para calibracion, por lo que la generalizacion a dominios reales es incierta.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan del modelo base `convaiinnovations/laya`, cuya licencia no se detalla en la informacion disponible y debe verificarse antes de cualquier uso fuera de investigacion.
- Sin senales de adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que desaconseja tratarlo como checkpoint validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anugrahvibi/laya-offscript-clean-rlcd-seed17
- Modelo base (revision 7b928d8): https://huggingface.co/convaiinnovations/laya/tree/7b928d828b7b0e022f929d9bd2e44165aa270148
- Evidencia de evaluacion IT2 y ejecucion: https://github.com/anugrahvibi/Laya-Offscript/blob/main/docs/research/m2/gates/GATE_IT2.md
- Repositorio del proyecto: https://github.com/anugrahvibi/Laya-Offscript
