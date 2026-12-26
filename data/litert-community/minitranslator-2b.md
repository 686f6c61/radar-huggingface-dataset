# litert-community/MiniTranslator-2B

## Resumen

MiniTranslator-2B es un modelo de traduccion automatica de 2.000 millones de parametros desarrollado por Caldalis y redistribuido por la comunidad litert-community en formato LiteRT-LM, el runtime de inferencia en dispositivo de Google. El modelo traduce entre chino, ingles y otros 20 idiomas, y esta orientado a ejecucion local en telefonos, portatiles y equipos de sobremesa sin depender de una API en la nube.

La relevancia de esta publicacion no esta en el modelo base, sino en el empaquetado: el repositorio distribuye tres ficheros `.litertlm` con pesos INT8 (alrededor de 2,5 GB cada uno), optimizados de forma diferenciada para GPU de Mac, GPU movil y CPU, con ventanas de contexto de 2.048 o 4.096 tokens segun la variante. Esto permite traducir en un dispositivo movil con latencia de unos 4 segundos hasta el primer token y una decodificacion de 15-16 tokens por segundo en una CPU de cuatro hilos, una cifra que unos pocos anos atras requeria un servidor.

El proyecto se publica bajo licencia Apache 2.0, lo que facilita su integracion comercial en aplicaciones de traduccion offline, y se apoya en el runtime litert-lm 0.20.1 o superior (Python 3.10+).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta en la informacion disponible) |
| Parametros totales | 2B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en las variantes `int8_v0200` y `mac_gpu_v0200`; 4.096 tokens en la variante `int8` dinamica |
| Tipos de cuantizacion | INT8 (pesos cuantizados; la variante `int8` es INT8 dinamico, las otras dos usan pesos INT8 fijos) |
| Idiomas soportados | zh, en, ja, ko, ar, de, fr, es, ru, bn, cs, et, fa, he, id, kn, ro, ta, te, tl, tr, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); no se ofrecen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 7,6 GB |
| Libreria | litert-lm (LiteRT-LM 0.20.1 o superior recomendado) |
| Pipeline | translation |

Variantes del repositorio:

| Fichero | Tamano | Contexto maximo | Destino |
|---|---|---|---|
| `MiniTranslator-2B_int8_mac_gpu_v0200.litertlm` | 2,53 GB | 2.048 tokens | GPU de Mac (LiteRT-LM 0.20 o 0.21) |
| `MiniTranslator-2B_int8_v0200.litertlm` | 2,56 GB | 2.048 tokens | GPU movil y CPU |
| `MiniTranslator-2B_int8.litertlm` | 2,55 GB | 4.096 tokens | Contextos largos, CPU o GPU |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `Caldalis/MiniTranslator-2B` (tipo de transformer, datos de entrenamiento, numero de tokens o si hubo RLHF/DPO). Lo que si se describe es el proceso de conversion a LiteRT-LM: los tres ficheros contienen los mismos pesos INT8, pero organiazados de forma distinta. La variante para Mac GPU reorganiza el grafo para reducir el numero de pasos por token, lo que en un Apple M5 Max se traduce en respuestas 1,13 veces mas rapidas y lectura de prompts un 2,08 veces mas rapida en 512 tokens y 1,07 veces en 1.024 tokens respecto a la variante `int8_v0200`, con contexto de 2.048 tokens y LiteRT-LM 0.21.0.

La variante `MiniTranslator-2B_int8.litertlm` usa cuantizacion INT8 dinamica para soportar hasta 4.096 tokens de contexto, pero la propia model card advierte de un comportamiento problematico: en GPU con configuracion por defecto, en prompts superiores a unos 2.048 tokens puede copiar numeros largos de forma incorrecta o caer en repeticiones sin lanzar error. El repo indica que la solucion es ejecutarla en CPU, e incluye una anecdota de pruebas en las que otro modelo construido de la misma forma copio correctamente un numero de 48 digitos en los nueve prompts largos.

## Capacidades

- Traduccion automatica entre pares de 22 idiomas, incluyendo chino, ingles, japones, coreano, arabe, aleman, frances, espanol, ruso y una veintena mas, entre ellos bengali, checo, estonio, persa, hebreo, indonesio, kannada, rumano, tamil, telugu, filipino, turco y ucraniano.
- Seguimiento de instrucciones mediante prompt de traccion: basta con indicar idioma de destino y una instruccion para que devuelva solo la traduccion.
- Inferencia en dispositivo sin conexion: funciona con LiteRT-LM en CPU, GPU de Mac y GPU de moviles Snapdragon y Tensor.
- Ejecucion con muestreo determinista (`top-k 1`) adecuada para traduccion.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion offline en aplicaciones moviles: integrar la variante `int8_v0200` o `mac_gpu_v0200` en una app Android o iOS que use LiteRT-LM; el modelo cabe en memoria junto al resto de la aplicacion y no requiere red.
- Atencion al cliente multilingue en local: procesar mensajes de clientes en los 22 idiomas soportados sin enviar datos a terceros, cumpliendo requisitos de privacidad y residencia de datos.
- Post-edicion y triaje de contenido generado por usuarios: traducir respuestas y tickets para personal interno, con contexto suficiente para conversaciones de hasta 2.048 tokens en la variante `v0200` o 4.096 en la dinamica.
- Traduccion de documentacion tecnica en portatiles: en un Mac con LiteRT-LM 0.20 o 0.21, la variante `mac_gpu_v0200` ofrece respuestas un 13% mas rapidas y lectura de prompts 512 tokens un 108% mas rapida que la variante generica.
- Integracion en pipelines de CI/CD para proyectos de software con locales multiples: generar traducciones de cadenas de recursos en pre-commit o en la fase de build, aprovechando el peso de 2,5 GB del runtime.
- Traduccion de interfaces en embedded y telefonos de gama media: la variante `int8_v0200` se ha probado en un Galaxy S26 y en un Pixel 11 Pro con `litert_lm_advanced_main` y ha traducido frases en la GPU de un Galaxy S26 con LiteRT-LM 0.21.0.
- Subtitulado y traduccion de chat en vivo en movil: con 15-16 tokens/s de decodificacion en CPU de cuatro hilos, los fragmentos cortos caben en un flujo conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, BLEU, COMET ni similares).

Los unicos datos de rendimiento publicados son mediciones de velocidad en el runtime LiteRT-LM:

| Dispositivo y entorno | Prompt | Prefill (tokens/s) | Decode (tokens/s) | Time to first token (s) |
|---|---|---|---|---|
| Snapdragon Galaxy S26, CPU 4 hilos, LiteRT-LM v0.20.1 | 1.024 tokens | 235,40–238,76 | 15,30–16,37 | 4,35–4,42 |

En Mac M5 Max con la variante `mac_gpu_v0200` y LiteRT-LM 0.21.0: 1,13 veces mas rapida en generacion y 2,08 veces mas rapida leyendo un prompt de 512 tokens que la variante `int8_v0200`; 1,07 veces en 1.024 tokens. En Mac M4 Max, `int8_v0200` fue mas rapido que `int8` en GPU.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita; los ficheros pesan entre 2,53 y 2,56 GB, por lo que la huella en memoria es aproximadamente de 2,6 GB mas el sobrecoste del KV cache.
- GPU de Mac: Apple M4 Max y M5 Max probados con LiteRT-LM 0.20.1 y 0.21.0.
- GPU movil: Snapdragon SM8850 Galaxy S26 y Pixel 9/11 Pro (Tensor) probados.
- CPU: probado en Snapdragon Galaxy S26 con 4 hilos y en Linux con LiteRT-LM 0.19.0 a 0.20.1; LiteRT-LM requiere Python 3.10 o superior.
- Despliegue: `litert-lm run --from-huggingface-repo litert-community/MiniTranslator-2B <fichero> --backend cpu|gpu --top-k 1 --prompt "..."`. No hay formato GGUF ni safetensors en este repo, asi que vLLM, llama.cpp y Ollama no son aplicables tal cual.
- Latencia: 4,35-4,42 s hasta primer token en movil; 15,3-16,4 tokens/s de decodificacion.
- Advertencia de scripting: cuando stdin no es una terminal, `litert-lm run` lo lee como prompt adicional; hay que anadir `< /dev/null`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de tabla comparativa con modelos equivalentes de traduccion en dispositivo. Los datos disponibles son insuficientes para establecer una comparacion con tablas de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No es un modelo generalista: la model card no documenta capacidades de razonamiento, codigo o tool calling; no debe esperarse buen rendimiento fuera de tareas de traduccion.
- La ventana de contexto es corta (2.048 tokens en las variantes `v0200` y `mac_gpu`, 4.096 en `int8`) y cuenta el prompt completo, el del sistema y todos los turnos en modo conversacion.
- `MiniTranslator-2B_int8.litertlm` puede fallar en GPU con prompts mayores de ~2.048 tokens: copia incorrecta de numeros largos o repeticiones enmascaradas como respuesta correcta.
- En Mac GPU no se han comprobado las respuestas de mas de ~150 tokens para `int8_v0200` y `mac_gpu_v0200`, ni ninguna respuesta de `int8`.
- La variante `mac_gpu_v0200` necesita LiteRT-LM 0.20 o 0.21; si se usa una version posterior hay que medirla contra `int8_v0200` antes de confiar en ella.
- Descargas interrumpidas no detectadas: si un fichero queda truncado, se reutiliza desde `~/.litert-lm/cache/huggingface/` y puede dar errores `bus error` o `too large for file size`; hay que borrar el `.litertlm` y relanzar.
- En versiones de LiteRT-LM 0.18.1 a 0.20.0 la llamada `send_message` de la API Python falla con `DEADLINE_EXCEEDED` si la generacion se bloquea mas de 10 minutos.
- Avisos de `weight_cache.cc:99: fingerprint ... could not be matched` en stderr pueden aparecer tras cambiar de build; la respuesta se imprime igualmente.
- Errata de `fingerprint` y de los resultados de la parte final de la model card (corte en mitad del texto sobre `DEADLINE_EXCEEDED`) no afectan a la licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de notificacion y atribucion.
- No se documenta el tamano de vocabulario, la arquitectura exacta ni la fuente de datos de entrenamiento, lo que dificulta evaluar sesgos por idioma y calidad por par de idiomas.

## Enlaces

- Repositorio LiteRT-LM en Hugging Face: https://huggingface.co/litert-community/MiniTranslator-2B
- Modelo base: https://huggingface.co/Caldalis/MiniTranslator-2B
