# flaviojoshua/deleteme-2-Qwen2.5-0.5B-Instruct-OBLITERATED

## Resumen

`flaviojoshua/deleteme-2-Qwen2.5-0.5B-Instruct-OBLITERATED` es una variante "abliterada" del modelo `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen, publicada por el usuario de Hugging Face flaviojoshua. La modificacion se ha realizado con la herramienta OBLITERATUS mediante el metodo `advanced`, una tecnica de ingenieria de activaciones (abliteration) que elimina la direccion de rechazo del modelo para reducir sus comportamientos de negativa ante peticiones sensibles.

El modelo conserva la arquitectura Qwen2 original y el total de 494.032.768 parametros del checkpoint base, por lo que su huella computacional es muy reducida (3,0 GB en el repositorio). Su relevancia es acotada: se trata de un experimento de investigacion sobre tecnicas de abliteracion aplicadas a un modelo pequeno, no de un modelo orientado a produccion. La model card no documenta detalles de entrenamiento, evaluacion ni licencia, y el propio identificador del repositorio incluye la palabra "deleteme", lo que sugiere que puede tratarse de un artefacto temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Qwen2.5-0.5B-Instruct: 32.768 tokens segun documentacion de Qwen) |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos safetensors |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Metodo de modificacion | abliteration, variante `advanced` via OBLITERATUS |
| Tamano del repositorio | 3,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint `Qwen/Qwen2.5-0.5B-Instruct`: un transformer decoder-only con atencion por grupos de consultas (GQA), normalizacion RMSNorm y embeddings atados, con 494 millones de parametros totales. No se ha realizado ningun entrenamiento adicional desde cero; la unica modificacion es la abliteracion aplicada con OBLITERATUS en su metodo `advanced`.

La abliteracion es una tecnica de ingenieria de activaciones que identifica la direccion latente asociada al comportamiento de rechazo (refusal) y proyecta los pesos para eliminarla, sin necesidad de fine-tuning supervisado ni RLHF. OBLITERATUS, desarrollado por elder-plinius, implementa esta tecnica sobre modelos abiertos. La model card no detalla el dataset de calibracion, el numero de capas intervenidas, ni si se aplico alguna fase de recuperacion posterior. Tampoco se documentan datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO), por lo que esos datos figuran como no disponibles en esta ficha.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano de 0,5B parametros.
- Generacion de codigo sencillo y resolucion de problemas matematicos elementales, con fiabilidad limitada por la escala del modelo.
- Comportamiento de rechazo reducido o eliminado en las capas intervenidas, segun el objetivo de la abliteracion.
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.5 (heredado del modelo base).
- Capacidades de tool calling y agentes: no documentadas en la model card; el modelo base Qwen2.5-Instruct si las soporta, pero no hay verificacion de que se conserven tras la abliteracion.
- Capacidades multilingues: los metadatos declaran unicamente ingles, aunque el modelo base Qwen2.5 es multilingue; no hay evaluacion que confirme el estado tras la modificacion.
- Modo de razonamiento extendido (etiquetas think): no disponible en este modelo.

## Casos de uso

- Investigacion sobre abliteracion: el modelo sirve como caso de estudio para medir el efecto de la tecnica `advanced` de OBLITERATUS sobre un modelo de 0,5B, comparando tasas de rechazo antes y despues de la intervencion.
- Evaluacion de seguridad de modelos abiertos: permite a equipos de alineacion analizar como se degradan las salvaguardas al eliminar la direccion de rechazo y disenar contramedidas.
- Experimentos academicos de interpretabilidad: al ser un modelo pequeno (494M parametros) y de acceso libre en el Hub, facilita analisis de activaciones en entornos con recursos limitados.
- Prototipado rapido en local: puede ejecutarse en CPU o en GPUs de gama baja para pruebas de generacion de texto sin restricciones de contenido, siempre que se asuma el riesgo asociado.
- Generacion de texto creativo sin filtros: util para experimentos de escritura donde el rechazo del modelo base resulta limitante, aunque la calidad sera inferior a la de modelos mayores.
- Benchmark de tecnicas de cuantizacion: su tamano reducido permite probar formatos GGUF y despliegues con llama.cpp u Ollama en hardware modesto como banco de pruebas.
- Docencia sobre ingenieria de activaciones: ejemplo practico para explicar como se localiza y proyecta una direccion de comportamiento en un transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tasas de rechazo antes y despues de la abliteracion, que serian los datos mas relevantes para valorar el efecto de la tecnica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los pesos (494M parametros) mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,5-1 GB; en 4 bits, menos de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3050, RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en portatiles con GPU integrada.
- Opciones de despliegue: transformers (segun el ejemplo de la model card), llama.cpp y Ollama tras conversion a GGUF, vLLM y TGI (compatibles con arquitectura Qwen2, aunque no hay configuracion especifica publicada para este checkpoint).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una generacion de decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| flaviojoshua/deleteme-2-Qwen2.5-0.5B-Instruct-OBLITERATED | 494M | no disponible (base: 32K) | no disponible | experimental, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | Apache 2.0 (segun Qwen) | oficial, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 (segun Qwen) | oficial, mayor calidad |
| Modelos abliterados de la comunidad (p. ej. variantes de Llama o Qwen abliteradas) | variable | variable | variable | no disponible como comparativa concreta |

La comparativa directa mas relevante es con el modelo base `Qwen/Qwen2.5-0.5B-Instruct`: misma arquitectura y numero de parametros, pero con licencia documentada, evaluaciones publicadas y soporte de la comunidad. Este checkpoint abliterado no aporta mejoras de capacidad y solo modifica el comportamiento de rechazo, con el coste de una posible degradacion de la coherencia y de las salvaguardas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base y del corpus de entrenamiento original, sin evaluacion especifica tras la abliteracion.
- Riesgo de alucinacion: alto, tanto por el tamano reducido del modelo (0,5B) como por la ausencia de evaluaciones que midan el impacto de la abliteracion en la fidelidad factual.
- Limitaciones de contexto e idioma: los metadatos solo declaran ingles; no hay verificacion del comportamiento multilingue tras la modificacion. La longitud de contexto efectiva no esta documentada en la model card.
- Restricciones de licencia: la licencia no esta declarada en el Hub; no se puede asumir uso comercial sin consultar al autor y al modelo base (Qwen2.5-Instruct se distribuye bajo Apache 2.0, pero la modificacion no especifica terminos propios).
- Eliminacion de salvaguardas: la abliteracion elimina o reduce el comportamiento de rechazo, lo que puede facilitar la generacion de contenido danino; no es apta para despliegues de cara al publico sin filtros adicionales.
- Calidad degradada: la proyeccion de pesos puede afectar a la coherencia, la utilidad general y el soporte de instrucciones; no hay evaluaciones que cuantifiquen esta perdida.
- Repositorio no verificado: 0 descargas, 0 likes y un identificador que incluye "deleteme"; el autor y la fecha de creacion (2026-12-20) no permiten confirmar la estabilidad ni el mantenimiento del artefacto.
- Uso en produccion: desaconsejado por la falta de licencia, evaluaciones, soporte y garantias de reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flaviojoshua/deleteme-2-Qwen2.5-0.5B-Instruct-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
