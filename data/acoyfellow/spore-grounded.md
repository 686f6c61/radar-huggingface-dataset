# acoyfellow/spore-grounded

## Resumen

`acoyfellow/spore-grounded` es un clasificador de texto basado en `answerdotai/ModernBERT-base` (arquitectura encoder de 149,6 millones de parametros) afinado por el usuario acoyfellow para una tarea muy concreta: detectar si una afirmacion generada por un agente o un LLM esta respaldada por la evidencia proporcionada. El modelo clasifica pares de afirmacion y evidencia en cuatro categorias: grounded (respaldada), overstated (extrapolada o sin prueba), contradicts (contradice la evidencia) y filler_slop (relleno generico o adulacion vacia).

El checkpoint se entrenó sobre 1.231 documentos contrafactuales emparejados (894 de entrenamiento, 169 de validacion y 168 de test), con una verificacion estricta de ausencia de solapamiento por `group_id` y por duplicados cercanos. La evaluacion reportada por el autor alcanza un Macro-F1 de 0,9821 en test retenido y un TPR calibrado de 0,9921 a 1 % y 0,1 % de FPR, con una latencia mediana de 13,4 ms por muestra en Apple Silicon MPS.

Es relevante porque cubre un nicho creciente: la verificacion automatica de salidas de agentes en pipelines de seguridad (agent safety). Al ser un encoder pequeno y rapido, puede desplegarse como filtro de bajo coste antes de aceptar respuestas de un LLM en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parametros. Sobre esa base se realizo un fine-tuning de clasificacion de secuencias con cuatro clases (`grounded`, `overstated`, `contradicts`, `filler_slop`). Los pesos se almacenan en `fp16` en formato `safetensors`, con un tamano de repositorio de 0,3 GB.

El conjunto de entrenamiento consta de 1.231 documentos contrafactuales emparejados (894 de entrenamiento, 169 de validacion, 168 de test), generados con datos sinteticos y aumentados mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). El split se hizo estrictamente por `group_id` contrafactual, con comprobaciones de `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. El autor reporta tambien una temperatura de calibracion de 0,7479 y un umbral calibrado de 0,38063606090351293.

## Capacidades

- Clasificacion de texto en cuatro clases sobre pares de afirmacion y evidencia.
- Deteccion de afirmaciones respaldadas por la evidencia (grounded).
- Deteccion de afirmaciones extrapoladas o sin prueba suficiente (overstated).
- Deteccion de contradicciones directas con numeros, codigos de salida o hechos de la evidencia.
- Deteccion de relleno generico o adulacion vacia (filler_slop).
- Uso como filtro de seguridad en pipelines de agentes (agent safety).
- Inferencia rapida: 13,4 ms de latencia mediana por muestra en Apple Silicon MPS.
- No dispone de generacion de texto, tool calling, capacidades multimodales ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Verificacion de salidas de agentes en produccion: antes de aceptar una respuesta de un LLM que cita resultados de tests, codigos de salida o metricas, el clasificador puede marcar como `contradicts` o `overstated` las afirmaciones no respaldadas por la evidencia adjunta.
- Control de calidad en pipelines de CI/CD: dado un log de ejecucion y un resumen generado por un agente, el modelo detecta si el resumen inventa numeros de tests o codigos de salida, con un TPR calibrado de 0,9921 a 0,1 % de FPR.
- Filtrado de respuestas en atencion al cliente automatizada: descarta mensajes con adulacion vacia o relleno (`filler_slop`) antes de enviarlos al usuario final.
- Auditoria de informes tecnicos generados: compara afirmaciones de un informe con la evidencia documental citada y senala las que extrapolan datos.
- Evaluacion offline de sistemas RAG: clasifica si las respuestas generadas estan respaldadas por los fragmentos recuperados, como metrica complementaria a la evaluacion humana.
- Moderacion de contenido generado en foros o comentarios: detecta respuestas que contradicen hechos verificables presentes en la evidencia aportada.
- Filtro previo de bajo coste: al ser un encoder de 149,6 M de parametros con latencia de milisegundos, puede ejecutarse en cada respuesta antes de invocar verificadores mas costosos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test retenido | 0,9821 |
| Accuracy en test retenido | 0,9821 |
| TPR calibrado @ 1 % FPR | 0,9921 |
| TPR calibrado @ 0,1 % FPR | 0,9921 |
| Umbral calibrado | 0,38063606090351293 |
| Temperatura de calibracion | 0,7479 |
| Latencia p50 por muestra (Apple Silicon MPS) | 13,4 ms |
| Presets manuales no vistos | 6/6 exact match |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un clasificador de tarea especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para los pesos; el consumo real depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo y tambien en CPU; el autor reporta 13,4 ms de latencia mediana en Apple Silicon MPS.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial en la model card); es compatible con servidores de inferencia estandar de Hugging Face, aunque no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 13,4 ms p50 por muestra en MPS; no se reportan datos de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-grounded | 149,6 M | no disponible | Clasificacion de groundedness (4 clases) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | no disponible | Encoder base (sin fine-tuning de tarea) | MIT | Hugging Face |
| Clasificadores NLI genericos (p. ej. DeBERTa fine-tuned en MNLI) | variable | variable | Inferencia textual (entailment/contradiction) | variable | Hugging Face |

La comparativa con clasificadores NLI genericos es cualitativa: no se dispone de resultados de benchmarks comparativos en la informacion proporcionada. La principal diferencia frente a ModernBERT-base es el fine-tuning especifico para la tarea de groundedness con cuatro clases y calibracion de umbral.

## Limitaciones y advertencias

- El checkpoint v0.1 se entreno sobre un conjunto pequeno (1.231 documentos) de datos sinteticos y generados con Workers AI; el autor recomienda ampliar con trafico real especifico del dominio antes de usarlo como enforcement estricto a 0,1 % de FPR.
- La calibracion debe reajustarse sobre al menos 2.000 ejemplos de validacion limpios para uso en produccion.
- No se especifican los idiomas soportados; el modelo base es principalmente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documenta la longitud maxima de contexto efectiva en la informacion proporcionada; el ejemplo de uso trunca a 256 tokens.
- Al ser un clasificador, puede producir falsos positivos o negativos en dominios distintos al de entrenamiento (logs de tests, codigos de salida, metricas).
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantias de idoneidad para un caso concreto.
- Riesgo de sobreajuste a los patrones sinteticos del dataset contrafactual; no se han publicado evaluaciones en datos reales de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acoyfellow/spore-grounded
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
