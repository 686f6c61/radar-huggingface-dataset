# FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF

## Resumen

Gemma 4 26B-A4B · Vortiax Flow GGUF es un repositorio de cuantizacion y reempaquetado del modelo Gemma 4 26B-A4B-it de Google, publicado por el usuario FJ-Martinez. No se trata de un modelo nuevo, sino de una adaptacion del GGUF UD-IQ2_XXS de Unsloth para el motor Vortiax Flow, un fork de llama.cpp que implementa streaming de expertos MoE desde el SSD. El objetivo es ejecutar un modelo MoE de aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos en un iPhone con 12 GB de RAM, donde los pesos no caben en la memoria asignada a una aplicacion.

El modelo base emplea una arquitectura MoE de 30 capas, todas ellas con 128 expertos (8 activos) mas un MLP denso por capa, combinando 25 capas de atencion de ventana deslizante de 1.024 tokens con 5 capas de atencion global. La cuantizacion UD-IQ2_XXS reduce el archivo a 10,24 GB. El reempaquetado anade un reordenado de tensores, una cabeza de salida podada a 166.797 de los 262.144 tokens y cuatro predictores de expertos entrenados que anticipan que expertos se necesitaran, permitiendo precargarlos desde el SSD.

La relevancia de esta publicacion radica en que demuestra inferencia local de un modelo MoE de gran tamano en hardware movil, con velocidades medidas de 30,8 a 34,9 tokens por segundo en un iPhone 18 Pro Max. Es un ejemplo practico de tecnicas de expert streaming y prediccion de rutado aplicadas a modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, 30 capas, 128 expertos por capa con 8 activos mas MLP denso; 25 capas de atencion sliding-window (1.024 tokens) y 5 globales |
| Parametros totales | 25.750.421.970 (~26B) |
| Parametros activos | ~4B |
| Longitud de contexto | No disponible (las capas sliding-window operan con ventana de 1.024 tokens; el contexto maximo declarado no se especifica) |
| Tipos de cuantizacion | UD-IQ2_XXS (Unsloth Dynamic, sin recuantizar); predictores en f16 convertidos a q8_0 al cargar |
| Idiomas soportados | No disponibles en metadatos; con la cabeza podada, limitado a escritura latina, ASCII, simbolos, puntuacion, emoji y tokens de byte (no escribe chino, japones ni cirilico) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (archivo `gemma-4-26B-A4B-it-UD-IQ2_XXS-VortiaxFlow.gguf`, 10.238.722.048 bytes); predictores tambien en `.vpr`/`.vpt` y safetensors f16 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it de Google, un transformer MoE con 30 capas, cada una con 128 expertos y 8 activos por token, ademas de un MLP denso. La atencion alterna 25 capas de ventana deslizante de 1.024 tokens con 5 capas de atencion global. El checkpoint original tiene 25.750.421.970 parametros, de los cuales aproximadamente 4.000 millones se activan por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

El reempaquetado de Vortiax Flow introduce tres modificaciones sobre el GGUF de Unsloth sin alterar los valores de los pesos: reordenado de tensores (tensores residentes primero, expertos enrutados al final), una cabeza de salida podada (`output.kept`) con 166.797 de 262.144 tokens y cuatro predictores de expertos aprendidos (`vx.pred.n1`, `vx.pred.n2`, `vx.pred.l0`, `vx.pred.token`) almacenados como tensores I8 en crudo. Los predictores se entrenaron sobre 100 conversaciones trazadas con la plantilla de chat y el muestreo del propio modelo. El predictor de siguiente capa alcanza un 87,0 % de acierto en el top-8 frente al 70,0 % de reutilizar el router; para las capas 0-2 del siguiente token, el acierto top-8 es de 76/65/66 % desde la ultima capa y de 81/68/70 % una vez conocido el token muestreado. La cabeza completa permanece en el archivo y puede activarse con `LLAMA_VOCAB_FULL_HEAD=1`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`conversational` en los tags).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 26B-A4B-it (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion local offline en dispositivos iOS mediante streaming de expertos desde SSD.
- Precarga anticipada de expertos mediante predictores aprendidos (solo con el motor Vortiax Flow).
- Escritura limitada a escritura latina, ASCII, simbolos, puntuacion, emoji y tokens de byte cuando se usa la cabeza podada.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se confirma soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo puede mantener conversaciones multi-turno sin conexion a red, con 30,8-34,9 tokens/s de generacion y 1,4 GB de pesos residentes en GPU mas 3,7 GB de cache de expertos, gracias al streaming desde SSD.
- Aplicaciones de privacidad en dispositivo: al ejecutarse completamente en local, los datos del usuario no salen del telefono, lo que es adecuado para escenarios con requisitos de confidencialidad.
- Prototipado de tecnicas de expert streaming: el repositorio sirve como referencia para investigar prediccion de rutado MoE y precarga de expertos, con predictores publicados por separado en `predictors/` para estudio o reentrenamiento.
- Evaluacion de cuantizaciones agresivas: permite medir el impacto de UD-IQ2_XXS en calidad y velocidad sobre un modelo de ~26B en hardware restringido.
- Generacion de texto en entornos sin conectividad: aplicaciones de campo, aviacion o zonas sin cobertura donde se necesite un modelo de cierto tamano sin depender de la nube.
- Integracion en pipelines de texto con endpoints compatibles: el tag `endpoints_compatible` sugiere su uso detras de servidores compatibles con la API de llama.cpp para generacion de texto en servidor.
- Estudio de reordenado de tensores y poda de vocabulario: la cabeza podada y el layout reordenado son un caso practico de optimizacion de memoria en inferencia movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro) con decodificacion greedy, medidas sobre los tokens 10-149 de la respuesta:

| Prompt | Prefill | Time to first token | Generacion |
|---|---|---|---|
| 74 tokens | 114 tok/s | 0,65 s | 34,9 tok/s |
| 742 tokens | 270 tok/s | 2,75 s | 32,5 tok/s |
| 2.706 tokens (v0.2) | 747 tok/s | ~3,6 s | 30,8 tok/s |

El prefill se procesa por lotes; desde la version v0.2 del motor, los prompts de 1.024 tokens o mas usan prefill de capa completa. Con v0.1, el prompt largo medía 303 tok/s sobre 2.272 tokens. La memoria residente es de ~1,4 GB en GPU y una cache de ~3,7 GB de expertos (61 de 128 por capa). Las optimizaciones del motor estan verificadas para producir la misma salida token a token que la ruta de streaming simple.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,4 GB de pesos residentes en GPU mas ~3,7 GB de cache de expertos en iPhone 18 Pro Max (12 GB); el resto del archivo de 10,24 GB permanece en SSD y se lee bajo demanda.
- GPU recomendadas: el caso documentado es iPhone 18 Pro Max con A20 Pro; no se especifican GPUs de escritorio en la informacion disponible.
- Cabe en GPU consumer: si, en el escenario movil documentado; para escritorio no hay datos.
- Opciones de despliegue: Vortiax Flow (obligatorio para usar los predictores `vx.pred.*` y el streaming de expertos); el GGUF base de Unsloth es compatible con llama.cpp.
- Latencia y throughput: time to first token de 0,65 s (prompt de 74 tokens) a ~3,6 s (prompt de 2.706 tokens); generacion de 30,8 a 34,9 tok/s; prefill de 114 a 747 tok/s segun longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B-it-VortiaxFlow-GGUF (este) | ~26B totales / ~4B activos | No disponible (sliding window 1.024) | 30,8-34,9 tok/s en iPhone 18 Pro Max | Apache 2.0 | Hugging Face, 1.631 descargas |
| google/gemma-4-26B-A4B-it (base) | ~26B totales / ~4B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| unsloth/gemma-4-26B-A4B-it-GGUF (UD-IQ2_XXS) | ~26B totales / ~4B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (fuente de la cuantizacion) |

Los tres comparten pesos y arquitectura; las diferencias estan en el formato (GGUF estandar frente a GGUF reempaquetado con predictores) y en el motor de ejecucion. No se dispone de datos de benchmarks para comparar calidad entre ellos.

## Limitaciones y advertencias

- Requiere el motor Vortiax Flow: los tensores `vx.pred.*` solo los lee ese fork de llama.cpp; con llama.cpp estandar se pierden los predictores y el streaming optimizado.
- La cabeza podada impide escribir chino, japones, cirilico y otros sistemas de escritura; para recuperar la cabeza completa hay que activar `LLAMA_VOCAB_FULL_HEAD=1`, con mayor coste de memoria y tiempo.
- La cuantizacion UD-IQ2_XXS es muy agresiva (2 bits), con el riesgo de degradacion de calidad asociado que no se cuantifica en la informacion disponible.
- Riesgo de alucinacion no evaluado: no hay benchmarks de calidad publicados.
- Los predictores se entrenaron sobre 100 conversaciones trazadas con este modelo; su tasa de acierto fuera de ese dominio no esta documentada.
- La licencia Apache 2.0 del repositorio remite a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de uso comercial.
- El rendimiento medido corresponde a un unico dispositivo (iPhone 18 Pro Max, 12 GB); no hay datos de otros dispositivos.
- El modelo no tiene likes ni informacion de idiomas en los metadatos del Hub; la cobertura multilingue real no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/gemma-4-26B-A4B-it-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Motor Vortiax Flow: https://github.com/FJ-Martinez/vortiax-flow
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
