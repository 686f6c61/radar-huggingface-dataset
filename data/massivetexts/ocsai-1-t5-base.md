# massivetexts/ocsai-1-t5-base

## Resumen

Ocsai 1 familiar-prompt T5-base es un modelo de puntuacion automatica de creatividad derivado de google-t5/t5-base y publicado por massivetexts. Su tarea concreta es estimar, en una escala de 1 a 5, la originalidad de respuestas en ingles a la tarea de usos alternativos (alternate uses), un test clasico de pensamiento divergente. El modelo recibe una pregunta completa y una respuesta, y devuelve una puntuacion numerica que aproxima el juicio humano medio.

El checkpoint original es de agosto de 2022 y se ha reempaquetado para su uso en navegador con Transformers.js mediante exportaciones ONNX (opset 17), con encoder separado y decoder fusionado en cache. Se ofrecen dos variantes: fp32 y una cuantizada con INT8 dinamico por tensor sobre operaciones MatMul y Gather. El modelo esta pensado exclusivamente para el prompt familiar de la tarea de usos alternativos en ingles; su rendimiento en otras tareas, idiomas o poblaciones requiere evaluacion independiente.

Es relevante ahora porque permite ejecutar una evaluacion psicometrica de creatividad completamente en cliente, sin servidor, dentro de una aplicacion web, con el modelo base T5-base y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base) |
| Parametros totales | Aproximadamente 220 millones (heredados de T5-base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el scorer interactivo) |
| Tipos de cuantizacion | FP32 y INT8 dinamico por tensor (MatMul y Gather) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), exportado para Transformers.js |

## Arquitectura y entrenamiento

El modelo parte de google-t5/t5-base, un transformer encoder-decoder con tokenizador SentencePiece de Google. Sobre esa base se realizo un ajuste fino supervisado para predecir puntuaciones de originalidad en la tarea de usos alternativos a partir de pares pregunta-respuesta. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion practica esta en el pipeline de inferencia: el export ONNX usa un encoder separado y un decoder fusionado en cache, con truncado a 512 tokens y decodificacion voraz (un beam, hasta 12 tokens nuevos). El scorer interactivo limpia cada campo, elimina la puntuacion definida en el runner, anade un marcador EOS a cada campo y formatea la entrada como "autscore question: ... response: ...". Solo se aceptan salidas numericas completas y finitas. En la comparacion local retenida, FP32 reprodujo las 32 predicciones archivadas de Python; INT8 reprodujo 20 de 32 con diferencia absoluta media de 0,15 y maxima de 1,2.

## Capacidades

- Puntuacion automatica de originalidad en escala 1-5 para respuestas a la tarea de usos alternativos en ingles.
- Procesamiento de pares pregunta-respuesta completos, no solo de la respuesta aislada.
- Ejecucion en navegador mediante Transformers.js 3.8.1 con AutoTokenizer y AutoModelForSeq2SeqLM.
- Seleccion entre variante fp32 (fidelidad maxima) y q8 (menor tamano, ligera perdida de precision).
- Salida numerica acotada y validada (se descartan salidas no numericas o no finitas).
- No dispone de tool calling, function calling, modo agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion de creatividad en investigacion psicometrica: el modelo sustituye o complementa el juicio humano en estudios de pensamiento divergente, aplicando la misma escala 1-5 validada en el articulo de Organisciak et al. (2023) sobre respuestas de usos alternativos.
- Aplicaciones web educativas sin backend: al ejecutarse via Transformers.js en el navegador, permite puntuar ejercicios de creatividad en tiempo real sin enviar datos de estudiantes a un servidor.
- Screening masivo de respuestas en encuestas: con 512 tokens de contexto y decodificacion de hasta 12 tokens, el coste por evaluacion es minimo y permite procesar lotes grandes de respuestas abiertas.
- Investigacion longitudinal de cohortes: la variante fp32 reproduce fielmente las predicciones del pipeline Python original (32/32 en la comparacion archivada), lo que facilita la comparabilidad con estudios previos.
- Prototipado de herramientas de feedback creativo: integrado en un editor o formulario, el modelo puede dar una estimacion inmediata de originalidad al participante mientras escribe.
- Evaluacion comparativa de modelos de lenguaje en tareas de creatividad: sirve como scorer de referencia para medir la originalidad de respuestas generadas por otros LLM en benchmarks de pensamiento divergente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la fidelidad de la exportacion ONNX frente al pipeline Python original: FP32 reprodujo 32 de 32 predicciones archivadas; INT8 reprodujo 20 de 32 con diferencia absoluta media de 0,15 y maxima de 1,2.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,4 GB en total; la variante fp32 de T5-base ronda los 0,9 GB y la q8 aproximadamente 0,3 GB.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer reciente (RTX 3060 o superior) ejecuta la inferencia con holgura.
- Cabe en GPU consumer: si, incluso en GPUs integradas y en CPU, dado el tamano de T5-base.
- Opciones de despliegue: Transformers.js 3.8.1 en navegador (via ONNX), y en Python mediante transformers con los pesos T5-base ajustados.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion voraz con un solo beam y hasta 12 tokens nuevos sugiere latencias bajas por par evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ocsai 1 familiar-prompt T5-base | ~220 M (T5-base) | 512 tokens | Puntuacion de creatividad (usos alternativos) | Apache 2.0 | Hugging Face, ONNX para Transformers.js |
| google-t5/t5-base | ~220 M | 512 tokens | Generacion texto-a-texto general | Apache 2.0 | Hugging Face |
| Otros scorers de creatividad basados en LLM | No disponible | No disponible | Puntuacion de creatividad | No disponible | No disponible |

No se dispone de datos de otros modelos especializados en puntuacion de creatividad en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado solo en ingles y sobre el prompt familiar, puede no generalizar a otras poblaciones o culturas.
- Riesgo de alucinacion: el modelo genera una puntuacion numerica; el scorer descarta salidas no numericas o no finitas, pero no hay garantia de calibracion fuera de la tarea de usos alternativos.
- Limitaciones de contexto o idioma: solo ingles; truncado a 512 tokens; disenado exclusivamente para el prompt familiar de usos alternativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los pesos base derivan de Google T5-base, tambien Apache 2.0.
- Caveats para produccion: la variante INT8 pierde fidelidad frente a FP32 (20/32 reproducciones, diferencia maxima 1,2), por lo que en contextos de investigacion conviene usar fp32; el scorer interactivo procesa un par cada vez sin padding por lotes, lo que puede diferir de las predicciones por lotes del pipeline original.

## Enlaces

- Hugging Face: https://huggingface.co/massivetexts/ocsai-1-t5-base
- Modelo base: https://huggingface.co/google-t5/t5-base
- Articulo: https://doi.org/10.1016/j.tsc.2023.101356
- Materiales del estudio: https://github.com/massivetexts/llm_aut_study
