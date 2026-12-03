# ermiaazarkhalili/LFM2.5-1.2B-Function-Calling-xLAM-GGUF

## Resumen

LFM2.5-1.2B-Function-Calling-xLAM-GGUF es una coleccion de cuantizaciones GGUF de un ajuste fino mediante LoRA sobre el modelo LiquidAI/LFM2.5-1.2B-Instruct, desarrollado por el usuario ermiaazarkhalili. El objetivo del ajuste es especializar un modelo pequeno de 1.170 millones de parametros en la tarea de function calling (llamada a funciones o herramientas), entrenandolo de forma supervisada sobre el dataset Salesforce/xlam-function-calling-60k. El resultado es un modelo compacto pensado para ejecutarse en local con llama.cpp u Ollama, con tamanos que van desde 483 MB en cuantizacion q2_k hasta 1,25 GB en q8_0.

El modelo parte de la familia LFM2.5 de LiquidAI, una arquitectura disenada para eficiencia en dispositivos de borde, y hereda su licencia "other". Al tratarse de un ajuste fino de una sola tarea con LoRA fusionado en los pesos base, el modelo no puede separarse del ajuste original: es un artefacto final, no un adaptador reutilizable. Su relevancia practica radica en ofrecer capacidades de function calling en un paquete de menos de 1 GB, desplegable en hardware modesto, aunque sin evaluacion de benchmarks publicada por el autor.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face y en la model card del autor; los datos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2.5-1.2B-Instruct); detalles internos no disponibles |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q2_k, q3_k_m, q4_k_m, q5_k_m, q6_k, q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | GGUF (pesos completos en safetensors en el repo del adaptador) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante LoRA sobre LiquidAI/LFM2.5-1.2B-Instruct, aplicado con las librerias PEFT y TRL de Hugging Face. El entrenamiento se realizo sobre el dataset Salesforce/xlam-function-calling-60k, orientado a la generacion de llamadas a funciones estructuradas. Los adaptadores LoRA se fusionaron en los pesos base, de modo que el checkpoint resultante es un modelo unico e inseparable del ajuste. El entrenamiento se ejecuto de forma no interactiva con papermill sobre una particion SLURM con GPU H100, segun indica la model card.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de su nombre, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (tipo de atencion, innovaciones como atencion lineal o decodificacion especulativa) mas alla de su identificacion como LFM2.5-1.2B-Instruct. Las cuantizaciones GGUF se generaron a partir del repositorio de pesos completos ermiaazarkhalili/LFM2.5-1.2B-Function-Calling-xLAM.

## Capacidades

- Generacion de texto y seguimiento de instrucciones, heredados del modelo base LFM2.5-1.2B-Instruct.
- Function calling: especializacion principal del ajuste, entrenado sobre el dataset xLAM de llamadas a funciones.
- Generacion de llamadas estructuradas a herramientas a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso orientado a la seleccion y composicion de funciones, en la medida en que lo permita el dataset de entrenamiento.
- Capacidades multilingues: no disponibles (no documentadas).
- Capacidades de vision o audio: no disponibles (no documentadas).
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion local: el modelo puede desplegarse con Ollama o llama.cpp en equipos sin GPU dedicada y utilizarse como capa de seleccion de herramientas en un agente, traduciendo peticiones en lenguaje natural a llamadas JSON sobre APIs internas.
- Asistentes de linea de comandos: integrado en un CLI o bot de terminal, el modelo puede mapear instrucciones del usuario a comandos del sistema o a funciones de un SDK, con la ventaja de un peso de 483-731 MB en cuantizaciones bajas.
- Enrutamiento de peticiones en pipelines: como clasificador y generador de llamadas a funciones en un sistema mayor, el modelo decide que servicio invocar (busqueda, calculo, base de datos) antes de delegar en un modelo mayor.
- Prototipado rapido de integraciones de function calling: al ser un GGUF pequeno, permite validar esquemas de herramientas y prompts en local antes de escalar a modelos mayores en produccion.
- Despliegue en dispositivos de borde: con cuantizaciones q2_k o q3_k_m de 483-600 MB, puede ejecutarse en Raspberry Pi, portatiles modestos o contenedores con poca memoria, ofreciendo function calling basico sin conexion.
- Educacion y experimentacion: sirve como ejemplo reproducible de un pipeline SFT con LoRA + TRL + PEFT sobre un dataset de function calling, util para investigadores que quieran replicar el flujo en H100 o hardware equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ninguna evaluacion de benchmarks sobre este checkpoint y que los unicos numeros reportados son observaciones de perdida de entrenamiento (training loss), que no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en q2_k, 0,6 GB en q3_k_m, 0,75 GB en q4_k_m, 0,85 GB en q5_k_m, 1 GB en q6_k y 1,3 GB en q8_0, mas el overhead del contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente en cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos de servidor, A100 o H100 no son necesarias para inferencia, aunque se usaron para el entrenamiento.
- Cabe en GPU consumer: si, en todas las cuantizaciones disponibles, incluidas GPUs de gama baja y ejecucion en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama mediante Modelfile, y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Function-Calling-xLAM-GGUF | 1.170 M | no disponible | Function calling (SFT sobre xLAM) | other | GGUF en HF |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1.170 M | no disponible | Instrucciones generales | other | Pesos completos en HF |
| ermiaazarkhalili/LFM2.5-1.2B-Function-Calling-xLAM | 1.170 M | no disponible | Function calling (pesos completos) | other | Safetensors en HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria. La comparativa se limita a parametros, licencia y disponibilidad segun la informacion proporcionada.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluacion de benchmarks sobre este checkpoint; el rendimiento real en function calling es desconocido.
- Hereda los sesgos, el corte de conocimiento y los modos de fallo del modelo base LFM2.5-1.2B-Instruct.
- El ajuste se realizo sobre un unico dataset de instrucciones (xLAM); el comportamiento fuera de esa distribucion no esta probado.
- Los adaptadores LoRA se fusionaron en los pesos base, por lo que no pueden separarse del ajuste.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos de LiquidAI/LFM2.5-1.2B-Instruct antes de cualquier uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no disponible; no se garantiza el manejo de conversaciones o documentos largos.
- Riesgo de alucinacion en la generacion de llamadas a funciones inexistentes o con argumentos incorrectos; conviene validar el esquema de las llamadas en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ermiaazarkhalili/LFM2.5-1.2B-Function-Calling-xLAM-GGUF
- Repositorio de pesos completos: https://huggingface.co/ermiaazarkhalili/LFM2.5-1.2B-Function-Calling-xLAM
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
