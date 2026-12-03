# minpeter/koasr-0.6b

## Resumen

KoASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano, desarrollado por el usuario minpeter y publicado bajo el paraguas de la "KoASR Suite", una coleccion de modelos ASR para coreano comercialmente seguros. Se trata de un fine-tuning del modelo base Qwen/Qwen3-ASR-0.6B, sobre el que se ha aplicado una adaptacion en seis dominios del coreano, robustez ante audio telefonico de 8 kHz, sesgo contextual mediante hotwords en el prompt de sistema, replay de ingles y entrenamiento anti-alucinacion en segmentos no hablados.

El modelo resuelve un problema concreto del ecosistema ASR coreano: la mayoria de los corpus y modelos disponibles (AI Hub, CC-BY-NC) no son utilizables en productos comerciales. KoASR-0.6B se distribuye con licencia Apache-2.0 y declara un 0% de datos con restricciones no comerciales, lo que lo hace apto para integracion en produccion sin fricciones legales. Con 782 millones de parametros, se posiciona como una alternativa ligera frente a modelos ASR de mayor tamano.

La relevancia actual del modelo radica en su relacion calidad/tamano: segun la model card, con un tercio de los parametros de TeamUNIVA/qwen3_asr_1.7b_ko, obtiene mejores resultados en el benchmark independiente KoASR-WildBench y elimina por completo la alucinacion en silencios (0,0% frente al 18,0% del modelo mayor). El repositorio ocupa 9,4 GB e incluye pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3-ASR, pipeline qwen3_asr) |
| Parametros totales | 782.426.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que el modelo deriva de Qwen/Qwen3-ASR-0.6B y se sirve con el pipeline `qwen3_asr` de Hugging Face. El autor describe el proceso de fine-tuning como una adaptacion en seis dominios del coreano, complementada con entrenamiento especifico para robustez ante audio telefonico de 8 kHz, replay de ingles para preservar capacidad bilingue y entrenamiento anti-alucinacion sobre segmentos no hablados mediante la emision de la etiqueta `language None<asr_text>`.

Una innovacion destacable es el sesgo contextual mediante hotwords introducidas en el prompt de sistema, que permite mejorar el reconocimiento de vocabulario especifico de dominio. La model card reporta una ganancia de +0,511 puntos porcentuales con hotwords. El autor menciona ademas una hoja de ruta v3 en curso sobre un corpus de 210 horas (Emilia-YODAS KO, Google SVQ y code-switching coreano-ingles en cuatro capas) con Model Soups y futuros informes de latencia en T4/RTX con batch size 1. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en coreano con salida de texto transcrito.
- Transcripcion bilingue coreano-ingles, con replay de ingles para mantener el rendimiento en ese idioma.
- Robustez ante audio telefonico de banda estrecha (8 kHz).
- Sesgo contextual mediante hotwords en el prompt de sistema para vocabulario de dominio especifico.
- Deteccion de segmentos no hablados con supresion de alucinaciones (etiqueta `language None<asr_text>`).
- Adaptacion a seis dominios del coreano (los dominios concretos no se detallan en la informacion disponible).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de atencion al cliente telefonica: el entrenamiento especifico en audio de 8 kHz y la supresion de alucinacion en silencios lo hacen adecuado para grabaciones de call center, donde los segmentos sin voz son frecuentes y deben transcribirse como vacios.
- Subtitulado de contenido audiovisual coreano: la transcripcion con soporte de code-switching coreano-ingles cubre videos con terminologia tecnica en ingles intercalada.
- Actas y notas de reuniones: el sesgo por hotwords permite inyectar nombres de participantes, productos o jerga interna para mejorar la precision en vocabulario especifico.
- Dictado y entrada de voz en aplicaciones: su tamano de 782 millones de parametros facilita el despliegue en infraestructura modesta para transcripcion en tiempo casi real.
- Indexacion y busqueda de archivos de audio: la transcripcion masiva de grabaciones permite generar indices de texto searchable en archivos corporativos.
- Sistemas de subtitulado en directo para accesibilidad: la licencia Apache-2.0 y la ausencia de datos no comerciales permiten integrarlo en productos comerciales sin restricciones de uso.
- Preprocesado de pipelines de voz a texto para posterior analitica: la salida limpia en segmentos no hablados reduce ruido en etapas posteriores de NLP.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el dataset TeamUNIVA/ko_asr_benchmarks (zeroth 449 + common_voice_ko 564 + fleurs_ko 382), metrica kocer `min(TN, ITN)`, y sobre KoASR-WildBench (240 clips, SemASR-100):

| Modelo | fleurs_ko (382) | Media 3-Set Gold | Alucinacion en silencio | WildBench SemASR-100 | Ganancia hotword |
|---|---|---|---|---|---|
| minpeter/koasr-0.6b (v2) | 2,736% | 3,882% | 0,0% | 73,9 | +0,511 pp |
| minpeter/koasr-0.6b (v1) | 3,255% | 4,005% | no disponible | no disponible | no disponible |
| Qwen/Qwen3-ASR-0.6B (base) | 2,419% | 4,512% | no disponible | 73,4 | no disponible |
| TeamUNIVA/qwen3_asr_1.7b_ko | 1,045% | 2,510% | 18,0% | 71,1 | +0,056 pp |

Nota: en fleurs_ko el modelo base obtiene mejor WER que la version fine-tuneada (2,419% frente a 2,736%), mientras que en la media de los tres conjuntos y en WildBench el fine-tuning mejora al base. El modelo de 1,7B mantiene mejor WER en los conjuntos de referencia pero peor rendimiento en WildBench y una tasa de alucinacion en silencio del 18,0%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 782 millones de parametros, en fp16 el peso ocupa aproximadamente 1,6 GB; en cuantizacion de 8 bits, en torno a 0,8 GB, y en 4 bits, alrededor de 0,4 GB, mas el overhead del codificador de audio y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores; el autor menciona futuros informes de latencia en T4 y RTX.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en cuantizacion, aunque no hay cifras oficiales.
- Opciones de despliegue: no se documentan opciones especificas; al usar el pipeline `qwen3_asr`, se espera compatibilidad con el ecosistema Transformers. No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor anuncia que los publicara en la version v3 con batch size 1 en T4/RTX.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | fleurs_ko | WildBench SemASR-100 | Alucinacion silencio | Licencia |
|---|---|---|---|---|---|---|
| minpeter/koasr-0.6b (v2) | 782 M | ko, en | 2,736% | 73,9 | 0,0% | Apache-2.0 |
| Qwen/Qwen3-ASR-0.6B (base) | 0,6 B (no confirmado) | no disponible | 2,419% | 73,4 | no disponible | no disponible |
| TeamUNIVA/qwen3_asr_1.7b_ko | 1,7 B (segun nombre) | ko | 1,045% | 71,1 | 18,0% | no disponible |

El modelo se posiciona como la opcion mas ligera y con menor alucinacion en silencios del grupo, a costa de un WER algo superior en fleurs_ko frente al modelo de 1,7B.

## Limitaciones y advertencias

- El WER en fleurs_ko (2,736%) es peor que el del modelo base (2,419%), lo que sugiere una ligera perdida en audio de dominio generico tras el fine-tuning.
- Cobertura limitada a coreano e ingles; no se documenta soporte de otros idiomas.
- No se detallan los seis dominios de adaptacion ni la composicion exacta del corpus de entrenamiento, lo que dificulta evaluar el sesgo de dominio.
- Alucinacion en silencios reportada como 0,0% en el benchmark del autor, pero no verificada de forma independiente.
- La model card es la unica fuente de los benchmarks; no se han publicado evaluaciones externas.
- No se documentan sesgos demograficos, dialectales ni de genero; el rendimiento en variantes dialectales del coreano no esta cuantificado.
- No se especifican requisitos de hardware ni latencia, lo que complica la planificacion de despliegue en produccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara la ausencia de datos no comerciales sin verificacion independiente.
- Solo 4 descargas y 2 likes en el momento de la consulta, lo que indica un modelo muy reciente y con poca validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-0.6b
- Coleccion KoASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset de benchmarks: https://huggingface.co/datasets/TeamUNIVA/ko_asr_benchmarks
- Modelo de referencia de 1,7B: https://huggingface.co/TeamUNIVA/qwen3_asr_1.7b_ko
