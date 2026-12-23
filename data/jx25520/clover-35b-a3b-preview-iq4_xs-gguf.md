# jx25520/clover-35b-a3b-preview-IQ4_XS-GGUF

## Resumen

Clover-35B-A3B-Preview IQ4_XS es una cuantizacion GGUF en formato IQ4_XS del modelo base Clover-35B-A3B-Preview, un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion la publica el usuario jx25520 en Hugging Face y esta orientada a ejecucion local con llama.cpp, incluyendo compatibilidad con decodificacion especulativa automatica (`--spec-type self`).

El modelo resuelve el problema de desplegar un MoE de 35B en hardware de gama alta de consumo o estaciones compactas: el archivo pesa 18,7 GB en el repositorio, lo que permite cargarlo en GPUs con 24 GB de VRAM o en un DGX Spark. La cuantizacion se ha generado con imatrix, lo que reduce la perdida de calidad respecto a cuantizaciones sin calibracion.

Es relevante ahora porque el autor publica mediciones reproducibles de rendimiento y calidad (tool calling, QA cientifica y codigo) sobre el propio GGUF, algo poco habitual en cuantizaciones de terceros, y porque el modelo base combina razonamiento, llamadas a herramientas y generacion long-form con velocidades de decodificacion superiores a 100 tok/s en hardware de un solo nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; detalles internos no disponibles |
| Parametros totales | 34.661.350.848 (~35B) |
| Parametros activos | ~3B (segun nombre del modelo, A3B) |
| Longitud de contexto | 16.384 tokens en el ejemplo de servido (`-c 16384`); maximo nativo no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix); el autor menciona una "quant battery" con cuatro variantes en el dataset asociado |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; condiciones no detalladas) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. No se dispone de informacion sobre el numero de capas, dimensiones, numero de expertos, funcion de enrutamiento ni sobre el dataset de entrenamiento, el numero de tokens o si se aplicaron fases de RLHF o DPO.

La innovacion practica de esta publicacion es la cuantizacion IQ4_XS con imatrix, calibrada para minimizar el error de cuantizacion en un modelo MoE. Ademas, el autor valida explicitamente la decodificacion especulativa automatica de llama.cpp (`--spec-type self`), en la que el propio modelo genera y verifica borradores. Segun las mediciones publicadas, la tasa de aceptacion del borrador sube del 22% al 52% a medida que crece la longitud de salida, lo que mejora el throughput en generaciones largas (de 66 tok/s a 512 tokens hasta 129 tok/s a 8.000 tokens).

## Capacidades

- Generacion de texto en formato conversacional y ensayos de formato largo.
- Razonamiento y QA cientifica: evaluado en GPQA (50 preguntas) con un 62,0% de acierto.
- Llamadas a herramientas (tool calling / function calling): evaluado en BFCL 40 con un 72,5%.
- Generacion de codigo: evaluado en bcb40 (tarea de codigo dificil) con 2/40 aciertos.
- Razonamiento multi-paso y uso en agentes: la puntuacion BFCL indica soporte funcional de herramientas, aunque el modelo es una preview.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo de razonamiento extendido, vision o audio: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue gestionado.

## Casos de uso

- Asistente local de tool calling: con un 72,5% en BFCL 40, el modelo puede usarse como agente que decide que funcion invocar en flujos de automatizacion (calendario, busqueda, APIs internas) ejecutandose en una sola GPU de 24 GB gracias a la cuantizacion IQ4_XS.
- Generacion de documentacion tecnica long-form: el throughput medido crece con la longitud de salida (hasta 129 tok/s a 8.000 tokens) gracias a la decodificacion especulativa, lo que lo hace adecuado para redactar informes o articulos extensos en local.
- QA cientifica asistida: el 62,0% en GPQA permite usar el modelo como apoyo en revision de literatura tecnica o preguntas de dominio, siempre con verificacion humana por el riesgo de alucinacion.
- Prototipado de agentes multi-paso en investigacion: el bajo coste de inferencia del MoE (3B activos) y el soporte de `--spec-type self` en llama.cpp permiten iterar rapidamente sobre prompts y herramientas sin depender de APIs externas.
- Despliegue en estaciones compactas tipo DGX Spark: el autor reporta 100,8 tok/s en BFCL y 108,5 tok/s en GPQA con concurrencia 1 y temperatura 0, un perfil valido para entornos de desarrollo individuales.
- Evaluacion comparativa de cuantizaciones: el dataset `clover-35b-quant-battery` permite reproducir las cuatro variantes y elegir el equilibrio calidad/tamano para un caso concreto.
- Generacion de codigo asistida en local: aunque el resultado en bcb40 es bajo (2/40), puede servir para autocompletado o generacion de fragmentos simples en pipelines internos con revision posterior.

## Benchmarks y rendimiento

Mediciones del autor sobre este GGUF, en un DGX Spark con llama.cpp, `--spec-type self`, temperatura 0 y concurrencia 1:

| Suite | Puntuacion | Decodificacion media |
|---|---|---|
| BFCL 40 (tool calling) | 72,5% | 100,8 tok/s |
| GPQA 50 (QA cientifica) | 62,0% | 108,5 tok/s |
| bcb40 (codigo dificil) | 2/40 | 98,2 tok/s |

Barrido de ensayos long-form: 66 tok/s a 512 tokens de salida, 69 tok/s a 2.048 tokens y 129 tok/s a 8.000 tokens; la aceptacion del borrador especulativo pasa de 22% a 24% y 52% respectivamente.

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa aproximadamente 18,7 GB; con overhead de contexto (16K tokens) se recomienda un minimo de 22-24 GB de VRAM.
- GPU recomendadas: NVIDIA DGX Spark (hardware de referencia del autor), RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100/H100 para mayor concurrencia.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 de 24 GB con contexto moderado; en GPUs de 16 GB no entra sin offload a RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (formato GGUF compatible), y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF directamente.
- Latencia y throughput estimados: ~100 tok/s de decodificacion media en DGX Spark con decodificacion especulativa y concurrencia 1; el throughput escala con la longitud de salida hasta 129 tok/s a 8.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview IQ4_XS | 35B totales / ~3B activos | 16K en ejemplo de servido | BFCL 72,5%, GPQA 62,0%, bcb40 2/40 | other | GGUF en Hugging Face |
| Clover-35B-A3B-Preview (base) | 35B totales / ~3B activos | no disponible | no disponible en esta ficha | other | Hugging Face (modelo base) |
| Otras variantes de la quant battery del autor | 35B / ~3B | no disponible | dataset con cuatro brazos | other | dataset jx25520/clover-35b-quant-battery |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una version "preview" del modelo base: el comportamiento puede cambiar en versiones posteriores.
- El resultado en codigo dificil es bajo (2/40 en bcb40), por lo que no es adecuado como generador de codigo de produccion sin revision.
- Riesgo de alucinacion inherente a modelos de 35B en tareas de QA cientifica; el 62,0% en GPQA implica un 38% de respuestas incorrectas.
- La licencia es "other" y no se detallan condiciones; es necesario revisar la licencia del modelo base antes de uso comercial.
- Los idiomas soportados no estan declarados, por lo que el rendimiento multilingue es incierto.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en BF16; los benchmarks publicados corresponden a esta cuantizacion concreta y a un hardware especifico (DGX Spark), por lo que no son directamente extrapolables a otras configuraciones.
- El contexto maximo nativo no esta documentado; el ejemplo de servido usa 16.384 tokens.
- Concurrencia 1 en todas las mediciones: el throughput con multiples peticiones simultaneas no esta caracterizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jx25520/clover-35b-a3b-preview-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Clover/Clover-35B-A3B-Preview
- Dataset de resultados de cuantizacion: https://huggingface.co/datasets/jx25520/clover-35b-quant-battery
