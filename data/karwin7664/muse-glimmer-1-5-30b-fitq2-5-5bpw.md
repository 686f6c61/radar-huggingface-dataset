# karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ2-5.5bpw es una cuantizacion de 5,50 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario karwin7664 en el ecosistema CUDAXceed. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) orientado a generacion conversacional a partir de imagenes y texto. La cuantizacion emplea el formato FITQ 2.0 (trellis quantization) generado con la herramienta Morrowmake/fitq v2.0.1, y se distribuye en safetensors con la libreria trellis.

Se trata de un checkpoint cuantizado a 5,50 bpw pensado para GPUs de 24 GB o superiores: segun la model card ocupa 19,67 GiB de pesos en GPU incluyendo 1,35 GiB correspondientes a la parte de vision, y 18,32 GiB en modo solo texto. La cuantizacion se presenta como "near-lossless" y se evaluo contra el modelo BF16 original, conservando 13 tensores de atencion de alta sensibilidad en formato plain8 y 562 tensores en fq6.

La relevancia es de tipo practico: permite ejecutar un modelo de 30.000 millones de parametros en GPUs de gama alta consumer (24 GB) o de centro de datos de gama media mediante un esquema de cuantizacion alternativo a GGUF/AWQ, apoyado en los motores CUDAXceed y sus forks por arquitectura (Volta, Turing, Ampere, Ada, Blackwell), cuyo soporte nativo de inferencia FITQ 2.0 esta planificado para la version v1.1 del software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla si es transformer denso o MoE; el modelo base es multimodal vision-lenguaje) |
| Parametros totales | 6.556.744.592 segun metadatos del Hub (el nombre indica 30B; probablemente se refiere a parametros activos o al nombre del modelo base; dato no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (trellis quantization) a 5,50 bpw; tensiones mixtas: 13 tensores de atencion en plain8 y 562 en fq6; vision en fq6 |
| Idiomas soportados | no disponible (la model card esta en ingles, coreano, chino y japones, pero no lista los idiomas soportados por el modelo) |
| Licencia | Apache-2.0 (heredada del modelo base meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors (libreria trellis); tamano del repo 21,1 GB |

## Arquitectura y entrenamiento

La ficha disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, mecanismo de atencion, componentes de vision o datos de entrenamiento). La informacion se limita a la nature del checkpoint cuantizado: una cuantizacion FITQ 2.0 con redondeo trellis bilateral (2-sided `H_out`), que asigna mayor precision a las capas de atencion mas sensibles (plain8 y fq6) y comprime el resto a una media de 5,50 bpw.

La cuantizacion fue generada con Morrowmake/fitq v2.0.1 y evaluada directamente contra el original en BF16 con el comando `fitq eval`. Segun la model card, el resultado se considera "near-lossless" en el nivel de 5,50 bpw, con un peso total en GPU de 19,67 GiB incluyendo 1,35 GiB de la parte de vision. No se informan datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas del modelo base.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text) y modo conversacional.
- Razonamiento multimodal segun el pipeline declarado; el detalle de capacidades concretas de vision no se especifica en la informacion disponible.
- Soporte de cuantizacion de pesos con el formato FITQ 2.0 orientado a motores CUDAXceed.
- Compatibilidad prevista con los forks de arquitectura CUDAXceed para GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_120a/121a), una vez llegue el soporte nativo FITQ 2.0 en v1.1.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Modo agente o razonamiento multi-paso: no disponible.
- Otras capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistencia multimodal en escritorio: ejecutar el modelo en una GPU de 24 GB (RTX 4090, RTX 3090 o RTX PRO 6000) para responder preguntas sobre imagenes capturadas en aplicaciones locales, aprovechando los 19,67 GiB de pesos en GPU.
- Servicio de chat image-text-to-text en servidor de gama media: desplegar la variante solo texto (18,32 GiB) en GPUs como A100 40 GB o L40S para atender consultas de texto con el modelo de 30B cuantizado, reservando la parte de vision si se necesita.
- Analisis documental con imagenes: clasificar o resumir capturas y fotografias en un flujo interno, evaluando antes la calidad frente al modelo BF16 con `fitq eval`.
- Portabilidad entre generaciones de GPU: usar los forks CUDAXceed (Volta, Turing, Ampere, Ada, Blackwell) para ejecutar el mismo checkpoint en parques heterogeneos de NVIDIA, desde V100 hasta RTX 50.
- Integracion en pipelines de investigacion de cuantizacion: emplear el checkpoint como referencia para estudiar el impacto de FITQ 2.0 a 5,50 bpw frente a BF16 en tareas de vision-lenguaje.
- Prototipado local de aplicaciones conversacionales con imagenes en equipos de desarrollador con una unica GPU consumer de 24 GB, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint se evaluo frente al modelo BF16 original con `fitq eval`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni otros indicadores, ni compara con modelos similares.

## Requisitos de hardware

- VRAM estimada: 19,67 GiB de pesos en GPU con la parte de vision incluida; 18,32 GiB en modo solo texto (segun la model card). Debe sumarse el espacio para cache KV y activaciones, no cuantificado en la informacion disponible.
- GPUs objetivo: el nivel de 5,50 bpw esta pensado para GPUs de 24 GB o mas. RAM total del repositorio: 21,1 GB.
- Comportamiento en consumer GPU: cabe teoricamente en RTX 4090, RTX 3090, RTX 4090 Ti-class o RTX PRO 6000 con 24 GB o mas, siempre que el motor de inferencia deje margen para la cache KV.
- GPUs de centro de datos compatibles: A100, H100 o L40S, aunque el checkpoint esta pensado para el rango de 24 GB. Los forks de CUDAXceed cubren sm_70 a sm_121a, es decir, desde V100 hasta Blackwell.
- Opciones de despliegue: actualmente se indica que el soporte nativo FITQ 2.0 en CUDAXceed y sus forks esta previsto para la version v1.1; el estado actual es "targeting v1.1". No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos sobre modelos comparables en la informacion proporcionada; no hay cifras de rendimiento del modelo base ni del cuantizado que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ2-5.5bpw | 6.556.744.592 (metadatos) / nombre 30B | no disponible | FITQ 2.0, 5,50 bpw | Apache-2.0 | Hugging Face (repo de karwin7664) |
| Muse-Glimmer-1.5-30B (base) | no disponible | no disponible | BF16 | Apache-2.0 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia publica de validacion independiente del checkpoint.
- El soporte de inferencia nativa FITQ 2.0 no esta disponible aun en CUDAXceed; esta planificado para la version v1.1, lo que puede impedir usarlo en produccion con los motores actuales.
- La model card no documenta la longitud de contexto, los idiomas soportados ni las capacidades exactas del modelo base, por lo que no se pueden verificar requisitos de contexto largo o multilingue.
- Como toda cuantizacion de 5,50 bpw, puede introducir degradaciones frente al BF16 aunque el autor la describa como "near-lossless"; la cuantizacion mixta (plain8 y fq6) supone un consumo de memoria superior al nominal de 5,50 bpw en las capas sensibles.
- No se informa de sesgos conocidos, riesgo de alucinacion ni restricciones de uso comercial. La licencia Apache-2.0 del modelo base se conserva literalmente en el repositorio, pero no se documentan clausulas adicionales del cuantizador FITQ (formato CC BY 4.0; codigo Apache-2.0).
- La discrepancia entre el nombre del modelo (30B) y el numero de parametros de los metadatos del Hub (6.556.744.592) no se explica en la informacion disponible y conviene verificarla antes de planificar infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ2-5.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (URL parcial en la model card, dominio incompleto en el texto extraido)
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) de CUDAXceed: https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- Conversor y verificador FITQ 2.0 (Morrowmake/fitq): https://github.com/Morrowmake/fitq
- Forks por arquitectura: https://github.com/wjsghk7664/VoltaXceed-Dense, https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
