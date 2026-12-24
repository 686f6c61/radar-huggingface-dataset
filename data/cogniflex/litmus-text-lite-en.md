# cogniflex/litmus-text-lite-en

## Resumen

Litmus Text Lite (English) es un clasificador binario de deteccion de texto generado por IA, desarrollado por el equipo Cogniflex. Se construye sobre RoBERTa-base (125M parametros) y estima la probabilidad de que un texto en ingles haya sido producido por un modelo de lenguaje. Es la version "lite" de la familia Litmus: prioriza una latencia baja en CPU frente a la variante completa, que usa DeBERTa-v3-base.

El modelo resuelve un problema concreto de moderacion de contenido y verificacion editorial: filtrar contenido generado automaticamente en plataformas, aulas, medios y pipelines de datos. Su version v2.0 declara metricas muy altas en el benchmark interno de Cogniflex (AUROC 0.9976 y TPR@1%FPR del 97.06%), con 123.139 filas de entrenamiento y una ventana de 512 tokens.

Es relevante ahora porque los detectores clasicos basados en perplexity o en modelos pequeños estan sufriendo con la nueva generacion de LLM; esta ficha documenta un detector de encoder ligero que cabe en CPU y que publica resultados comparativos frente a otros detectores del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con cabeza de clasificacion MLP |
| Parametros totales | 124.843.010 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (max_length usado en entrenamiento e inferencia) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; fp16 de 250 MB segun la model card) |
| Idiomas soportados | Ingles (sufijo `-en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un clasificador proxy sobre RoBERTa-base (`FacebookAI/roberta-base`). La cabeza de clasificacion es una secuencia Dropout(0.3) -> Linear(hidden_size, 256) -> ReLU -> Dropout(0.3) -> Linear(256, 2) aplicada al vector del primer token (`[CLS]`/`last_hidden_state[:, 0, :]`). La clase 0 corresponde a texto humano y la clase 1 a texto generado por IA. Un detalle de preprocesado relevante es que el texto se aplana (se colapsan los espacios en blanco) antes de tokenizar, tanto en entrenamiento como en inferencia; esto elimina un atajo que la version original explotaba a partir de saltos de linea ausentes en corpus humanos.

El entrenamiento de la v2.0 utiliza 123.139 filas. Los corpus humanos son anteriores a 2022 (RAID, AESLC, ELI5, resenas de polaridad de Amazon, mitad humana de `rasbt/human-vs-ai-50k`, MAGE, CNN/DailyMail, arXiv, PG-19, Wikipedia, WritingPrompts y FineWeb de 2019 y 2021). Los textos de IA provienen de RAID (solo ataques clean, paraphrase y synonym), MAGE, `rasbt/human-vs-ai-50k` (con las filas de Kimi eliminadas por ser generador de benchmark en reserva) y 3.137 generaciones de OpenRouter repetidas tres veces, de generadores como deepseek-v4-flash, gemma-4-31b-it, gpt-6-luna, qwen3.8-flash, mistral-small-2603, claude-haiku-5.5, gemini-3.1-flash-lite, glm-5.3-flash y minimax-m3.1-flash. Un 45 % de los prompts pedian estilo humano o informal.

El entreno se hizo en fp16 sobre dos GPU Kaggle T4, dos epocas, learning rate 2e-5, batch size 32, 6 % de warmup, 512 tokens y 6.000 filas de validacion. La mejor AUROC de validacion fue 0.992 y la temperatura de calibracion 1.934. La perdida es cross-entropy con pesos por clase y los splits usan MD5 de source document IDs, con deduplicacion 8-gram shingle frontal contra el benchmark.

## Capacidades

- Clasificacion binaria de texto en ingles (humano vs. generado por IA) con probabilidad calibrada.
- Puntuacion batch y por lotes aprovechando el tokenizador y la ventana de 512 tokens.
- Deteccion robusta a ataques de parafraseo y sinonimos (RAID) y a distintos estilos: se entreno con un 45 % de prompts de estilo humano/coloquial.
- Entrada a plana de espacios en blanco como preprocesado canonico.
- Adecuado para pipelines de moderacion y filtrado en CPU con latencia baja (segun la model card, p50 332 ms / p95 618 ms con 2 hilos).
- No es un generador: no hace tool calling, function calling, agentes, vision ni audio. No soporta otros idiomas distintos del ingles.

## Casos de uso

- Moderacion de foros y plataformas UGC: aplicar el clasificador a nuevos posts o comentarios para marcar contenido sospechoso de ser generado por IA con un umbral calibrado sobre la probabilidad, dado que el coste de inferencia en CPU es bajo.
- Filtrado de datos para entrenamiento: antes de ingerir un corpus web o de reseñas en un dataset de fine-tuning, pasar los documentos por el detector y descartar los que superen un umbral de probabilidad de ser sinteticos.
- Verificacion editorial en medios: revisar articulos o comunicados recibidos para comprobar si su redaccion coincide con patrones de LLM, gracias a la calibracion con temperatura 1.934 y los controles pre-2022 del benchmark.
- Antifraude en resenas de producto: marcar resenas de Amazon-like y otros mercados que tengan alta probabilidad de haber sido generadas por un LLM a partir de un prompt comun, apoyandose en el entrenamiento con resenas de polaridad de Amazon.
- Triaje academico: en evaluaciones y trabajos escritos en ingles, usar el detector como primera senal (no como veredicto) para que un revisor humano haga la comprobacion final, conociendo las limitaciones de los corpus de ensayos como ASAP.
- Chequeo de correos y formularios de contacto: identificar mensajes automatizados con apariencia personal antes de escalar a soporte, aprovechando la rapidez de inferencia en CPU para procesar volumen alto.
- Control de calidad de asistentes y copilotos: monitorizar las respuestas de un producto propio para detectar salidas con estilo LLM donde se espera redaccion humana (por ejemplo, respuestas firmadas por personal).

## Benchmarks y rendimiento

Resultados declarados por el autor en `cogniflex/litmus-text-en-bench` (split `core`). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---|
| AUROC | 0.9975729170729942 |
| TPR@1%FPR | 0.9705561613958561 |

Comparativa publicada en la model card dentro del mismo benchmark (core):

| Detector | AUROC | TPR @ 1% FPR |
|---|---:|---:|
| litmus-text-lite-en v1.0 | 0.7859 | 8.62 % |
| litmus-text-lite-en v2.0 | 0.9976 | 97.06 % |
| litmus-text-en v1.0 (DeBERTa-v3-base) | 0.9982 | 98.36 % |
| fakespot | 0.9407 | 68.27 % |
| hello_simpleai | 0.6802 | 3.82 % |
| desklib | 0.9239 | 59.00 % |
| rasbt | 0.8880 | 55.51 % |
| tropa | 0.9843 | 78.08 % |
| superannotate | 0.9255 | 18.21 % |
| binoculars* | 0.7177 | 8.40 % |
| fastdetect* | 0.7838 | 22.79 % |

El benchmark completo tiene 11.576 filas. El slice `core` empareja 3.858 documentos humanos con 917 textos de IA generados a partir de los mismos titulos en 15 generos. Las 429 generaciones en reserva usan proveedores no vistos (x-ai/grok-4.3 y moonshotai/kimi-k2.6) y modelos mayores de proveedores ya vistos (openai/gpt-5.4-mini y anthropic/claude-sonnet-5). Otros slices cubren 142 ediciones ligeras, 800 controles pre-2022 (ASAP essays y 20 Newsgroups), 1.650 generaciones antiguas de RAID, SemEval, MAGE out-of-distribution, rasbt y TextSight. Umbral FPR/TPR de 0.5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 250 MB de pesos fp16 en la model card, la inferencia en GPUs consumer es trivial.
- Caben en cualquier GPU consumer moderna (RTX 3060, 4070, 4090) y tambien en GPUs de datacenter (A100, H100) sin problema de memoria.
- Inferencia en CPU: la model card reporta p50 332 ms / p95 618 ms con 2 hilos para textos hasta 512 tokens; el modelo esta pensado para este escenario.
- Opciones de despliegue: el ejemplo oficial carga `AutoConfig`, `AutoModel` y `AutoTokenizer` de `transformers` y los pesos `model.safetensors` con `safetensors.torch.load_file` mas `hf_hub_download`. No hay soporte documentado de vLLM, llama.cpp u Ollama en la informacion disponible (es un clasificador de encoder, no un modelo generativo).
- Throughput: no disponible; la latencia por documento en CPU con 2 hilos esta en el orden de centenares de milisegundos.

## Comparativa con modelos similares

| Modelo | Encoder / tamano | AUROC | TPR@1%FPR | Latencia CPU 2 hilos (p50/p95) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| litmus-text-lite-en v2.0 | RoBERTa-base (125M) | 0.9976 | 97.06 % | 332 / 618 ms | Apache 2.0 | Hugging Face |
| litmus-text-en v1.0 | DeBERTa-v3-base (184M) | 0.9982 | 98.36 % | 533 / 902 ms | Apache 2.0 | Hugging Face |
| fakespot | No disponible | 0.9407 | 68.27 % | No disponible | No disponible | No disponible en la info |
| tropa | No disponible | 0.9843 | 78.08 % | No disponible | No disponible | No disponible en la info |
| desklib | No disponible | 0.9239 | 59.00 % | No disponible | No disponible | No disponible en la info |
| rasbt | No disponible | 0.8880 | 55.51 % | No disponible | No disponible | No disponible en la info |

Entre los detectores listados por la model card, Lite v2.0 es el segundo mejor en AUROC y TPR@1%FPR, por detras de la variante completa de Cogniflex (DeBERTa-v3-base), con una mejora sustancial frente a la mayoria de alternativas publicadas.

## Limitaciones y advertencias

- Solo ingles: no cubre otros idiomas pese al sufijo `-en` que anticipa una futura variante `-multi`.
- Ventana de 512 tokens: textos mas largos deben truncarse y el score puede degradarse en documentos extensos.
- Es un detector estadistico sobre estilo: existe riesgo de sesgo por dominio, genero textual y estilo de escritura, y tambien de falsos positivos en textos humanos con redaccion muy pulida o con rasgos estilisticos sobrerrepresentados en el corpus de IA.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de sobreconfianza: la calibracion depende de aplicar la temperatura 1.934 reportada en entrenamiento.
- La comparacion con la v1.0 muestra un salto muy grande (AUROC 0.7859 -> 0.9976), lo que sugiere que las metricas v2.0 dependen en buena medida del benchmark interno; el resultado frente a generadores nuevos puede ser inferior a lo que sugiere el numero.
- El benchmark no esta verificado de forma independiente (campo `verified: false`).
- Licencia Apache 2.0 permisiva, sin restricciones de uso comercial conocidas. No obstante, el uso como prueba de autoría en contextos academicos o legales deberia acompañarse de revision humana por la tasa de error residual.
- La version v1.0 tenia un checkpoint de 249.710.236 bytes frente a los 124.843.010 parametros actuales; conviene fijar la revision (`v2.0`) al descargar para evitar mezclar pesos y configuraciones.
- No hay soporte documentado de cuantizacion especifica ni de exportacion a GGUF/ONNX en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/litmus-text-lite-en
- Variante completa: https://huggingface.co/cogniflex/litmus-text-en
- Dataset de generaciones: `cogniflex/litmus-text-en-generations` (referenciado en la model card; URL no incluida en la informacion disponible)
- Dataset de benchmark: `cogniflex/litmus-text-en-bench` (referenciado en la model card; URL no incluida en la informacion disponible)
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Repositorio con la receta de entrenamiento: no disponible como URL; la model card menciona el commit `d248537` de un repositorio fuente no enlazado en la informacion de la busqueda.
