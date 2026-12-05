# hsilvosa/feishengmt

## Resumen

feishengmt es un modelo de traduccion automatica especializado en ficcion wuxia y xianxia, desarrollado por hsilvosa como un ajuste fino (LoRA fusionado en los pesos) del modelo tencent/Hy-MT2-1.8B. Resuelve un problema muy concreto: la traduccion del chino al ingles de novelas web de artes marciales y cultivacion, un genero con vocabulario propio (terminos de cultivacion, honorificos, nombres recurrentes) que los modelos de traduccion genericos tratan de forma inconsistente. El modelo tiene 1.791.080.448 parametros y se distribuye bajo licencia Apache 2.0.

La version 1.2 incorpora un glosario curado (Glossary v2, 175 terminos de cultivacion, honorificos, sectas y objetos) y una etapa de ajuste por preferencias. El modelo esta construido principalmente para ingles, pero una segunda etapa corta lo adapta para responder tambien en frances, portugues, espanol, indonesio, japones y coreano cuando se solicita explicitamente. Se distribuye junto con un pipeline en Python que segmenta el texto en ventanas de parrafos completos (hasta 400 caracteres), inyecta entradas del glosario y verifica la coherencia de parrafos y comillas en la salida.

Es relevante ahora porque cubre un nicho desatendido por los modelos de traduccion generalistas y porque su autor publica una evaluacion comparativa rigurosa frente al modelo base y frente a Index-Translate-2B, con intervalos de confianza por bootstrap. Ademas ofrece versiones cuantizadas GGUF (1,1 GB) y ONNX/WebGPU para navegador, lo que facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hunyuan_v1_dense), ajuste fino LoRA fusionado sobre tencent/Hy-MT2-1.8B |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el pipeline trabaja con ventanas de hasta 400 caracteres) |
| Tipos de cuantizacion | GGUF disponible en repo separado (1,1 GB); ONNX/WebGPU para navegador |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y ONNX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de tencent/Hy-MT2-1.8B, un transformer denso de 1.800 millones de parametros orientado a traduccion. Sobre esa base se aplico un ajuste fino con LoRA que posteriormente se fusiono en los pesos, entrenado sobre texto wuxia y xianxia. El entrenamiento se centro en dos objetivos: adquirir el vocabulario y las convenciones del genero (terminos de cultivacion, honorificos como Senior/Junior Brother, nombres recurrentes) y operar a nivel de parrafo en lugar de fragmentos cortos, generando las comillas de forma autonoma incluso cuando el chino usa corchetes angulares o caracteres tradicionales, cuando una cita abarca varios parrafos o cuando la entrada empieza o termina a mitad de una cita.

La version 1.2 anade una etapa de ajuste por preferencias sobre la 1.1 y actualiza el glosario a Glossary v2. El pipeline incluido aplica coincidencia de spans no solapados sobre el glosario, reglas ampliadas para unidades de tiempo (时辰, 一炷香, 一盏茶, 一刻钟), presets de convencion (core, ri, martial, pinyin) y overrides opcionales por novela. Tras la traduccion verifica que la salida conserve los mismos parrafos y las mismas comillas que el origen, y reintenta en partes mas pequenas cuando no se cumple. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Traduccion chino-ingles de ficcion wuxia y xianxia a nivel de parrafo, con vocabulario especializado del genero.
- Traduccion a frances, portugues, espanol, indonesio, japones y coreano cuando se solicita el idioma en el prompt (sin el pipeline especializado, que es solo para ingles).
- Generacion autonoma de comillas y preservacion de la estructura de parrafos, incluidos casos de citas multi-parrafo y entradas que empiezan o terminan a mitad de cita.
- Manejo de caracteres tradicionales y de comillas chinas de estilo 「」.
- Aplicacion de glosario curado de 175 terminos de cultivacion, honorificos, sectas y objetos, con presets de convencion y overrides por novela.
- Ajuste por preferencias (version 1.2) orientado a reducir omisiones de frases y a mantener nombres propios.
- No se menciona soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion de novelas web para plataformas de publicacion: el modelo procesa capitulos completos mediante el pipeline de ventanas de hasta 400 caracteres, manteniendo la estructura de parrafos y comillas, lo que reduce la revision manual antes de publicar.
- Localizacion de catalogos de wuxia/xianxia a varios idiomas: cambiando el nombre del idioma en el prompt se obtienen versiones en frances, portugues, espanol, indonesio, japones o coreano, util para editoriales que licencian obras chinas en multiples mercados.
- Traduccion asistida para fansubs y comunidades de traduccion: el glosario con presets (core, ri, martial, pinyin) permite fijar convenciones coherentes entre capitulos y entre traductores de un mismo proyecto.
- Preprocesado de corpus para investigacion en PLN: el modelo sirve para generar traducciones de referencia de novelas chinas y estudiar terminologia de genero, con evaluacion reproducible mediante chrF, BLEU y COMET.
- Despliegue en navegador o en equipos sin GPU: la version ONNX/WebGPU y la GGUF de 1,1 GB permiten traduccion local en el cliente, util para lectores que quieren traducir mientras leen sin enviar texto a un servidor.
- Traduccion por lotes en pipelines de CI o scripts: la CLI (`python -m webnovel_mt.translate`) acepta glosarios TSV personalizados, lo que facilita integrar la traduccion en flujos automatizados de procesamiento de capitulos.
- Creacion de glosarios por obra: la opcion de overrides por novela permite fijar nombres propios y terminos especificos de una saga concreta sin contaminar el glosario general.

## Benchmarks y rendimiento

Evaluacion de la version 1.2 sobre tres conjuntos (novelas no vistas, test externo de BWB y dominio interno), decodificacion greedy, ventana completa como un unico prompt:

| Sistema | Novelas no vistas chrF / BLEU / COMET | Test externo chrF / BLEU / COMET | Dominio interno chrF / BLEU / COMET |
|---|---|---|---|
| feishengmt 1.2 | 49,1 / 19,2 / 78,1 | 53,0 / 22,6 / 81,2 | 55,2 / 23,1 / 77,6 |
| feishengmt 1.1 | 47,7 / 19,1 / 77,3 | 51,6 / 21,8 / 80,6 | 53,3 / 22,3 / 76,6 |
| feishengmt 1.0 | 43,2 / 15,2 / 76,2 | 48,2 / 18,6 / 79,6 | 52,9 / 21,6 / 76,8 |
| Hy-MT2-1.8B (base) | 45,9 / 15,9 / 78,0 | 49,0 / 18,7 / 81,0 | 45,9 / 13,2 / 76,5 |
| Index-Translate-2B | 48,7 / 18,8 / 78,3 | 51,8 / 21,3 / 81,2 | 50,3 / 15,5 / 77,1 |

Diferencias de COMET de la version 1.2 con intervalo de confianza del 95 % (bootstrap pareado):

| | Frente a 1.1 | Frente a 1.0 | Frente al modelo base | Frente a Index-Translate-2B |
|---|---|---|---|---|
| Novelas no vistas | +0,9 (+0,6 a +1,1) | +1,9 (+1,5 a +2,3) | +0,1 (-0,2 a +0,4) | -0,2 (-0,5 a +0,0) |
| Test externo | +0,7 (+0,6 a +0,8) | +1,6 (+1,3 a +2,1) | +0,3 (+0,1 a +0,4) | +0,0 (-0,1 a +0,2) |
| Dominio interno | +1,0 (+0,5 a +1,7) | +0,8 (+0,5 a +1,1) | +1,1 (+0,8 a +1,5) | +0,5 (+0,2 a +0,8) |

chrF, no usado en entrenamiento, sube junto con COMET: +1,4, +1,4 y +1,9 frente a la 1.1. Las traducciones son mas completas (unas 1,02 palabras por palabra de referencia frente a 0,93-0,96 de la 1.1), en parte por menos frases omitidas y por nombres conservados. En un conjunto de 22 pasajes de novelas antiguas en caracteres tradicionales sin referencias, la puntuacion sin referencia sube de -42,7 (1.1) a -40,5, pero Index-Translate-2B sigue por delante (-36,7): el chino antiguo no esta resuelto.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): en torno a 3,6 GB para los 1.791 millones de parametros, mas overhead de activaciones y cache.
- La version GGUF de 1,1 GB permite inferencia en CPU o en GPU de gama baja con llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) para fp16; para lotes grandes o mayor throughput, A100 o H100.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas en fp16 y en practicamente cualquier GPU moderna con la GGUF cuantizada.
- Opciones de despliegue: transformers (>=5.6) con el pipeline incluido, llama.cpp u Ollama con la GGUF, ONNX Runtime Web/WebGPU para navegador. No se menciona soporte explicito de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET (test externo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| feishengmt 1.2 | 1,79 B | no disponible | 81,2 | Apache 2.0 | HF (safetensors, GGUF, ONNX) |
| Hy-MT2-1.8B (base) | 1,8 B | no disponible | 81,0 | no disponible en la informacion | HF (Tencent) |
| Index-Translate-2B | 2 B (aprox.) | no disponible | 81,2 | no disponible en la informacion | HF |

feishengmt 1.2 supera al modelo base en chrF y BLEU de forma clara en los tres conjuntos y en COMET en el test externo y en dominio interno, mientras que en novelas no vistas la diferencia en COMET frente al base no es concluyente (+0,1, intervalo -0,2 a +0,4). Frente a Index-Translate-2B, la ventaja es solida en dominio interno (+0,5) y neutra en el test externo, mientras que en novelas no vistas queda ligeramente por detras (-0,2). La ventaja practica de feishengmt esta en el pipeline, el glosario y las versiones ligeras para despliegue.

## Limitaciones y advertencias

- El modelo esta construido principalmente para chino-ingles; el soporte de frances, portugues, espanol, indonesio, japones y coreano proviene de una segunda etapa corta y el pipeline de validacion solo cubre ingles, por lo que el autor recomienda enviar un parrafo o ventana corta y revisar el resultado manualmente.
- El chino antiguo y las novelas en caracteres tradicionales no estan resueltos: en el conjunto de 22 pasajes antiguos, la puntuacion sin referencia (-40,5) queda por debajo de Index-Translate-2B (-36,7).
- Riesgo de omision de frases y de perdida de nombres propios, mitigado en parte por la etapa de preferencias de la 1.2 pero no eliminado.
- El glosario v2 no incluye nombres especificos de novelas; para mantener nombres propios hay que aportar overrides por novela mediante `--glossary`.
- Es un modelo derivado de Hy-MT2-1.8B y no esta respaldado por Tencent; la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base.
- No se han publicado datos sobre sesgos, robustez ante entradas adversarias ni comportamiento fuera del dominio de ficcion wuxia/xianxia.
- La longitud de contexto nativa no se documenta; el pipeline asume ventanas de hasta 400 caracteres, por lo que textos mas largos deben segmentarse.
- No se menciona soporte de tool calling ni de modo de razonamiento explicito; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt
- Version GGUF: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Version ONNX/WebGPU: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Blog del autor sobre el desarrollo: https://hsilvosa.com/projects/feishengmt/
- Paper de referencia del corpus BWB (Jiang et al., 2022): no disponible como enlace en la informacion proporcionada
- Paper citado en los tags (arXiv:2605.22064): https://arxiv.org/abs/2605.22064
