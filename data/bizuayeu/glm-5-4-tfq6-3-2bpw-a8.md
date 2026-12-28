# Bizuayeu/GLM-5.4-TFQ6-3.2bpw-A8

## Resumen
GLM-5.4-TFQ6-3.2bpw-A8 es una cuantizacion de terceros del modelo base zai-org/GLM-5.4, publicada por el usuario Bizuayeu en Hugging Face. Se trata de un transformer de tipo MoE con 19.546.452.994 parametros de pesos completos segun los metadatos del Hub, que el autor describe como "suficientemente pequeno para tres maquinas de 128 GB". La variante TFQ6 aplica el formato TFP6 de la herramienta TFQ (TFQ v6) a los expertos enrutados, con una media de 3,2 bits por peso, mientras que el resto de pesos se copia sin cambios de la distribucion MXFP8 del autor original.

La relevancia de esta imagen radica en que reduce el modelo a un directorio de 298 GiB (319,8 GB en el repositorio del Hub), desglosado en 276,5 GiB de expertos y 21,3 GiB para el resto de componentes. El modelo conserva la capacidad de razonamiento, generacion de texto y codigo del base, y mantiene el modulo MTP (multi-token prediction) que permite decodificacion especulativa interna. Su principal limitacion operativa es que ninguna engine publicada lo carga todavia: solo funciona en una rama de desarrollo de TensorFold, lo que restringe su uso a entornos experimentales de investigacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (glm_loop), capas 26 a 53 ejecutadas dos veces por token; capa MTP adicional |
| Parametros totales | 19.546.452.994 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor cita pruebas con prompts de 32.000 tokens) |
| Tipos de cuantizacion | TFP6 (TFQ v6) a 3,2 bpw media en expertos enrutados; MXFP8 en pesos no expertos; BF16 en los tensores originales |
| Idiomas soportados | en, zh (la model card tambien evalua con texto en japones) |
| Licencia | other, glm-5.4-license |
| Formato de pesos | safetensors para componentes no expertos; archivos propietarios .tffp6 para los expertos por capa (moe_L03.tffp6 a moe_L78.tffp6) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura glm_loop del base GLM-5.4: un MoE con 256 expertos enrutados por capa y un experto compartido, donde las capas 26 a 53 se recorren dos veces en cada pasada. Incluye una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa y, segun la model card, tambien un vision tower heredado del modelo original, aunque la pipeline declarada es text-generation.

El proceso de cuantizacion no ha entrenado el modelo: el conversor solo lee los pesos y aplica precision diferenciada. Las capas del bucle reciben 4,0 bits (SNR 23,1 dB), los expertos mas elegidos de las capas 3 a 77 reciben 3,0 bits (SNR 17,1-17,3 dB) y los menos elegidos 2,5 bits (SNR 14,1-14,3 dB); la capa MTP tambien baja a 2,5 bits. La seleccion de expertos "mas usados" se calculo sobre cuatro textos de calibracion que coinciden con los textos de evaluacion, por lo que la perdida en textos nuevos puede ser algo mayor. No se uso mas data de calibracion. El autor indica que no se ha medido la KL de la distribucion MXFP8 de zai-org sobre esos textos ni ningun benchmark de codigo o razonamiento.

## Capacidades
- Generacion de texto conversacional en ingles y chino, con soporte adicional observado en texto en japones durante la evaluacion.
- Razonamiento y generacion de codigo (el autor evalua con codigo Zig), aunque sin benchmarks publicados.
- Capacidad multimodal latente: los pesos incluyen el vision tower transferido de zai-org, pero la pipeline declarada es text-generation y no se documenta el uso de entrada visual.
- Decodificacion especulativa mediante la capa MTP propia: el autor reporta 2,72 tokens por paso y 14,2 tok/s en chats cortos, frente a 9,8-10,2 tok/s sin borradores.
- Contexto de trabajo extenso: pruebas a 32.000 tokens con 196 tok/s de prompt y 9,8 tok/s de decodificacion.
- Inferencia multi-dispositivo mediante sharding en tres maquinas GB10 con TensorFold (rama glm54-loop-mxfp8-tfq6).
- No se documenta tool calling, function calling ni modos de razonamiento explicito tipo etiquetas think.

## Casos de uso
- Evaluacion e investigacion de cuantizacion: reproduccion de las metricas KL frente al BF16 (KL 0,046 de media sobre 16.158 filas) para validar tecnicas de precision mixta en MoE, dado que el autor publica script de comparacion en numpy.
- Servicio privado de chat en ingles o chino con tres DGX Spark o nodos GB10: la configuracion cabe con 105 GiB por maquina (107 GiB con la capa MTP), permitiendo un endpoint de generacion de texto conversacional sin dependencias de nube.
- Generacion de codigo de bajo rendimiento y alta privacidad: el modelo evalua codigo Zig con una retencion del 96,4% en el mejor token respecto al BF16, suficiente para completado o generacion asistida en entornos internos.
- Analisis de documentos extensos: con 32.000 tokens de contexto y 196 tok/s de prompt, es viable resumir o responder preguntas sobre documentos largos, aunque a 9,8 tok/s de decodificacion.
- Prototipado de decodificacion especulativa con MTP: el modelo incluye su propio borrador y permisos de uso experimental, lo que permite medir aceleraciones y tasa de aceptacion en pipelines de investigacion.
- Experimentos de sharding y memoria distribuida en 3 nodos: el desglose publicado (276,5 GiB expertos, 21,3 GiB resto) sirve como caso de estudio para distribucion de pesos MoE entre GPUs consumer o de estacion de trabajo.

## Benchmarks y rendimiento
El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Solo presenta metricas de fidelidad frente a la version BF16 del modelo base, medidas sobre 16.158 filas de cuatro textos.

| Texto | Filas | KL | Mismo mejor token | NLL (repo) | NLL (BF16) |
|---|---|---|---|---|---|
| Codigo Zig | 4.095 | 0,0193 | 96,4% | 0,6315 | 0,6283 |
| Ingles WikiText-2 | 4.095 | 0,1147 | 93,3% | 0,3364 | 0,2475 |
| Prosa en japones | 4.095 | 0,0406 | 91,2% | 1,4323 | 1,4357 |
| Tabla inventada con preguntas | 3.873 | 0,0092 | 78,0% | 1,3566 | 1,3463 |

La KL se calcula sobre los 20 mejores tokens del modelo de referencia, por lo que el valor real es ligeramente superior. El autor indica que la misma comparativa en float64 frente a float32 del BF16 ya produce KL 0,0097 en el texto japones, por lo que no considera cero como objetivo realista. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tres NVIDIA GB10 (DGX Spark o equipos equivalentes) conectados por sus puertos rapidos, con 105 GiB de pesos y buffers por maquina (107 GiB con la capa MTP). No cabe en una sola GPU consumer ni en una RTX 4090 (24 GB).
- Almacenamiento: 319,8 GB de repositorio completo, 298 GiB efectivos segun el autor.
- Motor de inferencia: unicamente la rama TensorFold glm54-loop-mxfp8-tfq6 (snapshot del 27 de diciembre de 2026), compilada con Zig 0.17 y CUDA 13.0 (nvcc). Requiere claves compartidas entre nodos para el servicio distribuido.
- Rendimiento publicado: prompt a 2.000 tokens a 224 tok/s; prompt a 32.000 tokens a 196 tok/s; decodificacion de 9,8 a 10,2 tok/s sin borradores; 14,2 tok/s y 2,72 tokens por paso con la capa MTP activada.
- No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-TFQ6-3.2bpw-A8 | 19.546.452.994 (Hub) | no disponible | KL 0,046 media frente a BF16 | glm-5.4-license | Hugging Face, 0 descargas |
| zai-org/GLM-5.4 (BF16) | no disponible | no disponible | Referencia; NLL 0,2475 en WikiText-2 | glm-5.4-license | no disponible |
| zai-org/GLM-5.4 (MXFP8) | no disponible | no disponible | No medido frente a TFQ6 | glm-5.4-license | no disponible |

La comparativa se limita a las variantes del mismo modelo base, ya que la model card no presenta alternativas externas. Frente a la distribucion BF16 original, la TFQ6 pierde 0,089 de NLL en ingles (WikiText-2), 0,003 en codigo Zig y 0,010 en la tabla sintetica, y gana 0,003 en japones; la mayor perdida se concentra en texto que el modelo parece memorizar.

## Limitaciones y advertencias
- Ninguna engine publicada abre el formato .tffp6: solo funciona con una rama de desarrollo de TensorFold que no seguira a main. El riesgo de mantenimiento es alto.
- La cuantizacion amplifica el redondeo: el propio autor advierte que el modelo parece conocer WikiText-2 "de memoria" (NLL 0,25) y pierde parte de esa capacidad; la perdida en textos nuevos puede ser mayor porque la seleccion de expertos se calibro sobre los mismos textos evaluados.
- La KL se calculo truncando a los 20 mejores tokens del modelo de referencia, por lo que el valor real es mayor.
- No hay benchmarks de tarea (MMLU, HumanEval, GSM8K) ni evaluaciones de tool calling, agentes o razonamiento multi-paso.
- Soporte de idiomas limitado a en y zh en la model card; la evaluacion en japones no implica multilingue general.
- Licencia glm-5.4-license de tipo "other": no se detallan condiciones comerciales en la informacion disponible; hay que revisar el LICENSE para uso en produccion.
- El formato de pesos mixto (safetensors + archivos .tffp6 con checksums) exige verificar el "integrity" con SHA256SUMS y complica el uso con herramientas estandar.
- El rendimiento de decodificacion (9,8 tok/s sin borrador, 14,2 tok/s con MTP) es bajo para cargas interactivas en produccion; los 32.000 tokens de contexto se probaron con un solo usuario concurrente.
- El repositorio tiene 0 descargas y 0 likes, lo que refleja una adopcion nula y nula validacion externa.
- El vision tower presente en los pesos no tiene documentacion de uso ni pipeline declarada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Bizuayeu/GLM-5.4-TFQ6-3.2bpw-A8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Repositorio TensorFold: https://github.com/Bizuayeu/TensorFold
- Rama de ejecucion: https://github.com/Bizuayeu/TensorFold/tree/glm54-loop-mxfp8-tfq6
- Referencia BF16 en numpy: https://github.com/Bizuayeu/TensorFold/tree/glm54-reference
- Rama de la pasada directa: https://github.com/ajensenwaud/TensorFold/tree/glm54-pack
- Pull request: https://github.com/ajensenwaud/TensorFold/pull/3
- Pull request: https://github.com/ajensenwaud/TensorFold/pull/4
- Pull request: https://github.com/ashhart/TensorFold/pull/12190
- Pull request: https://github.com/ajensenwaud/TensorFold/pull/5
