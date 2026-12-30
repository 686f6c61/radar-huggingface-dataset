# kenwaylabs/Bienenelfe-Mini-NVFP4-EAGLE3

## Resumen

Bienenelfe-Mini-NVFP4-EAGLE3 es un modelo borrador (drafter) para decodificación especulativa publicado por kenwaylabs, diseñado para acelerar la inferencia del modelo principal Bienenelfe-Mini-NVFP4. Emplea el metodo EAGLE-3 para proponer hasta 3 tokens futuros que el modelo principal verifica, de modo que la calidad de las respuestas no se degrada. Cuenta con 197.184.384 parametros totales y se distribuye en safetensors para su uso con vLLM.

Su relevancia reside en la ganancia de velocidad medida en un entorno concreto: con un unico usuario, prompts cortos y una RTX 3090, el servidor pasa de 227 a 307 tokens por segundo (1,35 veces), con un aumento de la latencia del primer token de 18 ms a 22 ms. La ganancia se desvanece con carga alta (1,01 veces con 128 usuarios) y se vuelve negativa con contextos largos de 32.000 tokens (0,79 veces), por lo que la herramienta esta pensada para despliegues de baja concurrencia con prompts cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador especulativo EAGLE-3 para decodificacion especulativa |
| Parametros totales | 197.184.384 (197,2 M) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.000 tokens en pruebas (el entrenamiento se realizo con textos de hasta unos 8.000 tokens) |
| Tipos de cuantizacion | No disponible (requiere KV cache BF16 para el borrador, con el modelo principal en FP8) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo de 395 MB) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador especulativo basado en EAGLE-3 que acompana al modelo principal Bienenelfe-Mini-NVFP4 (un modelo MoE en NVFP4, segun los metadatos del repo). El borrador propone hasta 3 tokens por paso de verificacion, que el modelo principal valida antes de emitirlos. La configuracion de vLLM habilita un cambio automatico del numero de tokens especulativos segun la concurrencia: 3 para 1-2 usuarios, 2 para 3-16 usuarios y 1 para 17 o mas usuarios (`num_speculative_tokens_per_batch_size: [[1, 2, 3], [3, 16, 2], [17, 512, 1]]`). Recomienda ademas los parsers `bienenelfe1` para razonamiento y tool calling, y la variable `VLLM_KV_CACHE_LAYOUT=BLNHC` para coexistir con la cache KV FP8 del modelo principal.

La model card no detalla la cifra exacta de tokens de entrenamiento ni la composicion del dataset. Si indica que el borrador se entreno solo con textos de hasta aproximadamente 8.000 tokens, lo que explica su degradacion con prompts de 32.000 tokens. En esa prueba se midio que apenas 1 de cada 5 primeras predicciones acertaba en contextos largos, frente a cerca de la mitad con prompts cortos. El borrador unicamente es aplicable junto a Bienenelfe-Mini-NVFP4 y no funciona como modelo de chat autonomo.

## Capacidades

- Decodificacion especulativa EAGLE-3 con hasta 3 tokens propuestos por paso en vLLM.
- Ajuste dinamico del numero de tokens especulativos segun la concurrencia del servidor.
- Verificacion integra por parte del modelo principal, de modo que las respuestas conservan la calidad del modelo base (sin perdida medible).
- No es un modelo de chat independiente: no genera respuestas por si mismo.
- Soporte de los parsers de razonamiento y tool calling `bienenelfe1` heredados de la configuracion del modelo principal.
- Idiomas: aleman e ingles (en las pruebas del borrador, con prompts de Spec-Bench y MT-Bench-DE).

## Casos de uso

- Asistente personal o demo interactiva: con un unico usuario y prompts cortos se obtiene un incremento de 1,35 veces en velocidad (307 frente a 227 tokens por segundo en una RTX 3090), con una latencia de primer token de 22 ms, adecuado para experiencias interactivas.
- Atencion al cliente de bajo volumen (hasta 8 usuarios): el servidor mantiene una mejora de 1,13 veces (1.570 frente a 1.384 tokens por segundo) con una latencia de primer token de 39 ms.
- Resolucion de problemas matematicos en una unica sesion: en la categorias de problemas de palabra matematicos se midio un 1,61 veces de mejora (370 frente a 230 tokens por segundo).
- Generacion aumentada por recuperacion (RAG) con preguntas y fuentes: 1,45 veces en rapida (321 frente a 221 tokens por segundo) con prompts de longitud corta o moderada.
- Traduccion aleman-ingles: 1,38 veces (316 frente a 229 tokens por segundo) para usuarios unicos.
- Chat mixto en ingles y aleman: 1,36 y 1,28 veces respectivamente con un solo usuario (314 y 296 frente a 230 tokens por segundo), aprovechando el soporte bilingue de Bienenelfe-Mini-NVFP4.
- Resumen de documentos cortos: 1,20 veces (260 frente a 218 tokens por segundo), siempre que el contexto no se acerque a los 8.000 tokens.
- No recomendado para contextos largos ni alta concurrencia: con 128 usuarios en una tarjeta la mejora es practicamente nula (1,01 veces) y con prompts de 32.000 tokens el rendimiento cae a 0,79 veces; en esos casos conviene arrancar el modelo principal sin el borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en el sentido habitual (MMLU, HumanEval, etc.). Lo que la model card si documenta es la degradacion cero de calidad medida sobre 1.060 preguntas con 8 respuestas cada una, provenientes de MMLU-Pro, MMLU-ProX (aleman), GSM8K y MGSM (aleman):

| Prueba (1.060 preguntas, 8 respuestas) | Sin borrador | Con borrador | Diferencia [IC 95 %] |
|---|---|---|---|
| Razonamiento (`medium`) | 76,0 % | 76,1 % | +0,1 [−0,5, +0,7] |
| Sin razonamiento | 66,0 % | 65,6 % | −0,3 [−1,1, +0,4] |
| Ambos | 71,0 % | 70,9 % | −0,1 [−0,6, +0,3] |

Rendimiento en tokens por segundo del servidor completo en una RTX 3090 (limite de 240 W), comparado con el modelo principal sin borrador:

| Usuarios simultaneos | Sin borrador | Con borrador | Mejora | Primer token |
|---|---|---|---|---|
| 1 | 227 | 307 | 1,35x | 18 ms -> 22 ms |
| 8 | 1.384 | 1.570 | 1,13x | 26 ms -> 39 ms |
| 32 | 3.264 | 3.407 | 1,04x | 40 ms -> 56 ms |
| 128 | 6.319 | 6.378 | 1,01x | 77 ms -> 113 ms |
| 256 (2 x 3090) | 12.680 | 12.780 | 1,01x | 76 ms -> 113 ms |

Con contexto largo (32.000 tokens, una tarjeta):

| Usuarios simultaneos | Sin borrador | Con borrador | Mejora | Primer token |
|---|---|---|---|---|
| 1 | 135 | 107 | 0,79x | 1,6 s -> 1,7 s |
| 8 | 263 | 245 | 0,93x | 1,7 s -> 1,8 s |

## Requisitos de hardware

- El borrador ocupa un archivo de 395 MB que debe caber tambien en la GPU; se suma a los requisitos del modelo principal Bienenelfe-Mini-NVFP4.
- Reduce el espacio de cache KV disponible: de 2,19 a 0,65 millones de tokens en una tarjeta de 24 GB, principalmente por los CUDA graphs que vLLM registra para cada numero de conjeturas.
- Probado unicamente en RTX 3090 (configuraciones de una y dos tarjetas) con `aleph-alpha-inference>=4` y vLLM con `--moe-backend marlin`.
- Cabe en GPU de consumo (RTX 3090 de 24 GB) junto al modelo principal en NVFP4, siempre que se active `--kv-cache-dtype fp8` y `VLLM_KV_CACHE_LAYOUT=BLNHC`.
- No hay datos de VRAM total conjunta, latencia en otras GPU ni throughput en A100/H100.
- Despliegue mediante vLLM con `--speculative-config` apuntando al borrador y `--speculative-config` method `eagle3`; requiere `attention_backend: flash_attn`.
- Latencia y throughput observados: 22 ms de primer token y 307 tokens por segundo con 1 usuario en RTX 3090; 113 ms y 6.378 tokens por segundo con 128 usuarios.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otros modelos borradores EAGLE-3 comparables ni sus cifras.

## Limitaciones y advertencias

- No funciona de forma independiente: requiere Bienenelfe-Mini-NVFP4 y no responde como modelo de chat.
- Con contextos largos (32.000 tokens) ralentiza el servidor: 0,79 veces con 1 usuario; el entrenamiento solo cubrio textos de unos 8.000 tokens.
- Con alta concurrencia (128 usuarios en una tarjeta) la mejora es practicamente nula (1,01 veces), dentro del margen de error de las pruebas.
- El interruptor de conjeturas por lotes no depende de la longitud del prompt, por lo que no puede evitar la degradacion en contextos largos.
- Aumenta la latencia del primer token: 18 a 22 ms con 1 usuario y 77 a 113 ms con 128 usuarios.
- Reduce la capacidad de cache KV en un 70 % (de 2,19 a 0,65 millones de tokens en 24 GB).
- Probado solo en RTX 3090 y con versiones concretas de `aleph-alpha-inference` y vLLM; otro hardware o versiones pueden comportarse de forma distinta.
- Alterar la configuracion recomendada (por ejemplo, dejar la cache KV en BF16) degrada gravemente el rendimiento: el modelo principal llego a solo el 30 % de su velocidad con 128 usuarios.
- Sin datos publicados sobre sesgos; la evaluacion de calidad se hizo sobre preguntas de desarrollo previamente empleadas, por lo que solo la diferencia es informativa.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4-EAGLE3
- Modelo base: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4
- Seccion de medicion de velocidad del modelo base: https://huggingface.co/kenwaylabs/Bienenelfe-Mini-NVFP4#speed
