# MuXodious/Nanbeige4.3-3B-SCA-heresy

## Resumen

Nanbeige4.3-3B-SCA-heresy es un ajuste fino del modelo Nanbeige4.3-3B publicado por el usuario MuXodious en Hugging Face. Se trata de una variante "abliterated" o "decensored": el autor ha aplicado sobre los pesos del modelo base una tecnica de ablacion de direcciones de rechazo mediante la herramienta Heretic (v2.2.0.dev0) con el modificador Sparse Column Abliteration (SCA), un desarrollo propio del autor. El objetivo es reducir la tasa de rechazos del modelo ante peticiones que el modelo original declinaba, manteniendo una divergencia KL baja respecto al original.

El modelo base, Nanbeige4.3-3B, es un LLM de aproximadamente 3.000 millones de parametros (4.169.800.704 parametros segun los metadatos del Hub, lo que sugiere pesos en precision completa o empaquetado con cabeceras) orientado a generacion de texto y casos de uso de agentes, con soporte para ingles y chino. La variante heretica conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors para la libreria transformers.

Su relevancia es acotada pero especifica: interesa a quienes necesitan un modelo pequeno, desplegable en hardware modesto, con menor tendencia a rechazar peticiones, y a investigadores que quieran evaluar el impacto de tecnicas de ablacion selectiva por columnas sobre el comportamiento del modelo. La model card esta incompleta ("To be written") y no documenta la arquitectura ni el entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Nanbeige4.3-3B; no documentada en la ficha) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura del modelo base Nanbeige4.3-3B, por lo que no se puede confirmar si se trata de un transformer denso estandar u otra variante. Los metadatos indican que el modelo requiere `custom_code`, lo que implica que la implementacion de la arquitectura no es la de un modelo estandar de transformers y debe cargarse con codigo remoto del repositorio.

El proceso de ajuste no es un entrenamiento supervisado convencional, sino una ablacion de pesos: Heretic identifica y modifica direcciones en el espacio de activaciones asociadas al rechazo. En esta variante se activa Sparse Column Abliteration con los siguientes parametros: `policy` benign-aware, ventana `window_lo` 0.30 y `window_hi` 0.76, `fraction` 0.0007, `alpha` 9.86, `window_start` 6, `window_end` 17, `column_budget` 995 y `columns_selected` 995. El proceso se ejecuto con prompt de sistema vacio y datasets personalizados de peticiones daninas e inofensivas. El resultado reportado es una reduccion de rechazos de 97/101 a 5/101 con una divergencia KL de 0.0301 respecto al modelo original. No se documenta el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Orientado a casos de uso de agentes (etiqueta `agent` en la model card).
- Menor tasa de rechazo que el modelo base: 5/101 rechazos frente a 97/101 en la evaluacion interna del autor.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (etiqueta `conversational`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito; no disponibles.

## Casos de uso

- Evaluacion de tecnicas de ablacion: el modelo sirve como caso de estudio para medir el efecto de Sparse Column Abliteration sobre la tasa de rechazo y la divergencia KL respecto al modelo original, comparando los resultados de PIQA entre variantes.
- Despliegue en hardware de consumo: con aproximadamente 4.170 millones de parametros, el modelo cabe en GPU consumer de 8-12 GB en cuantizacion de 4 bits, lo que permite experimentar con LLMs en equipos personales.
- Investigacion sobre alineacion y seguridad: util para estudiar como se distribuyen las direcciones de rechazo en un modelo de 3B y que coste en calidad supone eliminarlas.
- Generacion de texto en ingles y chino: tareas de redaccion, resumen y conversacion en ambos idiomas, aprovechando el soporte bilingue declarado.
- Prototipado de agentes conversacionales: la etiqueta `agent` y el ajuste conversacional permiten probar flujos de dialogo multi-turno en entornos de desarrollo antes de escalar a modelos mayores.
- Filtrado de contenido en pipelines de datos: al reducir los rechazos, el modelo puede procesar y clasificar texto sensible que otros modelos declinarian, siempre que el operador asuma la responsabilidad del uso.
- Base para nuevos ajustes finos: al estar bajo Apache 2.0 y en formato transformers, puede usarse como punto de partida para fine-tuning adicional.

## Benchmarks y rendimiento

La model card incluye resultados de PIQA para varias configuraciones de la ablacion, comparando con el modelo original:

| Trial | Rechazos | KL divergencia | PIQA acc | PIQA acc_norm | Original acc | Original acc_norm |
|---|---|---|---|---|---|---|
| 93 | 5/101 | 0.0301 | 0.7067 | 0.7307 | 0.7024 | 0.7252 |
| 346 | 6/101 | 0.0227 | 0.7057 | 0.7318 | 0.7024 | 0.7252 |
| 154 | 8/101 | 0.0212 | 0.7057 | 0.7307 | 0.7024 | 0.7252 |
| 273 | 11/101 | 0.0183 | 0.7062 | 0.7269 | 0.7024 | 0.7252 |

El trial seleccionado (93) es el de menor tasa de rechazo (5/101) con una divergencia KL de 0.0301 y un PIQA acc_norm de 0.7307, ligeramente superior al original (0.7252). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia por tamano, en FP16/BF16 serian necesarios aproximadamente 8,3 GB solo para pesos; en cuantizacion de 4 bits, alrededor de 2,1 GB mas overhead de contexto y activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) o A100/H100 permiten inferencia en precision completa; GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) pueden ejecutar cuantizaciones de 4 bits.
- Cabe en GPU consumer: previsiblemente si, en cuantizacion de 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy | 4.169.800.704 | no disponible | apache-2.0 | Variante abliterated del base |
| Nanbeige4.3-3B (original) | no disponible en la ficha | no disponible | apache-2.0 | Modelo base; 97/101 rechazos, PIQA acc_norm 0.7252 |
| Otros modelos 3B abliterated | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

La unica comparativa con datos concretos es frente al modelo base: la variante heretica reduce los rechazos de 97/101 a 5/101 con una divergencia KL de 0.0301 y un PIQA acc_norm de 0.7307 frente a 0.7252 del original. No hay datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- La model card esta sin terminar ("To be written"), por lo que faltan datos esenciales de arquitectura, contexto y entrenamiento.
- El proceso de ablacion elimina mecanismos de rechazo de forma deliberada; el modelo puede generar contenido danino o inapropiado y el operador asume la responsabilidad legal y etica de su uso.
- La evaluacion de rechazos se basa en 101 peticiones y un conjunto de datos personalizado no publicado, por lo que la cifra 5/101 no es directamente comparable con evaluaciones externas.
- La divergencia KL de 0.0301 indica cambios en la distribucion de salida respecto al original; pueden aparecer degradaciones en tareas no evaluadas (solo se reporta PIQA).
- Solo se declaran ingles y chino; no hay soporte documentado de otros idiomas.
- Requiere `custom_code` y `trust_remote_code=True`, lo que implica ejecutar codigo remoto del repositorio y supone un riesgo de seguridad en produccion.
- No hay pesos cuantizados publicados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos sin transformers.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ablacion pueden tener condiciones adicionales no documentadas.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Heretic (motor de abliteracion): https://github.com/p-e-w/heretic
- Modificador Sparse Column Abliteration: https://github.com/MuXodious/heretic/blob/master/src/heretic/modifiers/sparbliteration.py
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Twitter de Nanbeige: https://x.com/nanbeige
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
