# Fealtyy/statetrace-qwen3.5-2b-transcoders

## Resumen

statetrace-qwen3.5-2b-transcoders es un conjunto de transcoders por capa entrenados sobre Qwen/Qwen3.5-2B, un modelo hibrido de 24 capas que combina 18 capas Gated DeltaNet con 6 capas de atencion completa. No es un modelo generativo: es un artefacto de interpretabilidad mecanistica que permite sustituir las MLP del modelo base por diccionarios dispersos de 16.384 caracteristicas JumpReLU y calcular grafos de atribucion exactos sobre modelos hibridos con estado recurrente.

Lo desarrolla Fealtyy (autoria del codigo y del paper: Madhav Bhanushali) como parte del proyecto statetrace, que extiende las tecnicas de circuit tracing del proyecto circuit-tracer al caso de modelos con atencion lineal hibrida. El problema que resuelve es concreto: los metodos de atribucion existentes asumen atencion cuadratica estandar, y los modelos hibridos con estado recurrente (Gated DeltaNet) rompen esas suposiciones. Estos transcoders permiten trazar circuitos causales a traves del estado recurrente.

El repositorio ocupa 6,4 GB y contiene los pesos de los 24 transcoders en fp32, en el formato de circuit-tracer. Es relevante para investigadores que trabajan en interpretabilidad de arquitecturas hibridas, un terreno poco cubierto por las herramientas existentes. La calidad de reconstruccion es limitada: el diccionario tiene el mismo tamano que el del modelo de 0,8B pero opera sobre un residual el doble de ancho, lo que degrada la fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transcoder por capa (encoder/decoder disperso) sobre MLP de Qwen3.5-2B; modelo base hibrido con 18 capas Gated DeltaNet y 6 de atencion completa |
| Parametros totales | no disponible (24 transcoders con W_enc y W_dec de 16384 x 2048 en fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (layer_{i}.safetensors) mas config.yaml |

## Arquitectura y entrenamiento

Cada transcoder lee la entrada de la MLP (hook mlp.hook_in) y predice su salida (mlp.hook_out) mediante 16.384 caracteristicas dispersas. Los ficheros contienen W_enc [16384, 2048], W_dec [16384, 2048], b_enc, b_dec y el umbral de activacion, todo en fp32. Se entrenaron con objetivo BatchTopK con k = 48 y una perdida AuxK para caracteristicas muertas, y se exportaron con umbrales JumpReLU. El entrenamiento uso 400 millones de tokens de FineWeb-Edu y consumio 4,9 horas con un pico de 35,9 GB de memoria en una sola GPU H200.

La innovacion tecnica esta en el propio metodo statetrace: calcula grafos de atribucion exactos para modelos hibridos, propagando atribuciones a traves del estado recurrente de las capas Gated DeltaNet, algo que las herramientas de circuit tracing convencionales no manejan. La receta es identica a la usada para los transcoders de Qwen3.5-0.8B.

## Capacidades

- Prediccion de la salida de la MLP a partir de su entrada en cada una de las 24 capas del modelo base.
- Descomposicion de activaciones en 16.384 caracteristicas interpretables por capa, con 48 activas por token de media (L0 = 48).
- Generacion de grafos de atribucion exactos sobre arquitecturas hibridas con estado recurrente.
- Trazado de circuitos (circuit tracing) mediante la sustitucion de todas las MLP del modelo.
- Integracion con la libreria statetrace (ReplacementModel, attribute) y compatibilidad con el formato de circuit-tracer.
- No realiza generacion de texto, razonamiento, codigo ni vision por si mismo: opera sobre el modelo base.

## Casos de uso

- Investigacion en interpretabilidad mecanistica de modelos hibridos: permite identificar que caracteristicas y circuitos contribuyen a una prediccion concreta en un modelo con capas Gated DeltaNet, terreno donde las herramientas estandar fallan.
- Analisis de seguridad y alineamiento: los grafos de atribucion permiten rastrear el origen de comportamientos indeseados hasta caracteristicas concretas del MLP, facilitando auditorias de modelos en produccion.
- Estudio de la interaccion entre atencion lineal y atencion completa: al disponer de transcoders en las 24 capas, se puede comparar la contribucion de las 18 capas DeltaNet frente a las 6 de atencion completa en una misma tarea.
- Depuracion de fallos de razonamiento: dado un prompt donde el modelo base falla, el grafo de atribucion ayuda a localizar las caracteristicas responsables y a disenar intervenciones.
- Docencia e investigacion academica: el ejemplo de uso incluido (atribucion sobre "The Eiffel Tower is located in the city of") sirve como caso reproducible para ensenar circuit tracing con modelos hibridos.
- Base para experimentos de edicion de modelos: las caracteristicas JumpReLU identificadas pueden servir para intervenciones de steering o ablacion sobre el modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entropia cruzada, modelo original | 2,605 |
| Entropia cruzada, 24 MLP sustituidas | 3,400 (+0,795 nats) |
| Fraccion de varianza no explicada (media por capa) | 0,301 |
| Caracteristicas activas por token (L0, media) | 48 |
| Caracteristicas muertas | 0 |
| Replacement score (42 prompts del paper) | 0,60 |
| Completeness score (42 prompts del paper) | 0,91 |
| Referencia Qwen3.5-0.8B (FVU / delta nats) | 0,230 / +0,610 |

## Requisitos de hardware

- El entrenamiento requirio 35,9 GB de pico en una H200 durante 4,9 horas; la inferencia de atribucion con grafos de hasta 8192 nodos de caracteristicas exige memoria proporcional al grafo.
- El repositorio pesa 6,4 GB en fp32; cargar los 24 transcoders requiere al menos esa cantidad de VRAM o RAM, mas la del modelo base Qwen3.5-2B.
- GPU recomendadas: H200 o A100 para grafos grandes; una RTX 4090 (24 GB) puede ser insuficiente para grafos de 8192 nodos junto con el modelo base.
- Despliegue mediante la libreria statetrace (ReplacementModel.from_pretrained y attribute); no es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de reconstruccion | Licencia |
|---|---|---|---|---|
| statetrace Qwen3.5-2B transcoders | 24 transcoders, 16384 features | no disponible | FVU 0,301; +0,795 nats | Apache-2.0 |
| statetrace Qwen3.5-0.8B transcoders | 24 transcoders, 16384 features | no disponible | FVU 0,230; +0,610 nats | Apache-2.0 |
| circuit-tracer (transcoders estandar) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La reconstruccion es mas debil que en la version de 0,8B: el diccionario mantiene 16.384 caracteristicas para un residual el doble de ancho, lo que eleva la FVU a 0,301 y la perdida a +0,795 nats.
- El replacement score de 0,60 sobre los 42 prompts del paper indica fidelidad parcial: los grafos no reproducen completamente el comportamiento del modelo original.
- No es un modelo generativo: no puede usarse para texto, codigo, vision ni ninguna tarea de inferencia directa.
- Solo se ha entrenado sobre FineWeb-Edu (400M tokens), por lo que la cobertura de caracteristicas esta sesgada hacia texto educativo en ingles.
- Los idiomas soportados no estan declarados; el sesgo del dataset de entrenamiento limita la interpretabilidad en otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero el valor practico esta en la investigacion; no hay garantias de soporte ni mantenimiento.
- El proyecto depende de la libreria statetrace y del formato de circuit-tracer; cambios en esas dependencias pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fealtyy/statetrace-qwen3.5-2b-transcoders
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Transcoder de referencia 0.8B: https://huggingface.co/Fealtyy/statetrace-qwen3.5-0.8b-transcoders
- Codigo statetrace: https://github.com/Madhav-Bhanushali/statetrace
- Formato circuit-tracer: https://github.com/safety-research/circuit-tracer
- Paper (DOI): https://doi.org/10.5281/zenodo.24715992
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
