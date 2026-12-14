# cagataydev/whisper-large-v3-turbo-mlx-8bit

## Resumen

Whisper large v3 turbo en formato MLX con cuantizacion de 8 bits es una version optimizada del modelo de reconocimiento automatico del habla (ASR) de OpenAI, adaptada por cagataydev para ejecutarse de forma nativa en el framework MLX de Apple, orientado a chips de la serie M y a dispositivos iOS. El modelo base, whisper-large-v3-turbo, es una variante reducida del decoder de Whisper large v3 que mantiene la calidad de transcripcion del original pero con una arquitectura encoder-decoder transformer mas ligera, pensada para inferencia de baja latencia.

El problema que resuelve esta version concreta es el despliegue eficiente en hardware Apple: al convertir los pesos a MLX y cuantizarlos a 8 bits, el modelo pasa a ocupar 864 MB en disco, lo que permite ejecutarlo en portatiles Mac y en dispositivos iOS sin depender de CUDA ni de infraestructura en la nube. La model card reporta una tasa de error por palabra (WER) de 6,0 % en turco y 4,2 % en ingles sobre los primeros 100 clips de FLEURS, practicamente identica a la del modelo sin cuantizar.

Es relevante para desarrolladores que construyen aplicaciones de transcripcion local, subtitulado o dictado con privacidad de datos, ya que cubre 99 idiomas declarados, se distribuye bajo licencia MIT y se integra con la libreria mlx-audio mediante una API de tres lineas. Existe tambien una variante de 4 bits de 463 MB para escenarios con mayor restriccion de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large v3 turbo), cuantizado a 8 bits |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits |
| Idiomas soportados | 99 idiomas declarados, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de whisper-large-v3-turbo de OpenAI: un encoder transformer que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto. La variante turbo reduce el numero de capas del decoder respecto a large v3, lo que baja el coste computacional y la latencia manteniendo el encoder de large v3. Esta version de cagataydev no reentrena el modelo: aplica conversion a MLX y cuantizacion a 8 bits sobre los pesos originales, con relacion `base_model_relation: quantized`.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF) ni sobre innovaciones adicionales mas alla de la propia cuantizacion. La model card solo documenta el proceso de conversion y la evaluacion de precision, no el entrenamiento del modelo base.

## Capacidades

- Transcripcion de voz a texto (ASR) en 99 idiomas, con deteccion automatica del idioma por parte del modelo.
- Reconocimiento de habla sobre audio limpio y frases leidas; el rendimiento en audio ruidoso o conversacional no esta documentado en la model card.
- Generacion de texto a partir de audio mediante la API `model.generate("speech.wav").text` de mlx-audio.
- Ejecucion nativa en Apple Silicon (MLX) y en iOS, sin dependencia de CUDA.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento extendido; es un modelo puramente ASR.
- Capacidad multilingue amplia: la model card evalua explicitamente turco e ingles, y declara el resto de idiomas sin metricas publicadas.

## Casos de uso

- Transcripcion local en portatiles Mac: con 864 MB de pesos, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M, permitiendo dictado y transcripcion sin enviar audio a la nube.
- Aplicaciones iOS de notas de voz: al estar empaquetado para MLX y orientado a iOS, se puede integrar en apps que transcriben grabaciones en el propio dispositivo, preservando la privacidad del usuario.
- Subtitulado de video en multiples idiomas: la cobertura de 99 idiomas y la deteccion automatica de lengua facilitan generar subtitulos para contenido en idiomas minoritarios sin pipeline externo.
- Prototipado rapido de pipelines ASR: la API de tres lineas de mlx-audio permite montar un servicio de transcripcion en minutos para validar productos antes de invertir en infraestructura.
- Investigacion en eficiencia de cuantizacion: la model card publica WER comparativos entre original, 8 bits y 4 bits, lo que lo convierte en un punto de referencia para estudiar el impacto de la cuantizacion en ASR.
- Procesamiento por lotes de entrevistas o reuniones en equipos con hardware Apple: el bajo consumo de memoria permite ejecutar varias instancias o procesar colas de audio en un solo equipo.
- Despliegue en entornos con requisitos de soberania del dato: al ser local y MIT, encaja en organizaciones que no pueden enviar audio a servicios externos.

## Benchmarks y rendimiento

La model card reporta WER (palabras erroneas, menor es mejor) sobre los primeros 100 clips de FLEURS, con audio limpio de frases leidas y deteccion de idioma por el propio modelo, ignorando mayusculas y puntuacion:

| Version | Turco (WER) | Ingles (WER) |
|---|---|---|
| Original sin cuantizar | 6,3 % | 4,2 % |
| 8 bits (esta version) | 6,0 % | 4,2 % |
| 4 bits | 6,8 % | 4,2 % |

El autor advierte que con 100 clips las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 864 MB para los pesos en 8 bits; la variante de 4 bits ocupa 463 MB. Hay que sumar la memoria del runtime MLX y del audio en proceso.
- GPU recomendadas: chips Apple Silicon (serie M1, M2, M3, M4 y posteriores) con memoria unificada; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M y en dispositivos iOS compatibles con MLX; no requiere GPU dedicada.
- Opciones de despliegue: libreria mlx-audio (`mlx_audio.stt.load`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cagataydev/whisper-large-v3-turbo-mlx-8bit | no disponible | no disponible | 99 | MIT | safetensors (MLX) |
| openai/whisper-large-v3-turbo (base) | no disponible | no disponible | 99 | MIT | safetensors |
| cagataydev/whisper-large-v3-turbo-mlx-4bit | no disponible | no disponible | 99 | MIT | safetensors (MLX) |

La comparativa con alternativas de otros ecosistemas (por ejemplo, modelos ASR de NVIDIA o Meta) no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el formato MLX y la cuantizacion, con WER practicamente identico en las pruebas publicadas.

## Limitaciones y advertencias

- La evaluacion se limita a 100 clips de FLEURS por idioma (turco e ingles) con audio limpio; el rendimiento en audio ruidoso, acentos marcados o habla espontanea no esta documentado.
- Solo se publican metricas para dos idiomas; el resto de los 99 declarados carece de evaluacion en la model card.
- La cuantizacion a 8 bits puede introducir degradaciones no capturadas por una muestra pequena; el autor reconoce que diferencias de un punto pueden ser ruido estadistico.
- Riesgo de alucinacion inherente a los modelos ASR: en silencios o audio de baja calidad Whisper puede generar texto no presente en el audio.
- Sesgos del modelo base de OpenAI no reevaluados en esta version cuantizada.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- Dependencia del ecosistema Apple: no es utilizable en GPU NVIDIA ni en servidores Linux convencionales sin recompilacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-turbo-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/whisper-large-v3-turbo-mlx-4bit
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
