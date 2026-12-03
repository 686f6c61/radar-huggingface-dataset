# DannielYu/Inkling-2-Mini-Unbund-RCO

## Resumen

Inkling-2-Mini-Unbund-RCO es una publicacion de cuantizacion GGUF del modelo base Inkling-2-Mini-Unbound-v3.1, desarrollado por nokeepai. El autor de este repositorio, DannielYu, distribuye dos artefactos: una matriz de importancia (imatrix) generada localmente en BF16 y un fichero GGUF cuantizado en IQ3_S que emplea la tabla de asignacion de tensores RCO (Rate-Controlled Optimization) del ISTA-DASLab. No se trata de un modelo entrenado desde cero, sino de un derivado de inferencia optimizado para ejecucion en runtimes compatibles con GGUF.

El modelo subyacente cuenta con 26.070.385.152 parametros (aproximadamente 26.000 millones) en precision safetensors, lo que lo situa en la categoria de modelos de talla media-grande. La distribucion GGUF ocupa 11,5 GB en el repositorio, coherente con una cuantizacion de 3 bits por peso mas los metadatos de la imatrix. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

La relevancia de esta ficha radica en que documenta un flujo de cuantizacion reproducible: la imatrix permite regenerar el GGUF con la misma calibracion, y la tabla RCO cubre 704 tensores, con nueve slots de expertos no observados durante la calibracion que recibieron importancia neutra por defecto. La informacion publica es escasa en cuanto a arquitectura, datos de entrenamiento y capacidades del modelo base, por lo que numerosos campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base presenta slots de expertos, lo que sugiere arquitectura MoE) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (unico fichero GGUF publicado); imatrix en BF16 para recalibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (IQ3_S); imatrix en GGUF BF16 |
| Tamano del repositorio | 11,5 GB |
| Tensores cubiertos por la tabla RCO | 704 |
| Slots de expertos sin calibrar | 9 (importancia neutra por defecto) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura del modelo base Inkling-2-Mini-Unbound-v3.1 en la documentacion proporcionada. La referencia a "expert slots" en las notas de cuantizacion sugiere una arquitectura de mezcla de expertos (MoE), aunque no se confirma el numero de expertos, el numero de parametros activos por token ni el mecanismo de enrutamiento. Tampoco se documentan la longitud de contexto nativa, la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

El proceso de cuantizacion documentado si es trazable: se parte de `Inkling-2-Mini-Unbound-v3.1-BF16.gguf`, se genera una imatrix local a partir de datos de calibracion y se aplica el cuantizador IQ3_S con la tabla de asignacion RCO especifica para Inkling-2-Mini, publicada por ISTA-DASLab. La tabla cubre 704 tensores; nueve slots de expertos no aparecieron en las ejecuciones de calibracion y recibieron la importancia neutra por defecto del cuantizador, lo que puede introducir un sesgo de cuantizacion en esos expertos concretos. La imatrix se distribuye unicamente como documentacion del proceso y no debe cargarse como pesos del modelo.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto para dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Matematicas: no confirmado en la informacion disponible.
- Vision: no confirmado; no se mencionan modulos multimodales.
- Tool calling / function calling: no confirmado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo thinking o razonamiento extendido: no confirmado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia tipo Hugging Face Endpoints o equivalentes.

## Casos de uso

- Despliegue en hardware de consumo: el fichero IQ3_S de 11,5 GB permite ejecutar un modelo de 26.000 millones de parametros en GPUs con 12-16 GB de VRAM mediante llama.cpp, algo inviable con el checkpoint BF16 original (que requeriria del orden de 52 GB).
- Prototipado de asistentes conversacionales: el tag `conversational` y la plantilla de chat del modelo base permiten montar un chatbot local para pruebas de concepto sin coste de API.
- Reproduccion de pipelines de cuantizacion: la imatrix publicada permite a investigadores regenerar el GGUF IQ3_S y estudiar el impacto de la calibracion en la calidad final, comparando con la tabla RCO de ISTA-DASLab.
- Investigacion sobre asignacion de tensores: la tabla RCO de 704 tensores y la documentacion de los nueve slots sin calibrar sirven como caso de estudio para analizar como la calibracion incompleta afecta a modelos MoE.
- Inferencia en entornos con restricciones de memoria: el formato GGUF con cuantizacion de 3 bits encaja en servidores con VRAM limitada o en CPU con RAM moderada, usando llama.cpp con offloading parcial.
- Evaluacion comparativa de cuantizaciones: al existir una referencia RCO de ISTA-DASLab, se puede contrastar la calidad del IQ3_S de DannielYu frente a otras asignaciones sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,5-13 GB con el fichero IQ3_S, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100 40 GB, H100 80 GB para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) usando llama.cpp con cuantizacion IQ3_S.
- Opciones de despliegue: llama.cpp es el runtime explicitamente recomendado por el autor; tambien son viables otros runtimes compatibles con GGUF. No se menciona soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: no disponibles; dependen del hardware, la longitud de contexto y el grado de offloading a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbund-RCO (este) | 26,07 mil M | no disponible | Apache 2.0 | GGUF IQ3_S | Cuantizacion con imatrix local y tabla RCO |
| Inkling-2-Mini-Unbound (base) | 26,07 mil M | no disponible | no disponible en esta ficha | BF16 (referenciado) | Modelo fuente de nokeepai |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 mil M | no disponible | no disponible en esta ficha | GGUF (RCO) | Referencia de asignacion de tensores RCO del mismo modelo base |

No se dispone de informacion suficiente para comparar con modelos de otras familias (por ejemplo, alternativas de 24-32 mil millones de parametros de otros desarrolladores) en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- La cuantizacion IQ3_S introduce perdida de precision frente al BF16 original; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- Nueve slots de expertos no fueron observados durante la calibracion y recibieron importancia neutra, lo que puede degradar de forma desigual el comportamiento de esos expertos.
- La imatrix distribuida no es un checkpoint: cargarla como pesos del modelo producira errores.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido y debe validarse antes de desplegar en produccion.
- No hay informacion publica sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Apache 2.0 del repositorio de cuantizacion no garantiza por si sola que el modelo base tenga la misma licencia; conviene verificar la licencia de `nokeepai/Inkling-2-Mini-Unbound` antes de uso comercial.
- El pipeline no esta declarado en Hugging Face, lo que limita la integracion automatica con herramientas que dependen de ese metadato.
- El repositorio tiene un volumen de descargas bajo (320) y un solo like, senal de validacion comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DannielYu/Inkling-2-Mini-Unbund-RCO
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Referencia de asignacion RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
