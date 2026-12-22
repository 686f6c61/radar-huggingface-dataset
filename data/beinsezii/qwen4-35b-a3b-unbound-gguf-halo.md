# Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO

## Resumen

Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO es una cuantizacion GGUF de tipo mixto (receta propia denominada HALO) del modelo nokeepai/Qwen4-35B-A3B-Unbound, un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4 con 35B de parametros en la denominacion comercial y 56.376.690.560 parametros totales segun los metadatos del Hub. Lo publica el usuario Beinsezii y se distribuye bajo licencia MIT, con actualizacion en diciembre de 2026 y 3.804 descargas acumuladas.

El objetivo declarado de esta variante no es mejorar el modelo base, sino ofrecer una cuantizacion optimizada para la relacion calidad/velocidad en sistemas con 128 GiB de memoria unificada, como un Strix Halo, y potencialmente tambien en plataformas tipo DGX Spark. El autor compara la receta HALO frente a una cuantizacion homogenea Q8_0 y reporta reducciones de divergencia KL de entre el 9 % y el 22 % segun el percentil y la longitud de contexto, a costa de una perdida de velocidad de generacion de aproximadamente el 10 % en el peor caso (batch 1).

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano con contexto muy largo (hasta 256k en las mediciones del autor) en hardware de memoria unificada, manteniendo una fidelidad numerica superior a Q8_0 sin aumentar el tamano del repositorio. La ficha describe tanto el modelo base como las caracteristicas especificas de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen4; la nomenclatura "A3B" indica Mixture of Experts con aproximadamente 3B de parametros activos) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B en la denominacion comercial |
| Parametros activos | ~3B (segun la nomenclatura "A3B" del nombre; cifra exacta no disponible) |
| Longitud de contexto | no disponible en la model card; las mediciones del autor llegan hasta 256k tokens |
| Tipos de cuantizacion | GGUF con receta mixta HALO (tipos de tensor por capa detallados en `tensor_types.txt`); comparativa frente a Q8_0 homogeneo |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 277,7 GB |
| Version actual | v2.0 (etiquetas historicas v1.0 a v1.4 disponibles) |
| Pipeline | no disponible |
| Compatibilidad | endpoints_compatible, conversational |

## Arquitectura y entrenamiento

El modelo base es nokeepai/Qwen4-35B-A3B-Unbound, un modelo de la familia Qwen4 con arquitectura Mixture of Experts: el sufijo "A3B" indica aproximadamente 3.000 millones de parametros activos por token sobre un total de 56.376.690.560 parametros. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineamiento.

La contribucion tecnica de esta ficha es la receta de cuantizacion HALO desarrollada por Beinsezii. Se trata de una asignacion heterogenea de tipos de tensor por capa (documentada en `tensor_types.txt`) que busca minimizar la divergencia KL respecto al modelo de referencia en lugar de aplicar un formato uniforme como Q8_0. El autor reporta que, con la misma huella de memoria, HALO reduce la KLD media un 18 % a 8k de contexto y un 17 % a 64k, y mejora el percentil 99,9 de KLD un 9 % a 8k y un 18 % a 64k. La tasa de coincidencia de top-p se mantiene en torno al 97 % en ambos formatos.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del Hub.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base Qwen4, aunque la model card no las detalla.
- Soporte de contexto largo: las mediciones del autor cubren ventanas de 4k, 16k, 64k y 256k tokens, lo que evidencia capacidad de procesar contextos extensos.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Tool calling, function calling, modo thinking o capacidades de vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con memoria unificada: el modelo esta optimizado para sistemas de 128 GiB como Strix Halo, donde la asignacion mixta de tipos de tensor permite cargar los 277,7 GB del repositorio (o una seleccion de sus ficheros) con una fidelidad superior a Q8_0.
- Analisis de documentos extensos: con contexto medido hasta 256k tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, manteniendo una KLD de 4,386 en el percentil 99,9 a 64k.
- Asistentes conversacionales de larga duracion: la etiqueta `conversational` y la estabilidad numerica en contextos largos lo hacen adecuado para sesiones multi-turno donde el historial crece progresivamente.
- Despliegue en DGX Spark y plataformas similares: el autor indica explicitamente que la receta puede ser beneficiosa en sistemas con caracteristicas de memoria comparables a Strix Halo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye una tabla de KLD y throughput frente a Q8_0 que sirve como referencia reproducible para ingenieros que calibran recetas de cuantizacion propias.
- Servicio de inferencia con multiples peticiones paralelas: el autor documenta que con `--spec-draft-n-max` y `--parallel` el batch efectivo de generacion crece, reduciendo a la mitad la penalizacion de velocidad de HALO frente a Q8_0.
- Experimentacion con decodificacion especulativa: la menor KLD se traduce, segun el autor, en una tasa de aceptacion de drafts ligeramente superior, lo que puede compensar parcialmente el coste de la cuantizacion mixta.

## Benchmarks y rendimiento

Los unicos datos publicados son las mediciones del autor comparando HALO frente a Q8_0 homogeneo en su propio sistema (Strix Halo 128 GiB), con llama-bench y batch de generacion 1:

| Metrica | Contexto | Q8_0 | HALO | Delta HALO vs Q8_0 |
|---|---|---|---|---|
| Mean KLD (menor es mejor) | 8k | 0,011 | 0,009 | -18 % |
| Mean KLD | 64k | 0,029 | 0,024 | -17 % |
| 90 % KLD | 8k | 0,019 | 0,016 | -16 % |
| 90 % KLD | 64k | 0,023 | 0,018 | -22 % |
| 99 % KLD | 8k | 0,163 | 0,133 | -18 % |
| 99 % KLD | 64k | 0,318 | 0,257 | -19 % |
| 99,9 % KLD | 8k | 0,805 | 0,735 | -9 % |
| 99,9 % KLD | 64k | 5,33 | 4,386 | -18 % |
| Top P Same % (mayor es mejor) | 8k | 96,8 | 97,1 | +0 % |
| Top P Same % | 64k | 96,7 | 97,0 | +0 % |
| PP b2048 T/S (mayor es mejor) | 4k | 1252,5 | 1230,6 | -2 % |
| PP b2048 T/S | 16k | 1129,9 | 1098,7 | -3 % |
| PP b2048 T/S | 64k | 969,2 | 975,8 | +1 % |
| PP b2048 T/S | 256k | 705,9 | 701,7 | -1 % |
| TG b1 T/S (mayor es mejor) | 4k | 35,4 | 31,4 | -11 % |
| TG b1 T/S | 16k | 34,7 | 30,9 | -11 % |
| TG b1 T/S | 64k | 32,3 | 29,0 | -10 % |
| TG b1 T/S | 256k | 25,3 | 23,2 | -8 % |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo ocupa 277,7 GB, por lo que la carga de todos los ficheros requiere al menos esa cantidad de memoria mas overhead del runtime. La receta esta disenada para sistemas de 128 GiB de memoria unificada, lo que implica que en esos equipos se cargan subconjuntos o variantes del repositorio, no necesariamente todos los ficheros.
- GPU recomendadas: el autor cita explicitamente Strix Halo (128 GiB) y DGX Spark como plataformas objetivo. No se mencionan A100, H100 ni RTX 4090.
- Consumer GPU: no disponible. Con 56.376.690.560 parametros totales, el modelo no cabe en GPUs de consumo convencionales de 24 GB ni en configuraciones multi-GPU de gama alta sin cuantizaciones mucho mas agresivas que las descritas.
- Opciones de despliegue: llama.cpp / llama-bench (el autor usa llama-bench para las mediciones), y por extension cualquier runtime compatible con GGUF (Ollama, llama-server). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados.
- Throughput medido por el autor (Strix Halo, batch 1): prompt processing de 1.230,6 T/s a 4k y 701,7 T/s a 256k; generacion de 31,4 T/s a 4k y 23,2 T/s a 256k. Con batch efectivo mayor (por ejemplo `(1 + 3) * 2 = 8` usando `--spec-draft-n-max 3` y `--parallel 2`) la penalizacion de velocidad frente a Q8_0 se reduce aproximadamente a la mitad, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO | 56,4B totales (~3B activos) | hasta 256k medidos | GGUF (receta mixta HALO) | MIT | Cuantizacion optimizada para Strix Halo 128 GiB; KLD inferior a Q8_0 |
| nokeepai/Qwen4-35B-A3B-Unbound | 56,4B totales (~3B activos) | no disponible | no disponible (modelo base) | no disponible | Modelo original sin cuantizar; fuente de esta derivacion |
| Cuantizacion Q8_0 homogenea del mismo modelo base | 56,4B totales (~3B activos) | hasta 256k medidos | GGUF Q8_0 | MIT (derivada) | Referencia de comparacion del autor; KLD entre 9 % y 22 % superior a HALO y TG hasta 11 % mas rapido |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinacion ni limitaciones idiomaticas del modelo base.
- El campo de idiomas del Hub esta vacio, por lo que no hay garantia documentada de soporte multilingue.
- La cuantizacion HALO introduce una perdida de velocidad de generacion de entre el 8 % y el 11 % frente a Q8_0 en batch 1; el autor recomienda usar otra cuantizacion Q8 si esa perdida es inaceptable.
- El autor describe la receta como optimizada para Strix Halo 128 GiB; el rendimiento en otras plataformas (DGX Spark y similares) es una expectativa declarada, no una medicion publicada.
- El repositorio ocupa 277,7 GB, lo que exige almacenamiento considerable y complica la distribucion en entornos con cuotas.
- El autor mantiene las versiones como etiquetas sobre el mismo repositorio en lugar de crear repositorios nuevos, lo que puede dificultar la reproducibilidad si no se fija explicitamente la etiqueta (`v2.0`, `v1.4`, etc.).
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original nokeepai/Qwen4-35B-A3B-Unbound antes de uso comercial, ya que su licencia no aparece en la informacion proporcionada.
- No hay informacion sobre tool calling, function calling, modo de razonamiento ni capacidades multimodales, por lo que no deben asumirse en produccion sin verificacion previa.
- Las mediciones de KLD y throughput provienen de un unico sistema y un unico metodo (llama-bench), sin validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Etiqueta v2.0: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v2.0
- Etiqueta v1.4: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v1.4
- Etiqueta v1.3: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v1.3
- Etiqueta v1.2: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v1.2
- Etiqueta v1.1: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v1.1
- Etiqueta v1.0: https://huggingface.co/Beinsezii/Qwen4-35B-A3B-Unbound-GGUF-HALO/tree/v1.0
- Receta de tipos de tensor: `tensor_types.txt` en la raiz del repositorio
