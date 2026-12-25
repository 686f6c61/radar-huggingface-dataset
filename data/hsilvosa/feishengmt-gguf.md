# hsilvosa/feishengmt-GGUF

## Resumen

feishengmt-GGUF (v2.6) es la distribucion en formato GGUF del modelo de traduccion hsilvosa/feishengmt, un traductor neuronal de novelas web chinas (wuxia y xianxia) hacia 12 idiomas, derivado y cuantizado a partir de tencent/Hy-MT2-1.8B. Lo publica el desarrollador independiente hsilvosa bajo licencia Apache-2.0, y esta pensado para ejecutarse con llama.cpp en CPU o GPU.

Resuelve un problema muy concreto: la traduccion de capitulos largos de narrativa china manteniendo coherencia entre parrafos mediante una ventana deslizante de contexto previo (`prev_context`) y un glosario de 210 terminos de genero localizados en los 12 idiomas (Glossary v3). El modelo tiene 1.791.080.448 parametros (1,8B) y se distribuye en tres cuantizaciones Q4/IQ4 calibradas con una matriz de importancia (imatrix) libre de fugas.

Su relevancia practica esta en que ofrece calidad cercana al modelo bf16 original en un fichero de menos de 1,2 GB, ejecutable en hardware de consumo o en un servidor CPU, con resultados verificados en llama-server: 0,0 % de fuga de `prev_context` en Q4_K_M, 95,12 % de paridad de parrafos y 98,3 % de acierto en Glossary v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de tencent/Hy-MT2-1.8B; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 1.791.080.448 (1,8B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; en los ejemplos de uso se sirve con `-c 16384` y ventana deslizante `prev_context` |
| Tipos de cuantizacion | Q4_K_M (1.133,08 MB), Q4_K_S (1.083,67 MB), IQ4_XS-q4kemb (970,07 MB) |
| Idiomas soportados | zh (origen) a en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi (12 destinos; metadatos Hub: zh, en, fr, pt, es, id, ja, ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La info disponible no describe en detalle la arquitectura interna: solo indica que el modelo esta derivada de tencent/Hy-MT2-1.8B (Apache-2.0), con 1,8B de parametros, y que ha sido modificado y cuantizado por hsilvosa. No se indican numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

Las innovaciones tecnicas destacables de esta version se centran en la cuantizacion y el pipeline de traduccion: las tres cuantizaciones se calibraron con una imatrix de 12 idiomas sin fugas (330 bloques repartidos entre los 12 idiomas, incluidas ventanas `prev_context`; 96 fragmentos de 2.048 tokens; solapamiento de shingles verificado de 0/30.447 frente a las Suites 7 y 8). El modelo incorpora una ventana deslizante de contexto previo para continuidad entre capitulos y un glosario v3 de 210 terminos de genero traducidos a los 12 idiomas.

## Capacidades

- Traduccion chino a ingles y a 11 idiomas secundarios (es, fr, pt, id, ja, ko, de, ru, th, ar, vi) con adaptacion al registro de novela web (wuxia, xianxia).
- Continuidad entre capitulos mediante ventana deslizante `prev_context`, con 0,0 % de fuga de contexto en Q4_K_M segun la model card.
- Glosario de 210 terminos de genero (Glossary v3) localizados en los 12 idiomas, con 98,3 % de acierto reportado.
- Anulacion de terminos dinamica ("dynamic overrides", 100 % segun la model card).
- Traduccion de prosa clasica (OOD classical QE reportado) ademas de narrativa web.
- Preservacion del formato de parrafos (95,12 % de paridad en Q4_K_M).
- Adherencia de idioma (100 % en Multilang Eval v2) y sin fugas de caracteres CJK en los idiomas secundarios.
- No se menciona soporte de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion automatica de novelas web por capitulos: con `pipeline/webnovel_mt.translate` y el parametro `--context`, el modelo mantiene coherencia entre parrafos usando la ventana `prev_context`, lo que evita cambios de terminologia y de voz narrativa a lo largo de un capitulo.
- Localizacion masiva a 12 idiomas: un solo modelo cubre ingles, espanol, frances, portugues, indonesio, japones, coreano, aleman, ruso, tailandes, arabe y vietnamita, calibrado por idioma en la imatrix; reduce el numero de despliegues necesarios en una editorial.
- Servidor local de alta concurrencia: con `llama-server -c 16384 -np 8 -ctk q8_0 -ctv q8_0 -fa on --jinja` se atienden 8 ventanas en paralelo sobre un mismo fichero de ~1,1 GB, adecuado para un worker CPU como el usado en feishengmt.com.
- Preservacion de terminologia de genero (wuxia/xianxia): el glosario v3 de 210 terminos y las anulaciones dinamicas permiten fijar nombres de tecnicas, sectas y titulos, util en equipos de traduccion con guias de estilo.
- Traduccion en equipos de escritorio o portatiles sin GPU: la variante IQ4_XS-q4kemb ocupa 970,07 MB, encaja en cualquier equipo moderno y evita costes de API en volumenes grandes de texto.
- Evaluacion y comparacion de traductores en investigacion: los tres ficheros cuantizados permiten medir el impacto de la cuantizacion con las mismas pruebas internas (Suites 7 y 8, Multilang Eval v2, MetricX-24-XL, COMET-QE20) sin necesitar el modelo bf16.
- Procesamiento de archivado o corpus historico: la variante Q4_K_S es la de decodificacion mas rapida en GPU segun la model card, adecuada para lotes masivos sin interaccion en tiempo real.

## Benchmarks y rendimiento

Resultados de calidad reportados por el autor (referencia bf16 v2.6, 1,8B, y verificaciones en Q4_K_M con llama-server). No se comparan con otros modelos salvo donde se indica.

| Prueba | v2.6 (bf16 / Q4_K_M) | Notas |
|---|---|---|
| Holdout EN/classical COMET | 78,33 | Fugitividad 0,0 / 0,38 / 0,0 % |
| BWB COMET | 81,49 | |
| Own COMET | 77,82 | |
| OOD classical QE | -34,81 | |
| TermEval v2 FP traps | 100,0 % | |
| Dynamic overrides | 100,0 % | |
| Multilang Eval v2 (1.100 items) | 6,133 MetricX-24-XL | Mejor que v2.5 (6,320) y que Index-Translate-2B (6,306) |
| Multilang Eval v2 COMET-QE20 | -8,68 | 100 % adherencia de idioma, 0 fugas CJK, 89,5 % glosario |
| Suite 7 `prev_context` leak | 0,0 % en Q4_K_M | Baja desde 21,95 % en v2.5 |
| Suite 7 paridad de parrafos | 95,12 % en Q4_K_M | Sube desde 80,49 % en v2.5 |
| Suite 7 ECS con glosario | 1,069 en Q4_K_M | 100,0 % de acierto de glosario |
| Suite 8 Probe v3 | 74,33 % | +3,21 pp respecto a v2.5 |
| IQ4_XS-q4kemb en Suite 7 | 1,000 ECS con glosario | 4,88 % de fuga |
| IQ4_XS-q4kemb en Suite 8 | 72,73 % | |
| Glossary v3 accuracy | 98,3 % | En Q4_K_M |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 970,07 MB (IQ4_XS-q4kemb), 1.083,67 MB (Q4_K_S) y 1.133,08 MB (Q4_K_M); la memoria adicional depende de la cache KV. Con `-c 16384` y cache KV en q8_0 el consumo total es de unos pocos GB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: no se especifican modelos concretos; la decodificacion mas rapida en GPU corresponde a Q4_K_S segun la model card.
- Cabe en GPU de consumo: por tamano de pesos (menos de 1,2 GB), cualquier GPU con al menos ~2 GB de VRAM puede cargar el modelo; el factor limitante sera la longitud de contexto y el numero de ventanas paralelas.
- Opciones de despliegue: llama.cpp (llama-server), pipeline `webnovel_mt` del autor para el procesado de capitulos, y descarga via huggingface-cli. No se mencionan vLLM, TGI, Ollama ni otros.
- Latencia y throughput: no se publican numeros. El ejemplo de servidor usa 8 ventanas paralelas (`-np 8`), FlashAttention y KV q8_0; el worker de produccion de feishengmt.com corre sobre CPU con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt-GGUF v2.6 | 1,8B | Ventana deslizante `prev_context`; servido a 16.384 | 6,133 MetricX-24-XL en Multilang Eval v2 | Apache-2.0 | GGUF (Q4_K_M, Q4_K_S, IQ4_XS) |
| Index-Translate-2B | no disponible | no disponible | 6,306 MetricX-24-XL segun la model card del autor | no disponible | no disponible en la info |
| feishengmt-v2-1.2B-GGUF | 1,2B (aprox.) | no disponible | no disponible | Apache-2.0 | GGUF de 643 a 765 MB |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | no disponible | Apache-2.0 | Modelo base en HF |

## Limitaciones y advertencias

- Modelo especializado: el par de traduccion principal es chino a 12 idiomas; no se documenta traduccion entre los idiomas secundarios ni hacia el chino.
- Derivado de terceros: no esta respaldado por Tencent; el autor pide conservar el NOTICE de atribucion (Apache-2.0).
- Las metricas internas (Suites 7 y 8, ECS, paridad de parrafos) son pruebas propias del autor, no benchmarks publicos independientes; no hay MMLU, HumanEval ni GSM8K.
- Riesgo de alucinacion: propio de un traductor neuronal con ventana deslizante, no se documenta una verificacion formal de fidelidad semantica; las cifras de "runaway" (0,0 / 0,38 / 0,0 %) son internas.
- Calidad dependiente de la cuantizacion: IQ4_XS-q4kemb alcanza 72,73 % en Suite 8 frente al 74,33 % de referencia bf16, y el Q4_K_M presenta 0,0 % de fuga pero el IQ4_XS registra 4,88 %.
- El glosario cubre 210 terminos de genero; terminos no incluidos dependen de anulaciones manuales.
- Los metadatos del Hub listan 8 idiomas (zh, en, fr, pt, es, id, ja, ko) mientras que la model card y las etiquetas declaran 12 (anaden de, ru, th, ar, vi); verificar la disponibilidad real de las 5 lenguas anadidas en v2.5 segun el caso de uso.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias de calidad juridica ni de exactitud de traduccion para contenidos sensibles; el cauteloso apartado "no endorsado por Tencent" conviene reflejarlo en despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo base (bf16): https://huggingface.co/hsilvosa/feishengmt
- Variante reducida 1.2B: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Notas de ingenieria del autor: https://hsilvosa.com/projects/feishengmt/
- Descarga via huggingface-cli: `huggingface-cli download hsilvosa/feishengmt-GGUF feishengmt-v2.6-1.8B-Q4_K_M.gguf --include "pipeline/*" --local-dir feishengmt`
