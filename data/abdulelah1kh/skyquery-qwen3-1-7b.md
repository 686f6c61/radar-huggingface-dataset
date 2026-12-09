# abdulelah1kh/SkyQuery-Qwen3-1.7B

## Resumen

SkyQuery Qwen3-1.7B es un adaptador LoRA (QLoRA) construido sobre el modelo base Qwen/Qwen3-1.7B, desarrollado por el usuario abdulelah1kh como proyecto de curso. Su proposito concreto es la seleccion de herramientas (tool calling) y la generacion de argumentos en arabe sobre datos de deteccion aerea almacenados, es decir, un asistente especializado que decide que funcion invocar y con que parametros a partir de una consulta del usuario. No es un modelo de proposito general, sino un adaptador de tarea acotada.

El adaptador se entrena con el template de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think deshabilitadas), y delega la ejecucion de herramientas y la validacion a nivel de aplicacion fuera del propio adaptador. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo base completo.

Es relevante como ejemplo de especializacion ligera: demuestra como un modelo pequeno de 1.700 millones de parametros puede adaptarse con QLoRA a un dominio vertical (consultas geoespaciales en arabe) con un conjunto de datos muy reducido, en torno a 450 ejemplos de entrenamiento, y un coste de computo minimo (una sola GPU Tesla T4 durante unos 71 minutos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA es un subconjunto adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento uso una longitud maxima de secuencia de 3328 tokens |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4 con doble cuantizacion; el adaptador se distribuye en safetensors (precision del adaptador, no del base) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |
| Version del modelo base | Qwen/Qwen3-1.7B en el commit 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste fino emplea QLoRA con cuantizacion 4-bit NF4 y doble cuantizacion, rango LoRA 16, alpha 32, dropout 0,05, tasa de aprendizaje 0,0002, tres epocas, tamano de lote por dispositivo 1, acumulacion de gradiente 8 y longitud maxima de secuencia de 3328 tokens. Se utiliza perdida solo sobre la completacion (completion-only loss), lo que concentra el aprendizaje en las respuestas del asistente y no en el prompt. El entrenamiento se ejecuto en una Tesla T4 en Colab durante 4284,7 segundos.

Los datos de entrenamiento combinan 268 ejemplos propios del proyecto SkyQuery y 182 ejemplos filtrados del dataset AISA-AR-FunctionCall (licencia Apache-2.0, revision 5bb4d6efaee23ff75eb5c1f5469e37eb056a3371). Se reservaron 32 ejemplos de validacion, tambien propios del proyecto, y un Golden Test mantenido fuera del conjunto. La perdida de entrenamiento descendio de 0,4999 en la primera epoca a 0,0146 en la tercera, y la de validacion de 0,0948 a 0,0175, lo que indica un ajuste rapido y sin senales evidentes de sobreajuste en las metricas reportadas. No se documenta uso de RLHF ni DPO.

## Capacidades

- Seleccion de herramientas (tool calling) en arabe: identifica que funcion del esquema SkyQuery debe invocarse ante una consulta del usuario.
- Generacion de argumentos: produce los parametros de la funcion seleccionada a partir de la consulta.
- Consultas sobre datos de deteccion aerea almacenados, dentro del dominio del proyecto.
- Uso del template de chat de Qwen3 con el modo de razonamiento desactivado (etiquetas think deshabilitadas).
- Generacion de texto en arabe en el contexto de la tarea de tool calling.
- No se documentan capacidades de vision, audio, codigo general, matematicas avanzadas ni razonamiento multi-paso fuera del flujo de seleccion de herramienta.
- La ejecucion de la herramienta y la validacion de esquema y argumentos corren a cargo de la aplicacion, no del adaptador.

## Casos de uso

- Asistente de consulta geoespacial en arabe: el usuario formula una pregunta en lenguaje natural sobre detecciones aereas y el adaptador devuelve la funcion y los argumentos necesarios para recuperar los datos, que la aplicacion ejecuta contra su backend.
- Enrutamiento de intenciones en un chatbot vertical: se usa como capa de clasificacion y extraccion de parametros antes de llamar a servicios internos de consulta de detecciones.
- Prototipado rapido de tool calling en arabe: al ser un adaptador ligero sobre un modelo de 1,7B, permite iterar sobre esquemas de herramientas con coste de inferencia bajo en una GPU de consumo.
- Filtrado y busqueda sobre registros de deteccion: el adaptador traduce una consulta como un rango temporal o una zona geografica en argumentos estructurados para el sistema de almacenamiento.
- Demostracion educativa de QLoRA: sirve como referencia reproducible de ajuste fino con QLoRA sobre un modelo pequeno y un dataset reducido, con hiperparametros y curvas de perdida documentados.
- Evaluacion de pipelines de validacion: al requerir validacion externa de esquema y argumentos, encaja en arquitecturas donde el modelo propone y un validador determinista confirma antes de ejecutar.
- Base para extension del dominio: el adaptador puede servir de punto de partida para anadir nuevos esquemas de herramientas manteniendo el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta perdidas de entrenamiento y validacion:

| Epoca | Perdida de entrenamiento | Perdida de validacion |
|---|---:|---:|
| 1 | 0,499900 | 0,094809 |
| 2 | 0,042800 | 0,031774 |
| 3 | 0,014600 | 0,017485 |

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,1 GB; el modelo base Qwen3-1.7B en 4 bits requiere aproximadamente 1,5-2 GB de VRAM, y en 16 bits en torno a 3,5-4 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base cuantizado; el entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con cuantizacion de 4 bits.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; para inferencia puede cargarse junto al modelo base con Transformers y PEFT, y exportarse a GGUF para llama.cpp u Ollama si se fusiona con el base. vLLM y TGI son opciones viables una vez fusionado el adaptador, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyQuery Qwen3-1.7B | 1,7B (base) + adaptador LoRA | no disponible (entrenado a 3328) | Tool calling en arabe sobre dominio aereo | no disponible | Hugging Face (adaptador) |
| Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Modelo generalista multilingue | no disponible en la informacion | Hugging Face |
| AISA-AR-FunctionCall (dataset) | no aplica | no aplica | Dataset de referencia para function calling en arabe | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta disenado exclusivamente para los esquemas de herramientas y los datos del proyecto SkyQuery; su uso fuera de ese dominio no esta garantizado.
- Las salidas requieren validacion de esquema y de argumentos por parte de la aplicacion antes de ejecutarse; el modelo no valida sus propias llamadas.
- Dataset de entrenamiento muy reducido (268 + 182 ejemplos), lo que limita la cobertura y aumenta el riesgo de sobreajuste a los esquemas vistos.
- Solo soporta arabe; no se documenta comportamiento en otros idiomas.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor.
- Riesgo de alucinacion en la seleccion de herramientas o en los argumentos generados, especialmente ante consultas fuera de distribucion.
- No se han publicado benchmarks ni evaluaciones independientes; las unicas metricas son perdidas de entrenamiento y validacion.
- El modo de razonamiento de Qwen3 esta desactivado, por lo que no se aprovechan las capacidades de pensamiento del modelo base.
- Proyecto de curso con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulelah1kh/SkyQuery-Qwen3-1.7B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset AISA-AR-FunctionCall: https://huggingface.co/datasets/AISA-Framework/AISA-AR-FunctionCall
- Repositorio del proyecto (datos y preprocesamiento): https://github.com/Mason-alharthi/skyquery-arabic-tool-calling/tree/ca895d9d4c17172ba37318b0aeae3fa2dba75b96
