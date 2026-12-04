# mradermacher/DesignWorld-35B-RL-i1-GGUF

## Resumen

DesignWorld-35B-RL-i1-GGUF es una cuantizacion en formato GGUF del modelo FineEnvs/DesignWorld-35B-RL, un modelo de 34.660.610.688 parametros (aproximadamente 35B) especializado en computer-use y agentes de interfaz grafica (GUI) orientado a tareas de diseno grafico. Lo publica mradermacher, autor conocido en el ecosistema por sus cuantizaciones con imatrix, y esta pensado para ejecutar el modelo en entornos locales y de bajos recursos mediante llama.cpp y derivados.

El modelo base se entrena mediante aprendizaje por refuerzo, segun indican las etiquetas de la model card (GRPO, TRL, openenv) y el dataset perpetual-research/designworld-sft. Su proposito es resolver la interaccion con aplicaciones de diseno a traves de una interfaz grafica: interpretar pantallas, decidir acciones y ejecutar operaciones propias de herramientas de diseno. Es relevante porque combina un modelo de vision-lenguaje con un bucle de agente GUI, un nicho donde escasean los modelos abiertos de este tamano.

Esta ficha cubre la variante i1-GGUF, que ofrece cuantizaciones desde IQ1_S (7,6 GB) hasta Q6_K (28,6 GB), con un fichero imatrix para generar cuantizaciones propias. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (vision model, segun la model card); detalles internos no disponibles |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien disponibles cuantizaciones estaticas en repositorio aparte) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarlo como modelo de vision (vision model) y de su naturaleza conversacional. El modelo base FineEnvs/DesignWorld-35B-RL se entrena con aprendizaje por refuerzo: las etiquetas grpo, trl y openenv apuntan a Group Relative Policy Optimization sobre la libreria TRL, en un entorno OpenEnv de interaccion con GUI. El dataset de partida es perpetual-research/designworld-sft, un conjunto de datos de ajuste supervisado orientado a tareas de diseno.

La innovacion principal es el bucle de agente GUI: el modelo observa capturas de pantalla, razona sobre el estado de la aplicacion y emite acciones concretas. La cuantizacion de mradermacher emplea un fichero imatrix para preservar la calidad en cuantizaciones agresivas (IQ2, IQ3) y ofrece versiones estaticas en un repositorio separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de DPO o RLHF adicional.

## Capacidades

- Comprension de imagenes y capturas de pantalla para interpretar el estado de una interfaz grafica.
- Generacion de acciones de agente GUI (computer-use) sobre aplicaciones de diseno.
- Razonamiento multi-paso para completar tareas de varios pasos en un entorno visual.
- Capacidades conversacionales multi-turno, segun la etiqueta conversational.
- Especializacion en tareas de diseno grafico (graphic-design) y flujos de trabajo con herramientas de edicion.
- Ajuste mediante aprendizaje por refuerzo (GRPO) para mejorar la ejecucion de tareas en entorno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de codigo, matematicas o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas repetitivas en herramientas de diseno: el modelo puede observar la pantalla de un editor grafico y ejecutar acciones como aplicar capas, ajustar propiedades o exportar archivos, reduciendo el trabajo manual en produccion de contenido.
- Agente GUI para pruebas de regresion de aplicaciones de diseno: se usa para recorrer flujos de interfaz de forma autonoma y detectar fallos de usabilidad o de renderizado en entornos de CI.
- Asistente de diseno guiado por capturas: el usuario muestra una imagen de referencia y el modelo propone y ejecuta los pasos para replicar el estilo en la aplicacion abierta.
- Generacion de macros y automatizaciones de escritorio: integrado en un orquestador de agentes, traduce instrucciones en lenguaje natural a secuencias de acciones sobre la GUI.
- Prototipado rapido de interfaces: el modelo puede operar sobre herramientas de maquetacion para crear variantes de una pantalla a partir de una descripcion.
- Despliegue local con cuantizacion IQ4_XS o Q4_K_M en estaciones de trabajo con GPU consumer, para equipos que necesitan un agente de diseno sin enviar capturas a servicios en la nube.
- Investigacion en agentes GUI: sirve como base para experimentos de RL en entornos OpenEnv, ya que el modelo base esta entrenado con GRPO y TRL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead del contexto. IQ1_S ocupa 7,6 GB; IQ2_M 11,8 GB; IQ3_M 15,5 GB; IQ4_XS 18,8 GB; Q4_K_M 21,3 GB; Q5_K_M 24,8 GB; Q6_K 28,6 GB.
- GPU recomendadas: para cuantizaciones IQ3/IQ4, GPU de 24 GB como RTX 3090 o RTX 4090; para Q5/Q6, A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: si, en IQ1 a IQ4 con GPUs de 12-24 GB, con perdida de calidad en las cuantizaciones mas agresivas. Q4_K_M (21,3 GB) es la opcion recomendada para RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama y otros frontends compatibles con GGUF; vLLM y TGI requieren los pesos originales en safetensors del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| DesignWorld-35B-RL-i1-GGUF | ~34,7B | no disponible | Agente GUI de diseno | Apache 2.0 | GGUF |
| Modelos generalistas de ~32B (p. ej. familia Qwen) | ~32B | no disponible | Proposito general | variable | safetensors, GGUF |
| Agentes GUI abiertos de menor tamano | no disponible | no disponible | Computer-use | variable | variable |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas. La comparativa anterior es orientativa por categoria y tamano.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Modelo especializado en computer-use y diseno grafico: su rendimiento en tareas generales de texto, codigo o matematicas no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la secuencia de acciones; requiere validacion y limites de seguridad en produccion.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las marca como "for the desperate" o "lower quality".
- No se han publicado benchmarks ni evaluaciones independientes, por lo que la calidad real del modelo base es dificil de verificar.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de un uso comercial.
- Es una cuantizacion de un modelo de vision: los ficheros mmproj, si existen, estan en el repositorio estatico, no en el i1, lo que puede complicar el despliegue multimodal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/DesignWorld-35B-RL-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/DesignWorld-35B-RL-GGUF
- Modelo base: https://huggingface.co/FineEnvs/DesignWorld-35B-RL
- Dataset de entrenamiento: https://huggingface.co/datasets/perpetual-research/designworld-sft
- Pagina de descargas del autor: https://hf.tst.eu/model#DesignWorld-35B-RL-i1-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
