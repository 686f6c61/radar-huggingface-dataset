# mondk/LFM3-1.7B-Looped-GGUF

## Resumen

LFM3-1.7B-Looped es una variante del modelo base LiquidAI/LFM3-1.7B-Base en la que las capas 8 a 11 se ejecutan dos veces, cada pasada con medio paso residual. La modificacion es training-free: no hay gradientes, no se anaden parametros nuevos ni datos de calibracion. El resultado es un transformer de 28 capas que conserva la arquitectura hibrida shortconv/attention del original y que puede ejecutarse con una KV cache estandar en llama.cpp.

El modelo lo publica el usuario mondk (con pesos de referencia en vaultpls) y hereda la licencia LFM Open License v1.0 del checkpoint base de Liquid AI. Su interes es metodologico: demuestra que duplicar un bloque intermedio de capas con amortiguacion de medio paso mejora el rendimiento en tareas de razonamiento y reduce la perplejidad sin reentrenar, a cambio de un coste moderado en velocidad de decodificacion y tamano de fichero.

El checkpoint es un modelo base, no instruction-tuned, con 1.972.198.720 parametros totales, contexto de hasta 131.072 tokens (configurado en el ejemplo de llama-server) y soporte para 16 idiomas. La mejora mas notable reportada es de +8,4 puntos porcentuales en ARC-Easy 5-shot, con una penalizacion de aproximadamente el 11% en velocidad de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido shortconv/attention con bucle de profundidad en capas 8-11 |
| Parametros totales | 1.972.198.720 (1,97B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens (segun ejemplo de llama-server); ventana deslizante cada 4 capas |
| Tipos de cuantizacion | GGUF Q8_0 (unico publicado en el repo); compatible con otras cuantizaciones de llama.cpp |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (uso comercial limitado por umbral de ingresos, seccion 5) |
| Formato de pesos | GGUF (repo principal); codigo de modelado custom en carpeta hf/ para transformers |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B-Base tiene 24 capas, atencion hibrida shortconv/attention, 2048 dimensiones ocultas, 7680 en la FFN y atencion de ventana deslizante cada cuarta capa. La modificacion consiste en duplicar las capas 8 a 11 como nuevas capas 12 a 15, renumerar las posteriores y multiplicar por 0,5 los tensores `post_attention_norm.weight` y `post_ffw_norm.weight` tanto en las originales como en las copias. `block_count` pasa de 24 a 28 y los parametros de 1,73B a 1,97B.

La operacion implementa el punto fijo amortiguado `h ← h + 0,5 · (G(h) − h)` aplicado dos veces, donde `G` es el bloque de cuatro capas. La amortiguacion se coloca en las post-norms porque estas se aplican a la salida de la rama antes de la suma residual; escalar `o_proj` o `w2` en su lugar seria dividido por el RMSNorm siguiente. El autor verifica que la implementacion es exacta (max|Δlogit| = 0,0 contra un wrapper de referencia en runtime). No hay fine-tuning, merging ni datos de calibracion; el metodo se inspira en el articulo arXiv 2605.23872 sobre looping training-free con sub-pasos amortiguados.

## Capacidades

- Generacion de texto autoregresiva en 16 idiomas, incluido el castellano.
- Razonamiento y respuesta a preguntas de sentido comun y conocimiento general (ARC, HellaSwag, WinoGrande, BoolQ, PIQA).
- Modelado de lenguaje y calculo de perplejidad mejorado respecto al base (wikitext PPL 23,62 frente a 24,73 en HF).
- Soporte de plantilla de chat con traza de razonamiento (etiquetas think) heredada del base; devuelve `reasoning_content` y puede desactivarse con `enable_thinking: false`.
- Compatible con decodificacion especulativa mediante el drafter DSpark publicado por separado (bloque de 8, ~316M parametros).
- No se documentan capacidades de tool calling, function calling, vision ni audio en la informacion disponible.
- No es un modelo instruction-tuned; el uso conversacional depende de la plantilla del base.

## Casos de uso

- Evaluacion de tecnicas de bucle de profundidad: sirve como referencia reproducible para investigar looping training-free y sub-pasos amortiguados, comparando directamente contra el base con los mismos items.
- Razonamiento de sentido comun en pipelines de investigacion: la mejora de +8,4 pp en ARC-Easy 5-shot lo hace adecuado para experimentos de QA cientifico de opcion multiple donde el coste de inferencia no es critico.
- Generacion de texto multilingue ligera: con 1,97B parametros y 16 idiomas, encaja en servicios de generacion de texto en entornos con VRAM limitada.
- Despliegue en llama.cpp con contexto largo: el ejemplo con `-c 131072` y `-fa on` permite procesar documentos extensos en una sola GPU consumer.
- Decodificacion especulativa en produccion de JSON estructurado: con el drafter DSpark se reporta +112% de throughput en JSON estructurado (+172% con n-max 6), util para extraccion de datos y APIs.
- Benchmarking reproducible: el autor documenta resultados negativos y advertencias, lo que lo hace util como caso de estudio de mejoras dependientes de configuracion.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia heredada, puede servir como punto de partida para ajuste supervisado en dominios concretos.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo | Delta |
|---|---|---|---|
| ARC-Easy 5-shot (n=1000) | 60,8 | 69,2 | +8,4 pp (p=2,4e-9) |
| ARC-Challenge 5-shot (n=1000) | 30,0 | 34,1 | +4,1 pp |
| HellaSwag 0-shot (n=10042) | 53,6 | 54,3 | +0,7 pp (p=0,006) |
| WinoGrande 0-shot (n=1267) | 54,7 | 57,4 | +2,7 pp (p=0,014) |
| ARC-Easy 0-shot (n=2376) | 38,5 | 41,0 | +2,5 pp (p=0,0001) |
| ARC-Challenge 0-shot (n=1172) | 26,1 | 27,7 | +1,6 pp (p=0,073) |
| PIQA 0-shot (n=1838) | 60,3 | 60,6 | +0,3 pp (no significativo) |
| BoolQ 0-shot (n=3270) | 75,4 | 74,8 | −0,6 pp (no significativo) |
| wikitext PPL (HF) | 24,73 | 23,62 | −4,5% |
| wikitext PPL (llama.cpp Q8) | 18,29 | 17,87 | −2,3% |

Throughput medido en RTX 4070 con Q8_0 y `-ngl 99` en llama-bench aislado: pp512 de 18.184 a 16.699 t/s y tg128 de 160,31 a 142,55 t/s. Con el drafter DSpark en single stream, contexto de 16k y generaciones de 160 tokens: +45% en prosa, +112% en JSON estructurado y +95% en aritmetica, con aceptacion de borrador de ~34% en prosa y ~66% en JSON.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 2,10 GB; la inferencia completa con KV cache para contexto largo requiere varios GB adicionales segun la longitud de contexto.
- Cabe en GPUs consumer: el autor mide en una RTX 4070 con `-ngl 99`, por lo que es viable en tarjetas de 8-12 GB para contextos moderados.
- GPUs recomendadas: RTX 4070 o superior para uso local; A100/H100 para servir con contextos de 131k y multiples peticiones.
- Opciones de despliegue: llama.cpp (requiere arquitectura LFM3, master ≥ `1014775c8`), llama-server con `--jinja`, transformers con `trust_remote_code=True` y `dtype="bfloat16"`.
- Decodificacion especulativa: soportada con el drafter DSpark (344 MB GGUF, ~316M parametros) mediante `--spec-type draft-dspark --spec-draft-n-max 4`.
- Latencia y throughput: tg128 de 142,55 t/s en RTX 4070 con Q8_0; el drafter solo debe usarse en single stream, ya que con `--parallel 8` y KV cache unificada cuesta ~26% de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped (este) | 1,97B | hasta 131.072 | ARC-Easy 5-shot 69,2; PPL wikitext 23,62 | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B-Base | 1,73B | hasta 131.072 | ARC-Easy 5-shot 60,8; PPL wikitext 24,73 | LFM Open License v1.0 | HF |
| LiquidAI/LFM3-1.7B-DSpark-loop-taps | ~316M (drafter) | no disponible | No es un modelo autonomo; acelera al anterior | Apache-2.0 | GGUF en HF |

No se dispone de datos de benchmarks frente a otras familias de modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: con la plantilla de chat emite una traza de razonamiento (etiquetas think) y devuelve `content` vacio si `max_tokens` es demasiado bajo; conviene usar `/v1/completions` o desactivar `enable_thinking`.
- Las ganancias dependen de la configuracion: +8,4 pp en ARC-Easy 5-shot frente a +2,5 pp en 0-shot; no se ejecutaron los ajustes canonicos de 25-shot en ARC ni 10-shot en HellaSwag.
- Solo se ha validado una ventana de bucle (capas 8-11) en una familia de arquitectura; mover la ventana al ultimo cuarto degrada el modelo y exige re-medicion.
- Coste: ~11% mas lento en decodificacion y ~14% mas grande el fichero respecto al base.
- No se aplico entrenamiento de seguridad adicional mas alla del que trae el modelo base.
- Licencia LFM Open License v1.0: el uso comercial esta limitado por el umbral de ingresos de la seccion 5; los ficheros modificados se listan en NOTICE.
- El modelo no esta afiliado ni respaldado por Liquid AI; "LFM" solo describe el origen de los pesos.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas de sesgo ni de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondk/LFM3-1.7B-Looped-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Drafter DSpark: https://huggingface.co/vaultpls/LFM3-1.7B-DSpark-loop-taps
- Pesos de referencia en transformers: https://huggingface.co/vaultpls/LFM3-1.7B-Looped
- Articulo sobre looping training-free: arXiv 2605.23872
