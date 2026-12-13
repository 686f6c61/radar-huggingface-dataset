# ant-intl/Antom-3-in-1-Transformer

## Resumen

Antom 3-in-1 Transformer es un modelo fundacional orientado a la evaluacion de riesgo de pago (payment risk) desarrollado por Ant International. Se presenta como un transformer de aproximadamente 7000 millones de parametros totales, de los cuales unos 1700 millones se activan por cada ruta de tarea, lo que sugiere una arquitectura de tipo mezcla de expertos (MoE) o con enrutamiento condicionado por tarea. El modelo combina codificadores de secuencia, tabulares y de grafo con una fusion condicionada por tarea, pensada para manejar datos heterogeneos propios del dominio de pagos.

La relevancia del modelo radica en su aplicacion practica: segun el informe tecnico, en produccion reduce la tasa de perdida global un 37,88 % frente a XGB-Online con el mismo presupuesto de intervencion del 0,5 %. Es, por tanto, un ejemplo de modelo fundacional aplicado a un dominio vertical regulado, donde la evaluacion de fraude y riesgo exige combinar multiples modalidades de datos.

No obstante, el autor no publica los pesos del modelo ni los detalles de arquitectura, configuracion de entrenamiento o construccion del dataset, argumentando que su divulgacion podria facilitar la evasion de la deteccion de fraude por parte de terceros malintencionados. La informacion publica se limita a un informe tecnico y a la ficha del repositorio, sin pipeline declarado ni resultados de benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificadores de secuencia, tabulares y de grafo y fusion condicionada por tarea (posible MoE con enrutamiento por tarea) |
| Parametros totales | Aproximadamente 7B |
| Parametros activos | Aproximadamente 1,7B por ruta de tarea |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

La arquitectura descrita en el informe combina tres tipos de codificadores: uno para datos de secuencia, otro para datos tabulares y otro para grafos, unidos mediante un mecanismo de fusion condicionado por la tarea. Esta combinacion permite al modelo procesar simultaneamente eventos transaccionales secuenciales, atributos tabulares y relaciones entre entidades representadas como grafo, lo cual encaja con el dominio de riesgo de pago. El reparto de parametros (7B totales, 1,7B activos por ruta) apunta a un diseno con rutas especializadas por tarea, aunque el autor no detalla si se trata de un MoE clasico ni como se realiza el enrutamiento.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas de regularizacion) no se han publicado. El autor indica explicitamente que la arquitectura detallada, las configuraciones de entrenamiento y los procedimientos de construccion del dataset solo se comparten con terceros invitados. Tampoco se publican los pesos del modelo. La unica innovacion tecnica cuantificada es el resultado en produccion: una reduccion del 37,88 % en la tasa de perdida global frente a XGB-Online con un presupuesto de intervencion del 0,5 %.

## Capacidades

- Evaluacion de riesgo de pago y deteccion de fraude en transacciones, combinando datos secuenciales, tabulares y de grafo.
- Fusion condicionada por tarea: el modelo activa rutas especializadas segun el tipo de tarea solicitada.
- Procesamiento de datos heterogeneos en un mismo modelo fundacional, sin necesidad de pipelines separados por modalidad.
- Idiomas soportados: unicamente ingles segun la ficha.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible en la informacion publicada.
- Capacidades multilingues: no disponibles; la ficha declara solo en.

## Casos de uso

- Deteccion de fraude en tiempo real: el modelo puede puntuar transacciones combinando el historial secuencial del usuario, atributos tabulares de la operacion y relaciones en el grafo de entidades, lo que permite integrarlo en sistemas de autorizacion con presupuestos de intervencion acotados.
- Priorizacion de revisiones manuales: con un presupuesto de intervencion del 0,5 %, el modelo ayuda a seleccionar que operaciones revisar manualmente, reduciendo la carga sobre equipos de analisis.
- Evaluacion de riesgo en onboarding de comercios: el uso de codificadores de grafo permite incorporar relaciones entre comercios, cuentas y dispositivos para estimar el riesgo de un nuevo comercio antes de su activacion.
- Monitorizacion de abuso en promociones: el modelo puede detectar patrones de abuso en campanas promocionales combinando datos transaccionales y de red de usuarios.
- Analisis de redes de fraude: la representacion en grafo facilita identificar clusters de cuentas o dispositivos vinculados a actividades fraudulentas.
- Investigacion y reproduccion metodologica: aunque no se publican pesos, el informe tecnico sirve como referencia para disenar modelos fundacionales multimodales en dominios regulados, siempre que se respeten las restricciones de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la reduccion del 37,88 % en la tasa de perdida global frente a XGB-Online con el mismo presupuesto de intervencion del 0,5 % en produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse pesos ni tipos de cuantizacion, no es posible estimar requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el modelo no se distribuye publicamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antom 3-in-1 Transformer | ~7B totales, ~1,7B activos por ruta | no disponible | Reduccion del 37,88 % de perdida frente a XGB-Online en produccion | no disponible | Sin pesos publicos |
| XGB-Online (referencia del autor) | no disponible | no disponible | Baseline superado por Antom en produccion | no disponible | no disponible |
| Alternativas de modelos fundacionales para riesgo de pago | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con otros modelos de la misma categoria mas alla del baseline citado por el autor.

## Limitaciones y advertencias

- No se publican los pesos del modelo, por lo que no es posible reproducir, auditar ni desplegar el modelo de forma independiente.
- La arquitectura detallada, la configuracion de entrenamiento y la construccion del dataset no estan disponibles publicamente; solo se comparten con terceros invitados.
- El modelo solo declara soporte de ingles, lo que limita su uso en entornos multilingues.
- La licencia no esta especificada, por lo que se desconoce si permite uso comercial o derivados.
- Al ser un modelo orientado a riesgo de pago, existe riesgo de sesgos en los datos de entrenamiento que no pueden evaluarse sin acceso al dataset.
- El riesgo de alucinacion no puede evaluarse sin acceso al modelo ni a sus pesos.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar su rendimiento con otros modelos.
- El unico dato de rendimiento procede del propio autor y se refiere a un entorno de produccion no reproducible.

## Enlaces

- [Hugging Face: ant-intl/Antom-3-in-1-Transformer](https://huggingface.co/ant-intl/Antom-3-in-1-Transformer)
- [arXiv: 2611.25403](https://arxiv.org/abs/2611.25403)
- [Informe tecnico (PDF)](./Antom-3-in-1-Transformer-Technical-Report.pdf)
