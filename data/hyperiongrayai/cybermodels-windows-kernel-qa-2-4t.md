# HyperionGrayAI/cybermodels-windows-kernel-qa-2.4t

## Resumen

HyperionGrayAI/cybermodels-windows-kernel-qa-2.4t (v0.4) es un adaptador LoRA de especializacion en seguridad defensiva y desarrollo de controladores del kernel de Windows, publicado por Hyperion Gray sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`. El adaptador se centra en preguntas y respuestas tecnicas sobre internals de Windows: `DRIVER_OBJECT`, IRP/IOCTL, trazado ETW, gestor de memoria y planificacion de hilos.

El entrenamiento se realizo con una tecnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", con adaptacion dispersa de rango 8 sobre `lm_head` y sin fuga de pasajes entre los conjuntos de entrenamiento y evaluacion. El repositorio incluye el adaptador PEFT (`adapter_model.safetensors`), su configuracion, un indice SQLite FTS5 de referencia offline y los resultados exactos de evaluacion en `eval/scores.json`. Es relevante porque propone un flujo de ajuste fino sin GPU y con trazabilidad completa de procedencia, orientado a dominios tecnicos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base `hyperiongray/qwennifer-flash-2.4t`; adaptacion dispersa de rango 8 en `lm_head` |
| Parametros totales | no disponible (el adaptador LoRA no declara numero de parametros; el modelo base se denomina "2.4t" pero no se detalla su conteo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) + `adapter_config.json`; indice de referencia `references.sqlite` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT, no un modelo completo: debe cargarse junto al modelo base `hyperiongray/qwennifer-flash-2.4t`. La adaptacion se aplica con rango 8 y de forma dispersa sobre la capa `lm_head`, lo que reduce el numero de parametros entrenables y el coste de inferencia frente a un ajuste completo.

El metodo de entrenamiento declarado es "GPUless native averaged MeZO + pTPU VNNI": MeZO (zeroth-order optimization) permite optimizar sin calcular gradientes completos, y la variante "native averaged" promedia las actualizaciones, mientras que pTPU VNNI hace referencia a una ejecucion sobre hardware tipo TPU/CPU con instrucciones VNNI. El autor afirma que no existe fuga de pasajes entre los splits de entrenamiento y de evaluacion. El repositorio incluye un indice SQLite FTS5 de referencia offline (`references.sqlite`) que se usa en el modo de evaluacion con recuperacion (`test-rag`), y un fichero `release.json` con la procedencia del release. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto tecnico en ingles sobre internals de Windows y desarrollo de controladores del kernel.
- Respuesta a preguntas sobre `DRIVER_OBJECT`, IRP/IOCTL, trazado ETW, gestor de memoria y planificacion de hilos.
- Recuperacion aumentada (RAG) con el indice FTS5 incluido, que mejora notablemente la precision en el modo `test-rag`.
- Especializacion en seguridad defensiva y ingenieria de sistemas; el autor declara que el alcance es estrictamente defensivo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Asistente de documentacion interna de kernel: el adaptador responde preguntas sobre `DRIVER_OBJECT`, IRP e IOCTL apoyandose en el indice FTS5, lo que resulta adecuado para equipos que mantienen controladores propios y necesitan consultas rapidas sin salir de la red.
- Analisis de trazas ETW: se puede usar para interpretar eventos ETW y explicar su significado en tareas de diagnostico y depuracion de rendimiento en sistemas Windows.
- Formacion de desarrolladores de drivers: sirve como tutor de preguntas y respuestas sobre gestion de memoria y planificacion de hilos, con la ventaja de que el conocimiento esta acotado al dominio y no depende de una GPU para el ajuste.
- Triaje defensivo en seguridad: ayuda a clasificar y explicar comportamiento sospechoso a nivel de kernel (por ejemplo, llamadas IOCTL anomalas) dentro de un flujo de analisis defensivo.
- Base para un pipeline de RAG propio: el indice SQLite FTS5 incluido puede sustituirse o ampliarse con documentacion interna, y el adaptador se reutiliza sin reentrenar.
- Evaluacion de tecnicas de ajuste sin GPU: el repositorio sirve como referencia reproducible de MeZO con pTPU VNNI, con `eval/scores.json` y `release.json` para auditar el proceso.
- Integracion en herramientas de soporte tecnico: al ser un adaptador LoRA pequeno, se puede cargar sobre el modelo base en un servicio de generacion de texto para responder consultas de sistemas en ingles.

## Benchmarks y rendimiento

Resultados de evaluacion held-out publicados por el autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 519 | 57.42% | 60.69% | 2.333 | 1.862 |
| Con recuperacion FTS5 (`test-rag`) | 1211 | 93.39% | 94.72% | 0.596 | 0.340 |

El adaptador mejora la precision Top-1 y reduce la NLL en ambas condiciones; la ganancia es mayor en NLL (de 2.333 a 1.862 en modo cerrado) que en Top-1. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `hyperiongray/qwennifer-flash-2.4t`, cuyas dimensiones no se detallan. El adaptador LoRA en si es de tamano reducido (el repo ocupa 0.0 GB segun Hugging Face).
- GPU recomendadas: no disponible. El entrenamiento se declara "GPUless" (MeZO + pTPU VNNI), por lo que no requiere GPU para el ajuste.
- Cabe en GPU consumer: no disponible, al depender del modelo base.
- Opciones de despliegue: carga mediante la libreria `peft` sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (adaptadores LoRA de seguridad defensiva o modelos especializados en internals de Windows). Los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere el modelo base `hyperiongray/qwennifer-flash-2.4t` para funcionar.
- Solo soporta ingles; no hay soporte multilingue documentado.
- El alcance declarado es estrictamente defensivo; no se documentan salvaguardas tecnicas frente a usos ofensivos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual fuera del conjunto held-out del autor.
- Los resultados de evaluacion son del propio autor y no han sido replicados de forma independiente; el conjunto de evaluacion es pequeno (519 y 1211 tokens).
- No se documentan sesgos conocidos ni limitaciones de contexto, pero tampoco se detalla la longitud de contexto del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y del indice de referencia incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-windows-kernel-qa-2.4t
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.4: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.4
