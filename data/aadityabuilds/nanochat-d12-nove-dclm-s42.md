# aadityabuilds/nanochat-d12-nove-dclm-s42

## Resumen

nanochat-d12-nove-dclm-s42 es un modelo de lenguaje de tipo transformer denso desarrollado por el usuario aadityabuilds dentro del proyecto nanochat, un marco de entrenamiento de modelos de lenguaje desde cero. Se trata de un modelo de 12 capas con anchura d_model de 768 y 6 cabezas de atención, entrenado sobre la ventana de contexto de 2048 tokens con un patrón de atención deslizante SSSL.

El modelo forma parte de un estudio de ablación sobre "value embeddings" (embeddings de valor) en datos de preentrenamiento. Concretamente, esta variante es el control sin value embeddings (no-VE) entrenado sobre el corpus DCLM (DataComp-LM), con semilla 42. El objetivo es comparar resultados de interpretabilidad entre distintos corpus de preentrenamiento (ClimbMix, DCLM y Atlantic-CC) manteniendo la misma arquitectura y receta de entrenamiento.

Su relevancia es principalmente de investigación: permite validar si los hallazgos de interpretabilidad sobre value embeddings se mantienen independientemente del corpus de datos utilizado. No está orientado a uso en producción ni a tareas de usuario final, sino a experimentos reproducibles de interpretabilidad y ablación de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 12 capas, d_model 768, 6 cabezas, patron de atencion deslizante SSSL |
| Parametros totales | No disponible (el repo ocupa 5,1 GB, pero no se indica el recuento exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | dataset-terms (pesos liberados para investigacion; datos de entrenamiento CC BY 4.0) |
| Formato de pesos | No disponible explicitamente (libreria nanochat; el repo incluye tokenizer y checkpoints) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura nanochat, un transformer denso de 12 capas con anchura d_model de 768 y 6 cabezas de atencion. La ventana de contexto es de 2048 tokens y emplea un patron de atencion deslizante denominado SSSL. Esta variante concreta no incorpora value embeddings (no-VE), lo que la convierte en el control del estudio de ablacion.

El entrenamiento se realizo desde cero sobre el corpus mlfoundations/dclm-baseline-1.0-parquet (commit 817d6752765f6a41261085171dd546b104f60626), con los documentos barajados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 2205 pasos de 524.288 tokens cada uno, lo que suma 1,16 mil millones de tokens (ratio parametros:datos de 10,5 segun la nomenclatura nanochat). El entrenamiento se llevo a cabo en una unica GPU H100 80GB HBM3, con torch.compile desactivado y empaquetado best-fit alineado a BOS. El tokenizador es el BPE de nanochat de 32.768 tokens (photonmz/nanochat-ve), incluido en el directorio `tokenizer/`. Se guardaron checkpoints cada 250 pasos mas el final (9 en total), con estado del optimizador solo para el paso final.

## Capacidades

- Generacion de texto autoregresiva basica como modelo base (no ajustado con instrucciones).
- Razonamiento y modelado de lenguaje a nivel de preentrenamiento, sin capacidades de chat ni alineacion RLHF/DPO documentadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Capacidades especiales: no disponibles. El modelo esta disenado para experimentos de interpretabilidad sobre value embeddings y ablacion de datos de preentrenamiento.

## Casos de uso

- Estudio de interpretabilidad de value embeddings: el modelo sirve como control no-VE para comparar activaciones y representaciones frente a variantes con value embeddings entrenadas sobre el mismo corpus DCLM, permitiendo aislar el efecto de los value embeddings.
- Ablacion de corpus de preentrenamiento: al compartir arquitectura y receta con las variantes entrenadas sobre ClimbMix y Atlantic-CC, permite comparar curvas de bits por byte (bpb) y resultados de interpretabilidad entre corpus.
- Reproducibilidad de experimentos: los hashes en `SHA256SUMS`, el commit del dataset y el job de Sherlock (55469495) permiten reproducir el entrenamiento y verificar la procedencia de los pesos.
- Analisis de curvas de entrenamiento: los 9 checkpoints intermedios (cada 250 pasos) permiten estudiar la evolucion de la perdida de validacion (de 1,3700 bpb en el paso 250 a 1,0544 bpb en el paso 2205).
- Investigacion sobre tokenizacion BPE: el tokenizador de 32.768 tokens incluido permite analizar el impacto de la tokenizacion en modelos de escala reducida.
- Docencia y formacion: modelo pequeno (12 capas, 1,16B tokens de entrenamiento) adecuado para demostrar el ciclo completo de preentrenamiento, evaluacion en bpb y analisis de interpretabilidad en un entorno de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento proporcionado es la evolucion de bits por byte (bpb) en validacion:

| Paso | bpb de validacion |
|---|---|
| 250 | 1,3700 |
| 500 | 1,2287 |
| 750 | 1,1838 |
| 1000 | 1,1516 |
| 1250 | 1,1247 |
| 1500 | 1,1017 |
| 1750 | 1,0816 |
| 2000 | 1,0647 |
| 2205 | 1,0544 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento se realizo en una H100 80GB HBM3; por el tamano del repo (5,1 GB, que incluye 9 checkpoints y tokenizer) y la arquitectura (12 capas, d_model 768), la inferencia en precision completa deberia caber en GPUs consumer de gama alta, aunque no se documenta.
- GPU recomendadas: H100 80GB para entrenamiento (documentado); para inferencia no se especifican.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: la model card indica cargar con el build nanochat del estudio VE (`checkpoint_manager.load_model`, tag `abl_dclm_d12_nove_s42`) y descargar con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de las variantes hermanas del estudio (ClimbMix, Atlantic-CC) en la informacion proporcionada, por lo que no es posible una comparativa numerica. Cualitativamente, las alternativas directas son las otras variantes del mismo estudio de ablacion:

| Modelo | Value embeddings | Corpus | Licencia |
|---|---|---|---|
| nanochat-d12-nove-dclm-s42 | No | DCLM | dataset-terms |
| Variantes con VE sobre DCLM | Si | DCLM | no disponible |
| Variantes sobre ClimbMix | no disponible | ClimbMix | no disponible |
| Variantes sobre Atlantic-CC | no disponible | Atlantic-CC | no disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no esta disenado para conversacion, agentes ni tareas de usuario final.
- Contexto limitado a 2048 tokens, insuficiente para tareas que requieran ventanas largas.
- Entrenado con solo 1,16 mil millones de tokens, lo que limita su calidad frente a modelos de escala mayor.
- No se documentan idiomas soportados ni sesgos conocidos; se desconoce su comportamiento multilingue.
- Riesgo de alucinacion propio de un modelo base de escala reducida, sin datos de evaluacion al respecto.
- Licencia dataset-terms: los pesos se liberan para investigacion; los datos de entrenamiento son CC BY 4.0 y deben consultarse los terminos del dataset antes de redistribuir.
- No hay evidencia de uso comercial permitido; el aviso de licencia apunta a fines de investigacion.
- Depende de un build especifico de nanochat (VE-study) para su carga, lo que reduce la portabilidad a otros frameworks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d12-nove-dclm-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador: https://huggingface.co/photonmz/nanochat-ve
