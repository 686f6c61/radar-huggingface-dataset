# maximoai-co/prometheus-v2-models

## Resumen

PROMETHEUS v2 es una coleccion de 42 checkpoints de investigacion publicados por Maximo AI Research (Maximo AI Ltd, Lagos, Nigeria) para estudiar el coste de la tokenizacion en lenguas africanas. No es un asistente ni un modelo ajustado para seguir instrucciones: son modelos pequenos de laboratorio disenados para que cada numero del paper asociado pueda reproducirse cargando los pesos. La coleccion cubre tres tamanos (S, M y L), tres semillas por configuracion y cinco variantes de tokenizacion: byte-level puro (BYTE), subword con vocabulario BPE de 8192 entradas (BPE-8k) y tres variantes de chunking aprendido (MOIRAI, MOIRAI-L y MOIRAI-U), todas entrenadas sobre los mismos bytes de ingles, yoruba, hausa e igbo.

El modelo mas grande alcanza 33M de parametros, con anchuras de 512 y 8 capas, y se entrena con 400M bytes. La innovacion central es MOIRAI, un mecanismo de segmentacion aprendida que decide donde cortar la secuencia de bytes antes de alimentar las capas Transformer, con una variante (MOIRAI-U) que restringe los cortes para no romper caracteres UTF-8 ni separar marcas combinantes. El objetivo declarado es medir en bits por byte (FLORES-200) cuanto paga cada lengua por la eleccion de tokenizador.

La relevancia actual es metodologica: libera pesos, datos, codigo y registros de ejecucion de un experimento controlado sobre tokenizacion multilingue, un problema con impacto directo en el coste computacional y la calidad de modelos multilingues de mayor tamano. La licencia MIT y el formato safetensors facilitan la verificacion independiente, aunque el uso practico en produccion queda fuera del alcance declarado por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tokenizacion byte-level, BPE o chunking aprendido (MOIRAI) |
| Parametros totales | 3M a 5M (S), 11M a 14M (M), 25M a 33M (L) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en, yo (yoruba), ha (hausa), ig (igbo) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors por checkpoint) |

## Arquitectura y entrenamiento

Los modelos son Transformers de tipo decoder con tres escalas: S (anchura 256, 4 capas, 3M-5M parametros, 100M bytes de entrenamiento), M (anchura 384, 6 capas, 11M-14M parametros, 200M bytes) y L (anchura 512, 8 capas, 25M-33M parametros, 400M bytes). La entrada puede ser byte-level (256 valores de byte mas un id de inicio de texto), ids BPE de un vocabulario de 8192 entradas, o chunks producidos por el router de MOIRAI. La variante MOIRAI-L calcula la perdida de ratio por secuencia en lugar de por lote, y MOIRAI-U impone que ningun chunk empiece en un byte de continuacion UTF-8 ni en un byte inicial de marca combinante, de modo que ningun corte cae dentro de un caracter.

Los datos de entrenamiento son C4 (ODC-BY) para ingles y el corpus AfriBERTa (Apache-2.0) para yoruba, hausa e igbo, descontaminado contra los conjuntos de evaluacion. El script `scripts/build_data.py` del repositorio reconstruye la mezcla exacta desde fuentes fijadas. No se documenta RLHF ni DPO: son modelos de lenguaje base entrenados con objetivo de modelado de lenguaje, sin ajuste de instrucciones. La innovacion tecnica destacable es el router de chunking aprendido de MOIRAI, que sustituye la segmentacion fija por una decision aprendida sobre donde cortar la secuencia de bytes.

## Capacidades

- Modelado de lenguaje y calculo de verosimilitud a nivel de byte, util para medir compresion y perdida por idioma.
- Generacion de texto base (pipeline `text-generation`), sin ajuste para seguir instrucciones.
- Segmentacion aprendida de texto en chunks mediante el router de MOIRAI, con control de fronteras UTF-8 en la variante MOIRAI-U.
- Evaluacion multilingue en cuatro idiomas: ingles, yoruba, hausa e igbo.
- Reproduccion de resultados cientificos: cada checkpoint corresponde a una semilla y permite recalcular las cifras del paper.
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre tokenizacion multilingue: comparar BYTE, BPE-8k y MOIRAI sobre los mismos bytes permite aislar el efecto del tokenizador en la perdida por byte, con pesos y datos publicados para replicar el experimento.
- Auditoria de resultados cientificos: cargar los 42 checkpoints y recalcular las cifras de FLORES-200 del paper verifica de forma independiente las conclusiones sobre el coste de tokenizar lenguas africanas.
- Estudio de compresion y bits por byte: los modelos sirven como banco de pruebas para medir cuantos bits necesita cada idioma bajo cada esquema de segmentacion, con semillas multiples para estimar varianza.
- Desarrollo de tokenizadores para lenguas de bajos recursos: el vocabulario BPE-8k y las variantes MOIRAI ofrecen una referencia reproducible para evaluar disenos alternativos antes de escalar a modelos mayores.
- Analisis de fronteras UTF-8 y marcas combinantes: MOIRAI-U permite estudiar el impacto de restringir los cortes para no romper caracteres, relevante en yoruba y otras lenguas con diacriticos.
- Docencia y experimentacion de bajo coste: con 3M a 33M de parametros, los checkpoints se entrenan y evaluan en hardware modesto, lo que facilita replicar el pipeline completo en cursos o laboratorios.

## Benchmarks y rendimiento

Resultados a tamano L en FLORES-200, en bits por byte y media de 3 semillas:

| Modelo | Vistos (en yo ha ig) | Latin no vistos (sw zu so) | FLOPs de entrenamiento |
|---|---|---|---|
| BYTE | 1.767 | 4.086 | 6,57e16 |
| BPE-8k | 1.772 | 4.279 | 2,04e16 |
| MOIRAI | 1.821 | 4.183 | 3,66e16 |
| MOIRAI-U | 1.822 | 4.184 | 3,66e16 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo L (33M de parametros, unos 132 MB de pesos), y del orden de decenas de MB para los tamanos S y M.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Tambien es viable en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors` y el codigo del repositorio (`prometheus/models.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PROMETHEUS v2 (L) | 25M-33M | no disponible | Transformer con tokenizacion byte/BPE/chunking aprendido | MIT | Hugging Face, pesos y codigo publicos |
| H-Net | no disponible en la informacion | no disponible | Mamba-2 con dos etapas y chunking aprendido | no disponible | Referencia citada en el paper, sin datos de disponibilidad |
| AfriBERTa | no disponible en la informacion | no disponible | Modelo multilingue para lenguas africanas (corpus de entrenamiento) | Apache-2.0 (corpus) | Usado como fuente de datos, no como comparativa de rendimiento |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo mas grande tiene 33M de parametros; las ventajas de H-Net frente a BPE que cita el paper aparecen a escalas de cientos de millones a miles de millones de parametros, por lo que estos resultados no se extrapolan directamente.
- MOIRAI aqui usa capas Transformer y una sola etapa, mientras que H-Net emplea Mamba-2 y dos etapas; la comparacion con H-Net es estructuralmente limitada.
- No son asistentes ni estan ajustados para seguir instrucciones: no deben usarse como chatbots ni en tareas de instruccion sin ajuste adicional.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; al ser modelos base pequenos, la generacion libre puede ser incoherente.
- Cobertura limitada a cuatro idiomas (en, yo, ha, ig); no hay soporte documentado para castellano ni otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar usos con secuencias largas.
- Licencia MIT: permite uso comercial, pero los autores no ofrecen garantias ni soporte; el uso en produccion queda fuera del proposito declarado.
- Los datos de evaluacion estan descontaminados, pero la calidad de C4 y AfriBERTa condiciona los resultados; no se documentan analisis de sesgo por lengua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maximoai-co/prometheus-v2-models
- Paper: https://github.com/maximoai-co/prometheus/blob/main/paper/prometheus_v2.pdf
- Codigo: https://github.com/maximoai-co/prometheus
- Leaderboard DELPHI: https://huggingface.co/spaces/maximoai-co/delphi-leaderboard
- Dataset de registros de ejecucion: https://huggingface.co/datasets/maximoai-co/prometheus
- Dataset DELPHI-0: https://huggingface.co/datasets/maximoai-co/delphi-0
- Organizacion en Hugging Face: https://huggingface.co/maximoai-co
- Sitio de Maximo AI: https://maximoai.co
- API de Maximo: https://maximoai.co/platform
- Agente de codigo Syntax: https://maximoai.co/syntax
