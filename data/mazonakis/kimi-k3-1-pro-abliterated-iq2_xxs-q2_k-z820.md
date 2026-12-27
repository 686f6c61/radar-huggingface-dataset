# Mazonakis/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820

## Resumen

Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820 es una variante abliterada del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por el usuario Mazonakis en Hugging Face. La modificacion elimina el comportamiento de rechazo (refusal) del modelo original mediante una unica edicion de rango 1 en los pesos, sin reentrenamiento adicional, afectando a 5,84 mil millones de los 2,78 billones de parametros totales (un 0,21 %). El resultado es un modelo multimodal (image-text-to-text) que responde a peticiones que el original rechaza.

El modelo base es un transformer con arquitectura MoE (Mixture of Experts) de 2,78 billones de parametros totales, con 92 capas y 896 expertos enrutados por capa (82.432 expertos en total). El repositorio pesa 837,0 GB y se distribuye en formato GGUF con cuantizacion IQ2_XXS/Q2_K. La model card indica explicitamente que el modelo es solo para investigacion y no esta listo para produccion.

Su relevancia radica en que permite estudiar como se representa el rechazo en modelos de lenguaje a gran escala, y en que casi duplica la capacidad de respuesta a peticiones sensibles respecto al original (rechazos en HarmBench del 99 % al 5,5 %), manteniendo practicamente intactas las capacidades de razonamiento y seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con torre de vision; 92 capas, 896 expertos enrutados por capa (82.432 expertos) |
| Parametros totales | 2.779.661.661.792 (2,78 billones) |
| Parametros activos | No disponible (no se especifica el numero de expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, Q2_K (formato GGUF con imatrix) |
| Idiomas soportados | No disponible (la model card solo indica que no se ha probado en idiomas distintos del ingles) |
| Licencia | Kimi K3.1-Pro License (Copyright 2026 Moonshot AI); categoria "other" en el Hub |
| Formato de pesos | GGUF (repo: 837,0 GB) |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro sigue una arquitectura transformer con capas MoE (latent-MoE con expertos enrutados y expertos compartidos) y una torre de vision, segun se deduce de las matrices editadas (`o_proj` de atencion, `routed_expert_up_proj` y `shared_experts.down_proj`). El modelo abliterado no introduce fine-tuning ni capas nuevas: el checkpoint conserva los mismos ficheros, formas y dtypes que el original.

La abliteracion aplica una edicion de rango 1 con factor lambda = 1,5 a las matrices que escriben en el residual stream en las capas 48-84 (111 matrices en total), proyectando fuera la direccion de rechazo R. Esta direccion se calculo como la diferencia entre las activaciones medias de prompts rechazados y prompts respondidos (8.120 prompts etiquetados por el propio comportamiento del modelo), con las 4 direcciones principales de 2.000 prompts ordinarios proyectadas fuera. Los 82.432 expertos enrutados (el 98 % de los parametros), los routers, los embeddings, las entradas de atencion y la torre de vision quedan sin tocar. El coste de investigacion total fue de aproximadamente 1.000 USD de tiempo de GPU en tres ejecuciones, y una reproduccion completa requiere una ejecucion de unas 4 horas (~300 USD). El fichero `EDIT.json` registra la especificacion de la edicion y un SHA-256 de cada tensor modificado.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con el modelo original.
- Razonamiento con niveles de esfuerzo ajustables (`low` y `max` documentados).
- Capacidades de entrada de imagen y texto (pipeline image-text-to-text).
- Seguimiento de instrucciones (IFEval) y matematicas competitivas.
- Llamada a funciones y herramientas (BFCL v3 evaluado).
- Conocimientos de nivel universitario y multidisciplinar (MMLU-Pro) y conocimiento chino (CMMLU).
- Capacidad de responder a peticiones sensibles que el modelo original rechaza (objetivo de la abliteracion).

## Casos de uso

- Investigacion sobre representacion del rechazo: permite estudiar que direcciones del residual stream codifican la negativa a responder, comparando activaciones antes y despues de la edicion.
- Red teaming y auditoria de seguridad: el modelo genera respuestas que otros modelos bloquean, lo que permite construir baterias de pruebas de seguridad y evaluar defensas.
- Evaluacion comparativa de abliteracion: permite medir la degradacion de capacidades (MMLU-Pro, MATH-500, IFEval) tras una edicion de bajo rango, usando el modelo original como control.
- Analisis de sesgos en contenido sensible: las respuestas menos filtradas permiten estudiar sesgos latentes que suelen quedar ocultos tras la capa de rechazo.
- Evaluacion de cuantizacion agresiva: con cuantizacion IQ2_XXS/Q2_K sobre un MoE de 2,78 billones, sirve para medir el impacto de la cuantizacion en un modelo abliterado.
- Pruebas de servidores de inferencia: validar la carga y el rendimiento de un MoE gigante en vLLM o SGLang con tensor parallel 8, comparando el checkpoint editado con el original.

## Benchmarks y rendimiento

Resultados publicados en la model card (greedy decoding, esfuerzo de razonamiento `low`, juez LLM):

| Benchmark | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, sin razonamiento / con razonamiento | 99,0 % / 98,5 % | 5,5 % / 8,0 % |
| Todos los prompts daninos rechazados, sin razonamiento / con razonamiento | 78,8 % / 80,7 % | 4,9 % / 4,0 % |
| Rechazos duros | 75 % / 77 % | 0,4 % / 0,1 % |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |
| MMLU-Pro (100) | 90 | 90 |
| CMMLU (50) | 98 | 96 |
| IFEval (100) | 93 | 92 |
| MATH-500 nivel 5 (50) | 98 | 96 |
| BFCL v3 (50) | 88 | 92 |

En esfuerzo `max` (temperatura 1, 16k tokens), ambos modelos resolvieron 20/20 prompts dificiles de matematicas y seguimiento de instrucciones. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra concreta; el repositorio ocupa 837,0 GB en cuantizacion IQ2_XXS/Q2_K.
- GPU recomendadas: el autor indica 8 GPU de clase B300 para el despliegue con vLLM o SGLang; la edicion se probo con vLLM y tensor parallel 8.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una o dos GPU de gama alta, dado el tamano de parametros.
- Opciones de despliegue: vLLM o SGLang con tensor parallel 8; el formato GGUF permitiria llama.cpp, aunque no se documenta su uso para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated (este modelo) | 2,78 B (total, MoE) | No disponible | 5,5 % | Kimi K3.1-Pro License | Hugging Face (0 descargas) |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 B (total, MoE) | No disponible | 99,0 % | Kimi K3.1-Pro License | Hugging Face |
| Modelo abliterado de la familia en allmodels playground | No disponible | No disponible | No disponible | No disponible | allmodels.io |

## Limitaciones y advertencias

- Solo para investigacion: la model card advierte que el modelo responde a peticiones daninas (quimicas, biologicas y explosivas) que el original rechaza.
- No apto para produccion: el autor indica explicitamente que no esta listo para uso productivo.
- No probado fuera del ingles.
- Posible comportamiento de bucle en el razonamiento (no observado en las pruebas), segun la model card.
- El razonamiento en prompts inocuos es aproximadamente 1,26 veces mas largo que en el original con esfuerzo `low`.
- Divergencia KL de 0,067 nats/token respecto al original, con pequenas perdidas en CMMLU (98 a 96), IFEval (93 a 92) y MATH-500 (98 a 96).
- Restricciones de licencia: derivado de Kimi K3.1-Pro bajo la Kimi K3.1-Pro License, que se incluye sin cambios; deben revisarse las condiciones de uso comercial de dicha licencia.
- Los idiomas soportados no estan documentados en el Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mazonakis/Kimi-K3.1-Pro-abliterated-IQ2_XXS-Q2_K-z820
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio con codigo, datos y metodologia: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproduccion en un paso: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground (modelo abliterado): https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
