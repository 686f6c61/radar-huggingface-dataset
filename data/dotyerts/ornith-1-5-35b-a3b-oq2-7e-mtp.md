# dotyerts/Ornith-1.5-35B-A3B-oQ2.7e-mtp

## Resumen

Ornith-1.5-35B-A3B-oQ2.7e-mtp es una cuantización en formato MLX del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario dotyerts. Se trata de una versión de precisión mixta de 2 bits (con tamaño de grupo 64) generada con la herramienta oQ de oMLX v0.6.3rc2, pensada para ejecutar el modelo en equipos Apple Silicon (Macs) mediante la librería MLX. El autor del modelo original es ornith-ai y la licencia declarada es MIT.

El modelo base pertenece a la familia qwen3_5_moe y, por su nomenclatura, emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B de parámetros totales y unos 3B activos por token, aunque los metadatos del repositorio cuantizado no verifican el recuento de parámetros. El sufijo "mtp" sugiere soporte de predicción multitoken (multi-token prediction), si bien la model card no detalla su implementación.

Su relevancia radica en la disponibilidad de una versión cuantizada de un modelo MoE de 35B con un peso de repositorio de 15,3 GB, que permite ejecutar un modelo de esta escala en memoria unificada de Mac con hardware de consumo, a costa de una cuantización agresiva a 2 bits. No obstante, el repositorio es reciente (creado en agosto de 2026), tiene un uso muy bajo (37 descargas, 0 likes) y carece de documentación sobre idiomas, contexto o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mezcla de expertos, Metadatos del repositorio) |
| Parametros totales | No disponible (el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 2 bits, precision mixta, grupo de 64 (oQ / oMLX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo base es de tipo qwen3_5_moe, una arquitectura de mezcla de expertos (MoE) del linaje Qwen 3.5. Esto implica que, por cada token, solo se activa un subconjunto de los expertos del modelo, lo que reduce el coste computacional por token frente a un transformer denso de 35B parametros. El nombre del repositorio incluye el sufijo "mtp", compatible con decodificacion mediante prediccion multitoken (multi-token prediction), aunque la model card no detalla como se entrena ni aplica esta tecnica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Asimismo, se desconoce si hubo entrenamiento con datos multilingues o de codigo. La unica innovacion tecnica documentada es el proceso de cuantizacion: la herramienta oQ de oMLX v0.6.3rc2 aplica una cuantizacion mixta de 2 bits con tamaño de grupo 64 y produce pesos en el formato MLX safetensors, optimizado para la libreria MLX de Apple.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen 3.5 MoE, sin detalle especifico en la model card.
- Generacion de codigo y matematicas: previsible por el linaje Qwen 3.5, aunque no esta confirmado en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el repositorio no lista idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon mediante MLX: confirmada por la libreria del repositorio.
- Decodificacion especulativa multitoken: sugerida por el sufijo "mtp" del nombre, sin documentacion adicional.

## Casos de uso

- Inferencia local en Macs con Apple Silicon: la version MLX de 2 bits reduce el peso a 15,3 GB, lo que hace viable cargar un MoE de 35B en memoria unificada de un Mac Studio o MacBook Pro de gama alta para tareas de generacion de texto sin conexion a la nube.
- Prototipado de aplicaciones con MLX: desarrolladores que construyen pipelines con la libreria MLX pueden integrar esta version para pruebas de rendimiento y calidad en el ecosistema Apple antes de desplegar el modelo base completo.
- Pruebas de compresion de modelos: este repositorio sirve como referencia de cuantizacion mixta de 2 bits con oQ, permitiendo comparar la degradacion de calidad frente al modelo base de mayor precision.
- Evaluacion de modelos MoE en memoria limitada: para investigadores que quieren validar el comportamiento de un modelo qwen3_5_moe bajo una compresion agresiva, este checkpoint permite medir calidad de razonamiento y coherencia con 15,3 GB de peso.
- Desarrollo de herramientas compatibles con MLX: integradores que necesitan un modelo grande de prueba para validar el soporte de formatos MLX safetensors, tokenizadores y carga de pesos en aplicaciones propias.
- Análisis de decodificacion multitoken: la nomenclatura "mtp" permite usar el checkpoint para experimentar con tecnicas de prediccion multitoken en MLX, aunque no se documenta su configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 15,3 GB de pesos en 2 bits; a esta cifra hay que sumar el espacio de contexto y la memoria de trabajo de MLX. No se proporciona una estimacion oficial.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para cargar los pesos (el formato MLX esta disenado para GPUs de Apple; no se documenta soporte en NVIDIA).
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada; la cifra concreta de memoria no esta disponible.
- Opciones de despliegue: libreria MLX; no se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| dotyerts/Ornith-1.5-35B-A3B-oQ2.7e-mtp | No verificado (~35B nominales) | No disponible | No disponible | MIT | MLX safetensors, 2 bits, 15,3 GB |
| ornith-ai/Ornith-1.5-35B-A3B | No disponible | No disponible | No disponible | MIT (según model card) | Modelo base, precision sin cuantizar |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion disponible es con el modelo base ornith-ai/Ornith-1.5-35B-A3B, del que esta version es una cuantizacion MLX de 2 bits con licencia MIT. No se dispone de datos de otros modelos de la misma categoria para comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una cuantizacion del modelo base, hereda los sesgos de este, que no estan documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la cuantizacion agresiva de 2 bits puede incrementar la degradacion de la calidad respecto al modelo base.
- Limitaciones de contexto e idioma: no disponibles; el repositorio no especifica ventana de contexto ni idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion.
- Recuento de parametros no verificado: la etiqueta del repositorio lo indica explicitamente, por lo que no debe usarse para estimar tamaño de pesos o VRAM.
- Soporte limitado: el formato MLX esta orientado a Apple Silicon; no se documenta compatibilidad con plataformas CUDA.
- Uso reducido: 37 descargas y 0 likes; sin validaciones independientes publicadas.
- Sin pipeline de inferencia definido: el campo "pipeline" del repositorio es no disponible.
- La documentacion carece de informacion sobre configuracion de "mtp", por lo que no puede asumirse que la decodificacion multitoken este activa o configurada de forma estandar.

## Enlaces

- Hugging Face: https://huggingface.co/dotyerts/Ornith-1.5-35B-A3B-oQ2.7e-mtp
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
