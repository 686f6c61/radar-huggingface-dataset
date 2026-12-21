# Hooshaai/bert-routing-attention-sst2

## Resumen

`Hooshaai/bert-routing-attention-sst2` es un checkpoint derivado de `bert-base-uncased` (110 millones de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `routing_attention` de la libreria NeuralOps, con complejidad operativa subcuadratica (O(N) o O(N log N) frente a O(N^2)). El modelo esta especializado en clasificacion binaria de sentimiento y se ha entrenado y evaluado sobre la tarea SST-2 del benchmark GLUE mediante un protocolo de destilacion de representaciones en cache (Cached Representation Distillation) que evita asignar VRAM al modelo profesor.

El checkpoint se distribuye con serializacion modular `attention_only_fp16`: solo se suben los pesos de atencion y la cabeza de clasificacion (~55 MB en `attention_weights.safetensors`), y el codigo remoto reconstruye los pesos base congelados de `bert-base-uncased` en tiempo de carga. Es relevante ahora porque documenta de forma reproducible el coste real de sustituir atencion cuadratica por atencion enrutada en un transformer estandar: la precision en SST-2 cae de 91,63% (profesor) a 76,15% tras destilacion, lo que sirve como referencia empirica del compromiso eficiencia/precision en este tipo de aproximaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atencion `routing_attention` subcuadratica en lugar de MHA softmax |
| Parametros totales | 110 M (arquitectura base BERT-Base); el repo solo almacena los pesos de atencion y la cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card; la base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16) mas codigo remoto (`modeling_neuralops_bert.py`) |
| Libreria | `neuralops` (con soporte via `trust_remote_code=True` en Transformers) |
| Pipeline | `text-classification` |
| Modelo base | `google-bert/bert-base-uncased` |
| Dataset | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atencion multi-cabeza estandar por `routing_attention`, un mecanismo de atencion enrutada con escalado subcuadratico declarado como O(N) u O(N log N). Los pesos base permanecen congelados y se inicializan dinamicamente desde el repositorio original; el checkpoint solo contiene los parametros de atencion destilados y el adaptador de tarea para clasificacion de secuencias.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation en dos fases: una primera etapa de alineamiento de subespacios ocultos (Stage 1 Subspace Hidden Alignment) y una segunda de KL sobre logits mas entropia cruzada de la tarea (Stage 2 Logit KL + Task CE). Se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con 83 pasos de optimizacion, 55,0 segundos de duracion total, un throughput efectivo de 12.352,9 tokens/s y un pico de VRAM de 8.657 MB. El modelo profesor no ocupa VRAM durante el entrenamiento porque sus representaciones se almacenan en cache offline. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de GLUE/SST-2.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (0 = negativo, 1 = positivo), tarea SST-2 de GLUE.
- Codificacion de secuencias con atencion subcuadratica `routing_attention`, orientada a reducir el coste asintotico frente a MHA.
- Inferencia via `AutoModelForSequenceClassification` con `trust_remote_code=True` o via la API de alto nivel `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga modular: reconstruccion de pesos base desde `bert-base-uncased` y aplicacion de pesos de atencion destilados en tiempo de carga.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso: es un modelo discriminativo de una sola tarea.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto o comentarios de usuarios en ingles: el modelo devuelve una etiqueta binaria por secuencia y puede integrarse en un pipeline de clasificacion por lotes con `text-classification`.
- Filtrado de feedback en soporte tecnico: clasificar tickets o mensajes entrantes como positivos o negativos para priorizar escalados, usando la cabeza de clasificacion ya entrenada en SST-2.
- Monitorizacion de marca en redes sociales: puntuar menciones en ingles a escala con un modelo de 110 M de parametros y un footprint de descarga de ~55 MB, adecuado para entornos con almacenamiento limitado.
- Experimentacion academica con atencion subcuadratica: servir como punto de comparacion reproducible frente a BERT-Base estandar para medir el impacto de `routing_attention` en precision y coste.
- Destilacion y transferencia: usar el checkpoint como estudiante preentrenado en el protocolo NeuralOps para nuevas tareas de clasificacion de GLUE, sustituyendo solo la cabeza de tarea.
- Despliegue en CPU o GPUs de gama baja: al almacenar solo los pesos de atencion en FP16 y reconstruir la base, el artefacto es ligero y facil de versionar en un registro de modelos.
- Baseline de investigacion en eficiencia: referencia para comparar mecanismos de atencion aproximada en tareas de comprension de lenguaje de nivel GLUE.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`routing_attention`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63% | 50,92% | 76,15% | +25,23% |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,5551 | Convergida |

Telemetria de entrenamiento: 83 pasos, 55,0 s, 12.352,9 tokens/s, pico de VRAM de 8.657 MB en RTX 3090 (24 GB).

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento consumio 8.657 MB de pico en una RTX 3090. Para inferencia de un BERT-Base de 110 M en FP16 se espera un consumo muy inferior (del orden de cientos de MB a ~1 GB incluyendo activaciones), aunque la model card no lo cifra.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM para inferencia en FP16; el autor verifico el flujo en NVIDIA GeForce RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, previsiblemente en GTX 1660, RTX 3060, RTX 4060 y superiores; no hay medicion publicada para estas tarjetas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publica latencia de inferencia; el unico dato de throughput es de entrenamiento (12.352,9 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-routing-attention-sst2` | 110 M (solo ~55 MB en repo) | No disponible | 76,15% | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63% (segun la model card) | Apache 2.0 | Hugging Face, Transformers estandar |
| BERT-Base fine-tuned en SST-2 (referencia habitual) | 110 M | 512 tokens | ~93% en literatura GLUE | Apache 2.0 (base) | Multiples checkpoints en Hugging Face |

La comparativa se limita a la familia BERT-Base porque la model card no ofrece datos frente a otros modelos de atencion subcuadratica (Longformer, BigBird, Performer). El dato de 91,63% del profesor y el 76,15% del estudiante proceden de la propia model card; no se ha verificado de forma independiente.

## Limitaciones y advertencias

- Caida de precision notable: el estudiante destilado obtiene 76,15% frente al 91,63% del profesor en SST-2, una diferencia de 15,48 puntos porcentuales. No es apto para produccion con requisitos de precision altos sin un fine-tuning adicional.
- Solo ingles y solo clasificacion binaria de sentimiento; no generaliza a otras tareas sin reentrenar la cabeza.
- Requiere `trust_remote_code=True` y la libreria `neuralops` para cargar los pesos; el codigo remoto se ejecuta en local, lo que implica un riesgo de seguridad a evaluar antes de desplegar.
- Los pesos base no se incluyen en el repositorio: la carga depende de descargar `bert-base-uncased` por separado, lo que anade una dependencia de red y de version del modelo base.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios distintos de SST-2 (resenas de pelicula).
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluacion fuera de dominio.
- El repositorio aparece con 58 descargas y 0 likes en el momento de la consulta, y el tamano declarado es 0.0 GB, coherente con el almacenamiento modular pero poco habitual.
- La model card contiene referencias a un autor/organizacion (`tahamajs`, `Hooshaai`) y a un repositorio de GitHub que conviene verificar antes de citar en trabajos formales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/bert-routing-attention-sst2
- Organizacion Hoosha AI: https://huggingface.co/Hooshaai
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
