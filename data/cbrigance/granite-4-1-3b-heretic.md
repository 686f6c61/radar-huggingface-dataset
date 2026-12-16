# cbrigance/granite-4.1-3b-heretic

## Resumen

`cbrigance/granite-4.1-3b-heretic` es un ajuste fino (fine-tune) del modelo `ibm-granite/granite-4.1-3b` de IBM, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated", es decir, con las capas de rechazo (refusal) parcialmente eliminadas o atenuadas mediante tecnicas de abliteracion, lo que reduce la tendencia del modelo a negarse a responder ante ciertas peticiones. El modelo conserva la arquitectura y el tamano del original: aproximadamente 3.400 millones de parametros en pesos safetensors, con licencia Apache 2.0 y etiquetado como solo para ingles (`en`).

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de un fine-tune comunitario de bajo perfil (0 descargas y 0 likes en el momento de la consulta) sobre un modelo base de IBM, con acceso restringido (gated) y una etiqueta explicita `not-for-all-audiences`. No se dispone de informacion publicada sobre datos de entrenamiento, benchmarks ni detalles tecnicos del proceso de abliteracion en la informacion proporcionada, por lo que la ficha refleja unicamente los metadatos del Hub y las caracteristicas heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base `ibm-granite/granite-4.1-3b`; detalles no disponibles) |
| Parametros totales | 3.402.836.480 (~3,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `ibm-granite/granite-4.1-3b`, que pertenece a la familia Granite de IBM. La arquitectura subyacente es de tipo transformer decoder-only, aunque en la informacion proporcionada no se detallan el numero de capas, dimensiones ocultas, mecanismo de atencion ni la longitud de contexto nativa. El pipeline declarado es `text-generation` y la libreria de carga es `transformers`.

El proceso de ajuste corresponde a una tecnica de "abliteration" (eliminacion o atenuacion de direcciones de rechazo en el espacio de activaciones), indicada por los tags `abliterated` y `heretic`. No se dispone de informacion sobre el dataset utilizado, el numero de tokens de entrenamiento, si hubo RLHF/DPO, ni hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia abliteracion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Granite 4.1 3B.
- Razonamiento y generacion de codigo: capacidades tipicas de la familia Granite, aunque no verificadas en esta variante concreta.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: limitadas al ingles segun el tag `en`.
- Modo de pensamiento (thinking): no disponible.
- Vision o audio: no disponible.
- Reduccion de rechazos: la abliteracion busca disminuir las negativas del modelo ante peticiones sensibles, aunque el alcance exacto no esta documentado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion sobre las tasas de rechazo y la utilidad general, comparandolo con el base `granite-4.1-3b` en entornos controlados de evaluacion.
- Generacion de texto creativo sin restricciones excesivas: para prototipos de escritura y lluvia de ideas donde se desea menor tasa de negativas, siempre que el contenido cumpla las politicas legales aplicables.
- Evaluacion de robustez de salvaguardas: usar la variante como caso de prueba para medir como se comportan los filtros de contenido de nivel superior (guardrails externos) frente a un modelo con rechazos atenuados.
- Experimentos academicos de interpretabilidad: analizar las direcciones de activacion eliminadas y su relacion con el comportamiento de rechazo en modelos de ~3,4 B.
- Fine-tuning posterior en dominios especificos en ingles: al ser un modelo pequeno con licencia Apache 2.0, puede servir como base para ajustes adicionales en tareas de generacion de texto, asumiendo los riesgos de la abliteracion.
- Despliegue en entornos de baja capacidad: con ~3,4 B de parametros, es viable en GPU de consumo para inferencia en local, siempre que se acepten las condiciones de acceso restringido del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~3,4 B en safetensors (pesos en fp16/bf16), se requeririan aproximadamente 7-8 GB de VRAM; en cuantizacion de 8 bits, en torno a 4 GB; en 4 bits, alrededor de 2-3 GB. Estas cifras son estimaciones generales, no datos publicados para este modelo.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 8 GB o mas de VRAM en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque al ser un modelo transformer estandar podrian ser compatibles previa conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cbrigance/granite-4.1-3b-heretic` | ~3,4 B | No disponible | Apache 2.0 | Gated en HF | Fine-tune abliterated del base |
| `ibm-granite/granite-4.1-3b` | ~3,4 B | No disponible | Apache 2.0 | Publico en HF | Modelo base original de IBM |
| Otras variantes abliterated de ~3-4 B | Variable | Variable | Variable | Variable | No se dispone de datos verificados en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de benchmarks ni de otros modelos comparables verificables.

## Limitaciones y advertencias

- La abliteracion reduce los mecanismos de rechazo del modelo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o danino. El tag `not-for-all-audiences` refleja esta advertencia.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es una limitacion comun en modelos de ~3,4 B.
- No se documentan datos de entrenamiento, evaluaciones de sesgo ni pruebas de seguridad, por lo que el comportamiento en produccion es incierto.
- Licencia Apache 2.0: permite uso comercial, pero el uso responsable recae en el desplegador, especialmente dado el caracter abliterated del modelo.
- Perfil comunitario de bajo uso (0 descargas, 0 likes en el momento de la consulta): no hay evidencia de validacion por parte de la comunidad.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/cbrigance/granite-4.1-3b-heretic
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Paper referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
