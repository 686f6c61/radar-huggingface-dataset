# javipercor/minigolfo-golfo-titan-c500-v31-s101

## Resumen

Golfo-Titán v3.1 C500 (s101) es un modelo de lenguaje de tipo MoE disperso desarrollado por el usuario javipercor dentro del proyecto Parametro-Golfo, una linea de modelos enmarcada en el ecosistema abierto de CervantesLabs. El modelo emplea una arquitectura transformer con 18 capas, dimension de modelo de 640 y mezcla de expertos con 64 expertos de 192 dimensiones y top-6 mas un experto compartido, complementada con atencion hibrida (14 capas de sliding window attention de ventana 256 y 4 capas globales), codificacion posicional PLE y un modulo PostEngram. Se distribuye en formato safetensors FP32 con un repositorio de 15,2 GB e incluye cinco checkpoints intermedios de entrenamiento.

El problema que aborda es el entrenamiento reproducible y auditable de un modelo MoE pequeno especializado en lenguas ibericas (castellano, catalan, gallego y euskera) con bajo coste computacional. Su relevancia radica en la transparencia metodologica: el autor documenta el commit exacto del codigo, la revision del dataset y un resultado oficial de 0,9730 BPB en la evaluacion BPB v1.2 sobre el checkpoint final, con desglose por idioma. Es un modelo de investigacion mas que un producto listo para produccion, con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (14 capas SWA-256 + 4 capas globales), GQA 8/4 (Q=512, KV=256), 18 capas, dim 640 |
| Parametros totales | No disponible de forma explicita (el repositorio ocupa 15,2 GB en safetensors FP32 con cinco checkpoints) |
| Parametros activos | No disponible (MoE-64x192 top-6 + shared=1024, lo que situa los activos en el orden de cientos de millones, pero sin cifra oficial) |
| Longitud de contexto | No disponible de forma explicita; las capas SWA usan ventana de 256 tokens |
| Tipos de cuantizacion | No disponible (los pesos distribuidos estan en FP32; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Castellano, catalan, gallego y euskera |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

Golfo-Titán v3.1 C500 es un transformer de 18 capas con dimension de modelo 640 y atencion con query grouping 8/4 (Q=512, KV=256). La atencion es hibrida: 14 capas emplean sliding window attention con ventana de 256 tokens y 4 capas son globales, lo que reduce el coste cuadratico manteniendo acceso a contexto largo en las capas globales. El bloque MoE tiene 64 expertos de 192 dimensiones con top-6 activos mas un experto compartido de 1024 dimensiones, con enrutado wRouter. Se anaden componentes extra: Spline-KAN7, Canon-A/C con k=8, un modulo lexico (lex_v6 524k x 48) con tablas morfologicas UTF-8 y PLE-48, PostEngram de 262k x 24, Char-Ngram UTF-8, residual MoS-r64 con cuatro cabezas de copia multicapa, la señal u[t,j] y sufijos canonicos. El tokenizador es spanislm-16k-baseline, con vocabulario de 16.384 tokens.

El entrenamiento se realizo sobre una epoca estricta de las primeras 500.000 filas (500M tokens) del dataset `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), con filas_repetidas=0 y un computo estimado de 2,860e17 FLOPs con FlopCounterMode (contando MATH, X y QK). El optimizador es NorMuon Polar Express para pesos densos y AdEMAMix para el resto. No se documenta si hubo fases de RLHF, DPO o ajuste por instrucciones. El autor indica una adaptacion sobre el proyecto parametro-golfo de CervantesLabs y sobre la contribucion Cauce Lexico de EduardGilM (Apache-2.0). El resultado de referencia es 0,9730 BPB en el checkpoint ck_100, con desglose por idioma: castellano 0,8872, catalan 0,9654, gallego 1,0251 y euskera 1,1002.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera.
- Modelado de lenguaje con modulo lexico y tablas morfologicas UTF-8, orientado a capturar morfologia de lenguas ibericas.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas ni evaluaciones; no disponible.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues limitadas a los cuatro idiomas mencionados.
- Capacidad especial: cabezas de copia multicapa y residual MoS-r64, orientadas a copiar informacion del contexto; no se documenta vision ni audio.

## Casos de uso

- Investigacion sobre arquitecturas MoE de bajo coste: el checkpoint ck_100 y los intermedios (ck_010, ck_025, ck_050, ck_075) permiten estudiar la curva de aprendizaje con el mismo dataset y codigo, util para replicar experimentos de aprendizaje de lenguaje con presupuesto reducido.
- Evaluacion de tokenizadores y modelado morfologico en lenguas ibericas: el modulo lex_v6 con tablas morfologicas UTF-8 y el tokenizador de 16.384 tokens hacen del modelo un banco de pruebas para medir BPB por idioma (castellano, catalan, gallego, euskera).
- Generacion de texto en castellano para tareas de baja latencia: con un modelo de ~18 capas y activacion MoE top-6, los costes de inferencia por token son moderados para experimentos academicos en entornos con una unica GPU.
- Prototipado de aplicaciones de escritura asistida en catalan/gallego/euskera: el desglose BPB (0,9654 CA, 1,0251 GL, 1,1002 EU) permite estimar calidad relativa por idioma antes de integrar el modelo en una demo.
- Estudio comparativo de atencion hibrida (SWA-256 + global): util para investigar el equilibrio entre ventana local y capas globales en tareas de contexto medio.
- Base para ajuste fino supervisado en tareas concretas: al estar bajo licencia Apache-2.0 y en safetensors FP32, es posible adaptarlo con tecnicas LoRA a dominios como resumen o clasificacion en las cuatro lenguas.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del evaluador BPB v1.2 del autor en el checkpoint ck_100:

| Metrica | Valor |
|---|---|
| BPB v1.2 global | 0,9730 |
| BPB castellano (ES) | 0,8872 |
| BPB catalan (CA) | 0,9654 |
| BPB gallego (GL) | 1,0251 |
| BPB euskera (EU) | 1,1002 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio completo de 5 checkpoints en FP32 ocupa 15,2 GB; un solo checkpoint FP32 estaria en el orden de 3 GB, pero el numero exacto de parametros no se documenta.
- GPU recomendadas: no disponibles; por el tamano (18 capas, dim 640, MoE-64x192), es esperable que quepa en GPUs consumer como RTX 3090/4090 en FP32 o FP16, aunque no hay confirmacion oficial.
- Cabe en GPU consumer: previsiblemente si, pero sin datos verificados de VRAM.
- Opciones de despliegue: los pesos estan en safetensors; se necesita cargar el codigo del repo `Javipercor/parametro-golfo` en el commit `83dd5c25` para ejecutar la arquitectura personalizada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con modelos comparables. Por tamano de vocabulario y enfoque en lenguas ibericas, podria compararse con modelos pequenos tipo encoder/decoder ibéricos, pero la informacion proporcionada no incluye resultados de terceros.

| Modelo | Parametros | Contexto | Resultado BPB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Golfo-Titán v3.1 C500 | No disponible (MoE-64x192 top-6) | No disponible (SWA-256 + globales) | 0,9730 (ck_100) | Apache-2.0 | Hugging Face (javipercor) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan analisis de sesgos; el entrenamiento sobre 500M tokens de un dataset especifico puede heredar sesgos del corpus.
- Riesgo de alucinacion: un modelo con 500M tokens de entrenamiento y sin fase de alineacion documentada tiene alta probabilidad de generar contenido factual incorrecto.
- Limitaciones de contexto: la ventana SWA de 256 tokens con solo 4 capas globales limita el razonamiento de largo alcance; la longitud maxima de contexto no esta documentada.
- Rendimiento desigual por idioma: el BPB en euskera (1,1002) y gallego (1,0251) es claramente peor que en castellano (0,8872), lo que se traduce en menor calidad relativa.
- Licencia: Apache-2.0 permite uso comercial, pero se deben respetar las atribuciones a CervantesLabs (parametro-golfo) y a EduardGilM (Cauce Lexico).
- Caveat de produccion: el modelo requiere codigo personalizado del repositorio del autor para cargar la arquitectura, no tiene integraciones estandar documentadas (vLLM, llama.cpp, Ollama) y presenta 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion por la comunidad.
- No hay documentacion de tool calling, agentes ni ajuste por instrucciones, por lo que no es adecuado como asistente conversacional sin ajuste adicional.

## Enlaces

- Hugging Face: https://huggingface.co/javipercor/minigolfo-golfo-titan-c500-v31-s101
- Codigo (commit exacto): https://github.com/Javipercor/parametro-golfo/commit/83dd5c255ece826c67da945a211cebb5f49979f9
- Proyecto base: https://github.com/cervanteslabs/parametro-golfo
- Contribucion Cauce Lexico: https://github.com/cervanteslabs/parametro-golfo/pull/48
- Dataset: rubenfb23/parametro-golfo-train (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
