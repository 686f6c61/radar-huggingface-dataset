# BSC-LT/SwitchXL-Think-SmolLM3-3B

## Resumen

SwitchXL-Think-SmolLM3-3B es un ajuste fino del modelo SmolLM3-3B desarrollado por el Barcelona Supercomputing Center (BSC-LT) en el que el idioma de la traza de razonamiento (cadena de pensamiento) se convierte en un parametro controlable en tiempo de inferencia. A diferencia de los modelos de razonamiento convencionales, que piensan en el idioma del prompt o en ingles por defecto, este modelo permite seleccionar de forma independiente el idioma del prompt y el idioma del razonamiento entre cinco lenguas: ingles, frances, aleman, italiano y espanol. El control se implementa mediante una unica etiqueta de idioma insertada al inicio del bloque de pensamiento, seleccionable a traves del argumento `think_lang` de la plantilla de chat.

El modelo parte de la arquitectura de SmolLM3-3B (3.000 millones de parametros, transformer denso) y se entreno mediante SFT de parametros completos sobre el dataset SwitchXL-Think, compuesto por aproximadamente 99.000 ejemplos derivados de 4.000 prompts paralelos del corpus ReasonXL, expandidos a las 25 combinaciones posibles de idioma de prompt por idioma de razonamiento. La relevancia actual del modelo reside en que demuestra una capacidad novedosa de control linguistico del razonamiento, util para investigacion en multilingueidad y para escenarios donde se requiere auditar o depurar el proceso de pensamiento en un idioma concreto.

Es importante senalar que los propios autores lo describen como una prueba de concepto: es un cold start solo de SFT disenado para instilar el formato de razonamiento conmutable, y su rendimiento en tareas de benchmark es inferior al del SmolLM3-3B original. No esta pensado como modelo de produccion, sino como base para una futura etapa de RLVR multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de SmolLM3-3B) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, frances, aleman, italiano y espanol (control del idioma de razonamiento); el prompt puede estar en cualquiera de los cinco |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de pesos de transformers; repo de 24,6 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de SmolLM3-3B, con aproximadamente 3.000 millones de parametros. El ajuste fino se realizo mediante SFT de parametros completos en bfloat16 con NeMo-RL sobre el superordenador MareNostrum 5 del BSC (4 nodos con 4 GPU NVIDIA H100 de 64 GB cada uno). La configuracion de entrenamiento replica la del SFT de ReasonXL: empaquetado de secuencias (first-fit decreasing modificado), longitud maxima de secuencia de 16.384 tokens, tamano de lote global de 256, optimizador AdamW, 2 epocas, tasa de aprendizaje pico de 8e-5 con calentamiento lineal del 10% y decaimiento coseno hasta 8e-6, y recorte de gradiente de 1.0.

La innovacion tecnica principal es el mecanismo de conmutacion del idioma de razonamiento: se inserta una etiqueta de idioma (por ejemplo, `<spanish>`) al inicio del bloque de pensamiento, seleccionable mediante el argumento `think_lang` de la plantilla de chat. El dataset de entrenamiento, SwitchXL-Think-5lang-SFT, se construyo a partir de unos 4.000 prompts unicos muestreados del corpus paralelo ReasonXL, expandidos a las 25 combinaciones de idioma de prompt por idioma de razonamiento (aproximadamente 99.000 ejemplos, con un 1% reservado para validacion). El modelo responde en el idioma del prompt del usuario mientras razona en el idioma solicitado.

## Capacidades

- Generacion de texto conversacional con soporte de razonamiento explicito mediante cadena de pensamiento.
- Control del idioma de la traza de razonamiento entre cinco lenguas (ingles, frances, aleman, italiano, espanol) de forma independiente al idioma del prompt.
- Respuesta en el idioma del prompt del usuario mientras el razonamiento se emite en el idioma seleccionado.
- Capacidad multilingue en los cinco idiomas de entrenamiento.
- Compatibilidad con el ecosistema transformers y con servidores compatibles con la API de OpenAI (endpoints_compatible).
- Despliegue en vLLM con paso de `think_lang` a traves de `chat_template_kwargs`.
- Recuperacion del comportamiento de razonamiento del modelo base (razonamiento en ingles) mediante `think_lang=""`.
- No se documentan capacidades de vision, audio ni tool calling especificas en la informacion disponible.

## Casos de uso

- Investigacion en multilingueidad del razonamiento: permite estudiar si la calidad del razonamiento varia segun el idioma en que se piensa, manteniendo constante el prompt, gracias al control independiente del idioma de la traza.
- Auditoria y depuracion de cadenas de pensamiento: equipos que necesitan revisar el proceso de razonamiento en un idioma concreto (por ejemplo, espanol) pueden forzar la traza en ese idioma sin cambiar el idioma de la consulta del usuario.
- Generacion de datos sinteticos de razonamiento multilingue: el modelo puede producir trazas de pensamiento paralelas en las cinco lenguas para un mismo prompt, util para construir corpus de entrenamiento o evaluacion.
- Demostraciones y prototipos de interfaces con control linguistico: integrable via vLLM o la API compatible de OpenAI para mostrar en un producto como se separa el idioma de respuesta del idioma de razonamiento.
- Experimentacion academica en tecnicas de SFT y RLVR: sirve como cold start para etapas posteriores de RL multilingue, tal y como plantean los autores.
- Evaluacion de identificacion de idioma en trazas cortas: util para estudiar limitaciones de herramientas como fastText en la clasificacion de razonamientos breves.
- Base para ajustes finos especificos de dominio en espanol u otras lenguas, partiendo de un modelo ya alineado con el formato de razonamiento conmutable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los autores indican explicitamente que el rendimiento en tareas de benchmark es inferior al del SmolLM3-3B original, al tratarse de un cold start solo de SFT, y que se espera recuperar dicho rendimiento en una futura etapa de RLVR multilingue.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3.000 millones de parametros, en bfloat16 requiere aproximadamente 6 GB solo para los pesos, mas memoria para el contexto (hasta 16.384 tokens) y el estado de la cache KV; en cuantizaciones de 8 y 4 bits el requisito baja de forma proporcional (no se especifican cuantizaciones oficiales en la informacion disponible).
- GPU recomendadas: los autores entrenaron con NVIDIA H100 de 64 GB; para inferencia son suficientes GPU profesionales como A100 o H100, asi como GPU de consumo de gama alta.
- Cabe en GPU de consumo: si, en tarjetas con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) para inferencia en bfloat16 o cuantizada; no se detallan requisitos exactos en la informacion disponible.
- Opciones de despliegue: transformers (con `chat_template_kwargs`), vLLM (documentado por los autores) y servidores compatibles con la API de OpenAI. No se documentan opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento conmutable por idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B | ~3.000 M | 16.384 | Si (5 idiomas) | Apache 2.0 | Hugging Face (BSC-LT) |
| SmolLM3-3B (modelo base) | ~3.000 M | No disponible en la informacion | No | Apache 2.0 | Hugging Face (HuggingFaceTB) |
| Otros modelos de razonamiento de ~3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa mas relevante es con el SmolLM3-3B original, del que hereda arquitectura y tamano pero del que difiere en el control del idioma de razonamiento y en el rendimiento de tareas (inferior en este ajuste, segun los autores). No se dispone de datos de benchmarks para una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un cold start solo de SFT: el rendimiento en tareas de benchmark es inferior al del SmolLM3-3B original, por lo que no se recomienda como modelo de produccion.
- El control del idioma de razonamiento solo funciona para los cinco idiomas de entrenamiento (ingles, frances, aleman, italiano, espanol).
- La evaluacion automatica del idioma utiliza identificacion con fastText, que puede clasificar erroneamente trazas cortas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no se documentan mitigaciones especificas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una prueba de concepto con rendimiento degradado, su uso en produccion no esta recomendado por los autores.
- El valor por defecto de `think_lang` es espanol; si no se especifica, el modelo razona en espanol, lo que puede sorprender en integraciones que esperen el comportamiento del modelo base.
- Limitaciones de contexto: la longitud de entrenamiento es de 16.384 tokens; no se garantiza un comportamiento optimo mas alla de esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/BSC-LT/SwitchXL-Think-5lang-SFT
- Corpus ReasonXL (paper): https://arxiv.org/abs/2604.12378
- Paper adicional referenciado: https://arxiv.org/abs/2612.15396
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Video demo: https://www.youtube.com/watch?v=Xq_4ygKTlvU
- Documentacion de vLLM: https://docs.vllm.ai/
