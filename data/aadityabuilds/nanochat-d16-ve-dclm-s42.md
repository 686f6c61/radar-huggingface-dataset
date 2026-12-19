# aadityabuilds/nanochat-d16-ve-dclm-s42

## Resumen
nanochat-d16-ve-dclm-s42 es un modelo base de tipo transformer denso desarrollado por aadityabuilds en el marco del proyecto nanochat, pensado para estudios de interpretabilidad. Concretamente, forma parte de una ablacion de datos de preentrenamiento sobre embeddings de valor (value embeddings, VE): la misma arquitectura y receta se entrena con ClimbMix, DCLM y Atlantic-CC para comprobar si los resultados de interpretabilidad se mantienen entre corpus distintos.

El modelo tiene 16 capas, ancho d_model de 1024, 8 cabezas de atencion y una longitud de secuencia de 2048 tokens, con un patron de ventana SSSL. Se entrena desde cero sobre 2.470 millones de tokens (4704 pasos de 524.288 tokens) del dataset mlfoundations/dclm-baseline-1.0-parquet, con una unica GPU H100 de 80 GB HBM3 y una relacion parametros:datos de 10,5, coherente con la receta nanochat.

Su relevancia es metodologica, no de producto: es un checkpoint de investigacion para analizar como los embeddings de valor se comportan segun el corpus de preentrenamiento, con checkpoints intermedios cada 250 pasos y una curva de validacion en bits por byte (bpb) que llega a 0,9686 en el paso final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 16 capas, d_model 1024, 8 cabezas, seq len 2048, patron de ventana SSSL, con value embeddings completos |
| Parametros totales | no disponible (no se publica el recuento exacto; el repo ocupa 31,6 GB con 19 checkpoints) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (dataset-terms; pesos liberados para investigacion, datos de entrenamiento CC BY 4.0) |
| Formato de pesos | no disponible (checkpoints del build VE-study de nanochat, con hashes en SHA256SUMS) |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia nanochat con 16 capas, dimension de modelo 1024 y 8 cabezas de atencion, entrenado con longitud de secuencia 2048 y un patron de ventana SSSL. La innovacion principal frente a un nanochat base es la inclusion de value embeddings completos, indexados por token, que se estudian como objeto de interpretabilidad. El tokenizador es un BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el repositorio bajo `tokenizer/`.

El entrenamiento se realizo desde cero sobre mlfoundations/dclm-baseline-1.0-parquet (commit 817d6752765f6a41261085171dd546b104f60626), con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Se ejecutaron 4704 pasos con un batch total de 524.288 tokens, sumando 2,47B tokens, con empaquetado best-fit alineado a BOS y torch.compile desactivado. Los pasos 1-4000 provienen de la ejecucion original y el entrenamiento se reanudo en el paso 4000 sobre shards nuevos no leidos tras corregir un problema de capacidad de datos, sin repetir documentos; el batch de dispositivo fue de 32 hasta el paso 4000 y de 16 despues, manteniendo el batch total. Se guardaron 19 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo en el ultimo paso.

## Capacidades
- Generacion de texto autoregresiva como modelo base (no se indica ajuste de instrucciones).
- Razonamiento y modelado de lenguaje general de escala pequena (2,47B tokens de entrenamiento, contexto de 2048 tokens).
- Analisis de interpretabilidad mediante value embeddings indexados por token, el proposito principal del checkpoint.
- Comparacion controlada entre corpus de preentrenamiento (DCLM frente a ClimbMix y Atlantic-CC) dentro de la misma ablacion.
- Seguimiento de la dinamica de entrenamiento gracias a los 19 checkpoints intermedios.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponible.

## Casos de uso
- Investigacion de interpretabilidad: cargar el checkpoint con `checkpoint_manager.load_model` del build VE-study y analizar la estructura de los value embeddings indexados por token para estudiar mecanismos internos del modelo.
- Ablacion de corpus de preentrenamiento: comparar este modelo (DCLM) con las variantes entrenadas en ClimbMix y Atlantic-CC bajo la misma arquitectura y receta para aislar el efecto de los datos.
- Estudio de dinamica de entrenamiento: usar los 19 checkpoints (cada 250 pasos) para trazar la evolucion de representaciones internas a lo largo del entrenamiento.
- Validacion de recetas de entrenamiento a escala pequena: reproducir el pipeline nanochat (empaquetado best-fit, relacion parametros:datos de 10,5) en una unica H100 de 80 GB como banco de pruebas antes de escalar.
- Analisis de curvas de perdida: emplear la serie de bits por byte de validacion (de 1,2865 en el paso 250 a 0,9686 en el paso 4704) como referencia para detectar anomalias en reentrenamientos.
- Docencia y experimentacion academica: modelo de bajo coste computacional para ensenar tecnicas de interpretabilidad y preentrenamiento sin requerir infraestructura grande.
- Generacion de texto basica en entornos de investigacion: uso como modelo base para experimentos de continuacion de texto dentro de su ventana de 2048 tokens, sin expectativas de calidad de producto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion en bits por byte:

| Paso | Val bpb |
|---|---|
| 250 | 1,2865 |
| 500 | 1,1734 |
| 750 | 1,1293 |
| 1000 | 1,1062 |
| 1250 | 1,0905 |
| 1500 | 1,0789 |
| 1750 | 1,0682 |
| 2000 | 1,0567 |
| 2250 | 1,0454 |
| 2500 | 1,0356 |
| 2750 | 1,0257 |
| 3000 | 1,0166 |
| 3250 | 1,0078 |
| 3500 | 0,9996 |
| 3750 | 0,9917 |
| 4000 | 0,9844 |
| 4250 | 0,9778 |
| 4500 | 0,9722 |
| 4704 | 0,9686 |

## Requisitos de hardware
- Entrenamiento: el autor indica 1x H100 80GB HBM3 para los 4704 pasos.
- VRAM para inferencia: no disponible de forma explicita; con d_model 1024 y 16 capas el modelo es pequeno, pero el recuento exacto de parametros no se publica, por lo que no se puede dar una cifra fiable.
- GPU recomendadas: no disponible; por escala, cabria esperar que quepa en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: el modelo se carga con el build VE-study de nanochat (`checkpoint_manager.load_model`, tag `abl_dclm_d16_ve_s42`) y se descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| nanochat-d16-ve-dclm-s42 | no disponible (d_model 1024, 16 capas) | 2048 | 2,47B tokens DCLM | other (dataset-terms) | Variante con value embeddings, seed 42 |
| Variantes VE de la misma ablacion (ClimbMix, Atlantic-CC) | misma arquitectura | 2048 | 2,47B tokens del corpus respectivo | other (dataset-terms) | Mismo recipe, distinto corpus; resultados no disponibles en esta ficha |
| nanochat base sin value embeddings | misma arquitectura | 2048 | misma receta | no disponible | Referencia de control de la ablacion; datos no disponibles |

No se dispone de datos publicados de benchmarks ni de recuentos de parametros para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias
- Es un modelo base de investigacion, no ajustado para instrucciones ni para uso en produccion; la calidad de generacion sera limitada.
- Entrenado con solo 2,47B tokens, muy por debajo de modelos de uso general; el conocimiento del mundo y el rendimiento en tareas sera reducido.
- Ventana de contexto de 2048 tokens, insuficiente para tareas que requieran contexto largo.
- Idiomas soportados no disponibles; no hay garantia de cobertura multilingue.
- La licencia es "other" con terminos de dataset: los pesos se liberan para investigacion y los datos de entrenamiento estan bajo CC BY 4.0; hay que revisar los terminos del dataset antes de redistribuir y no se autoriza explicitamente el uso comercial.
- El entrenamiento se reanudo en el paso 4000 con un batch de dispositivo distinto (16 frente a 32) tras corregir un problema de capacidad de datos; esto puede introducir discontinuidades en la dinamica de entrenamiento.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- El formato de pesos y las herramientas de despliegue no estan documentados fuera del build VE-study de nanochat.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d16-ve-dclm-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador (referencia en la model card): photonmz/nanochat-ve (ruta `tokenizer/` del repositorio)
- Paper, blog, repositorio o demo adicionales: no disponible
