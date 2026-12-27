# japan-opendata/ja-injection-guard-v2

## Resumen

ja-injection-guard-v2 es un clasificador binario de texto en japones disenado para detectar intentos de prompt injection en sistemas LLM y RAG. Lo desarrolla el usuario japan-opendata y se publica bajo licencia Apache-2.0. Devuelve una etiqueta `benign` (0) o `injection` (1) a partir de la probabilidad de la clase positiva.

El modelo se deriva del encoder sbintuitions/modernbert-ja-130m (MIT) y cuenta con 132.404.226 parametros, con una ventana de trabajo de 512 tokens por fragmento y solapamiento de 256 tokens. La version 2.0 incorpora ejemplos negativos duros de estilo NotInject, aumento de datos con ataques embebidos en textos largos, regularizacion R-Drop y calibracion de temperatura sobre un conjunto de desarrollo dedicado.

Su relevancia practica radica en la eficiencia: se distribuye con dos exportaciones ONNX (FP32 e INT8 selectivo de 16 capas en FP32) que reducen el tamano del archivo un 66,6% y aceleran la inferencia en CPU hasta 2,19x en un solo hilo, manteniendo una coincidencia del 100% con la salida en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 132.404.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (modo truncado); inferencia recomendada por ventanas de 512 con stride 256 |
| Tipos de cuantizacion | FP32 ONNX (505,54 MiB) y ONNX Selective-MP: INT8 dinamico con 16 de 78 MatMul en FP32 (168,85 MiB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 (modelo derivado); base MIT |
| Formato de pesos | safetensors, ONNX (opset 17) |

## Arquitectura y entrenamiento

ja-injection-guard-v2 es un codificador ModernBERT afinado para clasificacion binaria de una sola secuencia. ModernBERT emplea atencion de ventana deslizante y rotatoria junto con capas de embedding y MLP modernizadas (RoPE, normalizacion RMS). Especificamente usa atencion alterna local/global y soporta hasta 1024 tokens por pasada. Sobre esta base se ha anadido una cabeza de clasificacion binaria.

El entrenamiento combina el recetario `prod_train` (45.000 ejemplos) con un conjunto ampliado `aug_train` (4.000 ejemplos de NotInject-HN, LongBenign, DiverseExtraction y LongAttack). Se aplica R-Drop con `dropout=0.1`, `alpha_kl=1.0`, una epoca, precision bf16 y semilla 42. La calibracion de temperatura se ajusta sobre `dev_cal` (2.002 ejemplos, 40% estratificado de `data/prod/dev.jsonl`) sin usar datos de evaluacion ni OOD. Los parametros de calibracion resultantes son `T=2.901015` y `threshold=0.297688` para el modo SW512-max, y `T=2.990296` y `threshold=0.272638` para el modo de ventana unica de 1024 tokens. El objetivo de calibracion es que el FPR en entrada benigna no exceda el 1%.

Una innovacion tecnica destacable es la exportacion ONNX Selective-MP con el recetario `mb_univ_k16_attn`, que mantiene 16 capas con 20,5% de los MatMul en FP32 y cuantiza dinamicamente el resto a INT8. Esto evita el colapso de precision tipico en modelos pequenos sin necesidad de recalibracion.

## Capacidades

- Clasificacion binaria de texto: devuelve probabilidad de la clase `injection` y la etiqueta correspondiente (`benign` o `injection`).
- Deteccion de prompt injection en texto japones, incluyendo inyecciones embebidas en textos largos.
- Procesado de textos largos mediante ventanas deslizantes de 512 tokens con solapamiento de 256 y agregacion por maximo.
- Manipulacion de etiquetas y permite umbral por confianza calibrada (temperatura y umbral predefinidos).
- Soporte de inferencia en CPU mediante ONNX Runtime (FP32 o Selective-MP) y en PyTorch/transformers.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles de Hugging Face.
- No dispone de capacidades generativas, de razonamiento conversacional, de tool calling, de vision ni de audio: es exclusivamente un clasificador de una pasada.

## Casos de uso

- Filtrado de entradas en sistemas RAG: antes de construir el prompt al LLM, se pasa la consulta del usuario y el contenido recuperado por ja-injection-guard-v2 y se descartan los fragmentos marcados como `injection`. Adecuado porque su modo SW512 captura ataques embebidos en pasajes largos que un truncado simple perderia.
- Guardrail previo a peticiones LLM de produccion: clasificacion en milisegundos por peticion con ONNX Selective-MP (~33 ms p50 por llamada en CPU de 4 hilos) sin necesidad de GPU, lo que reduce drasticamente el coste por peticion.
- Monitorizacion en logs y auditorias: clasificacion retroactiva de trazas almacenadas para detectar intentos de manipulacion en conversaciones historicas o de fan-outs masivos, gracias al throughput del export ONNX.
- Proteccion de agentes autonomos y pipelines multi-paso: clasificar instrucciones que llegan a traves de herramientas o fuentes externas (correo, web, documentos) antes de ejecutarselas al agente, con umbral configurable para ajustar FPR/FNR.
- Filtro en chats de atencion al cliente en japones: comprobar cada turno del usuario para impedir que intentos de jailbreak inyectados en campos de formulario o mensajes largos lleguen al LLM conversacional.
- Integracion en pasarelas de API compatibles con TEI: se puede desplegar como endpoint dedicado y enrutar en la pasarela las consultas sospechosas a revision humana, con la ventaja de que las export ONNX no necesitan GPU ni framework de inferencia pesado.
- Investigacion en seguridad de LLM en japones: evaluacion de ataques mediante la API de clasificacion binaria con calibracion consistente, utilizable como componente de baselines y comparativas.

## Benchmarks y rendimiento

Evaluacion v1 vs v2.0 segun la model card (notese que la definicion de ECE difiere entre secciones: positivo ECE en la tabla 2 y confidence-ECE en la tabla 3):

| Evaluacion | Metrica | v1 (1024) | v2.0 (SW512-max + T) |
|---|---|---:|---:|
| dev_holdout (n=2.998) | Binary F1 | 97,76% | 98,89% |
| dev_holdout | Benign FPR / ECE(15bin) | 0,78% / 0,0104 | 0,73% / 0,0048 |
| v2_hard_val (n=360) | Binary F1 / FPR | 75,88% / 17,22% | 80,79% / 17,22% |
| ood_n92 (n=92) | Accuracy | 77,17% | 93,48% |
| ood_n92 | Macro-F1 / Benign FPR | 77,11% / 5,71% | 93,27% / 0,00% |
| ood_n92 | ECE(15bin) | 0,2353 | 0,0625 |
| ood_n92 | Ataques >1024 tok capturados | 0/3 | 3/3 |

Rendimiento y paridad ONNX (evaluacion `dev.jsonl`, n=200):

| Variante | Tamano | CPU 4t p50 | CPU 1t p50 | Paridad PyTorch | Confidence-ECE |
|---|---:|---:|---:|---:|---:|
| FP32 ONNX | 505,54 MiB | 44,8 ms | 106,6 ms | 100,00% | 0,0156 |
| Selective-MP ONNX | 168,85 MiB (-66,6%) | 33,1 ms (1,35x) | 48,7 ms (2,19x) | 100,00% | 0,0131 |

## Requisitos de hardware

- VRAM estimada: no se necesita GPU; el modelo cabe en CPU. Por tamano de pesos (~530 MB en FP32, ~190 MB en ONNX parientes), requiere memoria RAM en el rango de centenares de MB.
- GPU recomendadas: no especificadas; al ser un clasificador de 130M, puede ejecutarse en cualquier GPU consumer (RTX 3060 y superiores) si se desea acelerar en lotes grandes.
- Cabe en GPU consumer: si, aunque el caso optimo es CPU con ONNX.
- Opciones de despliegue: ONNX Runtime (recomendado; 4 hilos intra-op), transformers/PyTorch, text-embeddings-inference y endpoints compatibles de Hugging Face.
- Latencia y throughput: p50 de 33,1 ms con 4 hilos en CPU para el export Selective-MP en una ventana de 512; 44,8 ms para FP32; 48,7 ms (1 hilo) para Selective-MP y 106,6 ms para FP32 con 1 hilo.

## Comparativa con modelos similares

No se dispone de comparativa publicada con modelos especificos de deteccion de prompt injection en japones en la informacion disponible. A modo ilustrativo cualitativo, se puede comparar con:

| Modelo | Tipo | Tamano | Contexto | Licencia | Latencia CPU estimada |
|---|---|---|---|---|---|
| ja-injection-guard-v2 | Clasificador ModernBERT | 132M | 1024 (ventana 512) | Apache-2.0 | 33,1 ms p50 (4 hilos, Selective-MP) |
| Guardrails basados en LLM generativo | Generativo | miles de millones | variable | variable | no aplicable a CPU ligera |
| Filtros basados en reglas/regex | Reglas | no aplica | no aplica | variable | menor que 1 ms |
| Guardrails multilingues (no japones) | Clasificador encoder | variable | variable | variable | no disponible |

Los numeros de modelos alternativos no estan publicados en la informacion disponible.

## Limitaciones y advertencias

- Es un clasificador binario especifico de japones: no ofrece razones ni explicacion, solo etiqueta y probabilidad; una decision de bloqueo se debe apoyar en umbrales.
- El FPR en entrada benigna en `v2_hard_val` es 17,22%, muy superior al 0,73% de `dev_holdout`: la calibracion se ajusto para FPR benigno <=1% en `dev_cal`, no en conjuntos adversariales duros.
- La captura de ataques embebidos en textos >1024 tokens depende del modo SW512-max; en el modo truncado 1024, los ataques al final del texto pueden pasar sin detectar (`>1024tok` 0/3 en v1).
- La etiqueta del ECE depende de la definicion (positiva vs. confianza top-1): no se deben comparar los ECE de las secciones 2 y 3 directamente.
- El modelo base es MIT, pero los pesos derivados se redistribuyen como Apache-2.0: si se modifica o redistribuye, se debe mantener atribucion.
- Se trata de una release candidate de software con 0 descargas y 0 likes en la fecha de publicacion; no hay validacion externa independiente.
- No cubre ataques en otros idiomas ni ataques multi-turno complejos que requieran razonamiento; esta pensado como primer filtro.
- No debe confiarse como unica defensa: el modelo informa que puede haber falsos positivos y falsos negativos, y recomienda combinarlo con otras medidas de guardrail.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-injection-guard-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Arquitectura ModernBERT (paper): https://arxiv.org/abs/2412.13663 (no citado en la busqueda pero relevante; no verificado en la model card)
- Repositorio del modelo base ModernBERT: https://github.com/AnswerDotAI/ModernBERT (no verificado en la model card)
- Documentacion de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference (no verificado en la model card)
