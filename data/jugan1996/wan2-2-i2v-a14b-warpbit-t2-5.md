# Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5

## Resumen

Wan2.2-I2V-A14B-WarpBit-T2.5 es una version cuantizada del modelo Wan2.2-I2V-A14B-Diffusers, un modelo de generacion de video a partir de imagen (image-to-video) desarrollado por Wan-AI. Se trata de una arquitectura DiT (Diffusion Transformer) con estructura MoE dual de dos bloques de 14B parametros cada uno, lo que suma aproximadamente 27B parametros totales. Esta variante concreta ha sido publicada por el usuario Jugan1996 bajo el esquema de cuantizacion denominado WarpBit v0.6 en su modo nativo `v6_f2_x10`.

El proposito de esta publicacion es reducir drasticamente el espacio en disco del modelo original mediante una cuantizacion agresiva data-free, sin calibracion ni destilacion. El resultado son dos ficheros safetensors de aproximadamente 4.489 GiB cada uno (8.978 GiB en total) que contienen los dos transformadores del modelo, con una media ponderada de bits por peso de 2.698 y un RMSE ponderado declarado del 23.812% para el primer transformador y del 23.811% para el segundo.

Es relevante ahora porque permite ejecutar un modelo de generacion de video de gran tamano en hardware con menos VRAM que el modelo original en precision completa, a costa de una perdida de fidelidad cuantificada por el autor. La ficha se limita a los datos publicados; no se dispone de informacion sobre la licencia, los idiomas ni los resultados cualitativos de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) MoE dual, dos transformadores de 14B |
| Parametros totales | 14.288.901.184 por transformador (aprox. 27B en total) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v6 (`v6_f2_x10`), rotacion `f2_chirp`, 4 bits en f2, 2.25 bits nominales por peso, 2.698 bits efectivos totales |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`warpbit_dit_v6`, shard unico por transformador) |

## Arquitectura y entrenamiento

El modelo base es Wan2.2-I2V-A14B, un modelo de difusion para generacion de video condicionada por imagen. La arquitectura es un Diffusion Transformer con dos bloques MoE de 14B parametros cada uno (`transformer` y `transformer_2`), lo que da un total aproximado de 27B. Cada transformador contiene 14.288.901.184 parametros, de los cuales 14.050.918.400 (98.33%) han sido cuantizados, distribuidos en 400 capas lineales cuantizadas y 695 tensores protegidos sin cuantizar.

Esta version no ha sido reentrenada ni destilada: es una cuantizacion post-entrenamiento en modo data-free (`v6_f2_x10`), sin calibracion ni datos de calibracion. La tecnica aplicada es WarpBit v6, que combina una rotacion de pesos `f2_chirp` con cuantizacion de 4 bits en la componente f2 y un presupuesto nominal de 2.25 bits por peso. El proceso declaro un tiempo de cuantizacion de 397.73 s para el primer transformador y 386.64 s para el segundo. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video), heredada del modelo base Wan2.2-I2V-A14B.
- Generacion de secuencias de video mediante difusion con arquitectura DiT y MoE dual.
- Capacidad de ejecucion con menor huella de memoria que el modelo original gracias a la cuantizacion a 2.698 bits efectivos por peso.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la unica capacidad documentada es la generacion de video condicionada por imagen.

## Casos de uso

- Prototipado de image-to-video en equipos con VRAM limitada: al reducir el peso de los transformadores a unos 8.978 GiB en total, permite probar el pipeline de Wan2.2 en GPUs de gama alta de consumo o en estaciones de trabajo con menos memoria que las necesarias para el modelo completo.
- Generacion de clips cortos para previsualizacion creativa: util para animar storyboards o conceptos estaticos antes de producir el render final con el modelo sin cuantizar.
- Investigacion sobre cuantizacion extrema en modelos de difusion: sirve como referencia reproducible del esquema WarpBit v6 con RMSE declarado, para comparar tecnicas de cuantizacion data-free en DiT.
- Pruebas de integracion con pipelines Diffusers: el formato safetensors y la estructura de dos transformadores permiten cargar el modelo en entornos que ya usan Wan2.2-I2V-A14B-Diffusers.
- Evaluacion de degradacion perceptual: util para medir como afecta un RMSE ponderado del 23.8% a la calidad del video generado frente al modelo original.
- Despliegue en entornos de demostracion o docencia: permite mostrar generacion de video con un modelo de 27B en hardware mas asequible, asumiendo la perdida de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es el RMSE ponderado de la cuantizacion: 23.814% para `transformer` y 23.811% para `transformer_2`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el peso de los dos transformadores cuantizados suma 8.978 GiB, a lo que hay que anadir el resto de componentes del pipeline (VAE, text encoder, activaciones) no incluidos en este repo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de pesos (8.978 GiB solo en transformadores) sugiere que no cabe en GPUs de 8-12 GB y requeriria al menos 16-24 GB, pero este dato no esta confirmado por el autor.
- Opciones de despliegue: no disponible; el formato `warpbit_dit_v6` es propio y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-WarpBit-T2.5 | aprox. 27B (2x14B) | no disponible | safetensors WarpBit v6 (2.698 bits efectivos) | no disponible | Hugging Face (Jugan1996) |
| Wan2.2-I2V-A14B-Diffusers (original) | aprox. 27B (2x14B) | no disponible | safetensors (precision original) | no disponible | Hugging Face (Wan-AI) |
| Otras cuantizaciones de Wan2.2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de fidelidad cuantificada con un RMSE ponderado del 23.812% y 23.811% en cada transformador, lo que previsiblemente degrada la calidad del video generado respecto al modelo original.
- El esquema WarpBit v6 es propietario y su formato `warpbit_dit_v6` no es estandar; la compatibilidad con herramientas de inferencia habituales no esta documentada.
- La licencia no esta indicada, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- No se documentan los idiomas soportados ni sesgos conocidos.
- El repo solo contiene los dos transformadores cuantizados; faltan VAE, text encoder y demas componentes necesarios para un pipeline funcional completo.
- Riesgo de alucinacion visual y artefactos: no cuantificado por el autor; el RMSE elevado sugiere posibles artefactos en la generacion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- No hay resultados de benchmarks ni evaluaciones cualitativas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Wan2.2-I2V-A14B-WarpBit-T2.5
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
