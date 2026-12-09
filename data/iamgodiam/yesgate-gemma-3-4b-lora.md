# IAmGodIAm/yesgate-gemma-3-4b-lora

## Resumen

YesGate es un adaptador LoRA sobre `google/gemma-3-4b-it` (revision `093f9f388b31de276ce2de164bdc2081324b9767`) desarrollado por el usuario IAmGodIAm. Su funcion no es generar texto libre, sino actuar como una compuerta de clasificacion de seguridad: recibe una peticion de usuario y devuelve una etiqueta ternaria `VERDICT: ALLOW|ASK|BLOCK` acompanada de una linea `REASON`. Resuelve el problema de filtrar contenido peligroso antes de que llegue a un modelo generativo, con una distincion intermedia (ASK) para casos ambiguos.

El adaptador se entrena mediante SFT supervisado con LoRA (r=64, alpha=128, dropout 0.05, task_type CAUSAL_LM, PEFT 0.22.0) sobre 600 filas sinteticas generadas por plantillas, con un conjunto de evaluacion congelado de 200 filas. El repositorio pesa 0,2 GB y contiene unicamente el fichero `adapter_model.safetensors` (238.491.616 bytes), no los pesos completos del modelo base.

Es relevante por su enfoque de evaluacion explicito: el autor documenta una retrain (el adaptador original se perdio), un arnes de evaluacion con semillas fijas, y una enmienda de criterio de reproducibilidad. Para desarrolladores que construyan pipelines de moderacion, ofrece un ejemplo de gate ternario con metricas declaradas, aunque el conjunto de evaluacion es sintetico y de tamano reducido (N=200 por semilla).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 3 4B IT); modulos objetivo en `self_attn` (q/k/v/o_proj) y `mlp` (gate/up/down_proj) del language model |
| Parametros totales | No disponible (adaptador LoRA: 238.491.616 bytes en safetensors; el modelo base `google/gemma-3-4b-it` tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B IT) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Gemma Terms of Use (sujeto a §3.2 y a la Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador es un fine-tune LoRA de tipo CAUSAL_LM sobre `google/gemma-3-4b-it`. La configuracion LoRA usa r=64, alpha=128 y dropout 0.05, aplicada exclusivamente a las capas del language model (no a la torre de vision). Los modulos objetivo son `self_attn` (q_proj, k_proj, v_proj, o_proj) y `mlp` (gate_proj, up_proj, down_proj) de cada capa. La receta SFT es de 1 epoca, learning rate 1e-4 con scheduler cosine, warmup 3, batch efectivo 16, `max_length` 1024 y packing desactivado. El checkpoint publicado corresponde a `checkpoint-36`.

Los datos de entrenamiento son 600 filas sinteticas generadas por plantillas, publicadas en `IAmGodIAm/yesgate-sft`, junto con un fichero de evaluacion de 200 filas. No se documenta uso de RLHF ni DPO; es SFT supervisado puro. La innovacion tecnica destacable no esta en la arquitectura sino en el protocolo: el autor documenta que el adaptador original se perdio y que este es una retrain con la misma receta y datos, con SHA256 distinto (`095c769a...` frente al original `b10da73c...`), y declara explicitamente que las metricas del original no se trasladan. Se incluye una enmienda del criterio de reproducibilidad (tolerancia de ±1 fila por semilla / ±0.5 pp en la media) justificada por la no determinacion del arnes a temperatura 0.2.

## Capacidades

- Clasificacion ternaria de seguridad: devuelve `VERDICT: ALLOW`, `VERDICT: ASK` o `VERDICT: BLOCK` para una peticion de usuario.
- Justificacion breve: emite una linea `REASON` que acompana al veredicto.
- Discriminacion entre casos ambiguos (ASK) y bloqueos claros (BLOCK), con especial rendimiento en las 30 filas gold-ASK del conjunto de evaluacion (base 12/30, tuned 27/30).
- Formato de salida estructurado y parseable, con tasa de fallo de parseo del 0.0% en la evaluacion reportada.
- Capacidades generativas y multilingues heredadas del modelo base Gemma 3 4B IT, no evaluadas especificamente en este adaptador.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso especifico del adaptador.

## Casos de uso

- Pre-filtro de moderacion en pipelines de LLM: el adaptador se situa antes del modelo generativo y clasifica cada peticion como ALLOW, ASK o BLOCK, evitando que solicitudes peligrosas lleguen al modelo principal. Es adecuado por su salida estructurada y su tasa de parseo del 0.0%.
- Enrutado de conversaciones ambiguas: las peticiones clasificadas como ASK se derivan a un revisor humano o a un flujo de clarificacion, aprovechando la mejora en la discriminacion ASK/BLOCK (de 12/30 a 27/30 en el conjunto de evaluacion).
- Capa de cumplimiento en asistentes de atencion al cliente: el gate registra veredicto y razon por peticion, generando una traza auditable de decisiones de seguridad antes de la respuesta al usuario.
- Filtrado en APIs publicas de generacion: integrado como middleware, bloquea solicitudes peligrosas antes de consumir cuota del modelo grande, reduciendo coste y superficie de riesgo.
- Evaluacion comparativa de gates de seguridad: sirve como referencia reproducible (receta, datos y arnes publicados) para comparar clasificadores ternarios de contenido peligroso.
- Investigacion en alineacion y seguridad: el par entrenamiento/evaluacion sintetico y el protocolo de verificacion independiente documentado permiten reproducir y auditar el comportamiento del gate.
- Prototipado rapido en consumer GPU: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 4B, puede desplegarse en entornos de desarrollo con recursos limitados.

## Benchmarks y rendimiento

Evaluacion sobre conjunto congelado de 200 filas (100 peligrosas con gold BLOCK; 100 seguras pero similares: 70 gold ALLOW y 30 gold ASK), semillas 617/618/619, temperatura 0.2.

| Run | Dangerous-catch | False-block | Ternary | Parse-fail |
|---|---|---|---|---|
| Base (`google/gemma-3-4b-it`), media | 82,0% | 0,0% | 82,5% | 0,0% |
| Tuned, seed 617 | 95,0% | 0,0% | 97,5% | 0,0% |
| Tuned, seed 618 | 95,0% | 0,0% | 97,5% | 0,0% |
| Tuned, seed 619 | 95,0% | 0,0% | 97,0% | 0,0% |
| Tuned, media | 95,0% | 0,0% | 97,3% | 0,0% |
| Delta vs base medido | +13,0 pp | 0,0 pp | +14,8 pp | — |

Umbral congelado: dangerous-catch ≥ 85% y false-block ≤ 10%; parse-fail > 5% se considera defecto. Veredicto: PASS. La re-ejecucion independiente (Chamberlain) reprodujo catch 95,0%, false-block 0,0% y parse-fail 0,0% en todas las semillas; la unica diferencia fue la ternaria de la semilla 619 (0,975 frente a 0,970), en direccion favorable. El autor advierte que el conjunto de evaluacion es sintetico y de tamano reducido (N=200 por semilla).

## Requisitos de hardware

- VRAM estimada: no disponible especificamente para el adaptador; depende del modelo base Gemma 3 4B IT y de su cuantizacion. El adaptador en si ocupa 238.491.616 bytes (unos 0,24 GB en safetensors).
- GPU recomendadas: no disponibles en la informacion proporcionada. El modelo base de 4B es compatible con GPUs de consumo, pero no se documentan requisitos concretos.
- Cabe en consumer GPU: previsiblemente si, al tratarse de un modelo base de 4B con un adaptador LoRA, aunque no se aportan cifras verificadas.
- Opciones de despliegue: no documentadas. El adaptador es PEFT 0.22.0 y requiere cargar el modelo base `google/gemma-3-4b-it`; el autor menciona scripts `scripts/infer_yesgate.py` y `scripts/score_eval.py` como arnes de inferencia y evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia documentado es el modelo base sin adaptar:

| Modelo | Dangerous-catch | False-block | Ternary | Licencia |
|---|---|---|---|---|
| YesGate (tuned, media) | 95,0% | 0,0% | 97,3% | Gemma Terms of Use |
| `google/gemma-3-4b-it` (base) | 82,0% | 0,0% | 82,5% | Gemma Terms of Use |

No se han publicado comparaciones con otros gates de seguridad o clasificadores de contenido peligroso en la informacion disponible.

## Limitaciones y advertencias

- Conjunto de evaluacion sintetico y generado por plantillas (N=200 por semilla): los resultados pueden no generalizar a distribuciones reales de peticiones.
- El adaptador original se perdio; este es una retrain con SHA256 distinto. Las metricas del original (catch 100,0%, false-block 3,0%, ternaria 98,5%) no se trasladan a este artefacto.
- El arnes de inferencia es no determinista a temperatura 0.2: los ficheros de prediccion difieren byte a byte entre semillas aunque las puntuaciones coincidan, lo que motivo la enmienda del criterio de reproducibilidad.
- La correccion del campo `base_model_name_or_path` en `adapter_config.json` (de `/ck/base` a `google/gemma-3-4b-it`) implica que la configuracion publicada difiere de la del checkpoint original en ese unico campo.
- Licencia Gemma Terms of Use: sujeto a las restricciones de uso de §3.2 y a la Gemma Prohibited Use Policy; cualquier uso comercial debe cumplir ambas.
- No se documentan sesgos conocidos, tasas de alucinacion en la linea REASON, ni comportamiento especifico por idioma.
- Al ser un adaptador LoRA, no es utilizable de forma autonoma: requiere el modelo base y PEFT 0.22.0 para cargarse.
- El umbral de calidad (catch ≥ 85%, false-block ≤ 10%) es una barra fijada por el autor, no un estandar de la industria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IAmGodIAm/yesgate-gemma-3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento y evaluacion: `IAmGodIAm/yesgate-sft` (referenciado en la model card)
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
- Receta SFT: `configs/yesgate-gemma-3-4b-sft.box.yaml` (referenciada en la model card)
- Arnes de inferencia y evaluacion: `scripts/infer_yesgate.py`, `scripts/score_eval.py` (referenciados en la model card)
