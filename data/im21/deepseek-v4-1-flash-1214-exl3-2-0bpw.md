# im21/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw es una cuantizacion no oficial de la comunidad del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario im21 en Hugging Face. El modelo original es un modelo multimodal de tipo image-text-to-text con 281.118.567.634 parametros de pesos completos (segun los metadatos del Hub) y arquitectura deepseek_v41, orientado a tareas conversacionales y de razonamiento con entrada de imagen y texto.

La particularidad de esta version es que aplica cuantizacion EXL3 (ExLlamaV3) a 2,0 bits por peso (bpw) sobre los expertos enrutados del modelo, manteniendo sin cambios el resto de componentes: atencion, expertos compartidos, Engram, vision, MTP y lm_head. El objetivo declarado es permitir la ejecucion del modelo en un entorno de dos DGX Spark mediante vLLM y el recetario de sfxnz.

Es relevante porque demuestra la viabilidad de comprimir modelos de escala muy grande (decenas de miles de millones de parametros activos) a 2 bits por peso para despliegues locales en hardware de escritorio de gama alta, aunque el repositorio ocupa 358,1 GB y requiere una configuracion especifica de dos nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal, expertos enrutados tipo MoE segun la model card) |
| Parametros totales | 281.118.567.634 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,0 bpw en expertos enrutados (codebook MCG, Viterbi tail-biting, sin datos de calibracion); resto de componentes sin cuantizar respecto al original |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3 para los expertos enrutados) |

## Arquitectura y entrenamiento

La model card indica que el modelo base emplea la arquitectura `deepseek_v41`, con una organizacion de expertos enrutados (routed experts) y expertos compartidos (shared experts), ademas de componentes denominados Engram, vision, MTP y lm_head. La cuantizacion EXL3 se aplica exclusivamente a los expertos enrutados a 2,0 bpw, utilizando un codebook MCG y Viterbi tail-biting sin datos de calibracion. El resto de componentes se conserva sin cambios respecto al checkpoint original de DeepSeek.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base mas alla de lo que sugiere la nomenclatura de sus componentes (Engram, MTP). La model card tampoco detalla el mecanismo de atencion ni si existe decodificacion especulativa o atencion lineal. Esta version es una cuantizacion comunitaria no afiliada a DeepSeek, construida con la herramienta de compresion del recetario EXL3 + vLLM de sfxnz, aplicada a la revision `8108c1f4` del checkpoint 1214.

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text: acepta imagenes y texto como entrada).
- Razonamiento y respuesta en formato conversacional segun los tags del Hub.
- Procesamiento de imagenes combinado con texto (vision integrada en el modelo base).
- Soporte de componentes MTP (multi-token prediction) en el modelo base, segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en local con privacidad total: el modelo acepta entradas de imagen y texto, por lo que puede usarse para describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, ejecutandose en dos DGX Spark con vLLM.
- Asistente conversacional multimodal de escritorio: gracias a su naturaleza conversacional y a la ventana de contexto del modelo base (no disponible), puede gestionar dialogos multi-turno con imagenes adjuntas en entornos de desarrollo local.
- Evaluacion e investigacion de cuantizacion extrema: este checkpoint sirve como banco de pruebas para medir la perdida de calidad de EXL3 a 2,0 bpw frente al modelo original, util para investigadores que estudian tecnicas de compresion.
- Prototipado de aplicaciones de vision-lenguaje en hardware de gama alta: con dos DGX Spark y el recetario de sfxnz, se puede levantar un servidor vLLM compatible con la API de OpenAI para integrar el modelo en prototipos internos.
- Generacion de descripciones y etiquetado de imagenes a escala en un cluster pequeno: el modelo puede procesar lotes de imagenes con prompts de texto para generar metadatos, siempre que el throughput del despliegue en dos nodos sea suficiente.
- Reproduccion de pipelines de inferencia EXL3 + vLLM: el repositorio incluye instrucciones y scripts (run.sh) para desplegar el modelo, lo que lo hace adecuado como referencia para equipos que quieran replicar el flujo de cuantizacion y servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 358,1 GB, por lo que se necesita un total de memoria de al menos esa cifra repartida entre los nodos; no se proporciona un desglose por GPU.
- GPU recomendadas: dos DGX Spark (configuracion objetivo declarada en la model card), con un nodo head y un nodo worker.
- Cabe en consumer GPU: no en una sola GPU de consumo; la configuracion minima documentada son dos DGX Spark.
- Opciones de despliegue: vLLM con el recetario e imagen de sfxnz (EXL3 + vLLM para 2x DGX Spark); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| im21/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw | 281.118.567.634 (metadatos Hub) | no disponible | EXL3 2,0 bpw en expertos enrutados | MIT | Hugging Face, 117 descargas |
| sfxnz/DeepSeek-V4.1-Flash-EXL3 | no disponible | no disponible | EXL3 (formato equivalente, con refit de escalas y MXFP8 lm_head) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Sin cuantizar | MIT (segun credits) | Hugging Face |

La diferencia principal frente a la version de sfxnz es que esta cuantizacion no aplica refit de escalas en forma cerrada ni MXFP8 en el lm_head, y esta construida sobre el checkpoint 1214 en lugar de la revision usada por sfxnz.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta afiliada a DeepSeek y puede degradar la calidad respecto al modelo original, especialmente en tareas sensibles a precision numerica.
- Cuantizacion a 2,0 bpw sin datos de calibracion: el riesgo de perdida de calidad en los expertos enrutados es mayor que en cuantizaciones de 4 bits o superiores.
- Requiere una configuracion muy especifica (dos DGX Spark, recetario e imagen de sfxnz): no es un despliegue generico y depende de scripts externos.
- Tamano del repositorio de 358,1 GB: requiere almacenamiento considerable y tiempos de descarga largos.
- No se documentan idiomas soportados, longitud de contexto ni benchmarks, lo que dificulta evaluar su idoneidad para produccion.
- Riesgo de alucinacion: no se proporcionan datos especificos sobre este aspecto en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la licencia del modelo base debe verificarse en el repositorio de DeepSeek.

## Enlaces

- Hugging Face: https://huggingface.co/im21/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion de referencia de sfxnz: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Recetario EXL3 + vLLM para 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Scripts y notas del autor: https://github.com/eemaan0x/deepseek-v4.1-flash-1214-2x-dgx-spark
