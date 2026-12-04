# Harsha001/Raon-1-nano-ROCmFPX

## Resumen

Raon-1 nano ROCmFPX es una cuantizacion en formato GGUF de 8 bits del modelo Raon-1 nano desarrollado por KRAFTON AI, un modelo pequeno y bilingue (coreano e ingles) orientado a conversacion, seguimiento de instrucciones y tool calling. El modelo base cuenta con 3.185.653.961 parametros totales, de los cuales aproximadamente 1.500 millones corresponden a una tabla de embeddings por capa, lo que deja un nucleo computacional efectivo bastante menor que el nominal.

Esta publicacion concreta, firmada por el usuario Harsha001, no es una version oficial de KRAFTON. Se trata de un experimento de cuantizacion que combina pesos en formato estandar Q8_0 con 23 pesos convertidos al tipo ROCmFPX de 8 bits, seleccionados uno a uno porque su error de cuantizacion resultaba inferior al del tipo estandar. El resultado es practicamente identico en calidad al Q8_0 oficial (KL de 0.000341 frente a 0.000344) y apenas 4 MB mas pequeno, por lo que su interes practico es limitado.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta el modelo base Raon-1 nano de KRAFTON, util para despliegues ligeros en coreano e ingles; por otro, advierte de una dependencia critica, ya que el archivo requiere una rama especifica de ROCmFPX y no carga en llama.cpp estandar ni en la rama oficial de KRAFTON. El autor reconoce ademas que no lo ha probado en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); incluye cabeza de prediccion multi-token (MTP) de una capa |
| Parametros totales | 3.185.653.961 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | GGUF Q8_0 hibrido con 23 pesos en ROCmFPX 8-bit; el autor publica ademas referencias de Q6_K y Q4_K_M estandar y ROCmFPX 4-bit y 6-bit (no publicados) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `Raon-1-nano-Q8_0-ROCmFPX-mix.gguf`, 3.45 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Se sabe que es un transformer de 3.185 millones de parametros, de los cuales unos 1.500 millones pertenecen a una tabla de embeddings por capa, un diseno poco habitual que reduce el coste computacional efectivo respecto a lo que sugiere el recuento nominal. El archivo GGUF incluye una cabeza de prediccion multi-token (MTP) de una sola capa, aunque el autor indica que no la ha probado.

Tampoco se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas del modelo original. La model card de esta cuantizacion se centra exclusivamente en el proceso de cuantizacion: se parte de un Q8_0 estandar y se sustituye cada peso por su version ROCmFPX 8-bit cuando el error es menor, lo que ocurre en 23 pesos (la proyeccion de salida de atencion en 16 capas y la proyeccion down del feed-forward en 7 capas). La evaluacion se realizo con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en ingles, comparando contra un GGUF F16 (perplejidad 19.20 frente a 19.22 del archivo publicado).

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Seguimiento de instrucciones (instruction following).
- Tool calling / function calling, segun la model card del modelo base.
- Razonamiento aritmetico basico: el autor verifico en CPU con decodificacion greedy que responde correctamente a 17 x 23 = 391.
- Conocimiento factual simple: identifico Canberra como capital de Australia y respondio correctamente en coreano sobre la capital de Corea.
- Generacion de codigo basica: escribio una funcion iterativa de Fibonacci correcta en Python.
- Capacidad de prediccion multi-token (cabeza MTP incluida en el archivo, no probada).
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional bilingue coreano-ingles: el modelo puede mantener dialogos multi-turno con una ventana de hasta 32768 tokens, adecuado para aplicaciones de atencion al usuario en mercados coreano-parlantes donde se requiera un modelo ligero.
- Despliegue en hardware con recursos limitados: con 3.45 GB en Q8_0, cabe en GPUs de consumo con 8 GB o mas de VRAM, lo que permite ejecutar el modelo en estaciones de trabajo modestas o en equipos con GPU integrada.
- Pruebas de tool calling en pipelines de automatizacion: su soporte de function calling permite integrarlo en flujos donde el modelo decide que herramienta invocar, aunque conviene validar la calidad en produccion.
- Prototipado rapido de aplicaciones de IA en coreano: al ser Apache-2.0 y de tamano reducido, sirve para validar ideas antes de escalar a modelos mayores.
- Generacion de codigo asistida en entornos con restricciones de memoria: puede resolver tareas sencillas de programacion (como funciones de Fibonacci) en entornos donde no cabe un modelo mayor.
- Evaluacion comparativa de tecnicas de cuantizacion: este archivo concreto es util como referencia para estudiar el impacto de mezclar tipos de cuantizacion (Q8_0 + ROCmFPX) sobre la fidelidad respecto a F16.
- Educacion e investigacion sobre cuantizacion GGUF: el desglose de metricas KL y coincidencia de token top permite analizar el comportamiento de distintos esquemas de cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si aporta metricas de fidelidad de cuantizacion medidas con divergencia KL respecto a F16 sobre wikitext-2 en ingles:

| Variante | Tamano | KL a F16 | Mismo token top que F16 |
|---|---:|---:|---:|
| Este archivo (Q8_0 + ROCmFPX mix) | 3.45 GB | 0.000341 | 98.90% |
| Q8_0 estandar | 3.45 GB | 0.000344 | 98.95% |
| ROCmFPX 8-bit en todos los pesos principales | 3.42 GB | 0.000363 | 98.84% |
| Q6_K estandar | 2.70 GB | 0.0034 | 96.2% |
| ROCmFPX 6-bit | 2.70 GB | 0.0037 | 95.8% |
| Q4_K_M estandar | 2.13 GB | 0.0197 | 91.7% |
| ROCmFPX 4-bit (FP4) | 2.14 GB | 0.0221 | 91.2% |

La diferencia entre este archivo y el Q8_0 estandar esta dentro del margen de error de la medicion (aproximadamente ±0.000004). No se han publicado resultados de benchmarks de capacidad (razonamiento, codigo, matematicas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.5-4 GB para el archivo Q8_0 en GPU, mas el espacio para el contexto (hasta 32768 tokens incrementa el consumo de memoria KV).
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU con 8 GB o mas de VRAM es suficiente (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: requiere compilar la rama `raon-1-nano` del repositorio HarshaVardhan3002/ROCmFPX; no funciona con llama.cpp estandar ni con la rama oficial de KRAFTON. El comando de ejemplo es `llama-server -m Raon-1-nano-Q8_0-ROCmFPX-mix.gguf -ngl 99 -c 32768 --jinja`.
- Latencia y throughput: no disponibles; el autor indica explicitamente que no ha probado el modelo en hardware AMD y solicita a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raon-1 nano (KRAFTON, base) | 3.19B | No disponible | Apache-2.0 | Hugging Face, GGUFs oficiales |
| Raon-1 nano ROCmFPX (este archivo) | 3.19B | 32768 (segun ejemplo) | Apache-2.0 | Hugging Face, requiere build ROCmFPX |
| Q8_0 oficial de KRAFTON | 3.19B | No disponible | Apache-2.0 | Hugging Face (KRAFTON/Raon-1-nano-gguf) |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento con modelos de la misma categoria. La comparativa se limita a variantes del mismo modelo base; la diferencia practica entre este archivo y el Q8_0 oficial es negligible (KL practicamente identico, 4 MB menos de tamano).

## Limitaciones y advertencias

- Dependencia critica de software: el archivo no carga en llama.cpp estandar ni en la rama oficial de KRAFTON; requiere la rama `raon-1-nano` de ROCmFPX. Esto limita su portabilidad y su uso en produccion.
- No probado en hardware AMD: el autor no ha verificado velocidad ni calidad en las GPUs para las que teoricamente esta pensado el formato ROCmFPX.
- Beneficio marginal: la mejora frente al Q8_0 oficial es de 4 MB y una diferencia de KL dentro del margen de error; no justifica la dependencia de una rama no oficial.
- Cabeza MTP no probada: el archivo incluye una cabeza de prediccion multi-token de una capa cuyo comportamiento no ha sido validado.
- Evaluacion limitada al ingles: las metricas KL se calcularon sobre wikitext-2 en ingles, por lo que no dicen nada sobre el rendimiento en coreano ni en tool calling.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; no se han publicado evaluaciones de factualidad.
- Sesgos: no documentados en la informacion disponible.
- Cobertura linguistica reducida: solo coreano e ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero al ser una cuantizacion no oficial conviene verificar la trazabilidad y los terminos del modelo base.
- No es una release oficial: todos los creditos del modelo corresponden a KRAFTON AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Raon-1-nano-ROCmFPX
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- GGUFs oficiales de KRAFTON: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Repositorio ROCmFPX (rama raon-1-nano): https://github.com/HarshaVardhan3002/ROCmFPX/tree/raon-1-nano
