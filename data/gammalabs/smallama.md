# GammaLabs/Smallama

## Resumen
Smallama es un modelo de lenguaje de pesos abiertos desarrollado por Gamma Labs, disenado para inferencia en dispositivos moviles y hardware de borde (*edge*). Su rasgo principal es un tamano inferior a 1000 millones de parametros (sub-1B), pensado para ocupar un espacio reducido en memoria RAM y consumo energetico en telefonos, tabletas y plataformas embebidas.

El modelo se presenta como una alternativa de ejecucion 100 % local, sin necesidad de conexion a internet ni de API en la nube, lo que permite privacidad total de los datos y elimina la latencia de red. Se distribuye bajo licencia Apache 2.0, permisiva para uso comercial.

En el momento de redactar esta ficha, el modelo figura en estado "In Training": la model card confirma el nombre, la organizacion y la licencia, pero deja sin especificar datos clave como la arquitectura concreta, la longitud de contexto, los idiomas soportados o los resultados de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | Sub-1B (inferior a 1000 millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (TBD en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura del modelo ni los datos de entrenamiento: no indica si se trata de un transformer denso, un MoE, un modelo hibrido o una arquitectura SSM, ni especifica el numero exacto de tokens de entrenamiento, la composicion del dataset o si se empleo RLHF o DPO.

La unica informacion tecnica disponible es que el modelo es de tamano sub-1B y que esta optimizado para inferencia en moviles y dispositivos de borde, lo que sugiere un diseno enfocado en reducir el impacto en memoria y bateria, sin detalles publicados sobre las tecnicas concretas aplicadas.

## Capacidades
- Generacion de texto en dispositivo local (premisa del modelo, aunque no hay detalle de tareas evaluadas).
- Inferencia offline sin dependencia de la nube.
- Ejecucion en smartphones, tabletas y hardware embebido segun la model card.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modos de "thinking" (etiquetas think).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- **Autocompletado y correccion de texto en moviles:** el tamano sub-1B permite integrar el modelo en aplicaciones de teclado o edicion de texto sin salir del dispositivo, evitando enviar contenido del usuario a servidores externos y reduciendo la latencia a inferencia local.
- **Asistentes personales offline:** un asistente de voz o chat que funcione sin conexion, util en escenarios sin cobertura o en entornos con requisitos estrictos de privacidad (salud, legal), gracias a que el modelo no requiere API en la nube.
- **Procesamiento de documentos en el borde:** resumen o extraccion de texto en tabletas y dispositivos industriales que no pueden enviar datos a la nube por politica de seguridad, ejecutando Smallama localmente con pesos Apache 2.0.
- **Integracion en hardware embebido:** prototipos de IoT o dispositivos con RAM limitada donde un modelo sub-1B encaja en el presupuesto de memoria disponible, siempre que el despliegue se haga con una cuantizacion adecuada (no publicada).
- **Aplicaciones educativas sin red:** herramientas de aprendizaje de idiomas o tutoria basica en dispositivos sin conectividad, aprovechando la ejecucion local y la licencia permisiva para distribuir el modelo.
- **Investigacion en modelos pequenos:** punto de partida para experimentar con tecnicas de compresion, cuantizacion y despliegue en moviles bajo licencia Apache 2.0, permitiendo redistribuir y modificar los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- **VRAM/RAM estimada:** no disponible de forma especifica; por el rango sub-1B, la inferencia en memoria puede situarse en el orden de unos pocos gigabytes dependiendo de la cuantizacion, pero la model card no publica cifras.
- **GPU recomendadas:** no disponible; el objetivo declarado son moviles y dispositivos de borde, no GPUs de centro de datos.
- **GPU de consumo:** previsiblemente compatible con GPUs de consumo y con CPU/SoC moviles, aunque no se confirman requisitos concretos.
- **Opciones de despliegue:** no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smallama (GammaLabs) | Sub-1B | no disponible | Apache 2.0 | En entrenamiento (Hugging Face) |
| Modelos sub-1B comparables | No especificados en la informacion proporcionada | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias
- El modelo esta en estado **"In Training"**: los pesos y el comportamiento pueden cambiar y no hay garantias de calidad en produccion.
- No se publican la arquitectura, el contexto efectivo ni los idiomas soportados, lo que impide evaluar su idoneidad tecnica con rigor.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en tareas de lenguaje.
- Riesgo de alucinacion no evaluado; al ser un modelo sub-1B, la capacidad de razonamiento y de seguir instrucciones complejas es previsiblemente limitada, aunque no hay datos que lo confirmen.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero cualquier uso en produccion debe esperar a que se publique una version estable y documentada.
- No se especifican restricciones de seguridad, sesgos conocidos ni politicas de uso aceptable mas alla de la propia licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/GammaLabs/Smallama
