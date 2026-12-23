# MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF es una cuantizacion GGUF de baja precision (IQ2_XXS mixta con capas no expertas en 8 bits) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un modelo de arquitectura Mixture of Experts de 95.192.439.439 parametros totales con unos 7.000 millones de parametros activos por token. La publica el usuario MouseWurX bajo el metodo propietario WickTrim, que combina cuantizacion de precision mixta, calibracion con matriz de importancia (imatrix) y una asignacion de bits guiada por la relevancia medida de cada capa, sin podar ni reentrenar pesos.

El objetivo declarado es hacer viable un modelo MoE de casi 100.000 millones de parametros en hardware de consumo: el archivo principal ocupa 29,8 GB y, segun el autor, puede ejecutarse en llama.cpp con `--cpu-moe` manteniendo los expertos (unos 24 GB) en memoria RAM del sistema. El autor reporta una divergencia KL media frente al modelo original en MXFP4 de 0,094 sobre WikiText-2 y 0,106 sobre codigo C/C++ de llama.cpp, cifras inferiores a las de cuantizaciones IQ2_XXS comparables de Xylolabs y Unsloth.

La relevancia actual es doble: por un lado, demuestra que es posible servir modelos MoE de gran escala en equipos locales con perdida de fidelidad medida y acotada; por otro, expone una metodologia reproducible de cuantizacion (WickTrim) con codigo abierto y guia de verificacion. La licencia es la Mistral 5 Ecosystem Open Weight License, que impone restricciones adicionales frente a licencias permisivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) de tipo transformer; 28 capas de expertos segun la model card |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (indicado por el sufijo A7B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de ejecucion usa `-c 32768` |
| Tipos de cuantizacion | GGUF IQ2_XXS con precision mixta (expertos en 2 bits, resto de capas en 8 bits); calibracion imatrix |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en MXFP4 |
| Tamano del repositorio | 29,8 GB |
| Metodo de cuantizacion | WickTrim (precision mixta guiada por relevancia + redondeo optimizado) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los 95.192 millones de parametros totales solo se activan aproximadamente 7.000 millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card menciona explicitamente 28 capas de expertos y que los expertos concentran la mayor parte del peso del modelo (unos 24 GB en el archivo cuantizado). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion destacable de esta ficha es el metodo WickTrim, aplicado sobre el modelo ya entrenado: mide la importancia relativa de cada capa o bloque, asigna mas bits a las partes mas sensibles y menos a las menos sensibles, y optimiza el redondeo de los pesos cuantizados. No se elimina ningun parametro ni se reentrena el modelo. Segun el autor, para planificar la asignacion de bits se midieron 8 de las 28 capas de expertos sobre los textos de test (WikiText-2 y codigo C/C++ de llama.cpp), aunque el redondeo final no leyo esos textos de test. La evaluacion se realizo con divergencia KL media frente al modelo original en MXFP4 (el GGUF de 53 GB de ggml-org), sobre 16 fragmentos de 2.048 tokens.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y su model card incluye un ejemplo de servidor con plantilla Jinja (`--jinja`).
- Razonamiento y generacion de codigo: el autor evalua la fidelidad de la cuantizacion especificamente sobre codigo C y C++ de llama.cpp, lo que indica uso previsto en tareas de programacion.
- Ejecucion local en llama.cpp: compatible con cualquier aplicacion construida sobre llama.cpp que soporte la arquitectura NemoChonk.
- Descarga parcial de expertos a RAM: soporte de `--cpu-moe` para mantener los expertos en memoria del sistema y el resto en GPU.
- Capacidades multimodales: no disponibles; el autor indica explicitamente que los archivos solo se han probado con texto, no con imagenes.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran escala en estacion de trabajo: con 29,8 GB de archivo y `--cpu-moe`, un equipo con GPU de 16-24 GB de VRAM y 32-64 GB de RAM puede ejecutar un modelo de 95.000 millones de parametros totales, aprovechando que solo se activan unos 7.000 millones por token.
- Asistente de programacion offline: el autor mide la fidelidad de la cuantizacion sobre codigo C/C++ y reporta 0,106 de divergencia KL, por lo que el archivo es adecuado para autocompletado y generacion de codigo en entornos sin conexion donde no se puede enviar codigo a la nube.
- Servidor de chat privado con llama-server: el ejemplo oficial (`llama-server -m ... --jinja -ngl 99 -c 32768`) permite desplegar una API compatible con OpenAI en local con 32.768 tokens de contexto, util para prototipos y entornos con requisitos de privacidad.
- Evaluacion comparativa de metodos de cuantizacion: investigadores que estudien tecnicas de compresion pueden reproducir los resultados con el codigo de WickTrim y comparar frente a GSQ-RCO de Xylolabs y UD-IQ2_XXS de Unsloth, todos con el mismo modelo base.
- Procesamiento por lotes de texto en CPU+GPU hibrido: al poder mantener los expertos en RAM, es viable ejecutar tareas de resumen o clasificacion de documentos largos en equipos sin GPU de gran capacidad, priorizando coste frente a latencia.
- Base para ajustes y prototipos con presupuesto de memoria reducido: el archivo de 29,8 GB sirve como punto de partida para validar prompts, plantillas de chat y flujos de trabajo antes de migrar a la version de 3 bits (unos 41 GB) o al modelo original en MXFP4 cuando haya mas memoria disponible.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Publica metricas de fidelidad de cuantizacion: divergencia KL media frente al modelo original en MXFP4, medida sobre 16 fragmentos de 2.048 tokens de WikiText-2 (test) y de codigo C/C++ de llama.cpp.

| Archivo | Tamano | Error KL, Wikipedia | Error KL, codigo |
|---|---|---|---|
| WickTrim WICK-2-R-IQ2_XXS (este) | 29,8 GB | 0,094 | 0,106 |
| Xylolabs GSQ-RCO IQ2_XXS | 28,2 GB | 0,107 | 0,310 |
| Unsloth UD-IQ2_XXS | 26,8 GB | 0,242 | 0,188 |

Notas del autor: el archivo WickTrim es 1,6 GB mayor que el de Xylolabs y 3 GB mayor que el de Unsloth; la diferencia de tamano se debe a que las capas no expertas se mantienen en 8 bits. Frente a Xylolabs, la reduccion de error es del 66 % en codigo y del 12 % en Wikipedia (el autor considera este ultimo margen pequeno y recomienda tratarlos como equivalentes hasta disponer de textos nuevos de evaluacion). Si se dispone de unos 41 GB, el autor recomienda un archivo de 3 bits: el de Xylolabs en ese tamano alcanza 0,030 en Wikipedia y 0,044 en codigo.

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor indica que no ha probado estos archivos en tareas reales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo completo ocupa 29,8 GB, por lo que se necesita aproximadamente esa cantidad de VRAM (mas overhead de contexto KV) para cargarlo entero en GPU.
- Modo hibrido con `--cpu-moe`: mantiene los expertos (unos 24 GB) en RAM del sistema y el resto en GPU, reduciendo la VRAM necesaria a unos 6-8 GB mas el contexto.
- GPU recomendadas: para carga completa, A100 40/80 GB, H100 80 GB, RTX A6000 48 GB o dos RTX 4090 de 24 GB; para modo hibrido, cualquier GPU con 8-16 GB de VRAM (RTX 4090, RTX 4080, RTX 3090) acompanada de 32-64 GB de RAM.
- Cabe en consumer GPU: no en una unica GPU de 24 GB en modo completo; si en modo hibrido con `--cpu-moe`.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y cualquier aplicacion construida sobre llama.cpp que soporte NemoChonk. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles; el autor indica que no ha medido tiempos de ejecucion en modo `--cpu-moe`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Tamano del archivo | Error KL (Wikipedia / codigo) | Licencia |
|---|---|---|---|---|---|
| WickTrim WICK-2-R-IQ2_XXS (este) | 95,19 B (MoE, ~7 B activos) | No disponible | 29,8 GB | 0,094 / 0,106 | Mistral 5 Ecosystem |
| Xylolabs GSQ-RCO IQ2_XXS | 95,19 B (MoE, ~7 B activos) | No disponible | 28,2 GB | 0,107 / 0,310 | Mistral 5 Ecosystem |
| Unsloth UD-IQ2_XXS | 95,19 B (MoE, ~7 B activos) | No disponible | 26,8 GB | 0,242 / 0,188 | Mistral 5 Ecosystem |
| ggml-org MXFP4 (referencia) | 95,19 B (MoE, ~7 B activos) | No disponible | 53 GB | 0 (referencia) | Mistral 5 Ecosystem |

Los tres cuantizadores parten del mismo modelo base, por lo que la comparativa se centra en fidelidad frente al original y tamano del archivo. No se dispone de datos de benchmarks de tareas para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay evaluacion de tareas reales; el autor indica explicitamente que estos archivos no se han probado en tareas reales, solo en metricas de divergencia KL.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: los idiomas soportados no estan declarados en el Hub; la evaluacion se hizo con texto en ingles (WikiText-2) y codigo.
- Restricciones de licencia: la Mistral 5 Ecosystem Open Weight License no es permisiva; conviene revisar el archivo LICENSE.md del modelo base antes de uso comercial.
- Evaluacion potencialmente optimista: el autor advierte de que parte del texto de calibracion proviene de la misma coleccion de Wikipedia que el test (aunque no de los mismos articulos) y de que se midieron 8 de las 28 capas de expertos sobre los textos de test; ambos factores pueden inflar ligeramente los resultados.
- Multimodalidad no validada: el modelo base puede tener capacidades adicionales, pero esta cuantizacion solo se ha probado con texto, no con imagenes.
- Reproducibilidad incompleta: el plan de cuantizacion y las puntuaciones de este modelo concreto aun no estan publicados en el repositorio de WickTrim.
- Precision muy baja: IQ2_XXS implica una perdida de fidelidad no trivial frente al original; el autor recomienda un archivo de 3 bits (unos 41 GB) cuando la memoria lo permita.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Paper tecnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Codigo WickTrim: https://github.com/MouseWurX/WickTrim
- Scripts de cuantizacion: https://github.com/MouseWurX/WickTrim/tree/main/src/wicktrim/scripts
- Guia de reproduccion: https://github.com/MouseWurX/WickTrim/blob/main/docs/reproduce.md
- Resultados de otros modelos: https://github.com/MouseWurX/WickTrim/tree/main/runs
- Perfil del autor: https://huggingface.co/MouseWurX
- Video explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Cuantizacion GSQ-RCO IQ2_XXS de Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Cuantizacion UD-IQ2_XXS de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- GGUF MXFP4 de referencia (ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Proyecto Lightsmith: https://github.com/MouseWurX/Lightsmith
- Motor Lamplight: https://github.com/MouseWurX/lamplight
- Proyecto Bob: https://github.com/MouseWurX/Bob
- Referencia arXiv 2505.22988: https://arxiv.org/abs/2505.22988
- Referencia arXiv 2611.26157: https://arxiv.org/abs/2611.26157
