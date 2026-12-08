# hsilvosa/feishengmt-GGUF

## Resumen

feishengmt-GGUF es la distribucion cuantizada en formato GGUF para llama.cpp del modelo hsilvosa/feishengmt v2.0, un fine-tune de tencent/Hy-MT2-1.8B orientado a la traduccion de novelas web chinas (genero wuxia/xianxia) al ingles, con soporte adicional para frances, portugues, espanol, indonesio, japones y coreano. Lo desarrolla el usuario independiente hsilvosa y resuelve un problema muy concreto: traducir ficcion serial china de forma coherente, preservando terminologia de artes marciales, honorificos y nombres propios, algo que los traductores genericos suelen degradar.

El modelo base tiene 1.791.080.448 parametros (aproximadamente 1,8B) y es un transformer decoder-only derivado de la familia Hy-MT2 de Tencent. Esta version GGUF incluye unicamente tres cuantizaciones seleccionadas por su relacion tamano/calidad (IQ4_XS, Q4_K_S y Q4_K_M), descartando Q8_0 y Q3_K_M, e incorpora una importance matrix calculada sobre 300 ejemplos libres de fuga de datos.

Su relevancia actual reside en que ofrece traduccion de calidad cercana a bf16 en ficheros de menos de 1,2 GB, ejecutables en CPU y en GPU de consumo, con un pipeline CLI incluido que gestiona glosarios por novela y ventanas de parrafo. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte de que no cuenta con el aval de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de tencent/Hy-MT2-1.8B) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados en llama-server (2.048 por slot con -np 4); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS (970,07 MB), Q4_K_S (1.083,67 MB), Q4_K_M (1.133,08 MB); referencia bf16 (3.582,20 MB) |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,8B parametros afinado a partir de tencent/Hy-MT2-1.8B, un modelo especializado en traduccion. El fine-tune se orienta a la traduccion zh→en de novelas web de wuxia y xianxia, con extension a otros seis idiomas de destino. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos deben considerarse no disponibles en la informacion proporcionada; el autor remite a la model card principal para los detalles completos de entrenamiento.

La innovacion tecnica de esta distribucion GGUF esta en el proceso de cuantizacion: se calculo una importance matrix con llama-imatrix sobre 300 ejemplos verificados sin solapamiento (0 shingles chinos de 20 caracteres en comun con los seis conjuntos de evaluacion), compuestos por 240 ventanas de novela web en ingles y 60 ventanas multilingues (10 por idioma en fr/pt/es/id/ja/ko), aproximadamente 94.256 tokens en 46 fragmentos de 2.048 tokens. IQ4_XS emplea ademas embeddings de tokens en Q4_K. El pipeline incluye un glosario v2 con 175 entradas principales y 66 multilingues, con presets core, ri, martial y pinyin, y soporte de overrides por novela.

## Capacidades

- Traduccion zh→en especializada en ficcion wuxia/xianxia, con preservacion de terminologia marcial, honorificos y nombres propios mediante glosario.
- Traduccion multilingue hacia fr, pt, es, id, ja y ko, con calidad medida y documentada por idioma.
- Procesamiento por ventanas de parrafo con CLI dedicado (webnovel_mt.translate) que gestiona ficheros de capitulo completos.
- Soporte de glosarios externos en formato JSON, TSV o CSV y presets predefinidos.
- Servidor compatible con la API de llama-server (endpoints compatibles), con plantilla jinja y modo conversacional.
- Ejecucion en CPU y GPU mediante llama.cpp, con cuantizaciones de menos de 1,2 GB.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de capitulos de novelas web chinas: el pipeline CLI procesa un fichero de capitulo en chino y genera la version en ingles por ventanas de parrafo, manteniendo coherencia terminologica gracias al glosario v2 con 175 entradas principales.
- Localizacion de ficcion wuxia/xianxia a espanol, frances, portugues, japones, coreano o indonesio: el modelo cubre los seis idiomas de destino con calidad medida (QE multilingue del 100% en Q4_K_M), adecuado para editoriales o plataformas de serializacion.
- Despliegue en servidor modesto: con IQ4_XS (970 MB) y llama-server en CPU se obtienen 33,5 tok/s, suficiente para traducir por lotes sin GPU dedicada.
- Traduccion de alto rendimiento en GPU de consumo: Q4_K_S alcanza 187,0 tok/s de generacion en una RTX 3060, lo que permite procesar varios capitulos por minuto con cuatro slots paralelos.
- Integracion en pipelines editoriales automatizados: la compatibilidad con endpoints de llama-server y el formato GGUF permiten encadenar la traduccion con revisores automaticos o sistemas de control de calidad basados en COMET.
- Traduccion con terminologia controlada: el soporte de glosarios por novela (--glossary) permite fijar la traduccion de nombres de tecnicas, sectas y personajes para mantener consistencia a lo largo de cientos de capitulos.
- Prototipado e investigacion en traduccion literaria: el modelo sirve como referencia ligera para experimentos de MT especializada, con metricas publicadas de COMET, chrF y BLEU sobre conjuntos propios y externos.

## Benchmarks y rendimiento

Datos medidos en RTX 3060 12 GB con Ryzen 7 5700X a 8 hilos. Velocidad con llama-bench (-ngl 99 -p 512 -n 128 en GPU; -ngl 0 -t 8 -p 256 -n 64 en CPU). Calidad con llama-server --jinja, temperature=0, greedy, build 10615, COMET (wmt22-comet-da) y QE (wmt20-comet-qe-da).

| Fichero | Tamano (MB) | GPU pp512 / tg128 | CPU tg64 | Unseen (chrF / BLEU / COMET) | BWB COMET | Own COMET | OOD QE | Multilang (%) / QE |
|---|---:|---|---:|---|---:|---:|---:|---:|
| bf16 referencia | 3.582,20 | — | — | 48,32 / 18,08 / 78,43 | 81,48 | 77,76 | -35,48 | 100% / 19,85 |
| IQ4_XS | 970,07 | 5.112 / 152,1 tok/s | 33,5 tok/s | 48,35 / 18,02 / 78,41 | 81,38 | 77,72 | -36,67 | 98,3% / 19,27 |
| Q4_K_S | 1.083,67 | 5.748 / 187,0 tok/s | 30,9 tok/s | 48,08 / 17,91 / 78,42 | — | — | — | — |
| Q4_K_M | 1.133,08 | 5.831 / 183,0 tok/s | 29,1 tok/s | 48,13 / 18,23 / 78,35 | 81,35 | 77,63 | -36,23 | 100% / 19,43 |

Q4_K_S se evaluo solo sobre eval_holdout (120 ventanas no vistas) y llama-bench; IQ4_XS y Q4_K_M pasaron la evaluacion completa de seis benchmarks. Metricas legacy de v1.2 sobre el test externo BWB: 53,0 chrF / 22,7 BLEU, 98,9% de parrafos exactos, 1,5% de ventanas con CJK residual, 1,73 s/ventana en peticion unica y 1,06 s/ventana con cuatro slots en RTX 3060 (frente a 2,02 s y 1,17 s de Index-Translate-2B Q4_K_M).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para IQ4_XS con contexto de 8.192 tokens; entre 1,1 y 1,3 GB para Q4_K_S y Q4_K_M; unos 3,6 GB para la referencia bf16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; los datos publicados usan una RTX 3060 12 GB. En GPU de gama alta (A100, H100, RTX 4090) el modelo esta limitado por su tamano y no aprovechara la capacidad de computo.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas (GTX 1650, RTX 3050, RTX 3060, RX 6600, etc.).
- Despliegue: llama.cpp (llama-server build 10615 probado, Vulkan/CPU), con -c 8192 -np 4 --jinja. Ollama y LM Studio no fueron probados por el autor. El modelo base puede servirse en otros runtimes con soporte GGUF.
- Rendimiento: 187,0 tok/s de generacion en RTX 3060 con Q4_K_S y 152,1 tok/s con IQ4_XS; 33,5 tok/s en CPU (8 hilos) con IQ4_XS. Latencia legacy de 1,06 s por ventana con cuatro slots paralelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-GGUF v2.0 | 1,8B | 8.192 configurados | Traduccion zh→en wuxia/xianxia + 6 idiomas | Apache 2.0 | GGUF en HF |
| feishengmt-v2-1.2B-GGUF | 1,2B (no confirmado) | no disponible | Traduccion zh→en, version reducida (643-765 MB, hasta 270,3 tok/s en RTX 3060) | Apache 2.0 | GGUF en HF |
| Index-Translate-2B Q4_K_M | 2B (no confirmado) | no disponible | Traduccion generica | no disponible | Referenciado en la model card |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | Traduccion multilingue generica | no disponible | Modelo base en HF |

La comparativa cuantitativa disponible es limitada: en el test BWB legacy, feishengmt v1.2 obtuvo 1,73 s/ventana frente a 2,02 s de Index-Translate-2B en peticion unica, y 1,06 s frente a 1,17 s con cuatro slots. No se han publicado comparaciones directas de calidad COMET entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado en traduccion: no es un modelo de proposito general y su uso fuera de tareas de traduccion no esta validado.
- Riesgo de caracteres CJK residuales en la salida: IQ4_XS deja 27 caracteres en el conjunto propio y 9 en OOD, frente a 0 de Q4_K_M; para minimizar residuos conviene Q4_K_M.
- Calidad inferior en frances con IQ4_XS (QE de 1,78 frente a 10,95 de Q4_K_M); el autor recomienda Q4_K_M para frances y chino clasico antiguo.
- El fine-tune esta orientado principalmente a zh→en; el rendimiento en el resto de idiomas es secundario y con menos validacion.
- No cuenta con el aval de Tencent; es una version modificada y cuantizada por un tercero.
- Ollama y LM Studio no fueron probados; solo llama-server build 10615 esta validado.
- Riesgo de alucinacion y de degradacion en textos muy alejados del dominio (ficcion wuxia/xianxia); no se documentan sesgos especificos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Hy-MT2 de Tencent.
- El contexto practico por slot se reduce a 2.048 tokens con -np 4 y -c 8192; para parrafos muy largos hay que ajustar la configuracion.

## Enlaces

- Modelo GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo base (fine-tune): https://huggingface.co/hsilvosa/feishengmt
- Version reducida 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Tags legacy v1.2-glossary-v2: https://huggingface.co/hsilvosa/feishengmt-GGUF/tree/v1.2-glossary-v2
- Tags legacy v1.2: https://huggingface.co/hsilvosa/feishengmt-GGUF/tree/v1.2
- Tags legacy v1.1: https://huggingface.co/hsilvosa/feishengmt-GGUF/tree/v1.1
- Tags legacy v1.0: https://huggingface.co/hsilvosa/feishengmt-GGUF/tree/v1.0
