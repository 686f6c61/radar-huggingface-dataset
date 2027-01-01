# hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit

## Resumen

Gemma-4-26B-A4B-it-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX de una variante "abliterated" del modelo google/gemma-4-26B-A4B-it. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse en hardware de Apple (chips M-series) mediante el framework MLX. El modelo base es un Mixture of Experts (MoE) de Google con 26B parametros totales y 4B activos por token, instruido para tareas conversacionales.

El modelo resuelve dos requisitos habituales: la ejecucion local eficiente en Apple Silicon (gracias a la cuantizacion 8-bit en MLX, que reduce el peso del modelo respecto a los pesos de precision completa) y la reduccion de los filtros de contenido del modelo original mediante tecnicas de abliteration. Es relevante para desarrolladores que quieran un asistente conversacional de gran contexto ejecutado enteramente en local, sin depender de APIs, y que necesiten respuestas menos restrictas.

Se encuentra alojado con acceso restringido (gated) bajo licencia Apache 2.0 y cuenta con 331 descargas y 1 "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 26B |
| Parametros activos | 4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX afín) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it emplea une arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que permite un rendimiento comparable a un modelo denso de mayor tamano a un coste de inferencia reducido. La variante publicada es una conversion cuantizada a 8 bits y "abliterated": se han modificado los pesos para suprimir las direcciones de activacion asociadas con rechazos de contenido, manteniendo el resto de la red intacta.

No se proporciona informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El modelo base es "instruct" (sufijo -it), por lo que presuppone un ajuste de instrucciones previo. La cuantizacion a 8 bits es la unica modificacion tecnica documentada en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline: text-generation, conversational).
- Razonamiento y resolucion de problemas de caracter general.
- Generacion de codigo (capacidad heredada del modelo base; no verificada en el repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Uso como agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible (campo de idiomas vacio en la model card).
- Modo "thinking": no disponible.
- Capacidades de vision o audio: no disponibles.
- Comportamiento "uncensored": se espera una tasa reducida de rechazos ante peticiones sensibles gracias al proceso de abliteration, aunque su alcance exacto no esta documentado.

## Casos de uso

- **Asistente conversacional local en macOS:** ejecutar el modelo con MLX en equipos con Apple Silicon permite un chatbot privado sin conexion a APIs externas, aprovechando la cuantizacion 8-bit para reducir el consumo de memoria.
- **Investigacion en seguridad de modelos:** la variante abliterated sirve para estudiar el efecto del abliteration sobre la utilidad, el sesgo y la tasa de rechazos en comparacion con el modelo google/gemma-4-26B-A4B-it original.
- **Generacion de contenido creativo o sin filtros editoriales:** escritura de ficcion, guiones o textos de tono mas libre, donde el modelo original podria rechazar temas.
- **Prototipado de aplicaciones de texto en local:** integracion en herramientas de escritorio para macOS mediante la libreria MLX, sin costes por token.
- **Evaluacion comparativa de cuantizaciones:** servir como referencia 8-bit frente a versiones 4-bit o de precision completa del mismo modelo base.
- **Despliegue en entornos de privacidad estricta:** procesar documentos internos o datos sensibles sin salir de la maquina, dado que el modelo se ejecuta en local.
- **Experimentos academicos sobre modelos MoE:** analizar el comportamiento de los 4B parametros activos por token frente a modelos densos equivalentes.

## Benchmarks y rendimiento

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- **VRAM/memoria unificada estimada:** el repo ocupa 26,8 GB. Un modelo MoE de 26B en 8 bits requiere aproximadamente 26-30 GB de memoria unificada en Apple Silicon para cargarse completo, mas overhead del contexto.
- **Hardware recomendado:** Apple Silicon con al menos 32 GB de memoria unificada (M1/M2/M3 Max, Ultra). En Apple Silicon de 16 GB no cabe el modelo completo.
- **GPU NVIDIA:** el formato MLX esta optimizado para Apple Silicon; no es el formato nativo para CUDA. En NVIDIA seria necesario convertir los pesos a otro formato (GGUF, safetensors HF).
- **Consumer GPU:** no aplicable para el formato MLX; en GPUs con 24 GB (RTX 4090) el modelo completo en 8 bit no cabe, y con cuantizacion 4-bit puede que no sea suficiente para los 26B totales.
- **Opciones de despliegue:** MLX (libreria `mlx-lm` en macOS), conversion a llama.cpp/Ollama mediante herramientas de conversion de GGUF, aunque no estan documentadas en el repositorio.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit | 26B totales / 4B activos | no disponible | Apache 2.0 | Gated, MLX | safetensors |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / 4B activos | no disponible | Apache 2.0 (segun repo) | Publico | safetensors HF |
| Versiones GGUF de Gemma 4 (comunidad) | 26B totales / 4B activos | no disponible | Apache 2.0 | no disponible en esta busqueda | GGUF |

La comparativa mas directa es contra el modelo base: misma arquitectura y tamano, pero sin abliteration y en formato Hugging Face nativo en lugar de MLX. Las diferencias de rendimiento entre ambos no se han publicado.

## Limitaciones y advertencias

- **Abliteration no documentada:** no se especifica que capas o direcciones se han modificado ni el impacto medido sobre el rendimiento en benchmarks.
- **Riesgo de alucinacion:** al igual que el modelo base, puede generar informacion incorrecta con apariencia plausible.
- **Sin datos de idiomas ni contexto:** la model card no declara idiomas soportados ni longitud de contexto, lo que dificulta dimensionar el despliegue.
- **Acceso restringido (gated):** es necesario aceptar condiciones en Hugging Face para descargar el modelo.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial con atribucion; revisar los terminos de Google para el modelo base.
- **Distribucion marginal:** 331 descargas y 1 like indican un modelo poco validado por la comunidad.
- **Solo fabiles en Apple Silicon:** el formato MLX no se ejecuta de forma nativa en CUDA; requiere conversion.
- **Comportamiento "uncensored" impredecible:** no se han publicado evaluaciones de seguridad ni de utilidad tras el abliteration.
- **Parametros sin verificar:** el recuento de parametros (26B/4B) proviene del nombre del modelo, no de una verificacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper referenciado: arxiv:2607.02770
- Libreria MLX: https://github.com/ml-explore/mlx
