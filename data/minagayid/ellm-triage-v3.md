# minagayid/ELLM-triage-v3

## Resumen

ELLM-triage-v3 es un adaptador LoRA publicado por el usuario minagayid sobre el modelo base HuggingFaceTB/SmolLM2-135M-Instruct. Su propósito es clasificar un resumen estructurado de evidencia en una de cuatro etiquetas operativas: `RELEASE`, `WAIT`, `ABSTAIN` o `HUMAN_REVIEW`. No es un modelo de propósito general, sino un clasificador especializado entrenado sobre un conjunto sintético generado de forma procedural, con 20 características estructuradas y una regla determinista como etiqueta.

El adaptador es una nueva versión (v3) de un adaptador anterior publicado en `minagayid/ELLM`, cuyo checkpoint v0.2.0 colapsaba a una sola etiqueta (el 92,2 % de los casos no-RELEASE se etiquetaban como `RELEASE`). Esta versión corrige ese colapso elevando la exactitud del 30,9 % al 63,3 % en el mismo split de test congelado de 256 filas, y reduce los falsos `RELEASE` al 20,8 %. El autor lo etiqueta explícitamente como prototipo de investigación no apto para despliegue.

La relevancia de esta ficha es limitada: se trata de un experimento de clasificación cerrada sobre un modelo de 135 millones de parámetros, con métricas modestas y sin validación fuera del dominio sintético. Es útil como referencia metodológica sobre cómo ajustar LoRA en modelos pequeños para tareas de enrutamiento determinista, pero no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-135M-Instruct) con adaptador LoRA acoplado |
| Parametros totales | 135 millones (modelo base); parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el autor indica que el modelo base es inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se carga por separado |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros de la familia SmolLM2 de Hugging Face. Sobre él se aplica un adaptador LoRA con rango 16 y alpha 32, dirigido a los módulos `q`, `k`, `v`, `o`, `gate`, `up` y `down` (en la versión anterior el rango era 8, alpha 16 y solo se atacaban `q`, `k`, `v`, `o`). El entrenamiento se realizó durante 8 épocas (aproximadamente 1024 pasos de optimizador) con un scheduler OneCycle y un learning rate máximo de 2e-4, seleccionando el checkpoint por exactitud en el conjunto de desarrollo (época 7 de 8, 70,3 %).

Los datos de entrenamiento son un conjunto sintético generado de forma procedural: 512 ejemplos por etiqueta en train y 64 por etiqueta en test (256 filas en total). La etiqueta es una regla determinista sobre 20 características estructuradas, de modo que la tarea es aprendible en principio. No se usó texto web ni datos de terceros. El prompt se construye con `ellm.triage.build_messages(features)` del repositorio original y la decodificación es greedy con `max_new_tokens` pequeño; solo se acepta una etiqueta exacta y cualquier otra salida debe fallar de forma cerrada. No se reporta barrido de hiperparámetros ni validación cruzada.

## Capacidades

- Clasificación de un resumen estructurado de evidencia en cuatro etiquetas: `RELEASE`, `WAIT`, `ABSTAIN` y `HUMAN_REVIEW`.
- Generación de texto restringida al formato de etiqueta esperado por el parser del repositorio original.
- Decodificación greedy con salida de etiqueta exacta; el autor recomienda descartar cualquier salida que no coincida exactamente con una etiqueta.
- Tarea de mundo cerrado: no verifica hechos, no consulta fuentes externas y no realiza razonamiento multi-paso.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües no disponibles; el autor advierte que el modelo base es inglés y pequeño.

## Casos de uso

- Enrutamiento de evidencia en un pipeline interno de revisión: el adaptador puede etiquetar resúmenes estructurados como `RELEASE`, `WAIT`, `ABSTAIN` o `HUMAN_REVIEW` antes de una compuerta determinista que sigue siendo la única autoridad de liberación. Es adecuado porque el formato de entrada es fijo (20 características) y la salida es una etiqueta cerrada.
- Filtro previo de casos que requieren revisión humana: con una recall de 0,516 en `HUMAN_REVIEW`, puede usarse como primera pasada para priorizar colas, siempre que un revisor humano valide la decisión final.
- Señal auxiliar de abstención: la clase `ABSTAIN` alcanza precisión y recall de 1,000 en el split de test, por lo que puede emplearse para marcar casos claramente fuera de alcance antes de un sistema más costoso.
- Prototipo de investigación sobre ajuste LoRA en modelos de 135M: el repositorio incluye `train_script.py`, que evalúa el modelo base, el adaptador v0.2.0 y el nuevo adaptador en el mismo split, lo que permite reproducir el experimento en una Tesla T4 gratuita de Kaggle.
- Estudio de colapso de etiquetas en clasificación con modelos pequeños: la comparación entre v0.2.0 (92,2 % de falsos `RELEASE`) y v3 (20,8 %) sirve como caso documentado de cómo el rango LoRA, los módulos objetivo y la selección de checkpoint afectan al colapso de clases.
- Generación de datos de evaluación para compuertas deterministas: el conjunto sintético balanceado (512 ejemplos por etiqueta en train, 64 en test) puede reutilizarse para probar reglas de liberación alternativas antes de integrar un modelo.
- Docencia o formación en evaluación de modelos: las métricas por clase (F1 de 1,000 en `ABSTAIN`, 0,681 en `HUMAN_REVIEW`, 0,448 en `RELEASE`, 0,457 en `WAIT`) ilustran la diferencia entre exactitud global y rendimiento por clase en tareas desbalanceadas en coste.

## Benchmarks y rendimiento

Resultados reportados por el autor en el mismo split de test congelado de 256 filas, mismo constructor de prompt, mismo parser de etiquetas y decodificación greedy, medidos en una única ejecución:

| Checkpoint | Exactitud exacta | Macro F1 | Salidas inválidas | Casos no-RELEASE etiquetados como RELEASE |
|---|---:|---:|---:|---:|
| SmolLM2-135M-Instruct sin adaptador | 0,0 % | 0,00 | 256 | — |
| Adaptador `minagayid/ELLM` v0.2.0 | 30,9 % | 0,20 | 0 | 92,2 % |
| Este adaptador (v3) | 63,3 % | 0,65 | 0 | 20,8 % |

Métricas por clase de este adaptador:

| Etiqueta | Precisión | Recall | F1 |
|---|---:|---:|---:|
| ABSTAIN | 1,000 | 1,000 | 1,000 |
| HUMAN_REVIEW | 1,000 | 0,516 | 0,681 |
| RELEASE | 0,429 | 0,469 | 0,448 |
| WAIT | 0,393 | 0,547 | 0,457 |

Exactitud en desarrollo: 70,3 % en la época 7 de 8, checkpoint seleccionado solo con datos de desarrollo. El autor señala que la brecha entre desarrollo (70,3 %) y test (63,3 %) es real y que la cifra honesta es la de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (135M parámetros), la inferencia en fp16 requiere del orden de unos pocos cientos de MB, pero el dato no está publicado en la información proporcionada.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento y la evaluación se ejecutaron en una Tesla T4 gratuita de Kaggle.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (135M), aunque no se documenta una lista concreta de GPU verificadas.
- Opciones de despliegue: carga mediante `transformers` con `AutoModelForCausalLM` y `peft.PeftModel`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ELLM-triage-v3 (este adaptador) | 135M (base) + LoRA | No disponible | 63,3 % exactitud, macro F1 0,65 en test sintético | Apache-2.0 | Hugging Face, 0 descargas |
| `minagayid/ELLM` v0.2.0 | 135M (base) + LoRA | No disponible | 30,9 % exactitud, macro F1 0,20; 92,2 % de falsos RELEASE | Apache-2.0 (según repositorio original) | Hugging Face |
| SmolLM2-135M-Instruct sin adaptador | 135M | No disponible | 0,0 % exactitud, 256 salidas inválidas | Apache-2.0 | Hugging Face |

No se dispone de comparativas con otros clasificadores de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: el autor lo etiqueta explícitamente como "not-ready-for-deployment" y advierte que no debe usarse para tomar decisiones operativas.
- Tarea de mundo cerrado y sintética: las métricas no son evidencia de exactitud factual, verificación de fuentes, calidad multilingüe ni seguridad en el mundo real.
- Falsos `RELEASE`: el 20,8 % de los casos no-RELEASE se etiquetan como `RELEASE`, lo que impide usar el adaptador como autoridad de liberación. La compuerta determinista de evidencia sigue siendo la única autoridad.
- Precisión de `WAIT` del 39,3 %: aproximadamente tres de cada cinco predicciones `WAIT` corresponden a otra etiqueta.
- Recall de `HUMAN_REVIEW` del 51,6 %: casi la mitad de los casos que requieren un humano se etiquetan de otra forma.
- Evaluación limitada: una sola ejecución, una sola semilla y un checkpoint seleccionado en desarrollo; no se reporta barrido de hiperparámetros ni validación cruzada.
- Brecha desarrollo-test: 70,3 % en desarrollo frente a 63,3 % en test.
- Modelo base pequeño y en inglés: el adaptador hereda todas las limitaciones de SmolLM2-135M-Instruct.
- Idiomas soportados no disponibles; no hay evidencia de calidad multilingüe.
- Licencia Apache-2.0: permite uso comercial según los términos de la licencia, pero el autor restringe de facto el uso operativo mediante la advertencia de prototipo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamaño del repo reportado como 0,0 GB, lo que puede indicar que los pesos del adaptador no están presentes o no se han contabilizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/minagayid/ELLM-triage-v3
- Repositorio del adaptador original: https://huggingface.co/minagayid/ELLM
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
