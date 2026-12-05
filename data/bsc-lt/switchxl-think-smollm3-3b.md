# BSC-LT/SwitchXL-Think-SmolLM3-3B

## Resumen

SwitchXL-Think-SmolLM3-3B es un ajuste fino (SFT) de SmolLM3-3B desarrollado por el Barcelona Supercomputing Center (BSC-LT) en el que el idioma de la traza de razonamiento (cadena de pensamiento) se convierte en un parámetro controlable en tiempo de inferencia. El modelo permite seleccionar de forma independiente el idioma del prompt y el idioma del razonamiento entre cinco lenguas: ingles, frances, aleman, italiano y espanol, mediante una etiqueta de idioma insertada al inicio del bloque de pensamiento y seleccionada a traves del argumento `think_lang` de la plantilla de chat.

Se trata de un modelo transformer de 3.000 millones de parametros construido sobre la arquitectura de SmolLM3, con una ventana de contexto heredada del modelo base. Su relevancia reside en que demuestra una capacidad poco explorada: desacoplar el idioma en el que el modelo razona del idioma en el que responde, lo que resulta util para analisis de trazas, depuracion y control de coste computacional en entornos multilingues.

Es importante subrayar que se publica como prueba de concepto. Segun la propia model card, el rendimiento en tareas de benchmark es peor que el del SmolLM3-3B original, ya que se entreno exclusivamente para instilar el formato de razonamiento conmutable y se espera recuperar el rendimiento en una fase posterior de RLVR multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de hasta 16.384 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles, frances, aleman, italiano y espanol (para el control de idioma del razonamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de transformers, 12,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer decoder-only de 3.000 millones de parametros, y se ajusta con SFT de parametros completos en bfloat16 mediante NeMo-RL sobre MareNostrum 5 (4 nodos con 4 GPU NVIDIA H100 de 64 GB). La configuracion de entrenamiento replica la del SFT de ReasonXL: empaquetado de secuencias (first-fit decreasing modificado), longitud maxima de secuencia de 16.384 tokens, tamano de lote global de 256, optimizador AdamW, 2 epocas, tasa de aprendizaje maxima de 8e-5 con calentamiento lineal del 10 % y decaimiento coseno hasta 8e-6, y recorte de gradiente de 1.0.

El conjunto de entrenamiento es SwitchXL-Think, construido a partir de aproximadamente 4.000 prompts unicos muestreados del corpus paralelo ReasonXL (arXiv:2604.12378) y expandidos a las 25 combinaciones (5 idiomas de prompt x 5 idiomas de razonamiento), lo que da lugar a unos 99.000 ejemplos con un 1 % reservado para validacion. La innovacion tecnica central es el control del idioma del razonamiento mediante una unica etiqueta de idioma (por ejemplo, la etiqueta spanish) insertada al inicio del bloque de pensamiento y seleccionada a traves de `think_lang` en la plantilla de chat; una cadena vacia recupera el comportamiento de razonamiento en ingles del modelo base. No se menciona el uso de RLHF ni DPO en esta fase.

## Capacidades

- Generacion de texto conversacional con traza de razonamiento explicita (chain-of-thought) en un idioma seleccionable entre cinco.
- Control independiente del idioma del prompt y del idioma del razonamiento: el modelo responde en el idioma de la consulta mientras razona en el idioma solicitado.
- Recuperacion del comportamiento de razonamiento original de SmolLM3-3B pasando `think_lang` como cadena vacia.
- Capacidades multilingues limitadas a ingles, frances, aleman, italiano y espanol para el control de idioma del razonamiento.
- Integracion con `transformers` mediante `chat_template_kwargs` y con vLLM mediante peticiones compatibles con la API de OpenAI.
- Capacidades de razonamiento aritmetico basico y explicativo (la model card incluye ejemplos de calculo y de explicacion de mecanismos de atencion).
- No se documentan capacidades de tool calling, function calling, vision, audio ni soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre razonamiento multilingue: permite estudiar si el idioma de la traza de pensamiento afecta a la calidad del razonamiento manteniendo constante el prompt, algo util para trabajos academicos sobre cadenas de pensamiento.
- Analisis y depuracion de trazas: al poder fijar el idioma del razonamiento, un equipo puede auditar las cadenas de pensamiento en su lengua de trabajo aunque las consultas lleguen en otro idioma.
- Evaluacion de modelos multilingues: sirve como banco de pruebas controlado para medir el impacto del idioma de razonamiento en tareas de comprension y aritmetica en cinco lenguas europeas.
- Demostraciones y prototipos de interfaces conversacionales: el control mediante `think_lang` en la plantilla de chat facilita mostrar al usuario el razonamiento en su idioma mientras la respuesta sigue el idioma de la consulta.
- Experimentacion con tecnicas de SFT: al ser un cold start de SFT publicado con detalles completos de entrenamiento (NeMo-RL, hiperparametros, dataset), sirve de referencia para replicar o extender el enfoque a otras lenguas.
- Despliegue ligero en entornos de investigacion: con 3.000 millones de parametros y licencia Apache 2.0, puede servirse con vLLM en infraestructura modesta para pruebas internas de razonamiento conmutable.
- Generacion de datos sinteticos de razonamiento: puede emplearse para producir trazas de pensamiento en un idioma concreto como paso previo a fases de RLVR o destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el rendimiento en tareas de benchmark es peor que el del SmolLM3-3B original, al tratarse de un cold start de SFT centrado en el formato de razonamiento conmutable, y que se espera recuperar dicho rendimiento en una fase posterior de RLVR multilingue. La evaluacion automatica del idioma de las trazas utiliza identificacion de idioma con fastText, que puede clasificar erroneamente trazas cortas.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 12,3 GB del repositorio implican aproximadamente 6-7 GB de pesos; con overhead de activaciones y cache KV conviene disponer de 10-16 GB. En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no documentados) cabria en GPUs consumer de 8-12 GB.
- GPU recomendadas: NVIDIA H100 o A100 para servir con vLLM en produccion de investigacion; RTX 4090 (24 GB) o RTX 3090 para inferencia local holgada en bfloat16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bfloat16, y potencialmente en 8 GB con cuantizacion (no se proporcionan pesos cuantizados oficiales).
- Opciones de despliegue: `transformers` (con `chat_template_kwargs`), vLLM (`vllm serve`) y cliente compatible con la API de OpenAI via `extra_body`. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento se realizo en 16 GPU H100 de 64 GB, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento conmutable por idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwitchXL-Think-SmolLM3-3B | 3.000 M | no disponible | Si (5 idiomas) | Apache 2.0 | Hugging Face |
| SmolLM3-3B (modelo base) | 3.000 M | no disponible en la informacion | No (razonamiento en ingles) | Apache 2.0 | Hugging Face |
| Qwen3-4B | 4.000 M (aproximado) | no disponible en la informacion | No documentado | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3.000 M (aproximado) | no disponible en la informacion | No documentado | Llama 3.2 Community License | Hugging Face |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas model cards; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Es un cold start de SFT: el rendimiento en tareas de benchmark es inferior al de SmolLM3-3B; no debe usarse como modelo de produccion para tareas que requieran precision.
- El control del idioma del razonamiento solo funciona para los cinco idiomas de entrenamiento (ingles, frances, aleman, italiano y espanol); otros idiomas no estan soportados.
- El valor por defecto de `think_lang` es espanol, lo que puede sorprender a quien espere el comportamiento original del modelo base sin configuracion explicita.
- La evaluacion automatica del idioma de las trazas usa fastText, que puede clasificar erroneamente trazas cortas, lo que afecta a la fiabilidad de las metricas reportadas.
- Riesgo de alucinacion inherente a un modelo de 3.000 millones de parametros ajustado solo con SFT, sin fase de RLHF ni DPO documentada.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar el modelo base, cabe esperar los sesgos de sus datos de preentrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de prueba de concepto y el rendimiento inferior al base desaconsejan su uso en produccion sin una evaluacion previa.
- No se documentan pesos cuantizados oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de baja VRAM sin conversion manual.
- La cita bibliografica esta en preparacion (preprint), por lo que la referencia academica definitiva aun no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BSC-LT/SwitchXL-Think-SmolLM3-3B
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Corpus ReasonXL (paper): https://arxiv.org/abs/2604.12378
- Dataset de entrenamiento: https://huggingface.co/datasets/toroe/ReasonXL-SFT
- Video demo: https://www.youtube.com/watch?v=Xq_4ygKTlvU
- Documentacion de vLLM: https://docs.vllm.ai/
- Barcelona Supercomputing Center: https://www.bsc.es/
