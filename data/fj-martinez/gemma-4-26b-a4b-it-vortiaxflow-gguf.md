# FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF

## Resumen

Gemma 4 26B-A4B Vortiax Flow GGUF es un reempaquetado del modelo Gemma 4 26B-A4B de Google, en la cuantización dinámica UD-IQ2_XXS publicada por Unsloth, preparado específicamente para ejecutarse en iPhone mediante Vortiax Flow, un fork de llama.cpp que transmite los expertos MoE desde el SSD del dispositivo. El autor del reempaquetado es FJ-Martinez, y el modelo se presenta como la base del asistente privado Zion, que ejecuta modelos de lenguaje íntegramente en el teléfono.

El problema que resuelve es concreto: un modelo MoE de aproximadamente 26 000 millones de parámetros totales y unos 4000 millones activos no cabe en la memoria que iOS concede a una aplicación, incluso cuantizado a 10,24 GB. La solución consiste en mantener residentes en GPU unos 1,4 GB de pesos y una caché de aproximadamente 3,7 GB de expertos (61 de los 128 expertos por capa), leyendo el resto desde el SSD bajo demanda. El resultado declarado es de hasta 34,9 tokens por segundo en un iPhone 18 Pro Max con 12 GB de RAM y chip A20 Pro, funcionando completamente sin conexión.

La relevancia actual radica en que demuestra un patrón viable para inferencia MoE en dispositivos con memoria restringida: reordenación de tensores, poda de la cabeza de salida y predictores aprendidos de expertos que permiten precargar desde el SSD antes de que la GPU los solicite. No obstante, el formato es propietario y requiere el motor Vortiax Flow; no funciona con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (30 capas, todas MoE: 128 expertos con 8 activos mas un MLP denso por capa; 25 capas de atencion de ventana deslizante de 1024 tokens y 5 capas de atencion global) |
| Parametros totales | 25 750 421 970 (~26B) |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible (la model card solo detalla ventanas de atencion internas de 1024 tokens en 25 capas) |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (sin recuantizar); predictores en f16 convertidos a q8_0 al cargar |
| Idiomas soportados | no disponible; con la cabeza de salida podada el modelo no puede escribir chino, japones ni cirilico |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo `gemma-4-26B-A4B-it-UD-IQ2_XXS-VortiaxFlow.gguf`, 10 238 722 048 bytes); predictores tambien en VPR1/VPT1 y safetensors f16 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B de Google, un transformer con arquitectura de mezcla de expertos en las 30 capas: cada capa contiene 128 expertos enrutados de los que se activan 8, mas un MLP denso. La atencion combina 25 capas con ventana deslizante de 1024 tokens y 5 capas de atencion global, un esquema de atencion hibrida que reduce el coste de contexto largo. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este reempaquetado es el formato Vortiax Flow. Los tensores se reordenan para colocar primero los residentes y al final los expertos enrutados, conservando los mismos bytes que el GGUF original de Unsloth. Se anade una copia podada de la cabeza de salida (`output.kept`) que conserva 166 797 de los 262 144 tokens (escritura latina, ASCII, simbolos, puntuacion, emoji, los 256 tokens de byte y los especiales), reduciendo memoria y tiempo por token; la cabeza completa sigue en el archivo y se activa con `LLAMA_VOCAB_FULL_HEAD=1`. Ademas, se incorporan cuatro predictores aprendidos de expertos almacenados como tensores `I8`: `vx.pred.n1` (expertos de la capa siguiente, 19,9 MiB), `vx.pred.n2` (dos capas por delante, 19,3 MiB), `vx.pred.l0` (capas 0-2 del token siguiente desde la ultima capa actual, 2,1 MiB) y `vx.pred.token` (las mismas capas desde el embedding del token muestreado, 4,1 MiB). Se entrenaron sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo de la aplicacion; el predictor de capa siguiente alcanza un 87,0 % de acierto en el top-8 frente al 70,0 % de reutilizar el enrutador.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia de la aplicacion.
- Razonamiento y respuesta a instrucciones heredados del modelo instruct de Google (Gemma 4 26B-A4B-it).
- Eficiencia MoE: solo ~4B parametros activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Ejecucion completamente offline en dispositivo, sin llamadas a servicios externos.
- Salida identica token a token a la ruta de streaming simple de llama.cpp, segun las comprobaciones del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas por la cabeza podada; no puede escribir chino, japones ni cirilico salvo que se active la cabeza completa.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal privado en iPhone: el modelo se ejecuta integramente en el dispositivo, sin enviar conversaciones a la nube, adecuado para usuarios que requieren confidencialidad total. Es el caso real de Zion, el asistente que usa esta build.
- Generacion de texto offline en movilidad: redaccion de correos, resumenes y respuestas en entornos sin conectividad (vuelos, zonas rurales), con 34,9 tok/s de generacion declarados en hardware de 2026.
- Chat multi-turno con contexto moderado: los 2 272 tokens de prompt procesados a 303 tok/s de prefill y 7,49 s hasta el primer token permiten conversaciones con historial sin esperas excesivas.
- Prototipado de inferencia MoE en dispositivos: el formato y los predictores publicados en `predictors/` permiten estudiar y reentrenar el streaming de expertos para otras aplicaciones moviles.
- Investigacion sobre precarga de expertos: los predictores con 87,0 % de acierto top-8 sirven como referencia para tecnicas de prefetch en arquitecturas MoE con memoria limitada.
- Despliegue de un modelo de ~26B en hardware consumer movil: demuestra que un MoE de este tamano puede ejecutarse con 1,4 GB residentes y 3,7 GB de cache de expertos, abriendo la puerta a aplicaciones que antes exigian servidor.
- Evaluacion comparativa de cuantizaciones IQ2_XXS: util para medir la calidad real de UD-IQ2_XXS en tareas conversacionales sobre hardware restringido.

## Benchmarks y rendimiento

Datos de velocidad medidos por el autor en un iPhone 18 Pro Max (12 GB, A20 Pro) el 2026-12-10, con decodificacion greedy y generacion medida sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 74 tokens | 114 tok/s | 0,65 s | 34,9 tok/s |
| 742 tokens | 270 tok/s | 2,75 s | 32,5 tok/s |
| 2 272 tokens | 303 tok/s | 7,49 s | 31,8 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,4 GB de pesos residentes en GPU mas ~3,7 GB de cache de expertos (61 de 128 expertos por capa); el resto del archivo de 10,24 GB permanece en el SSD y se lee bajo demanda.
- Almacenamiento: al menos 10,24 GB libres para el GGUF, mas espacio para la cache.
- GPU recomendadas: el autor solo documenta iPhone 18 Pro Max con A20 Pro y 12 GB. Para escritorio o servidor no se proporcionan datos; el autor remite al GGUF original de Unsloth.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras tarjetas; el formato no es compatible con llama.cpp estandar.
- Opciones de despliegue: exclusivamente Vortiax Flow (fork de llama.cpp con streaming de expertos desde SSD). llama.cpp estandar no soporta los tensores `vx.pred.*` porque no forman parte de la arquitectura `gemma4`. vLLM, Ollama y TGI no estan soportados.
- Latencia y throughput: prefill de 114 a 303 tok/s segun longitud de prompt; time to first token de 0,65 a 7,49 s; generacion de 31,8 a 34,9 tok/s en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B Vortiax Flow GGUF (este) | ~26B / ~4B | no disponible | apache-2.0 | GGUF propietario, solo Vortiax Flow | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it | ~26B / ~4B | no disponible | licencia Gemma 4 | safetensors, transformers/vLLM | Hugging Face (modelo base) |
| unsloth/gemma-4-26B-A4B-it-GGUF | ~26B / ~4B | no disponible | apache-2.0 | GGUF estandar, llama.cpp | Hugging Face |

La comparativa de rendimiento con alternativas no esta disponible: no se han publicado benchmarks de calidad para este reempaquetado ni datos de velocidad de los otros formatos en el mismo hardware.

## Limitaciones y advertencias

- Dependencia total de Vortiax Flow: el archivo no carga en llama.cpp estandar ni en otros motores habituales (vLLM, TGI, Ollama), lo que limita su uso a iPhone y al ecosistema del autor.
- Cabeza de salida podada: por defecto el modelo no puede generar chino, japones ni cirilico; requiere `LLAMA_VOCAB_FULL_HEAD=1` para recuperar la cabeza completa, con mayor coste de memoria y tiempo.
- Cuantizacion agresiva: UD-IQ2_XXS es una cuantizacion de muy baja precision; no se han publicado evaluaciones de la degradacion de calidad frente al modelo original.
- Predictores entrenados sobre solo 100 conversaciones: el acierto del 87,0 % top-8 puede no generalizar a otros dominios, plantillas o estrategias de muestreo distintas de las de la aplicacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta build.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base de Google.
- Idiomas soportados: no disponibles; la poda de la cabeza restringe la escritura a alfabeto latino y simbolos por defecto.
- Licencia: apache-2.0 en el reempaquetado, pero el modelo base remite a la licencia de Gemma 4 de Google, que puede imponer condiciones adicionales al uso comercial; conviene revisarla antes de produccion.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto reciente (diciembre de 2026) sin validacion independiente.
- Rendimiento medido en un unico dispositivo (iPhone 18 Pro Max, A20 Pro); no hay datos de otros telefonos ni de hardware de escritorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion original de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
