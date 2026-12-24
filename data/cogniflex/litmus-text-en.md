# cogniflex/litmus-text-en

## Resumen

Litmus Text (English) es un clasificador binario de deteccion de texto generado por IA, desarrollado por el equipo Cogniflex. Se trata de un modelo derivado de microsoft/deberta-v3-base (184 millones de parametros) afinado para la tarea text-classification con etiqueta ai-text-detection. Su proposito es estimar la probabilidad de que un texto en ingles haya sido producido por un sistema de IA generativa, devolviendo dos clases: 0 para texto humano y 1 para texto generado por IA.

El modelo se presenta como la opcion recomendada de la familia Cogniflex, por delante de Litmus Text Lite (basado en RoBERTa-base, 125M), que prioriza velocidad en CPU. Litmus Text (English) v1.0 reporta un AUROC de 0,9982 y un TPR@1%FPR de 98,36% sobre el split core de su benchmark interno, un resultado notable frente a otros detectores comparados en la propia model card (fakespot, desklib, rasbt, tropa, binoculars, fastdetect).

Es relevante ahora porque los detectores de contenido IA se han vuelto piezas criticas en plataformas educativas, editoriales y sistemas de moderacion, y este modelo publica una evaluacion desglosada por generador, incluyendo generadores no vistos durante el entrenamiento, lo que permite estimar su robustez frente a modelos de IA nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con cabeza de clasificacion (Dropout -> Linear 768->256 -> ReLU -> Dropout -> Linear 256->2) |
| Parametros totales | 184.028.930 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncation en el ejemplo de uso) |
| Tipos de cuantizacion | fp16 (pesos de la model card: 368 MB en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors) |
| Pipeline | text-classification |
| Tarea | Deteccion de texto generado por IA (clases: 0 humano, 1 IA) |
| Tamano del repositorio | 0,4 GB |
| Modelo base | microsoft/deberta-v3-base |
| Revision | v1.0 |
| Fecha de creacion | 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte del encoder DeBERTa-v3-base (184M parametros) y anade una cabeza de clasificacion sobre el vector del primer token (CLS) de la ultima capa oculta: Dropout(0,3) -> Linear(768, 256) -> ReLU -> Dropout(0,3) -> Linear(256, 2). La salida son dos logits que, tras softmax, dan la probabilidad de clase 1 (texto IA). No se emplean tecnicas de decodificacion especulativa ni atencion linear; es un encoder estandar truncado a 512 tokens.

El entrenamiento se realizo con 148.960 filas de entrenamiento y 6.000 de validacion, dos epocas, learning rate 2e-5, batch size 32, 6% de warmup, 512 tokens y precision fp16, sobre dos GPUs Kaggle T4. El entrenamiento de DeBERTa duro aproximadamente 3,1 horas y alcanzo un AUROC de validacion de 0,996. El texto humano proviene de corpora anteriores a 2022 (RAID, AESLC, ELI5, Amazon polarity, CNN/DailyMail, XSum, PubMed, arXiv, PG-19, Wikipedia, WritingPrompts y FineWeb 2019 y 2021). El texto IA proviene de RAID (ataques de parafraseo y sinonimos), MAGE y 3.563 generaciones de OpenRouter con modelos como deepseek-v4-flash, gemma-4-31b-it, gpt-6-luna, qwen3.8-flash, mistral-small-2603, claude-haiku-5.5, gemini-3.1-flash-lite, glm-5.3-flash y minimax-m3.1-flash. El 45% de los prompts pedian estilo humano o casual; se eliminaron Markdown y preambulos de asistente.

Las etiquetas se balancearon por fuente, se normalizaron espacios en blanco (para eliminar un atajo aprendido por el modelo original a partir de saltos de linea ausentes en corpora humanos), la mitad de las muestras se recortaron aleatoriamente a 40-320 palabras y los splits se asignaron por MD5 de IDs de documento. El texto humano de entrenamiento se deduplico contra el benchmark mediante shingles de 8-gramas.

## Capacidades

- Deteccion binaria de texto generado por IA en ingles, con salida de probabilidad (softmax) por clase.
- Clasificacion de fragmentos de texto cortos y medios (hasta 512 tokens, con truncacion).
- Evaluacion en 15 generos textuales (split core), segun la model card.
- Robustez frente a generadores no vistos en entrenamiento (split held-out con x-ai/grok-4.3, moonshotai/kimi-k2.6, openai/gpt-5.4-mini y anthropic/claude-sonnet-5).
- Robusta frente a ataques de parafraseo y sinonimos (RAID) y a ediciones ligeras (slice de 142 ediciones).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni thinking mode. Es exclusivamente un clasificador de texto.
- Soporte multilingue: solo ingles; no se documentan otros idiomas.
- Normalizacion recomendada de entrada: aplanar todos los espacios en blanco antes de tokenizar.

## Casos de uso

- Moderacion de contenido en plataformas editoriales y foros: el modelo clasifica cada envio y devuelve una probabilidad de generacion IA. El AUROC de 0,9982 en el split core permite fijar umbrales altos (por ejemplo 0,9) para revision humana con baja tasa de falsos positivos.
- Deteccion de trabajos generados por IA en entornos educativos: con TPR@1%FPR de 98,36% sobre el benchmark interno, el modelo puede usarse como primer filtro antes de revision academica. Se recomienda usar como senal orientativa, no como prueba definitiva.
- Control de calidad en pipelines de generacion sintetica: comprobar de forma automatica que lotes de texto supuestamente humanos (corpus de evaluacion, datasets de anotacion) no contienen contenido IA infiltrado.
- Analisis de contenido en redes sociales y prensa: estimar la proporcion de texto IA en un flujo de noticias o publicaciones, agregando las probabilidades por fuente y genero.
- Auditoria de modelos generativos propios: validar la tasa de deteccion sobre textos producidos internamente para dimensionar el riesgo de suplantacion.
- Sistemas de revision en cascada: combinar Litmus Text (English) con Litmus Text Lite (ingles) para usar la version lite como filtro rapido en CPU (332/618 ms p50/p95 en 2 hilos) y la version base solo en casos limfronteras.
- Deteccion en achicharramiento de comentarios y reseñas: clasificar reseñas de producto como humanas o IA antes de publicar, apoyandose en la robustez documentada frente a parafraseo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados) sobre el split core del dataset cogniflex/litmus-text-en-bench:

| Metrica | Valor |
|---|---|
| AUROC | 0,9982234651841575 |
| TPR@1%FPR | 0,9836423118865867 |

Desglose del split core publicado en la model card (tambien declarado por el autor):

| Slice | N | AUROC | TPR@1%FPR | TPR@5%FPR | FPR | TPR | ECE | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| core | 4775 | 0,9982 | 0,9836 | 0,9935 | 0,1221 | 0,9978 | 0,1372 | 0,0752 |
| core seen generators | 4346 | 0,9997 | 0,9939 | 1,0000 | 0,1221 | 1,0000 | 0,1523 | 0,0823 |
| core held-out generators | 4287 | 0,9966 | 0,9720 | 0,9860 | 0,1221 | 0,9953 | 0,1538 | 0,0838 |
| gen anthropic/claude-haiku-5.5 | 3913 | 0,9996 | 1,0000 | 1,0000 | 0,1221 | 1,0000 | 0,1701 | 0,0913 |

Comparativa de detectores publicada en la model card (mismo benchmark):

| Detector | AUROC | TPR@1%FPR |
|---|---:|---:|
| litmus-text-en v1.0 | 0,9982 | 98,36% |
| litmus-text-lite-en v2.0 | 0,9976 | 97,06% |
| litmus-text-lite-en v1.0 | 0,7859 | 8,62% |
| tropa | 0,9843 | 78,08% |
| fakespot | 0,9407 | 68,27% |
| desklib | 0,9239 | 59,00% |
| superannotate | 0,9255 | 18,21% |
| rasbt | 0,8880 | 55,51% |
| fastdetect* | 0,7838 | 22,79% |
| binoculars* | 0,7177 | 8,40% |
| hello_simpleai | 0,6802 | 3,82% |

No se han publicado resultados en benchmarks independientes (MMLU, HumanEval, GSM8K y similares), pues la tarea no aplica. El dataset de evaluacion tiene 11.576 filas totales; el core empareja 3.858 documentos humanos con 917 textos IA generados a partir de los mismos titulos en 15 generos; el slice held-out usa 429 generaciones con proveedores no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp16 (pesos de 368 MB mas overhead de activaciones para 512 tokens y batch pequeno); en cuanto esto significativamente menos en fp16 con batch 1. No se documentan versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (T4, GTX 1650, RTX 3060 en adelante). El modelo se entreno en dos Kaggle T4, pero la inferencia no necesita nada de esa escala.
- Cabe sobradamente en GPU de consumidor: RTX 3050, RTX 3060, RTX 4060, RTX 4090, e incluso GPUs integradas modestas.
- Tambien corre en CPU. La model card reporta latencias de Litmus Text (English) en CPU con 2 hilos: p50 533 ms y p95 902 ms por inferencia. Para mayor velocidad en CPU, la version lite ofrece 332/618 ms p50/p95.
- Opciones de despliegue: transformers + safetensors (ejemplo oficial), y por tratarse de un encoder DeBERTa-v3-base cabe en vLLM, TGI o llama.cpp/GGUF si se convierte. La model card solo documenta el slicing con Transformers y Safetensors.
- Latencia/throughput: no se publican valores de throughput en GPU ni respecto a un baseline.

## Comparativa con modelos similares

| Modelo | Encoder / tamano | Contexto | AUROC (mismo benchmark) | TPR@1%FPR | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| cogniflex/litmus-text-en v1.0 | DeBERTa-v3-base, 184M | 512 tokens | 0,9982 | 98,36% | no disponible | Hugging Face |
| cogniflex/litmus-text-lite-en v2.0 | RoBERTa-base, 125M | 512 tokens | 0,9976 | 97,06% | no disponible | Hugging Face |
| tropa | no disponible | no disponible | 0,9843 | 78,08% | no disponible | citado en model card |
| fakespot | no disponible | no disponible | 0,9407 | 68,27% | no disponible | citado en model card |
| desklib | no disponible | no disponible | 0,9239 | 59,00% | no disponible | citado en model card |

La comparativa se limita a los detectores evaluados en el benchmark interno del autor. No hay datos publicos de los competidores sobre parametros, contexto o licencia en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles. Textos en otros idiomas o mezclas de idiomas no tienen garantia de rendimiento.
- Longitud maxima de 512 tokens con truncacion: documentos largos se evaluan solo por su prefijo, por lo que la probabilidad puede no reflejar el texto completo.
- El FPR al umbral 0,5 es elevado (0,1221 en el split core), es decir, un 12,21% de textos humanos se clasificarian como IA con ese umbral. Para uso en produccion conviene calibrar el umbral y usar los datos de TPR@1%FPR o TPR@5%FPR como referencia.
- La calibracion es mediocre (ECE en torno a 0,137-0,17 segun slice), por lo que las probabilidades no deben interpretarse como confianza absoluta sin recalibracion.
- Todos los resultados son declarados por el autor y marcados como no verificados (verified: false); la comparativa con otros detectores se hace unicamente sobre su propio dataset.
- El rendimiento decae en generadores no vistos (AUROC 0,9966 y TPR@1%FPR 97,20% frente a 99,39% en generadores vistos), y puede degradar mas con modelos futuros o con prompts de dominio muy especifico.
- Licencia no disponible en los metadatos, y el autor no la especifica en la model card: no se puede asumir permiso de uso comercial sin consultar al autor.
- Riesgo de falsos positivos sobre textos humanos atipicos, formales o editados con herramientas de reescritura; y de falsos negativos sobre IA muy editada humanamente.
- No apto como prueba decisiva en contextos academicos o legales: la model card no lo presenta como evidencia concluyente y la tarea admite error estadistico.
- Requiere aplanar espacios en blanco antes de tokenizar; la tokenizacion sin esta normalizacion puede alterar la clasificacion segun la documentacion del autor.
- Fecha de creacion muy reciente (2026-12-24) con 0 descargas y 0 likes: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/litmus-text-en
- Modelo comparado (lite): https://huggingface.co/cogniflex/litmus-text-lite-en
- Dataset de generaciones: https://huggingface.co/datasets/cogniflex/litmus-text-en-generations
- Dataset de benchmark: https://huggingface.co/datasets/cogniflex/litmus-text-en-bench
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Litmus Image (detector de imagen): https://huggingface.co/cogniflex/litmus-image
