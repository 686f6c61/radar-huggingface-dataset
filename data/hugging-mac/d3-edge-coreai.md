# hugging-mac/d3-edge-CoreAI

## Resumen

d3-edge-CoreAI es una conversión local al formato Core AI de Apple (`.aimodel`) del modelo vllm-sr/d3-edge, publicada por el usuario hugging-mac. No se trata de un modelo generativo: es un modelo de decisión de texto que devuelve probabilidades sobre opciones suministradas (choice, sí/no o niveles ordenados) sin producir texto libre. Su propósito es servir como clasificador zero-shot y motor de decisión para políticas conversacionales, por ejemplo decidir si el usuario pide interrumpir al asistente, descartar ruido o encolar una petición.

La conversión mantiene el backbone de texto en BF16 y una cabeza de lectura de 255 vías en FP32, sin cuantización ni reentrenamiento. El contexto está limitado a 512 tokens en total (estado, instrucciones, descripciones de candidatos y plantilla de chat), con rechazo explícito de entradas más largas en lugar de truncado. El modelo es text-only: el codificador visual original se ha omitido y las imágenes o vídeo se rechazan de forma explícita.

Es relevante ahora porque demuestra un flujo de despliegue de modelos de decisión en Apple Silicon mediante Core AI, con inferencia nativa en Swift y Python, y porque publica de forma transparente sus fallos de evaluación. El autor advierte que la precisión en rutado autónomo de producción no es suficiente, por lo que debe tratarse como un componente experimental dentro de un sistema con supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención completa no causal y capas DeltaNet causales; cabeza de lectura de 255 vías |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en total (estado, instrucciones, candidatos y plantilla de chat); rechazo explícito si se supera |
| Tipos de cuantizacion | sin cuantización en la conversión (BF16 en el backbone, FP32 en la cabeza de lectura) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | paquete Core AI `.aimodel` para Apple Silicon; no requiere los pesos PyTorch originales |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-edge emplea una arquitectura híbrida en la que las capas de atención completa permanecen no causales y las capas DeltaNet permanecen causales. Sobre ese backbone de texto en BF16 se sitúa una cabeza de lectura de 255 vías en FP32 que produce probabilidades sobre códigos candidatos, probabilidades de sí/no o puntuaciones de niveles ordenados. La conversión a Core AI no introduce cuantización ni entrenamiento adicional: es una traducción de formato con fidelidad numérica verificada frente al runtime original en CPU.

El entrenamiento original del modelo base no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La conversión sí documenta su contrato de ejecución: una pregunta independiente por pasada forward, hasta 16 preguntas por llamada a `system_one` procesadas secuencialmente, hasta 255 códigos candidatos (normalmente limitados antes por la capacidad del prompt), batch size 1 y sin estado recurrente ni KV persistente entre decisiones. El adapter gestiona padding, máscara de atención y pooling sobre el último token válido. La tokenización, el formateo de preguntas y el ensamblado de respuestas se ejecutan en el host, mientras que la inferencia neuronal corre en Core AI.

## Capacidades

- Clasificación zero-shot sobre candidatos suministrados: devuelve probabilidades relativas a las opciones, no texto generado.
- Preguntas de elección (choice), preguntas de sí/no y puntuaciones de niveles ordenados.
- Hasta 16 preguntas por llamada, procesadas secuencialmente, y hasta 255 códigos candidatos.
- Decisión sobre políticas conversacionales full-duplex: interrupción, descarte de ruido, encolado de peticiones, corrección, negación, acuse de recibo y respuestas cortas.
- Soporte bilingüe chino e inglés.
- Inferencia nativa en Apple Silicon mediante Core AI, con API asíncrona en Python (`D3CoreAI`) y carga nativa en Swift.
- Rechazo explícito de entradas no válidas: texto sobresaliente, medios (imagen y vídeo), opciones vacías, tipo de pregunta inválido, niveles de puntuación inválidos y admisión ocupada.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Enrutado de intenciones en asistentes de voz: el modelo recibe el estado de la conversación y las instrucciones de la política, y devuelve la probabilidad de cada acción (interrumpir, descartar, encolar), lo que permite decidir el siguiente paso sin generar texto.
- Detección de peticiones de interrupción: ante transcripciones como "para de hablar ahora", el modelo puntúa la opción de interrupción frente a alternativas, útil en sistemas de diálogo full-duplex donde la latencia de un LLM generativo sería excesiva.
- Clasificación de ruido y ecos: con metadatos de procedencia de ruido proporcionados por el sistema, el modelo puede puntuar si una entrada debe descartarse o procesarse, siempre que el pipeline aporte esa información.
- Encolado diferido de peticiones: cuando el usuario plantea una pregunta mientras el asistente habla, el modelo estima si conviene encolarla para después, integrado en la cola de turnos de la aplicación.
- Corrección y negación en diálogo: el modelo distingue respuestas cortas como "不要" en contextos de confirmación (por ejemplo, borrar un borrador), lo que permite resolver ambigüedades de confirmación en flujos de formularios o acciones destructivas.
- Clasificación zero-shot genérica de texto corto: cualquier tarea de etiquetado con candidatos definidos por prompt (categorías de tickets, niveles de urgencia, intención de compra) que quepa en 512 tokens y no requiera más de 255 clases.
- Componente de decisión en sistemas con supervisión humana: al no estar calibrado como confianza de rutado, encaja como señal auxiliar en pipelines donde un umbral o un revisor humano toma la decisión final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la conversión y de evaluación full-duplex:

| Suite | Misma opción seleccionada | Diferencia absoluta máxima de probabilidad |
|---|---:|---:|
| 27 casos de texto general + 48 casos full-duplex de política larga | 75/75 | 0,0188751 |
| Prompt corto en chino, mismos 48 casos de negocio | 48/48 | 0,0230880 |
| Prompt corto en inglés, mismos 48 casos de negocio | 47/48 | 0,0135900 |

| Prompt | Core AI correctos | Modelo original correctos | Falsa interrupción | Falso descarte | Interrupción perdida |
|---|---:|---:|---:|---:|---:|
| Política larga en chino + estado JSON | 24/48 | 24/48 | 0 | 16 | 9 |
| Prompt corto en chino (datos parciales en la información disponible) | no disponible | no disponible | no disponible | no disponible | no disponible |

Las 171 comparaciones son comparaciones de casos de prompt, no escenarios de negocio independientes. En el prompt en inglés, un caso casi empatado ("不要" respondiendo a "是否删除草稿？") cambió de encolar a descartar: probabilidades originales aproximadas `[0,0685, 0,4646, 0,4669]` frente a `[0,0717, 0,4680, 0,4603]` en orden interrumpir/descartar/encolar. La carga e inferencia nativa en Swift pasó, con una diferencia máxima de probabilidad de `5,96e-8` frente a Python Core AI en el fixture suministrado. Una entrada nativa de exactamente 512 tokens produce salida finita; 513 tokens se rechazan antes de la inferencia. Entradas repetidas produjeron probabilidades idénticas en cinco repeticiones de referencia.

## Requisitos de hardware

- Entorno probado: Apple M5 con 16 GiB de memoria unificada, macOS 27.2 y Python 3.13.13.
- No requiere GPU dedicada: la inferencia corre en Apple Silicon mediante Core AI, con carga nativa en Swift y API Python.
- El tamaño del repositorio es de 2,5 GB, correspondiente al paquete `.aimodel` y artefactos asociados.
- Batch size 1 y una única inferencia nativa simultánea por instancia; las llamadas solapadas se rechazan en lugar de encolarse.
- Despliegue mediante el paquete Core AI: `hf download`, entorno virtual con `requirements-lock.txt` y `smoke_package.py`; no se necesita PyTorch ni los pesos originales para ejecutar el bundle.
- El conversor advierte que PyTorch 2.14 es más reciente que su rango validado (<=2.13); las pruebas se ejecutaron con las versiones registradas.
- Latencia y throughput no disponibles en la información proporcionada.
- No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI; el formato `.aimodel` es específico de Core AI en Apple Silicon.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a los artefactos del propio ecosistema:

| Modelo | Formato | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| d3-edge-CoreAI | Core AI `.aimodel` | 512 tokens | zh, en | Apache 2.0 | Conversión text-only experimental, sin visión ni audio |
| vllm-sr/d3-edge (original) | Pesos PyTorch (BF16 backbone, FP32 readout) | 512 tokens | zh, en | no disponible en la información | Incluye codificador visual; runtime de referencia en CPU |
| Modelos generativos comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas equivalentes de decisión en la información disponible |

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que la precisión full-duplex no es suficiente para rutado autónomo en producción.
- Las probabilidades son relativas a los candidatos suministrados y no están calibradas como confianza de rutado; la probabilidad mayor no garantiza seguridad ni corrección.
- En la evaluación con política larga en chino se produjeron 16 falsos descartes y 9 interrupciones perdidas sobre 48 casos, con solo 24 aciertos.
- Contexto muy limitado: 512 tokens en total, con rechazo explícito de entradas más largas; no hay truncado.
- Solo texto: imágenes y vídeo se rechazan; el codificador visual original se ha omitido.
- Solo chino e inglés; no hay soporte documentado de otros idiomas.
- Sin estado persistente entre decisiones y sin ejecución de acciones de audio: el adapter no ejecuta interrupciones ni gestiona la cola de turnos de la aplicación.
- La cancelación es cooperativa y no garantiza interrupción inmediata del hardware.
- Una instancia admite una sola inferencia nativa a la vez; las llamadas solapadas se rechazan.
- Los casos de evaluación son sintéticos y con transcripciones ASR finales; no se evalúan ASR parcial ni temporización de endpoint.
- La procedencia de ruido y eco es metadato proporcionado, no detección acústica realizada por el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos publicados desaconsejan su uso autónomo sin supervisión.
- Diferencia numérica no nula frente al runtime original: no se reclama equivalencia numérica estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hugging-mac/d3-edge-CoreAI
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Repositorio del paquete: descarga vía `hf download hugging-mac/d3-edge-CoreAI --local-dir d3-edge-CoreAI`
- Artefactos de evaluación incluidos en el repo: `comparison.json`, `prompt_reference.json`, `runtime.json`, `package_smoke_isolated.json`, `swift-smoke.json`, `duplex_cases.py`, `evaluate_duplex.py`, `smoke_package.py`
- Dependencias: `requirements.txt` y `requirements-lock.txt` en el repositorio
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
