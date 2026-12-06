# hsilvosa/feishengmt-v2-1.2B-GGUF

## Resumen

feishengmt-v2-1.2B-GGUF es la coleccion de cuantizaciones GGUF para llama.cpp del modelo feishengmt-v2-1.2B, un modelo de traduccion automatica especializado en la traduccion de chino a ingles de novelas web de genero wuxia y xianxia. Lo desarrolla el usuario independiente hsilvosa a partir de tencent/Hy-MT2-1.8B, al que se ha aplicado poda, destilacion y modificacion para reducir el tamano a 1,178 millones de parametros (24 capas), un 34,2 % menos que el modelo original de 1,8B. El modelo base no esta respaldado por Tencent.

El modelo resuelve un problema muy concreto: la traduccion de grandes volumenes de ficcion china serializada con terminologia propia del genero (cultivo, honores, cronologia, nombres propios) manteniendo coherencia terminologica y sin filtrar caracteres CJK en la salida. Su tamano reducido permite inferencia en CPU o en GPU de baja VRAM con velocidades de decodificacion de 217-270 tokens por segundo en una RTX 3060 y 34-47 tokens por segundo en un Ryzen 7 5700X con 8 hilos.

Esta publicacion concreta contiene tres archivos cuantizados (IQ4_XS, Q4_K_S y Q4_K_M) calibrados con una imatrix libre de fugas de 300 muestras, pensados para despliegue ligero mediante llama-server. La licencia es Apache-2.0 y los pesos se distribuyen en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/Hy-MT2-1.8B, podada y destilada); 24 capas |
| Parametros totales | 1.178.677.248 (1,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_S, Q4_K_M (referencia bf16 de 2.357,40 MB) |
| Idiomas soportados | zh, en, ja, ko, fr, pt, es, id (rendimiento optimo solo zh→en; para fr, es, pt, id el autor recomienda el modelo 1.8B) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer de 24 capas y 1,18B de parametros obtenido mediante poda y destilacion de tencent/Hy-MT2-1.8B, un modelo de traduccion de Tencent bajo licencia Apache-2.0. El autor no detalla en esta model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion remite a la model card del modelo base de 1.2B.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: los tres archivos GGUF se calibraron con una imatrix de 300 muestras libres de fugas (aproximadamente 94.256 tokens), y el archivo IQ4_XS emplea ademas embeddings en Q4_K. El autor reporta una validacion especifica contra caracteres CJK residuales en la salida (0 caracteres en los conjuntos holdout, propio y out-of-domain) y una evaluacion terminologica en cinco categorias (cultivo, honores, cronologia, nombres propios y dinamicos). El pipeline de traduccion de referencia se probo con llama.cpp build 10615.

## Capacidades

- Traduccion chino→ingles de novelas web, con especializacion en wuxia y xianxia.
- Coherencia terminologica en cinco categorias evaluadas: terminos de cultivo, honorificos, cronologia, nombres propios y terminos dinamicos.
- Preservacion de parrafos (99,2 % en holdout para Q4_K_S y bf16) y ausencia de caracteres CJK residuales en la salida.
- Soporte multilingue declarado para zh, en, ja, ko, fr, pt, es e id, aunque el rendimiento en fr, es, pt e id es notablemente inferior (QE de 8,8-9,8 frente a 19,43 del modelo 1.8B).
- Compatible con endpoints conversacionales y con el pipeline `webnovel_mt.translate` del autor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion por lotes de novelas web chinas: el modelo procesa capitulos completos con `webnovel_mt.translate` contra un llama-server local, manteniendo la terminologia de cultivo y los honorificos coherentes entre capitulos.
- Traduccion en CPU sin GPU: con IQ4_XS (643,29 MB) se obtienen 46,7 tok/s en un Ryzen 7 5700X de 8 hilos, suficiente para traducir ficcion serializada en servidores sin acelerador.
- Despliegue en GPU de gama baja: Q4_K_S alcanza 270,3 tok/s de generacion en una RTX 3060 de 12 GB, lo que permite servir varios flujos de traduccion concurrentes con `-np 4`.
- Localizacion de comunidades de fan translation: el modelo puede integrarse en pipelines que traduzcan capitulos nuevos automaticamente y dejen la revision humana para el control de calidad terminologico.
- Preprocesado para analisis de corpus: traduccion rapida de grandes volumenes de texto chino a ingles para su posterior procesamiento con herramientas de NLP o busqueda semantica.
- Prototipado de productos de lectura: aplicaciones de lectura de novelas chinas que necesiten traduccion bajo demanda con latencia baja en hardware de consumo.
- Traduccion de referencia en investigacion de MT: al ser un modelo pequeno y con licencia Apache-2.0, sirve como linea base reproducible para experimentos de traduccion especializada.

## Benchmarks y rendimiento

Datos reportados por el autor (RTX 3060 12 GB + Ryzen 7 5700X, 8 hilos). Las metricas Unseen son chrF / BLEU / COMET; BWB, Own y OOD son COMET o QE segun se indica.

| Archivo | Tamano (MB) | GPU pp512 / tg128 | CPU tg64 | Unseen (chrF/BLEU/COMET) | BWB COMET | Own COMET | OOD QE | Parrafos (H/B/O) | Caracteres CJK (H/B/O) |
|---|---:|---|---:|---|---:|---:|---:|---|---|
| bf16 referencia | 2.357,40 | — | — | 47,53 / 17,73 / 78,19 | 81,03 | 77,31 | -35,90 | 99,2 / 98,9 / 98,9 % | 0 / 2 / 0 |
| IQ4_XS | 643,29 | 7.401 / 217,3 tok/s | 46,7 tok/s | 47,42 / 17,75 / 78,09 | 80,92 | 77,02 | -37,71 | 98,3 / 97,7 / 99,4 % | 0 / 2 / 0 |
| Q4_K_S | 736,31 | 8.915 / 270,3 tok/s | 43,3 tok/s | 47,30 / 17,39 / 78,16 | no evaluado | no evaluado | no evaluado | 99,2 % (H) | 0 (H) |
| Q4_K_M | 764,69 | 8.180 / 247,2 tok/s | 34,1 tok/s | 47,35 / 17,40 / 78,13 | 80,98 | 77,38 | -37,50 | 97,5 / 97,3 / 100 % | 0 / 2 / 0 |

Terminologia v2 (cultivo / honorificos / cronologia / nombres propios / dinamicos): IQ4_XS 98,6 / 94,4 / 95,8 / 91,7 / 100 %; Q4_K_M 97,1 / 94,4 / 91,7 / 91,7 / 100 %; bf16 95,7 / 96,3 / 83,3 / 91,7 / 100 %. Multilingue: IQ4_XS 98,3 % / QE 9,80; Q4_K_M 100 % / QE 8,83; bf16 100 % / QE 10,48.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB para los pesos cuantizados (643-765 MB); con contexto de 8.192 tokens y overhead de llama.cpp, el consumo total se mantiene holgadamente por debajo de 2 GB.
- GPU recomendadas: RTX 3060 12 GB (medida de referencia del autor), cualquier GPU consumer con 4 GB o mas de VRAM; para mayor throughput, GPU de datacenter como A100 o H100, aunque el modelo esta optimizado para hardware modesto.
- Cabe en cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) e incluso en inferencia pura de CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, build 10615 probado), con soporte de `--jinja` y `-np` para peticiones paralelas; el pipeline `webnovel_mt.translate` se conecta por HTTP al servidor.
- Rendimiento medido: 270,3 tok/s (Q4_K_S) y 217,3 tok/s (IQ4_XS) de generacion en RTX 3060; 46,7 tok/s (IQ4_XS) en CPU de 8 hilos; prompt processing de 7.401-8.915 tok/s en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B (esta publicacion, GGUF) | 1,18B | no disponible | Traduccion zh→en wuxia/xianxia, cuantizado para CPU/GPU baja | Apache-2.0 | Hugging Face |
| hsilvosa/feishengmt (1.8B) | 1,8B | no disponible | Traduccion multilingue (mejor QE en fr/es/pt/id: 19,43) | Apache-2.0 | Hugging Face |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | Modelo de traduccion original del que deriva | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de traduccion en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado para chino→ingles; para fr, es, pt e id el propio autor recomienda el modelo 1.8B, ya que el QE cae a 8,8-9,8 frente a 19,43.
- No esta respaldado por Tencent; es una modificacion independiente del modelo original.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni tasas de alucinacion; al ser un modelo de traduccion, el riesgo principal es la deriva terminologica o la omision de contenido en pasajes largos.
- Se observan 2 caracteres CJK residuales en el conjunto B en IQ4_XS y Q4_K_M, y la tasa de preservacion de parrafos baja al 97,5 % en holdout para Q4_K_M.
- Q4_K_S solo se evaluo en el conjunto holdout y con llama-bench, no en la bateria completa de seis benchmarks.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de atribucion a Tencent (archivo NOTICE).
- El contexto maximo no se documenta; el ejemplo de despliegue usa 8.192 tokens y no hay garantia de comportamiento correcto mas alla.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face (esta publicacion): https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Modelo base 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Modelo 1.8B multilingue: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
