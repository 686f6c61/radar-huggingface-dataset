# davim0/LARP4-103M

## Resumen

LARP4-103M es un checkpoint experimental de generacion de texto en ingles desarrollado por el usuario davim0 (repositorio davim0/LARP4-103M en Hugging Face), orientado especificamente a la generacion de ficcion y no a la respuesta factual. Se trata de un modelo pequeno de aproximadamente 102,8 millones de parametros neuronales entrenables inicializados desde cero, con una arquitectura causal de cuatro capas de atencion y ocho rutas feed-forward intercambiables, de las que cada inferencia activa una (unos 14,7 millones de parametros por ruta). El modelo emplea un tokenizador BPE de 4096 tokens y un limite de pregunta de 32 tokens.

El modelo no es un transformer denso convencional: incorpora un runtime personalizado en MLX (Apple Silicon) que combina los pesos neuronales con tablas estadisticas, un indice de solapamiento y una ruta feed-forward seleccionada, ademas de mecanismos para muestrear preguntas de entrenamiento similares, puntuar la coherencia tematica y copiar nombres desconocidos mediante un marcador. Su entrenamiento parte de SQuAD 1.1 y TinyStories como datos de calentamiento, seguido de una fase de ficcion con 19.500 ejemplos composicionales y 4.000 ejemplos de nombres inventados.

Es relevante como pieza de investigacion sobre memorizacion y copia en modelos pequenos: el autor publica metricas explicitas de solapamiento con el corpus indexado y el runtime rechaza coincidencias de nueve palabras. No obstante, se trata de un artefacto experimental sin licencia declarada, sin benchmarks publicados y con cero descargas, por lo que no es apto para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 4 capas de atencion y 8 rutas feed-forward intercambiables (activacion de una ruta por inferencia) |
| Parametros totales | 102.836.736 parametros neuronales entrenables |
| Parametros activos | 14.749.184 por ruta activada |
| Longitud de contexto | 32 tokens de pregunta (limite declarado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Pesos MLX (runtime propio en larp4.py); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina un nucleo neuronal pequeno (cuatro capas de atencion causal y ocho rutas feed-forward intercambiables, de las que se activa una por pasada) con un runtime estadistico externo. Ese runtime descarga, junto con los pesos y el tokenizador, tablas estadisticas, un indice de solapamiento y la ruta feed-forward seleccionada, mientras que otras rutas se obtienen bajo demanda. Ademas, puede muestrear una pregunta de entrenamiento similar, puntuar la concordancia de tema y copiar un nombre no visto mediante un marcador. El vocabulario es un BPE de 4096 tokens.

El entrenamiento se estructura en fases: calentamiento con SQuAD 1.1 y TinyStories, seguido de una etapa de ficcion con 19.500 ejemplos composicionales y 4.000 ejemplos de nombres inventados. Una actualizacion final penalizo ciertas continuaciones repetidas cuando se observaron otras alternativas. Los datos de variantes de pregunta provinieron del dataset anterior LARP4-Fiction, aunque sus respuestas se excluyeron de esta fase. No se documentan volumen total de tokens, uso de RLHF o DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo y ficcion en ingles, con enfasis en relatos breves y respuestas estilizadas.
- Respuesta a preguntas de hasta 32 tokens, con soporte para muestreo de preguntas de entrenamiento similares.
- Puntuacion de concordancia tematica entre pregunta y respuesta dentro del runtime.
- Copia de nombres no vistos mediante un marcador dedicado.
- Seleccion dinamica de ruta feed-forward entre ocho disponibles.
- Rechazo en tiempo de ejecucion de coincidencias de nueve palabras con el corpus indexado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre memorizacion y copia: el modelo expone metricas de solapamiento con el corpus indexado (285 de 384 muestras con coincidencia de nueve palabras, rechazadas por el runtime), lo que permite estudiar tecnicas de deduplicacion y filtrado en modelos pequenos.
- Generacion de ficcion breve controlada: adecuado para prototipos de relatos con vocabulario limitado (4096 tokens BPE) y preguntas cortas, gracias a su etapa de entrenamiento con TinyStories y ejemplos composicionales.
- Experimentacion con arquitecturas de rutas intercambiables: las ocho rutas feed-forward con activacion selectiva permiten comparar coste y calidad por ruta en entornos MLX sobre Apple Silicon.
- Pruebas de robustez ante nombres desconocidos: el mecanismo de copia por marcador sirve para evaluar el manejo de entidades no vistas en tareas de generacion.
- Docencia y demostraciones de pipelines MLX: el CLI del repositorio larp-study permite ejecutar el modelo con un solo comando en hardware Apple, util para talleres sobre inferencia local.
- Analisis de sesgos de recuperacion estadistica: la combinacion de tablas estadisticas e indice de solapamiento facilita estudiar como un modelo pequeno recupera informacion del corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta comprobaciones de regresion sobre copia: de 384 muestras no clasificadas, 285 contenian una coincidencia de nueve palabras con el corpus indexado; entre 22 salidas de desarrollo seleccionadas, ninguna coincidio en nueve palabras consecutivas, 14 coincidieron en ocho y las 22 coincidieron en cinco.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 102,8 millones de parametros totales y 14,7 millones activos por ruta, el peso en precision de 16 bits rondaria los 200 MB, aunque el repo ocupa 0,4 GB y el runtime descarga componentes adicionales bajo demanda.
- GPU recomendadas: el modelo esta disenado para MLX sobre Apple Silicon (chips M1, M2, M3 y posteriores); no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada; no se confirma compatibilidad con GPU NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el runtime propio en MLX del repositorio larp-study (larp4.py) y el CLI agent.py; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LARP4-103M | 102,8 M totales / 14,7 M activos | 32 tokens de pregunta | no disponible | Hugging Face, MLX |
| TinyStories-1M/33M (variantes) | 1 M a 33 M | variable | variable segun variante | Hugging Face |
| GPT-2 small | 124 M | 1024 tokens | MIT | Hugging Face, multiple runtimes |

No se dispone de datos de rendimiento comparables para LARP4-103M, por lo que la comparativa se limita a parametros, contexto y disponibilidad. Las alternativas citadas no han sido evaluadas con los mismos benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo escribe ficcion y que su salida no debe usarse como informacion factual.
- Riesgo alto de alucinacion y de reutilizacion de ideas familiares del corpus de entrenamiento.
- Puede perder el sujeto de la frase, producir oraciones rotas o declinar responder a una pregunta.
- Contexto muy limitado: 32 tokens de pregunta, insuficiente para conversaciones multi-turno o documentos largos.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribucion.
- Dependencia de un runtime propietario del autor en MLX, sin soporte para ecosistemas estandar de inferencia.
- Sin benchmarks publicados, cero descargas y cero likes: madurez y validacion externa nulas.
- El mecanismo de copia y el indice de solapamiento implican que parte del comportamiento depende de componentes no neuronales descargados aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davim0/LARP4-103M
- Repositorio de codigo y estudio: https://github.com/davi-1337/larp-study
- Codigo del runtime MLX: https://github.com/davi-1337/larp-study/blob/main/larp4.py
- Dataset SQuAD 1.1: https://rajpurkar.github.io/SQuAD-explorer/
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
