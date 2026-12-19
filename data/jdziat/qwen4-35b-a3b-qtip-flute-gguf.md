# jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF

## Resumen

`jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF` es una coleccion de builds GGUF de precision mixta derivadas de `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura Mixture-of-Experts (MoE) con 256 expertos y aproximadamente 41,7 mil millones de parametros totales (de ahi el sufijo 35B-A3B, que indica unos 3B de parametros activos por token). El autor, jdziat, ha aplicado un post-entrenamiento completo en BF16 (SFT con todos los parametros descongelados) seguido de RLVR con razonamiento de cadena larga (Clipped DAPO con enmascarado de secuencias excesivamente largas y ancla KL aguas arriba), y despues ha generado cuatro cuantizaciones GGUF que conservan los 256 expertos sin podar.

El interes practico de esta ficha es la combinacion de tecnicas de compresion agresivas: FLUTE 4-bit con SVDQuant, QTIP 2-bit con SpQR, expertos "super" en Q8_0 y offload de la tabla de embeddings por capa (PLE) a RAM del sistema, lo que permite ejecutar el modelo en GPUs de 16 GB (build QTIP 2-bit, unos 11,0 GiB de pesos en VRAM) o de 24-32 GB (build FLUTE 4-bit, unos 21,0 GiB). Incluye ademas una cabeza especulativa MTP emparejada de 1,18 GiB.

La relevancia actual reside en que demuestra que un MoE de ~42B parametros puede servirse en hardware de consumo manteniendo rendimiento competitivo en generacion de codigo (hasta 63,0 % en LiveCodeBench v6 en la variante Q6_K con esfuerzo `xhigh` y contexto de 40K). La contrapartida es que requiere un runtime especifico, Newt, porque `llama.cpp` upstream no soporta estos formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con 256 expertos y Multi-Token Prediction (MTP); runtime `qwen4exp` en Newt |
| Parametros totales | 41.708.381.792 (~41,7B) |
| Parametros activos | ~3B (segun la nomenclatura A3B del modelo base; cifra exacta no disponible) |
| Longitud de contexto | 40.960 tokens en los ejemplos de despliegue (`-c 40960`); contexto nativo maximo del modelo base no disponible |
| Tipos de cuantizacion | Q6_K (imatrix), FLUTE 4-bit + SVDQuant r=16, Q4_K (imatrix), QTIP 2-bit + SpQR; densos en Q8_0/Q6_K; expertos super en Q8_0; cabeza MTP en Q4_K_M |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos, de los que se activa un subconjunto por token (aproximadamente 3B de parametros activos sobre 41,7B totales). Una peculiaridad estructural de Qwen4 es la tabla de embeddings por capa (Per-Layer Embedding, PLE), un lookup de n-gramas de unos 11,6 GiB que en estos builds se almacena dentro del GGUF y que Newt puede descargar a RAM del sistema, reduciendo de forma sustancial la huella de pesos en VRAM.

El post-entrenamiento se describe en dos etapas: SFT completo en BF16 con todos los parametros descongelados, cubriendo codigo multilingue, depuracion, razonamiento de cadena larga y tool calling; y despues RLVR con Clipped DAPO, enmascarado de trazas demasiado largas y una ancla KL al modelo previo. La cuantizacion posterior emplea tecnicas especificas por build: FLUTE 4-bit con SVDQuant de rango 16 y top-4 expertos super en Q8_0; QTIP 2-bit con SpQR y top-4 expertos super en Q8_0; y Q6_K/Q4_K con matrices de importancia (imatrix) y densos "curados" en Q6_K. La cabeza MTP habilita decodificacion especulativa emparejada (`-md`).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con modo de razonamiento configurable por nivel de esfuerzo (`off`, `low`, `high`, `xhigh`).
- Generacion y depuracion de codigo en varios lenguajes, con rendimiento medido en HumanEval, HumanEval+, MBPP, MBPP+ y LiveCodeBench v6.
- Razonamiento matematico (MATH-500) y resolucion de problemas de competicion con trazas largas (hasta 40K tokens en `xhigh_40k`).
- Tool calling / function calling, segun la descripcion de la etapa de SFT.
- Decodificacion especulativa mediante cabeza MTP emparejada, con ganancia de velocidad en decodificacion.
- Offload automatico de la tabla PLE a RAM del sistema para reducir el uso de VRAM.
- No se mencionan capacidades de vision, audio ni agentes multi-paso explicitas en la informacion disponible.

## Casos de uso

- Asistente de programacion en estacion de trabajo con GPU de 24 GB: el build FLUTE 4-bit (~21,0 GiB de pesos en VRAM con PLE en CPU) ofrece 98,2 % en HumanEval en esfuerzo `high` y 54,0 % en LiveCodeBench en `low`, suficiente para autocompletado, explicacion de codigo y refactorizacion interactiva.
- Servicio de generacion de codigo en produccion con GPU de 32-48 GB: el build Q6_K (~27,3 GiB) alcanza 63,0 % en LiveCodeBench v6 con `xhigh_40k` y 95,7 %/90,2 % en HumanEval/HE+, adecuado para pipelines de CI/CD que generan parches o tests a partir de descripciones e issues.
- Razonamiento matematico y resolucion de problemas de competicion: MATH-500 en torno al 93,0 % en FLUTE4 y Q6_K, y 91,0 % en QTIP2 con esfuerzo `low`, util para tutoria automatica o generacion de soluciones paso a paso.
- Despliegue en hardware de consumo de 16 GB: el build QTIP 2-bit (~11,0 GiB con PLE en CPU) permite servir el modelo en una GPU de 16 GB con 46,0 % en LiveCodeBench y 91,0 % en MATH-500 a esfuerzo `low`, apropiado para prototipos, demos y entornos de desarrollo local.
- Generacion de codigo asistida con tool calling: la etapa de SFT cubre tool calling, de modo que el modelo puede invocar funciones externas (ejecucion de tests, consulta de APIs) dentro de un bucle de agente controlado por el orquestador.
- Atencion al cliente y soporte tecnico bilingue (ingles/chino): con contexto de hasta 40.960 tokens puede mantener conversaciones multi-turno con historial extenso y documentacion adjunta.
- Aceleracion de inferencia mediante decodificacion especulativa: emparejando cualquiera de los builds con la cabeza MTP `Q4_K_M` (1,18 GiB, ~1,4 GiB adicionales de VRAM) se reduce la latencia de decodificacion en servidores `llama-server` de Newt.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes sobre el conjunto de evaluacion indicado):

| Build | Esfuerzo | LiveCodeBench v6 | HumanEval / HE+ | MBPP / MBPP+ | MATH-500 | PPL held-out |
|---|---|---|---|---|---|---|
| 256E-Q6_K-RLVR | xhigh_40k | 63,0 % (Hard 39,1 %) | 95,7 % / 90,2 % | 94,4 % / 78,8 % | 93,0 % | no disponible |
| 256E-Q6_K-RLVR | off | 36,0 % | no disponible | no disponible | no disponible | no disponible |
| 256E-FLUTE4-RLVR | low | 54,0 % | 96,3 % / 89,6 % | no disponible | 93,0 % | 3,2186 |
| 256E-FLUTE4-RLVR | high | no disponible | 98,2 % / no disponible | no disponible | 93,0 % | 3,2186 |
| 256E-FLUTE4-RLVR | xhigh_40k | 60,0 % (Easy 100 %) | no disponible | no disponible | 93,0 % | 3,2186 |
| 256E-Q4_K-RLVR | no especificado | no disponible | no disponible | no disponible | no disponible | 3,1004 |
| 256E-QTIP2-SE4-RLVR | low | 46,0 % (Easy 95,7 %) | 90,2 % / 85,4 % | 90,5 % / 76,7 % | 91,0 % | 3,0237 |

Comparaciones declaradas por el autor frente al build stock `UD-Q4_K_XL`: Q6_K iguala el rendimiento global en LiveCodeBench y lo supera en Hard (39,1 % frente a 34,8 %) y en `off` (36,0 % frente a 34,0 %); FLUTE4 supera al stock en `effort=low` en HumanEval/HE+ (96,3 %/89,6 % frente a 95,7 %/88,4 %) y en LiveCodeBench (54,0 % frente a 52,0 %).

## Requisitos de hardware

- VRAM estimada para pesos en GPU (con tabla PLE descargada a RAM del sistema): ~11,0 GiB para QTIP2, ~19,6 GiB para Q4_K, ~21,0 GiB para FLUTE4 y ~27,3 GiB para Q6_K. La cabeza MTP anade ~1,4 GiB.
- La tabla PLE ocupa unos 11,6 GiB y reside en el GGUF; Newt la descarga a RAM del sistema cuando es necesario, por lo que hay que prever esa cantidad de RAM adicional.
- GPU de 16 GB: solo el build QTIP2 entra con holgura. GPU de 24 GB: Q4_K y FLUTE4 caben con margen; QTIP2 puede cargarse integramente en VRAM. GPU de 32-48 GB: Q6_K es el build recomendado.
- No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion disponible; la recomendacion del autor se expresa unicamente en funcion de la VRAM.
- Opciones de despliegue: exclusivamente Newt (repositorio `github.com/jdziat/newt`, con binarios en Releases), que expone `newt check` para verificar encaje de hardware y `llama-server` con soporte de `-md` para decodificacion especulativa. `llama.cpp` upstream no soporta estos formatos.
- Latencia y throughput: no disponibles. La model card solo indica que la cabeza MTP acelera la decodificacion sin cuantificar el factor de mejora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock `UD-Q4_K_XL`) | ~41,7B totales / ~3B activos | no disponible | LCB v6 ~52,0 % en `low`; HE 95,7 % | Apache-2.0 | GGUF estandar, compatible con llama.cpp |
| Qwen4-35B-A3B-256E-FLUTE4-RLVR (este repo) | ~41,7B totales / ~3B activos | 40.960 tokens (ejemplo) | LCB v6 54,0 % en `low`, 60,0 % en `xhigh_40k`; HE 98,2 % en `high` | Apache-2.0 | GGUF no estandar, requiere Newt |
| Qwen4-35B-A3B-256E-QTIP2-SE4-RLVR (este repo) | ~41,7B totales / ~3B activos | 40.960 tokens (ejemplo) | LCB v6 46,0 %; MATH-500 91,0 % | Apache-2.0 | GGUF no estandar, requiere Newt |

No se dispone de datos de otros modelos MoE comparables (por ejemplo de la familia Qwen3 o DeepSeek) en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio Qwen4-35B-A3B.

## Limitaciones y advertencias

- Dependencia de runtime: los builds usan la arquitectura `qwen4exp` con kernels de FLUTE 4-bit + SVDQuant, QTIP 2-bit + SpQR, expertos super Q8_0, offload PLE y MTP. `llama.cpp` upstream no los soporta; sin Newt actualizado el modelo no es ejecutable.
- El build QTIP2 en 2 bits degrada el rendimiento en esfuerzos altos: el autor advierte de que trazas muy largas (18K+ tokens) aumentan la tasa de truncamiento, por lo que recomienda no usar `high`/`xhigh` sin limite en esa variante.
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos de lenguaje, no cuantificado en la model card; los benchmarks de codigo y matematicas no miden fidelidad factual.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Licencia Apache-2.0 en el modelo base y en este repo, permisiva para uso comercial; sin embargo, las dependencias del runtime Newt y las tecnicas de cuantizacion (SVDQuant, SpQR, QTIP) pueden tener condiciones propias que conviene revisar antes de produccion.
- El repositorio ocupa 249,6 GB, aunque cada archivo individual va de 1,18 GiB a 38,98 GiB; hay que descargar solo el build necesario.
- Los datos de benchmarks proceden del propio autor del repo y no de una evaluacion independiente.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/Qwen4-35B-A3B-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Newt: https://github.com/jdziat/newt
- Binarios de Newt: https://github.com/jdziat/newt/releases
