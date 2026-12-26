# lovetech-ai/text-classifier-large

## Resumen

`lovetech-ai/text-classifier-large` es un encoder de 149 millones de parametros disenado especificamente para clasificacion de texto supervisada, desarrollado por Lovetech AI y publicado con licencia Apache-2.0. A diferencia de los encoders clasicos (BERT, RoBERTa, DeBERTa-v3, ModernBERT) preentrenados para prediccion de tokens enmascarados, este modelo se presenta como un encoder "classification-first" orientado a tareas discriminativas de extremo a extremo: clasificacion monoetiqueta, multiclase, multietiqueta, ordinal, verificacion de pares y clasificacion de documentos extensos.

El modelo combina una arquitectura transformer encoder con atencion global completa en todas las capas (sin ventanas deslizantes locales), una ventana de contexto arquitectonica de hasta 8.184 tokens y un entrenamiento ajustado a `L = 2.048`. La model card declara niveles de calidad superiores a lineas base como BERT-base y ModernBERT-base, asi como velocidad de inferencia competitiva (1.719 documentos por segundo en RTX 5090 en bf16 a `L = 128`, y 22,1 documentos por segundo en CPU).

Su relevancia reside en el enfoque de eficiencia de etiquetas: segun el autor, con 1.000 ejemplos etiquetados alcanza un Macro-F1 de 65,68 en una suite bloqueada de 28 tareas, cerca de lo que BERT-base o ModernBERT-base consiguen con 5.000 ejemplos. El repositorio ocupa aproximadamente 0,6 GB en formatos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con atencion global completa y posiciones RoPE |
| Parametros totales | 149.023.492 (149,0 M: 110,3 M tronco transformer + 38,7 M embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.184 tokens (maximo arquitectonico: 8.192 posiciones RoPE menos 8 registros internos); verificado tras entrenamiento a L = 2.048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (atribucion requerida via archivo NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de 149,0 M de parametros, con 110,3 M en el tronco y 38,7 M en embeddings. Utiliza posiciones RoPE y atencion global completa en todas las capas, sin ventanas deslizantes de 128 tokens, lo que permite kernels uniformes de FlashAttention/SDPA y evita truncar secuencias a 512 tokens. Reserva 8 registros internos dentro del limite de 8.192 posiciones RoPE, lo que deja el maximo operativo en 8.184 tokens. El tamano de pesos es de 596 MB en fp32 y 298 MB en bf16.

Los detalles del dataset de preentrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card indica que el modelo esta "post-entrenado y verificado en benchmarks" con `L = 2.048` y que se evaluo unicamente con un recetario estandar de fine-tuning: `AdamW` plano y cabeza linear, sin R-Drop, sin layerwise LR decay y sin multi-sample dropout. En cambio, segun el autor, las lineas base se evaluaron con recetas intensivas de ajuste (layerwise learning-rate decay, R-Drop, 5x Multi-Sample Dropout y multi-layer attention pooling). No se especifica si hubo fases de entrenamiento contrastivo, destilacion o ajuste especifico para calibracion.

## Capacidades

- Clasificacion de texto monoetiqueta y multiclase en dominios tecnicos y de lenguaje general.
- Clasificacion multietiqueta, segun los tags del repositorio y la model card.
- Clasificacion ordinal (declarada en la model card como tarea soportada).
- Verificacion de pares de texto (text-pair verification) y deteccion de hechos (por ejemplo, FEVEROUS).
- Clasificacion de documentos extensos gracias a su ventana de 2.048 tokens verificada y 8.184 tokens arquitectonicos.
- Probabilidades calibradas de serie: 0,0998 de Expected Calibration Error (ECE) medio en 22 benchmarks multiclase a `N = 5.000`, sin temperature scaling posterior.
- Multilingue: no soportado; el modelo esta entrenado solo en ingles.
- Tool calling, function calling, agentes, razonamiento generativo, generacion de texto o vision: no disponible (modelo discriminativo, no generativo).

## Casos de uso

- Clasificacion de tickets de soporte con pocos datos: con 1.000 ejemplos etiquetados por categoria y fine-tuning con `AdamW` estandar el modelo alcanza Macro-F1 de 65,7 en la suite oficial del autor, util cuando no hay presupuesto para etiquetar miles de casos.
- Moderacion de contenido multietiqueta: las etiquetas del repositorio (`multi-label`) y la calibracion de probabilidades (ECE 0,0998) permiten aplicar umbrales por categoria con menor riesgo de falsos positivos, aunque solo cubre texto en ingles.
- Clasificacion de documentos largos (contratos, informes, articulos): la atencion global a 2.048 tokens evita el truncado a 512 tokens de BERT-base y mejora el Macro-F1 a 58,9 (N=1.000) y 68,0 (N=5.000) en las 4 tareas de documento largo reportadas.
- Verificacion de afirmaciones y fact-checking: la model card cita resultados superiores a DeBERTa-v3-base en FEVEROUS (+0,5) con 1.000 etiquetas, util en pipelines de fact-checking donde se comparan frases contra fuentes.
- Clasificacion de titulos y resumenes de articulos cientificos: la model card reporta +2,9 de mejora frente a DeBERTa-v3-base en ArXiv Titles, apropiado para triaje bibliografico automatizado.
- Clasificacion de patentes en texto completo: la model card reporta +2,7 frente a DeBERTa-v3-base en Full-Text US Patents, adecuado para enrutamiento documental en repositorios juridicos en ingles.
- Analisis de cancer hallmarks y literatura biomedica: la model card reporta +4,3 frente a DeBERTa-v3-base, util para clasificacion de abstracts y articulos en pipelines de investigacion.
- Inferencia en CPU para bajo volumen: 22,1 documentos por segundo (~45 ms por documento) permite clasificacion batch en entornos sin GPU.
- Despliegue de alto volumen en GPU: 1.719 documentos por segundo en RTX 5090 (bf16) a `L = 128` para clasificacion en tiempo real de flujos de texto corto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (valores no verificados de forma independiente). Todos los datos corresponden a Macro-F1 en una escala 0-100 sobre la suite bloqueada de 28 tareas en ingles, con 3 semillas aleatorias:

| Metrica | N = 1.000 | N = 5.000 |
|---|---|---|
| Macro-F1 (todas las 28 tareas) | 65,68 | 70,71 |
| Macro-F1 (18 tareas duras OOD) | 58,51 | 64,93 |
| Macro-F1 (4 tareas de documento largo, L = 2.048) | 58,94 | 68,03 |

Tasas de victoria declaradas por el autor a `N = 1.000`: 25/28 frente a ModernBERT-base, 24/28 frente a BERT-base, 22/28 frente a RoBERTa-base, 20/28 frente a DeBERTa-v3-base y 26/28 frente a Ettin-150M.

Rendimiento segun la model card: 1.719 / 698 / 148,5 documentos por segundo en RTX 5090 (bf16) a `L = 128 / 512 / 2.048`; 22,1 documentos por segundo en CPU (~45 ms por documento). A `L = 2.048` el autor declara ser 1,52x mas rapido que ModernBERT-base y 1,63x mas rapido que Ettin-150M.

## Requisitos de hardware

- Tamano de pesos: 596 MB en fp32 y 298 MB en bf16, segun la model card.
- VRAM estimada para inferencia: no disponible de forma explicita; el peso en bf16 (298 MB) y la ventana de hasta 2.048 tokens lo hacen compatible con cualquier GPU consumer moderna.
- GPU recomendadas: RTX 5090 es la GPU usada en las mediciones oficiales; cualquier GPU consumer con mas de ~2 GB de VRAM deberia ser suficiente segun los pesos publicados.
- Cabe en GPU consumer: si, segun el autor, "entrena en minutos en una unica GPU consumer".
- Opciones de despliegue: transformers (libreria declarada en el repositorio y `custom_code` en los tags); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,1 documentos por segundo en CPU (~45 ms); 1.719 documentos por segundo en RTX 5090 (bf16) a `L = 128`; 698 a `L = 512`; 148,5 a `L = 2.048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-F1 28 tareas (1k / 5k) | Licencia | Win rate del autor (1k) |
|---|---|---|---|---|---|
| lovetech-ai/text-classifier-large | 149 M | 8.184 (verificado 2.048) | 65,7 / 70,7 | Apache-2.0 | — |
| ModernBERT-base | No disponible | No disponible | No disponible | No disponible | 25/28 |
| BERT-base | No disponible | No disponible | No disponible | No disponible | 24/28 |
| RoBERTa-base | No disponible | No disponible | No disponible | No disponible | 22/28 |
| DeBERTa-v3-base | No disponible | No disponible | No disponible | No disponible | 20/28 |
| Ettin-150M | 150 M (segun nombre) | No disponible | No disponible | No disponible | 26/28 |

Los datos de comparativa proceden de la model card del propio autor; no se han publicado valores numericos detallados de las lineas base en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el modelo no esta entrenado ni evaluado en castellano u otros idiomas.
- Evaluacion no verificada: los resultados del model-index y las tasas de victoria estan declarados por el autor con `verified: false`; la suite de benchmarks es personalizada ("28-Task Multi-Domain Zero-Overlap Classification Suite") y no coincide con benchmarks estandar (MMLU, GLUE, etc.).
- Comparativa asimetrica: segun la model card, el modelo se evaluo con un recetario simple mientras las lineas base se ajustaron con metodos avanzados; el resultado puede no ser directamente comparable con practicas de produccion.
- Validacion de contexto: aunque el maximo arquitectonico es 8.184 tokens, el modelo solo se post-entreno y valido a `L = 2.048`; por encima de esa longitud el comportamiento no esta documentado.
- Calibracion limitada a los benchmarks evaluados: el ECE de 0,0998 corresponde a 22 tareas multiclase de la suite del autor; puede degradarse en distribuciones externas.
- Riesgo de alucinacion: no es un modelo generativo, por lo que no produce texto libre, pero la calidad depende de los ejemplos etiquetados y de la distribucion de entrenamiento.
- Sesgos: no se documentan analisis de sesgo ni de composicion del dataset de preentrenamiento.
- Licencia Apache-2.0 con requisito de atribucion via archivo NOTICE; revisar las obligaciones antes del uso comercial.
- Requiere custom code para cargar el modelo con transformers, lo que anade dependencia de implementacion del autor.
- Adopcion muy reducida: 24 descargas y 1 like en el Hub en el momento de redactar esta ficha, con fecha de creacion 2026-12-18; no hay validacion independiente ni comunidad historica.

## Enlaces

- Hugging Face: https://huggingface.co/lovetech-ai/text-classifier-large
- Archivo NOTICE (atribucion): https://huggingface.co/lovetech-ai/text-classifier-large/blob/main/NOTICE
- Leaderboard de la model card: no disponible como enlace independiente (se referencia la imagen `assets/leaderboard_28tasks.png` dentro del repositorio)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
