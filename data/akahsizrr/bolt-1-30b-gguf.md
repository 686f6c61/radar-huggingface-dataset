# Akahsizrr/Bolt-1-30B-GGUF

## Resumen

Bolt-1 30B es una suite de cuantizaciones GGUF de 2, 3 y 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario Akahsizrr. El modelo base tiene 27.854.794.240 parametros (unos 27,85 mil millones) y esta orientado a tareas de image-text-to-text, es decir, generacion de texto condicionada por imagen y texto. La suite se distribuye en formato GGUF para llama.cpp y emplea una tecnica propia de cuantizacion denominada KLDQ v4/v4.5, basada en descenso por coordenadas con matriz hessiana reducida por Ledoit-Wolf y asignacion de bits mediante MCKP resuelto en Rust.

La relevancia de esta publicacion radica en que ofrece variantes de muy baja precision (2 bits, con tamanos de entre 9,98 y 11,38 GB) que permiten ejecutar un modelo de casi 28.000 millones de parametros en GPUs de consumo, acompanadas de un proyector de vision en F16 de 3,849 GB. El autor publica metricas detalladas de KLD (divergencia de Kullback-Leibler) frente a BF16 y comparaciones con cuantizaciones estandar de llama.cpp y con las variantes UD de Unsloth, lo que permite evaluar la perdida de calidad de forma cuantitativa.

La licencia declarada es Apache 2.0 y el repositorio ocupa 35,9 GB en total. El modelo no incluye informacion sobre idiomas soportados ni sobre la longitud de contexto en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada) |
| Parametros totales | 27.854.794.240 (27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_M (2 bits); IQ3_XXS, IQ3_S, Q3_K_M (3 bits); Q4_K_M (4 bits); proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en GGUF F16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Los metadatos indican que se trata de un modelo multimodal con pipeline image-text-to-text, con capacidad de vision y etiquetado como conversational.

La innovacion tecnica destacable de esta publicacion no reside en el modelo base, sino en el proceso de cuantizacion. El autor describe KLDQ v4/v4.5 como un metodo que combina descenso por coordenadas sobre una matriz hessiana reducida mediante Ledoit-Wolf, sensibilidad Fisher basada en KLD de salida, asignacion exacta de bits mediante MCKP implementado en Rust, y una paridad de descompresion de 0,00e+00 sobre llama.cpp estandar sin modificar. El proceso se ejecuta con codigo CUDA C++ y Rust y parte directamente de los pesos BF16 oficiales de Meta. Ademas, se menciona el uso de imatrix, tecnicas de Fisher-KLD y un mecanismo denominado DFlash2 para decodificacion especulativa en servido de alta concurrencia.

## Capacidades

- Generacion de texto conversacional en formato multimodal (image-text-to-text).
- Comprension de imagenes mediante el proyector de vision mmproj en F16 (3,849 GB).
- Razonamiento y generacion de texto en general, heredados del modelo base Muse-Glimmer-1.5-30B.
- Soporte de conversaciones multi-turno (etiqueta conversational en los metadatos).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecucion en llama.cpp con soporte CUDA.
- Posible decodificacion especulativa mediante DFlash2 (mencionada para servido de alta concurrencia).
- No se documentan capacidades especificas de tool calling, function calling, agentes, matematicas o codigo en la informacion disponible.

## Casos de uso

- Asistente multimodal en local para GPUs de consumo: las variantes de 2 bits (9,98 a 11,38 GB) permiten ejecutar un modelo de 27,85 mil millones de parametros en tarjetas con 12-16 GB de VRAM, gestionando consultas sobre imagenes y texto sin depender de la nube.
- Analisis de documentos con imagenes en entornos con requisitos de privacidad: el modelo puede procesar capturas, diagramas o fotografias junto con texto, manteniendo los datos en infraestructura propia gracias a la licencia Apache 2.0.
- Prototipado de aplicaciones de vision por computador con LLM: el proyector mmproj F16 permite integrar descripcion de imagenes y respuesta a preguntas visuales en pipelines de investigacion usando llama.cpp.
- Servido de alta concurrencia con decodificacion especulativa: el autor documenta el uso de DFlash2 junto con `--swa-full` y `--spec-type draft-dflash2` para escenarios de multiples slots, adecuado para servicios con muchas peticiones simultaneas.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores que estudian metodos de cuantizacion de baja precision pueden usar las metricas KLD publicadas (Mean KLD, P99 KLD, Top-1 %, PPL ratio) como referencia reproducible frente a cuantizaciones estandar y variantes UD de Unsloth.
- Despliegue en entornos con memoria limitada: las variantes de 3 y 4 bits (11,19 a 16,94 GB) ofrecen un equilibrio entre calidad y tamano para estaciones de trabajo con 16-24 GB de VRAM, con perdidas de KLD de entre el 20 % y el 54 % respecto a imatrix estandar.
- Integracion en aplicaciones conversacionales multilingues: aunque no se detallan los idiomas soportados, la naturaleza conversacional del modelo base permite su uso en asistentes de chat, siempre que se valide el rendimiento en el idioma objetivo.

## Benchmarks y rendimiento

El autor publica resultados de perplejidad y KLD medidos con llama.cpp sin modificar (`f81a5a7`, ggml 1.3.0) sobre WikiText-2 (64x512, PPL BF16 = 6,9124 ± 0,14060). Se muestran a continuacion los datos de las variantes de 2 bits del repositorio y su comparacion con cuantizaciones estandar y de Unsloth:

| Modelo | Tamano (GB) | Mean KLD ± SE | P99 KLD | Top-1 % | PPL(Q)/PPL(BF16) | pp512 / tg128 (t/s, A100) |
|---|---:|---:|---:|---:|---:|---:|
| stock-IQ2_XXS (+imatrix) | 7,955 | 0,481443 ± 0,005683 | 3,607 | 72,960 % | 1,4274 | 1460,3 / 60,49 |
| stock-IQ2_XS (+imatrix) | 8,714 | 0,343539 ± 0,004592 | 2,927 | 77,102 % | 1,2897 | 999,0 / 56,59 |
| stock-IQ2_M (+imatrix) | 9,845 | 0,210601 ± 0,003351 | 2,104 | 82,273 % | 1,1579 | 1013,1 / 53,94 |
| Bolt-1-30B-IQ2_XXS | 9,980 | 0,222567 ± 0,003764 | 2,245 | 81,403 % | 1,1695 | 1353,2 / 54,77 |
| Bolt-1-30B-IQ2_XS | 10,680 | 0,173782 ± 0,003011 | 1,827 | 83,670 % | 1,1195 | 1332,0 / 53,32 |
| stock-Q2_K (+imatrix) | 10,687 | 0,188497 ± 0,003004 | 1,811 | 83,150 % | 1,1400 | 1484,3 / 67,51 |
| unsloth-UD-IQ2_XXS | 10,741 | 0,093017 ± 0,001598 | 0,947 | 88,401 % | 1,0687 | 1213,8 / 53,45 |
| Bolt-1-30B-IQ2_M | 11,380 | 0,121160 ± 0,002229 | 1,257 | 86,256 % | 1,0732 | 1283,2 / 52,94 |
| unsloth-UD-IQ2_XS | 11,508 | 0,067673 ± 0,001229 | 0,675 | 89,792 % | 1,0381 | 1257,0 / 53,45 |
| unsloth-UD-IQ2_M | 12,252 | 0,059430 ± 0,001111 | 0,637 | 90,576 % | 1,0414 | 1338,2 / 52,01 |
| unsloth-UD-Q2_K_XL | 12,439 | 0,055847 ± 0,001087 | 0,590 | 90,919 % | 1,0357 | 1299,1 / 52,49 |

Resultados de las variantes de 3 y 4 bits publicadas en el repositorio complementario `Akahsizrr/Muse-Glimmer-1.5-30B-KLDQ-v4-GGUF`:

| Release | Tamano (GB) | Mean KLD ± SE | Delta KLD vs imatrix estandar | Top-1 % | PPL(Q)/PPL(BF16) |
|---|---:|---:|---:|---:|---:|
| KLDQ-v4-MCKP-Q4_K_M | 16,935 | 0,011865 ± 0,000343 | -35,43 % | 95,699 % | 1,0116 |
| KLDQ-v4-MCKP-Q3_K_M | 13,681 | 0,030925 ± 0,000830 | -54,44 % | 92,984 % | 1,0170 |
| KLDQ-v4-MCKP-IQ3_S | 12,524 | 0,049293 ± 0,001218 | -28,57 % | 91,232 % | 1,0244 |
| KLDQ-v4-MCKP-IQ3_XXS | 11,186 | 0,089625 ± 0,001872 | -20,05 % | 88,370 % | 1,0591 |

El autor senala que en 2 bits la variante Bolt-1-30B-IQ2_XS (10,680 GB) supera a stock-Q2_K (10,687 GB) en un 7,8 % de Mean KLD, pero queda por detras de las variantes UD de Unsloth. Se documenta como causa raiz que `output.weight` se asigno a Q6_K (1,103 GB) en lugar de IQ3_S (0,580 GB), un desajuste de normalizacion Fisher que se corregira en v4.6.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 10 y 12 GB para las variantes de 2 bits (IQ2_XXS 9,98 GB, IQ2_XS 10,68 GB, IQ2_M 11,38 GB) mas 3,849 GB adicionales del proyector mmproj F16 si se usa vision; entre 11,2 y 13,7 GB para 3 bits; 16,9 GB para Q4_K_M.
- GPU recomendadas: A100 para los datos de throughput publicados (pp512 entre 1.283 y 1.353 t/s, tg128 entre 52,9 y 54,8 t/s en las variantes de 2 bits); H100 no documentada; RTX 4090 (24 GB) puede alojar todas las variantes, incluidas las de 4 bits y el proyector de vision.
- Cabe en GPU de consumo: si, las variantes de 2 bits caben en tarjetas de 12-16 GB; las de 3 bits en 16 GB; Q4_K_M requiere 24 GB o cuantizacion del proyector.
- Opciones de despliegue: llama.cpp (libreria principal), con soporte CUDA; el autor menciona compatibilidad con endpoints. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: en A100, las variantes de 2 bits alcanzan 52,9-54,8 t/s en generacion (tg128) y 1.283-1.353 t/s en prefill (pp512); las cuantizaciones stock alcanzan hasta 67,5 t/s en tg128 (stock-Q2_K).
- Nota de servido: el autor recomienda pasar `-ctk q8_0 -ctv q8_0` al usar `--mmproj` con Muse-Glimmer-1.5-30B en builds recientes de llama.cpp, ya que `-ctk f16 -ctv f16` con `--mmproj` provoca corrupcion de memoria KV y bucles de texto. Para servido de alta concurrencia con DFlash2 se sugiere anadir `--swa-full --spec-type draft-dflash2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean KLD (2 bits) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Bolt-1-30B-IQ2_M (este repo) | 27,85 mil M | No disponible | 0,121160 | Apache 2.0 | GGUF en HF, llama.cpp |
| stock-Q2_K (+imatrix) | 27,85 mil M (mismo base) | No disponible | 0,188497 | Apache 2.0 | GGUF en llama.cpp |
| unsloth-UD-IQ2_XXS | 27,85 mil M (mismo base) | No disponible | 0,093017 | Apache 2.0 | GGUF en HF |
| unsloth-UD-Q2_K_XL | 27,85 mil M (mismo base) | No disponible | 0,055847 | Apache 2.0 | GGUF en HF |
| KLDQ-v4-MCKP-Q3_K_M (3 bits) | 27,85 mil M (mismo base) | No disponible | 0,030925 | Apache 2.0 | GGUF en HF (repo complementario) |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que no se dispone de datos de modelos de arquitectura o tarea equivalente fuera de la informacion proporcionada.

## Limitaciones y advertencias

- En 2 bits, las variantes Bolt-1 quedan por detras de las cuantizaciones UD de Unsloth en Mean KLD (por ejemplo, Bolt-1-30B-IQ2_XXS con 0,222567 frente a unsloth-UD-IQ2_XXS con 0,093017), lo que implica mayor perdida de calidad frente a BF16.
- El propio autor documenta un error de normalizacion en `output.weight` en la version v4.5 que asigna Q6_K en lugar de IQ3_S, consumiendo 523 MB extra y degradando la asignacion de bits en las capas ffn_down.
- Las cuantizaciones de 2 bits presentan ratios PPL(Q)/PPL(BF16) de hasta 1,1695, lo que puede traducirse en degradaciones notables en tareas sensibles a la precision.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de fidelidad factual para este modelo.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso que requieran ventanas largas.
- En servido multimodal con llama.cpp hay que aplicar `-ctk q8_0 -ctv q8_0` para evitar corrupcion de memoria KV y bucles de texto.
- El repositorio mezcla variantes de 2 bits con enlaces a un repositorio complementario para 3 y 4 bits; hay que descargar los archivos correctos segun el caso de uso.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base Muse-Glimmer-1.5-30B antes de uso comercial, ya que la informacion proporcionada no detalla restricciones adicionales.
- Los tamanos en GB decimales del autor difieren de los GiB mostrados en la interfaz de Hugging Face, lo que puede generar confusion al comparar con otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akahsizrr/Bolt-1-30B-GGUF
- Repositorio complementario 3 y 4 bits: https://huggingface.co/Akahsizrr/Muse-Glimmer-1.5-30B-KLDQ-v4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
