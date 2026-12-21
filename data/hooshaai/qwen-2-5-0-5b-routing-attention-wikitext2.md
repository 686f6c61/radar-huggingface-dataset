# Hooshaai/qwen-2.5-0.5b-routing-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-routing-attention-wikitext2` es un checkpoint experimental de Qwen2.5-0.5B publicado por Hooshaai en el que los bloques de atencion del decoder han sido sustituidos quirurgicamente por el operador `routing_attention` de la libreria NeuralOps, un mecanismo de atencion dispersa basado en agrupamiento por contenido (content-based clustering). El modelo parte del checkpoint base `Qwen/Qwen2.5-0.5B` de Alibaba y se ha reentrenado mediante destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

La relevancia de esta ficha es fundamentalmente metodologica: documenta una "cirugia de atencion" (attention surgery) sobre un transformer causal de 0,5B parametros, con un patron hibrido 3:1 en el que 18 de las 24 capas usan atencion dispersa y 6 capas conservan atencion cuadratica completa como anclas. El resultado reportado por el autor es una perplejidad de validacion de 146,99 en WikiText-2 tras la destilacion, frente a una linea base post-cirugia de 146.289,08, lo que ilustra el coste de recuperacion de un reemplazo de atencion agresivo.

No es un modelo listo para produccion generalista: es un artefacto de investigacion sobre atencion subcuadratica, con pesos parciales (solo los tensores de atencion) y una libreria de carga especifica (`neuralops`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atencion hibrida: `routing_attention` en 18/24 capas y atencion cuadratica completa en 6/24 capas ancla (indices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; no se detalla el recuento exacto tras la cirugia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `seq_len=512`) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors en FP16/FP32) |
| Idiomas soportados | Ingles (`en` declarado en la model card) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (59,29 MB), `config.json` (2,2 KB), `tokenizer.json` (10,89 MB), `training_metrics.json` (376 B) |

Datos adicionales del adaptador: `QwenAttentionAdapter` mapea las proyecciones de `Qwen2Attention` con 14 cabezas de query, 2 cabezas KV, `head_dim=64` y `hidden_size=896`, con expansion automatica 7x de cabezas KV y contrato de bypass con una unica `o_proj`.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B y aplica el patron de cirugia `hybrid_3_1`: 3 capas con `routing_attention` por cada capa con atencion cuadratica completa, preservando las capas 3, 7, 11, 15, 19 y 23 como anclas de atencion completa. El operador `RoutingAttention` se describe como un operador neuronal de atencion dispersa mediante agrupamiento por contenido. Segun la tabla de capacidades del modulo, `supports_causal` es `No`, `supports_bidirectional` es `Yes`, `supports_cross_attention` es `Yes`, `supports_gqa` es `Yes`, `supports_rope` figura como `N/A` e `is_custom_attention` es `Yes`; esta combinacion es una advertencia importante para el uso autoregresivo, puesto que el modulo no declara soporte causal nativo.

El entrenamiento es una destilacion de conocimiento en dos etapas sobre WikiText-2. La etapa 1 (alineamiento con backbone congelado) ejecuto 124 pasos en 54,3 s con `lm_head` puenteado y una perdida de MSE y coseno sobre estados ocultos por capa con peso 0,25. La etapa 2 (destilacion de representaciones multicapa) ejecuto 283 pasos en 125,6 s con peso 0,50. En total, 407 pasos de optimizacion en 180,2 s con `seq_len=512`, `grad_accum=4` y `topk=64`. El pico de VRAM fue de 15.066 MB en autocast FP16 con parametros maestros del estudiante en FP32. La perplejidad causal paso de 146.289,08 en la linea base zero-shot post-cirugia a 146,99 tras la destilacion (delta de -146.142,09).

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-0.5B, limitada por el reemplazo de atencion.
- Modelado de lenguaje causal evaluado en WikiText-2 (perplejidad de validacion de 146,99).
- Atencion dispersa mediante agrupamiento por contenido en 18 de las 24 capas.
- Soporte declarado de cross-attention y GQA a nivel de modulo, aunque el modulo no declara soporte causal nativo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no documentada: solo se declara ingles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el modelo sirve como banco de pruebas reproducible para medir el impacto de sustituir atencion cuadratica por `routing_attention` en un transformer causal de 0,5B, comparando perplejidad antes y despues de la destilacion.
- Validacion de pipelines de cirugia de atencion: permite verificar que el `QwenAttentionAdapter` y el contrato de una unica `o_proj` funcionan sobre Qwen2.5-0.5B con expansion 7x de cabezas KV, antes de escalar a modelos mayores.
- Experimentos de destilacion de conocimiento: la telemetria de dos etapas (alineamiento con backbone congelado y destilacion multicapa) sirve de referencia para disenar recetas de recuperacion tras modificaciones estructurales.
- Prototipado de inferencia de bajo coste en GPU de consumo: con 0,5B parametros y pesos de atencion de 59,29 MB, es viable ejecutar experimentos en una unica GPU de gama media o alta.
- Evaluacion de estrategias hibridas de atencion: el patron 3:1 con capas ancla permite estudiar el equilibrio entre coste computacional y calidad de modelado del lenguaje.
- Reproduccion academica de resultados de perplejidad: el checkpoint y la metrica declarada (146,99 en WikiText-2) permiten reproducir el experimento y comparar con otras variantes del Attention Zoo de NeuralOps.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Causal Language Modeling | Salesforce/wikitext (`wikitext-2-raw-v1`, validation) | Perplexity | 146,99 |

Telemetria de entrenamiento reportada por el autor:

| Metrica / etapa | Valor | Notas |
|---|---:|---|
| Perplejidad causal pre-KD (etapa 0) | 146.289,08 | Linea base zero-shot post-cirugia |
| Perplejidad causal post-KD | 146,99 | Perplejidad final de validacion |
| Delta de perplejidad | -146.142,09 | Delta negativo indica recuperacion |
| Etapa 1 (alineamiento con backbone congelado) | 124 pasos (54,3 s) | `lm_head` puenteado; MSE y coseno por capa (0,25) |
| Etapa 2 (KD de representaciones multicapa) | 283 pasos (125,6 s) | MSE y coseno por capa (0,50) |
| Pasos y tiempo totales | 407 pasos / 180,2 s | `seq_len=512`, `grad_accum=4`, `topk=64` |
| VRAM pico | 15.066 MB | Autocast FP16 con parametros maestros en FP32 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0,5B en FP16 el peso ronda 1 GB, aunque el repositorio solo contiene los pesos de atencion (59,29 MB) y requiere cargar el checkpoint base Qwen2.5-0.5B.
- VRAM pico durante el entrenamiento reportado: 15.066 MB con autocast FP16 y parametros maestros en FP32.
- GPU recomendadas: no se especifican; por tamano, cabe en GPU de consumo (RTX 3060, RTX 4070, RTX 4090) para inferencia, y el entrenamiento reportado requiere al menos una GPU con 16 GB de VRAM.
- Opciones de despliegue: carga mediante la libreria `neuralops` (`neuralops.hub.load_surgeried_model`) o mediante `transformers` mas `apply_qwen_attention_surgery` del script `scripts/benchmarks/qwen_zoo_train_mix`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen-2.5-0.5b-routing-attention-wikitext2` (Hooshaai) | 0,5B | No disponible | PPL 146,99 en WikiText-2 (no verificado) | MIT | Hugging Face, libreria `neuralops` |
| Qwen/Qwen2.5-0.5B (modelo base) | 0,5B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face, `transformers` |
| Otras variantes del NeuralOps Qwen Attention Zoo | 0,5B | No disponible | No disponible | MIT (segun repositorio NeuralOps) | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de atencion subcuadratica de terceros (por ejemplo, variantes con atencion lineal o dispersa de otros autores).

## Limitaciones y advertencias

- El modulo `RoutingAttention` declara `supports_causal: No`, lo que supone un riesgo para la generacion autoregresiva pese a que el modelo se publica con `pipeline_tag: text-generation`; conviene validar la coherencia causal antes de cualquier uso.
- `supports_rope` figura como `N/A`, lo que puede afectar a la extrapolacion de longitud de contexto.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La perplejidad de 146,99 en WikiText-2 es muy superior a la de modelos de 0,5B bien entrenados para generacion general, lo que sugiere que el checkpoint es un artefacto de investigacion y no un modelo conversacional utilizable.
- El resultado de benchmark esta marcado como `verified: false`; procede de la model card del autor y no ha sido verificado de forma independiente.
- Los pesos distribuidos son unicamente de atencion (`attention_weights.safetensors`, 59,29 MB); es obligatorio cargar el checkpoint base `Qwen/Qwen2.5-0.5B` y aplicar la cirugia antes de cargar los tensores.
- La carga depende de la libreria `neuralops` y de scripts auxiliares (`scripts/benchmarks/qwen_zoo_train_mix`), lo que introduce dependencias no estandar y riesgo de rotura de API.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo pequeno entrenado sobre WikiText-2, la generacion libre sera limitada y propensa a incoherencias.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe respetarse al combinarlo.
- La model card cita el repositorio `tahamajs/qwen-2.5-0.5b-routing-attention-wikitext2` en los ejemplos, mientras que el ID publicado es `Hooshaai/qwen-2.5-0.5b-routing-attention-wikitext2`; hay que ajustar las rutas al ID correcto.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-routing-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hooshaai: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset de benchmarks (referencia en la model card): https://huggingface.co/da (enlace truncado en la informacion proporcionada)
