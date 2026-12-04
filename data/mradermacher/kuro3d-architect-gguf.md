# mradermacher/Kuro3D-Architect-GGUF

## Resumen

Kuro3D-Architect es un modelo de lenguaje especializado en la generacion y asistencia de diseno CAD 3D, desarrollado por engenho-ai como parte de su linea "Kuro". Este repositorio concreto es una recopilacion de cuantizaciones GGUF estáticas producidas por mradermacher a partir del modelo original `engenho-ai/Kuro3D-Architect`, pensadas para su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo base es un transformer denso de 3.085.938.688 parametros (aproximadamente 3B), derivado de la familia Qwen2.5-Coder-3B-Instruct segun la licencia referenciada en la model card. Su proposito es asistir en tareas de modelado 3D, generacion de scripts OpenSCAD y automatizacion en Blender, lo que lo situa en la interseccion entre los modelos de codigo y las herramientas de diseno asistido.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo especializado en CAD 3D en hardware de consumo: las cuantizaciones van desde 1,4 GB (Q2_K) hasta 6,3 GB (f16), lo que permite desplegarlo en GPUs de gama media o incluso en CPU. El repositorio acumula 808 descargas y esta etiquetado como compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 3B parametros, construido sobre la arquitectura de Qwen2.5-Coder-3B-Instruct, segun indica el enlace de licencia de la model card. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card del repositorio GGUF no incluye esos datos.

La contribucion de este repositorio es exclusivamente de cuantizacion: mradermacher ha generado cuantizaciones estáticas (quantize_version 2) a partir de los pesos en formato Hugging Face (convert_type: hf), con el tensor de salida cuantizado. Se ofrece tambien una variante con cuantizaciones ponderadas/imatrix en el repositorio `mradermacher/Kuro3D-Architect-i1-GGUF`, que suele ofrecer mejor relacion calidad/tamano que las cuantizaciones estáticas equivalentes. No se documentan innovaciones arquitectonicas propias del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en portugues e ingles, orientada a tareas de asistencia tecnica.
- Generacion de codigo y scripts para OpenSCAD, segun las etiquetas del repositorio (`openscad`).
- Asistencia en flujos de trabajo de Blender, segun la etiqueta `blender`.
- Razonamiento sobre geometria y modelado 3D (etiqueta `cad-3d`).
- Formato conversacional (etiqueta `conversational`), apto para dialogos multi-turno.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de scripts OpenSCAD: el modelo puede producir codigo parametrico para piezas mecanicas, ensamblajes o prototipos, aprovechando su especializacion en la etiqueta `openscad`; el desarrollador revisa y renderiza el resultado en OpenSCAD.
- Automatizacion de modelado en Blender: asistencia para escribir scripts en Python que creen, modifiquen o animen objetos dentro de Blender, reduciendo el trabajo manual en pipelines de produccion 3D.
- Asistente de diseno CAD en escritorio: integrado en una herramienta local (por ejemplo, un plugin de VS Code o una CLI), el modelo sugiere geometrias y parametros mientras el disenador itera, con la ventaja de ejecutarse en una GPU de consumo gracias a las cuantizaciones de 1,4-2,0 GB.
- Documentacion tecnica de proyectos 3D: generar descripciones de piezas, fichas de ensamblaje y comentarios de codigo en portugues o ingles para equipos de ingenieria.
- Prototipado rapido en entornos sin conexion: al ser GGUF y ejecutable con llama.cpp u Ollama, permite trabajar en estaciones aisladas o sin acceso a APIs en la nube, algo habitual en entornos industriales.
- Educacion y formacion en CAD: un tutor conversacional que explica conceptos de modelado parametrico y propone ejercicios de OpenSCAD, ejecutable en portatiles con GPU modesta.
- Preprocesado en pipelines de impresion 3D: generar o adaptar scripts de reparacion y generacion de mallas antes de enviarlas a un slicer, con latencia baja en cuantizaciones Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con Q2_K a Q4_K_M; unos 3,5-4 GB con Q8_0; en torno a 6,5-7 GB con f16 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ambito profesional, A100 o H100 no son necesarias para este tamano, pero funcionan sin problema.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 4 GB o mas puede ejecutar las cuantizaciones Q4; con 2-3 GB se puede usar Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para el modelo original en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en un modelo de 3B con cuantizacion Q4 se espera un throughput alto en GPU de consumo, pero no se aportan cifras verificables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Kuro3D-Architect (este) | ~3,09B | no disponible | CAD 3D, OpenSCAD, Blender | qwen-research | GGUF, safetensors (base) |
| Qwen2.5-Coder-3B-Instruct | ~3B | 32K (segun documentacion publica de Qwen) | Codigo general | Apache 2.0 (variante estandar) | safetensors, GGUF |
| Llama 3.2 3B Instruct | ~3,2B | 128K | Proposito general | Llama 3.2 Community | safetensors, GGUF |
| Phi-3.5-mini-instruct | ~3,8B | 128K | Proposito general, razonamiento | MIT | safetensors, GGUF |

La comparativa es orientativa: no se dispone de benchmarks del modelo Kuro3D-Architect que permitan contrastar su rendimiento real frente a estas alternativas. La licencia qwen-research es mas restrictiva que Apache 2.0 o MIT, lo que condiciona su uso comercial.

## Limitaciones y advertencias

- Licencia qwen-research: no es una licencia de codigo abierto permisiva; conviene revisar los terminos antes de un uso comercial o de redistribucion.
- Idiomas limitados a portugues e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion en la generacion de codigo OpenSCAD o scripts de Blender: el codigo producido puede no compilar o generar geometrias invalidas, por lo que requiere validacion humana.
- Longitud de contexto no documentada en la informacion disponible; no se debe asumir una ventana amplia para conversaciones o archivos largos.
- Modelo base de ~3B parametros: capacidad de razonamiento limitada en comparacion con modelos de 7B o superiores, especialmente en tareas complejas de ingenieria.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia del codigo generado; se recomienda Q4_K_M o superior para produccion.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-Coder hereda los sesgos de su dataset de entrenamiento original.
- El repositorio es una cuantizacion de terceros (mradermacher), no el modelo oficial; para reportar problemas de calidad conviene contrastar con el modelo base `engenho-ai/Kuro3D-Architect`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Kuro3D-Architect-GGUF
- Repositorio con cuantizaciones imatrix: https://huggingface.co/mradermacher/Kuro3D-Architect-i1-GGUF
- Modelo base: https://huggingface.co/engenho-ai/Kuro3D-Architect
- Licencia referenciada: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Pagina de descargas del autor: https://hf.tst.eu/model#Kuro3D-Architect-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
