# laion/ACE-Step-1.5-25Hz-LM-4B-DPO

## Resumen
ACE-Step-1.5-25Hz-LM-4B-DPO es un modelo de lenguaje semantico de audio de 4,19 mil millones de parametros desarrollado por LAION, afinado desde la version SFT `laion/ACE-Step-1.5-25Hz-LM-4B` mediante una etapa de DPO con curriculum de dos fases y DPO normalizado por longitud. Forma parte del ecosistema ACE-Step 1.5, que propone generar musica en dos tramos: un LM generativo de tokens semanticos a 25 Hz que produce la partitura latente y un DiT de flujo (Stage 3) que la decodifica a audio estéreo de 48 kHz.

El modelo trabaja sobre tokens semanticos del codificador de 25 Hz, con una frecuencia de 25 tokens por segundo (unos 1.496 tokens para 60 s y 1.196 para 48 s), lo que le permite cubrir composiciones de entre 60 y 78 segundos con coherencia estructural. Cubre 497 subgeneros musicales, 19 idiomas y 12 emociones balanceadas, y su afinado DPO está dirigido a mejorar la estetica musical, la coherencia en formato largo y las aperturas naturales de cancion frente a inicios abruptos.

Es relevante ahora porque los modelos de generacion musical abierto suelen carecer de alineación por preferencias verificable con metricas objetivas (AudioBox PQ/CE, clasificador de 497 generos, limpieza espectral). Este modelo publica una evaluacion detallada antes y despues del DPO con prompts, semillas y sampler fijos, bajo licencia Apache-2.0 y pesos BF16 completos (398 de 398 claves).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (etiqueta `qwen3`), LM semantico de audio sobre codec de 25 Hz |
| Parametros totales | 4.189.554.176 (4,19B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible (los ejemplos entrenados usan hasta ~1.496 tokens para 60 s) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, 8,4 GB) |
| Idiomas soportados | 19: en, de, fr, nl, es, pt, it, ru, pl, uk, ro, cs, el, zh, ja, ko, vi, th, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 398/398 claves) |

## Arquitectura y entrenamiento
El modelo es un LM autoregresivo etiquetado como `qwen3` que opera sobre tokens semanticos producidos por `laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer`, un tokenizador a 25 Hz con conciencia emocional. La generacion completa requiere el pipeline de Stage 3 (`laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO`, 4,17B, entrenado con Flow-DPO), que convierte el flujo de tokens en audio de 48 kHz. El propio LM se entrena partiendo de la base SFT `laion/ACE-Step-1.5-25Hz-LM-4B`.

El afino utiliza DPO con curriculum de dos fases y mastering en FP32 con FSDP `HYBRID_SHARD` sobre 32 GPU H100, mas un ancla de NLL sobre la respuesta ganadora (`lambda_sft`). La recompensa combina 60% de estetica condicional a los 497 generos de LAION, 30% de estetica Meta AudioBox (CE y PQ al 50%) y 10% de limpieza espectral antihiss a 48 kHz; un 25% de los pares prefieren aperturas no abruptas midiendo RMS de 0,0–0,5 s y 1,5–3,5 s frente al cuerpo de la cancion, con proteccion contra silencio inicial. La fase 1 usó DPO off-policy con 6.184 pares de canciones de 60 s (496 de 497 subgeneros, 19 idiomas), 2 epoch, 182 pasos, `beta_tok=10.0`, `lambda_sft=0.15`, `lr=8e-6→8e-7`. La fase 2 adoptó DPO on-policy con 12.000 pares extraidos de 19.880 rollouts nuevos de 48 s (497 de 497 subgeneros, 19 idiomas, 12 emociones), 2 epoch, 178 pasos, `beta_tok=10.0`, `lambda_sft=0.10`, `lr=6e-6→6e-7`. Ambas fases finalizaron sin NaN.

## Capacidades
- Generacion de musica a partir de descripciones de texto con control fino de subgenero musical (497 categorias), idioma de la letra (19 idiomas) y emocion (12 categorias balanceadas).
- Produccion de secuencias de tokens semanticos de 25 Hz que, una vez decodificadas por el Stage-3 DiT, rinden audio estereo a 48 kHz.
- Composicion de canciones de 60 a 78 segundos con control de coherencia estructural larga y de aperturas musicales naturales.
- Generacion de fragmentos vocales breves (ejemplos de 20 a 31 s en ingles y aleman evaluados en la model card).
- Funciona como componente de un pipeline multimodal (texto → tokens → audio), no como generador de voz generalista ni como LM de texto convencional.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Capacidades de razonamiento textual, codigo o matematicas: no estan declaradas; el entrenamiento se centra en generacion musical.

## Casos de uso
- Composicion musical automatica para catalogos de stock: el modelo puede generar piezas de 60 a 78 segundos especificando subgenero y emocion, y luego pasarse por el DiT de Stage 3 para obtener audio final de 48 kHz.
- Prototipado de bandas sonoras para videojuegos y cortos: su cobertura de 497 subgeneros permite iterar rapidamente distintas ambientaciones para un mismo estado de animo antes de llevar la mejor a produccion.
- Generacion de canciones cantadas multilingues: admite letras en 19 idiomas, con ejemplos verificados en ingles y aleman, util para localizacion de jingles y anuncios sin cambiar la estructura musical.
- Estudio de investigacion en alineacion musical: la model card publica prompts, semillas, sampler fijo y metricas antes y despues del DPO, lo que permite reproducir experimentos de RL con recompensas compuestas.
- Creacion de datasets etiquetados por subgenero y emocion: un modelo que sigue instrucciones de estilo con 497 etiquetas es util para generar corpus sinteticos con etiquetas verificables por clasificadores externos.
- Personalizacion de anuncios con banda sonora variable: el modelo puede producir variantes de una pieza respetando emociones objetivo, lo que permite A/B testing sonoro con la misma guia textual.
- Exploracion de aperturas naturales en produccion musical: la preferencia Clean-Intro (25% de los pares) reduce inicios abruptos (del 67,9% al 35,7% con metrica `>-3 dB`), lo que resulta adecuado para fondos que deben entrar de forma suave.

## Benchmarks y rendimiento
La model card publica una comparativa antes y despues del DPO con los mismos prompts, semillas y sampler fijo, sobre 28 canciones completas de 76–78 s:

| Modelo | AudioBox PQ ↑ | AudioBox CE ↑ | 497-AES Top-1 ↑ | 497-AES Target ↑ | Anti-Hiss ↑ | HF 12–20 ↓ | Clean-Intro `r_intro` ↑ | Inicios abruptos (`>-3 dB`) ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 25-Hz LM (pre-DPO) | 7,256 | 6,628 | 2,255 | 1,916 | 0,803 | -27,66 dB | 0,102 (-2,0 dB) | 67,9% |
| 2-Stage DPO 25-Hz LM (4,19B) | 7,292 | 6,572 | 3,070 | 2,170 | 0,793 | -26,15 dB | 0,253 (-4,9 dB) | 35,7% |

Resultados adicionales declarados en la model card:

| Experimento | Resultado |
|---|---|
| Val DPO Acc fase 1 (off-policy 60 s) | 47,8% → 68,4% (calidad 47,2% → 69,1%; Clean-Intro 49,4% → 66,7%; loss 0,6956 → 0,6127) |
| Val DPO Acc fase 2 (on-policy 48 s) | 46,0% → 66,3% (calidad 46,2% → 61,8%; Clean-Intro 45,4% → 80,1%; loss 0,6971 → 0,6032) |
| 20 reinterpretaciones vocales EN+DE (20–31 s, `cs=0,65, gs=5,5`) | PQ=7,774; CE=7,050; AES=2,895; AntiHiss=0,742 (-34,8 dB) |
| Muestras individuales 76–78 s (`cs=1,00`) | `jazz_de`: PQ 7,94, CE 7,59, AES 3,64/5, AH 0,89, intro -6,5 dB; `metal_en`: PQ 6,22, CE 5,52, AES 2,98/5, AH 0,72, intro -4,2 dB; `ballad_de`: PQ 6,81, CE 5,39, AES 1,83/5, AH 0,97, intro -3,4 dB; `ndw_fr`: PQ 7,76, CE 6,99, AES 3,31/5, AH 1,00, intro -3,8 dB; `jpop_nl`: PQ 7,67, CE 6,49, AES 3,28/5, AH 0,61, intro +2,9 dB; `chess_endgame_de`: PQ 7,63, CE 7,03, AES 3,88/5, AH 0,61, intro -5,0 dB |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni para comparativas con otros modelos de generacion musical abiertos.

## Requisitos de hardware
- El repositorio ocupa 8,4 GB con pesos BF16 en safetensors; en inferencia con la pipeline completa (LM + tokenizador semantico + DiT Stage 3 de 4,17B) se requiere cargar varios componentes, por lo que no cabe en consumer GPU de gama media.
- Entrenamiento documentado: 32 GPU NVIDIA H100 con FSDP `HYBRID_SHARD` en FP32 y master weights.
- GPU recomendadas para inferencia: H100, H200 o A100 80 GB para ejecutar LM + DiT en BF16; B200 para mayor margen.
- Viabilidad en consumer GPU: no confirmada en la informacion disponible; con cuantizaciones de terceros (no publicadas en el repositorio) un LM de 4B podria caber en GPTX 24 GB, pero el DiT de 4,17B en paralelo eleva el consumo a valores no soportados por tarjetas domesticas.
- Opciones de despliegue: la model card no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors y la dependencia del sampleado con `cs=1,00` y `gs=3,0` sugiere un runtime especifico de LAION.
- Latencia y throughput: no disponibles; la model card solo indica el coste de entrenamiento (19.880 rollouts y 12.000 pares en 32 H100) sin mediciones de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / duracion | Alineacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| ACE-Step-1.5-25Hz-LM-4B-DPO (este) | 4,19B | canciones de 60–78 s (1.496 tokens a 25 Hz) | DPO con curriculum (2 fases) + ancla NLL | Apache-2.0 | Hugging Face, safetensors |
| ACE-Step-1.5-25Hz-LM-4B (base SFT) | 4,19B | mismo esquema | SFT sin DPO | Apache-2.0 | Hugging Face |
| ACE-Step-1.5-XL-25Hz-DiT-FlowDPO | 4,17B | decodificador de audio | Flow-DPO (Stage 3) | no disponible en la info | Hugging Face |
| ACE-Step-1.5-25Hz-Semantic-Tokenizer | no disponible | codec a 25 Hz | no aplica | no disponible en la info | Hugging Face |

No se han encontrado comparativas publicadas frente a modelos de generacion musical externos en la informacion disponible.

## Limitaciones y advertencias
- Sesgos: no se documentan analisis de sesgos de contenido, genero o cultura musical; con 497 subgeneros y 12 emociones, el rendimiento puede variar de forma notable entre ellos (en las muestras publicadas hay piezas con AES 1,83/5 frente a otras con 3,88/5).
- Alucinacion: no aplica en terminos de texto, pero la calidad musical puede degradarse en generos poco representados o en idiomas minoritarios (ro, cs, el, uk, th, id), donde no se publican muestras individuales.
- Duracion: el LM esta entrenado y evaluado para 48, 60 y 76–78 segundos; no hay evidencia de extrapolacion a canciones mas largas ni de coherencia en multiples secciones.
- Dependencia del ecosistema: el modelo no genera audio por si mismo; necesita el tokenizador semantico de 25 Hz y el DiT de Stage 3, y la evaluacion es sensible al sampler (`cs`, `gs`).
- Inicios abruptos: aunque el DPO reduce la tasa de inicios abruptos del 67,9% al 35,7%, mas de un tercio siguen por encima del umbral `-3 dB`.
- Licencia Apache-2.0: permite uso comercial sin restricciones declaradas, pero conviene revisar las licencias de los componentes auxiliares (tokenizador y DiT) antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la version DPO se creo el 24 de diciembre de 2026, por lo que carece de validacion de la comunidad.
- No se documenta filtro de contenido ni moderacion sobre las letras generadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B-DPO
- Modelo base SFT: https://huggingface.co/laion/ACE-Step-1.5-25Hz-LM-4B
- DiT de Stage 3 (Flow-DPO): https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-DiT-FlowDPO
- Tokenizador semantico de 25 Hz: https://huggingface.co/laion/ACE-Step-1.5-25Hz-Semantic-Tokenizer
- Demo interactiva (Space): https://huggingface.co/spaces/laion/acestep-15-25hz-gold-showcase
