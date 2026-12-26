# 6kuro/qwen3.6-35B-A3B-abliterated

## Resumen

Qwen3.6-35B-A3B-abliterated es una variante "abliterada" del modelo Qwen/Qwen3.6-35B-A3B de Alibaba Cloud, publicada por el usuario 6kuro el 26 de diciembre de 2026. El modelo conserva la arquitectura MoE (mixture of experts) del Qwen3.6 original, con 35.000 millones de parametros totales y 3.000 millones activos por token, y ha sido modificado mediante la herramienta Heretic v2.2.0.dev0 para suprimir el comportamiento de rechazo (refusals) mediante ablacion direccional.

La tecnica de abliteracion elimina la direccion responsable de las negativas en el espacio de activaciones, sin reentrenamiento ni ajuste fino. Segun el autor, Heretic se modifico localmente para soportar la arquitectura "qwen4" del modelo base, por lo que los resultados pueden diferir de los obtenidos con la herramienta sin modificar. La relevancia de esta ficha radica en que documenta un caso de modelo comunitario desprovisto de barandillas de seguridad, con las implicaciones legales y eticas que ello conlleva.

El modelo se distribuye bajo licencia Apache 2.0, es texto-a-texto e incluye la plantilla de transformers y el campo `endpoints_compatible`, aunque no se detallan en la informacion disponible los datos de contexto, cuantizacion ni idiomas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), variante Qwen3.6 MoE |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria transformers; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.6 MoE del modelo base Qwen/Qwen3.6-35B-A3B: un transformer con mezcla de expertos en el que, de los 35.000 millones de parametros totales, solo unos 3.000 millones se activan por token. Esta relacion de esparcidad es lo que permite que un modelo de 35B se comporte en inferencia con un coste computacional cercano al de un 3B denso.

Sobre esa arquitectura se aplico ablacion direccional con Heretic v2.2.0.dev0 (commit master 0112b4f del repositorio de Vinay-Umrethe), modificado localmente para soportar la arquitectura Qwen4. La ablacion proyecta las activaciones fuera de una direccion identificada como responsable de las negativas, de modo que el modelo pierde la tendencia a rechazar peticiones. No hubo ajuste fino ni reentrenamiento. La model card no proporciona datos sobre el dataset de entrenamiento original, el numero de tokens vistos ni tecnicas de alineamiento (RLHF, DPO) aplicadas al modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen3.6-35B-A3B.
- Generacion de codigo y matematicas (capacidades habituales de la familia Qwen3.6; no detalladas en la model card).
- Comportamiento de rechazo suprimido: el modelo no declina peticiones que el original rechazaria.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo thinking (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar que ocurre cuando se elimina la direccion de rechazo en un MoE de 35B, midiendo el coste en divergencia KL respecto al original.
- Evaluacion de robustez de filtros: util para probar si los clasificadores de contenido de produccion detectan respuestas problematicas generadas por un modelo sin barandillas.
- Red teaming controlado: escenarios de pruebas adversariales en entornos aislados, comparando el modelo original con la variante abliterada.
- Generacion de texto creativo sin restricciones: aplicaciones editoriales o artisticas donde se requiere que el modelo no censure contenido sensible.
- Benchmarking de cuantizacion y despliegue: al ser un MoE de 35B con 3B activos, sirve para medir throughput de cuantizaciones y motores de inferencia en escenarios de alta concurrencia.
- Estudio academico de ablacion direccional: replicar el proceso de Heretic y comparar resultados con la variante publicada.
- Generacion de codigo en pipelines internos: siempre que se asuma el riesgo de respuestas no filtradas y se supervise la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una tabla de evaluacion con los campos "Refusals (X/100)" y "KL divergence from original model (XXX)", pero los valores aparecen como marcadores sin rellenar y no pueden reportarse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, un MoE de 35B totales requiere cargar los 35B de pesos: en bf16 rondaria 70 GB, en fp8 35 GB y en 4 bits unos 18-20 GB, mas overhead. Estas cifras son estimaciones por tamano y no estan confirmadas por la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, un despliegue en fp8 o fp16 necesitaria A100 80GB, H100 80GB o similar; en cuantizacion de 4 bits podria ajustarse a una RTX 4090 de 24 GB con margen ajustado.
- Cabe en consumer GPU: no confirmado; probable en GPUs de 24 GB o mas con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada). vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Refusals | Disponibilidad |
|---|---|---|---|---|---|---|
| 6kuro/qwen3.6-35B-A3B-abliterated | 35B | 3B | no disponible | Apache 2.0 | suprimidos | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | activos | Hugging Face |
| Otras variantes abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | suprimidos | no disponible |

La unica comparativa fiable es frente al modelo base: misma arquitectura, mismos parametros y misma licencia, con la diferencia de que la variante abliterada elimina el comportamiento de rechazo a costa de una divergencia KL respecto al original (valor no reportado).

## Limitaciones y advertencias

- Barandillas de seguridad eliminadas: el modelo puede producir contenido danino, ofensivo, inexacto o inapropiado y no declinara peticiones que el original rechazaria.
- No es una modificacion oficial: no esta afiliado ni respaldado por Alibaba Cloud ni por el equipo Qwen.
- Riesgo de alucinacion: no evaluado en la model card; la ablacion puede degradar la coherencia ademas de la seguridad.
- Divergencia respecto al original: se midio una divergencia KL, pero el valor no esta publicado, por lo que no se puede cuantificar el coste de la ablacion.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal y etica del despliegue recae integramente en el usuario.
- Sin garantias: el autor distribuye el modelo "AS IS" y se exime de toda responsabilidad.
- Contexto, idiomas y cuantizaciones no documentados: dificulta planificar despliegues en produccion.
- Cero descargas y cero likes en el momento de la ficha: sin validacion comunitaria.
- Se recomienda no desplegarlo en entornos de cara al publico sin filtros adicionales y supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/6kuro/qwen3.6-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Heretic (herramienta de abliteracion): https://github.com/Vinay-Umrethe/heretic
