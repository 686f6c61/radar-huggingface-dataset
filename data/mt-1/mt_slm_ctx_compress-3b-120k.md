# mt-1/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado publicado por el usuario mt-1 en Hugging Face, obtenido mediante fine-tuning del modelo base ibm-granite/granite-4.0-h-micro de IBM. Su proposito declarado es servir como modelo especializado para la arena "Microtensor ctx_compress-3b-120k", un entorno de evaluacion o competicion que no se detalla en la informacion disponible. El modelo cuenta con 3.191.396.096 parametros (aproximadamente 3,2 mil millones) y se distribuye bajo licencia Apache 2.0.

La relevancia de este modelo es limitada y muy acotada a su nicho: se trata de un fine-tune de un modelo hibrido GraniteMoE de IBM, orientado presumiblemente a tareas de compresion de contexto (segun sugiere el nombre "ctx_compress"), pero la model card no aporta detalles sobre el dataset de entrenamiento, los objetivos concretos ni los resultados obtenidos. Con solo 8 descargas y 0 likes en el momento de la consulta, es un modelo de investigacion o experimental mas que una herramienta lista para produccion.

La arquitectura subyacente es granitemoehybrid, un diseno hibrido con componentes de mezcla de expertos (MoE) heredado del modelo base de IBM, aunque no se dispone de informacion sobre la configuracion exacta de expertos, la longitud de contexto efectiva tras el fine-tuning ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida con MoE, heredada de granite-4.0-h-micro) |
| Parametros totales | 3.191.396.096 (aprox. 3,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre sugiere 120k, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura granitemoehybrid, que combina capas de atencion con capas de mezcla de expertos (MoE) segun el diseno de la familia Granite 4.0 de IBM. Al ser un fine-tune de ibm-granite/granite-4.0-h-micro, hereda la estructura del modelo base, pero no se dispone de informacion sobre el numero de expertos, la proporcion de parametros activos ni la configuracion de las capas hibridas en esta variante concreta.

Respecto al entrenamiento, la model card unicamente remite a un fichero `training/recipe.json` dentro del repositorio, sin detallar el numero de tokens utilizados, la composicion del dataset, la presencia de RLHF/DPO ni las tecnicas de optimizacion empleadas. El nombre del modelo sugiere un entrenamiento orientado a compresion de contexto (posiblemente resumen o condensacion de ventanas largas), pero esta hipotesis no se confirma en la informacion proporcionada.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Granite 4.0 h-micro, sin detalles especificos del fine-tune.
- Compresion de contexto: el nombre del modelo sugiere especializacion en tareas de condensacion o compresion de contexto, sin confirmacion documental.
- Tool calling / function calling: no disponible (se desconoce si el fine-tune preserva esta capacidad del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en compresion de contexto: el modelo puede emplearse para experimentar con tecnicas de condensacion de ventanas largas en entornos de evaluacion tipo Microtensor, aunque su rendimiento real en esta tarea no esta documentado.
- Punto de partida para fine-tuning adicional: al ser un modelo de 3,2 B parametros con licencia Apache 2.0, sirve como base para experimentos de ajuste en tareas de procesamiento de contexto, con un coste computacional moderado.
- Evaluacion comparativa de arquitecturas hibridas MoE: util para investigadores que quieran analizar el comportamiento de variantes de Granite 4.0 h-micro tras un fine-tuning especifico.
- Reproduccion de experimentos: el fichero `training/recipe.json` referenciado en la model card permite, en principio, reproducir o adaptar la receta de entrenamiento en entornos de investigacion.
- Pruebas de integracion en pipelines de Hugging Face: al usar safetensors y licencia permisiva, puede integrarse en flujos de experimentacion con la libreria transformers.
- Docencia y formacion: como ejemplo de fine-tune de un modelo MoE hibrido de tamano medio para demostrar flujos de especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por el tamano (3,2 B parametros), en fp16 requeriria aproximadamente 6,4 GB solo para pesos, y en cuantizacion de 8 bits alrededor de 3,2 GB, sin contar cache de atencion ni overhead.
- GPU recomendadas: no disponible. Por tamano, cabria esperar compatibilidad con GPU consumer de gama alta (RTX 3090, RTX 4090) en cuantizaciones bajas, sin confirmacion del autor.
- Cabe en GPU consumer: probablemente si en cuantizaciones de 8 o 4 bits, segun el tamano de parametros, aunque no esta verificado.
- Opciones de despliegue: no disponible. Al ser safetensors, seria compatible en principio con transformers, vLLM o TGI, sin documentacion del autor al respecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,2 B | no disponible | Apache 2.0 | Hugging Face (8 descargas) |
| ibm-granite/granite-4.0-h-micro (base) | no disponible en esta ficha | no disponible | Apache 2.0 (segun familia Granite) | Hugging Face (oficial IBM) |
| Alternativas de ~3 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia de documentacion: la model card es minima y no detalla dataset, objetivos, metricas ni limitaciones, lo que dificulta evaluar su calidad y adecuacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica publicada, el riesgo no esta cuantificado.
- Sesgos conocidos: no disponible; se heredarian los del modelo base Granite 4.0 h-micro, no documentados aqui.
- Limitaciones de contexto o idioma: no disponible; el sufijo "120k" del nombre no esta confirmado como longitud de contexto efectiva.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero al ser un fine-tune experimental sin validacion, no se recomienda para produccion sin evaluacion previa.
- Madurez: con 8 descargas y 0 likes, es un modelo practicamente sin validacion por parte de la comunidad.
- Dependencia del modelo base: cualquier limitacion o restriccion del modelo base de IBM se hereda en este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt-1/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
