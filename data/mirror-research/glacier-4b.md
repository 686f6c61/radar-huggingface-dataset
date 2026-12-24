# mirror-research/Glacier-4B

## Resumen

Glacier 4B es un adaptador LoRA para agentes de interfaz gráfica en Android, desarrollado por Mirror Research. Parte del modelo fundacional OS-Atlas-Pro-4B, que permanece congelado, y añade 3.145.728 parámetros entrenables destinados a predecir la siguiente acción sobre una pantalla: el tipo de operación (`CLICK`, `TYPE`, `OPEN_APP`), el punto de la pantalla donde actuar y los argumentos exactos de la acción, condicionado por un objetivo, una captura de pantalla y el historial previo de acciones.

El modelo es relevante porque el ajuste fino se limita a las proyecciones de atención y MLP de las capas 24 a 31 del modelo de lenguaje, con rango 8, y requiere únicamente el modelo fundacional y el adaptador para ejecutar inferencia. No necesita un profesor externo ni un planificador en tiempo de ejecución. Con un presupuesto de entrenamiento muy reducido (163 pasos de optimizador y 4.202 segundos), el autor declara mejoras de 10,7 puntos en operación, 12,9 en grounding de clic y 12,0 en acción exacta frente al mismo modelo fundacional congelado en el conjunto de evaluación MDI-150.

La publicación incluye el adaptador únicamente; el modelo base OS-Atlas-Pro-4B debe descargarse por separado desde una revisión fijada. El pipeline declarado es `image-text-to-text` y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal OS-Atlas-Pro-4B; proyecciones de atención y MLP de las capas de lenguaje 24–31, rango 8, alpha 16, dropout 0,05 |
| Parametros totales | 4.146.868.224 (modelo fundacional congelado) + 3.145.728 entrenables en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No especificados por el autor; la evaluación se realizó con el modelo de lenguaje en NF4 y la visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el fundacional se descarga por separado |

## Arquitectura y entrenamiento

Glacier 4B es un adaptador LoRA sobre OS-Atlas-Pro-4B (revisión fijada `06b790b907d82f29bb317ba889e6888805953036`), con 4.146.868.224 parámetros congelados en el modelo base y 3.145.728 parámetros entrenables en el adaptador. El módulo se aplica a las proyecciones de atención y MLP de las capas de lenguaje 24 a 31, con rango 8, alpha 16 y dropout 0,05. No se requiere ningún profesor externo ni planificador en inferencia: el modelo recibe objetivo, captura de pantalla e historial observable de acciones y emite la siguiente acción.

El checkpoint publicado, denominado DPO652, es una continuación conservadora de optimización de preferencias offline sobre un adaptador supervisado previo. Se utilizaron 218 pares de preferencia distintos, 652 exposiciones de pares y 163 exposiciones de retención ordinaria. Las principales fuentes de pares fueron AndroidControl (126 pares distintos, 377 exposiciones) y entornos ejecutables propios (92 pares, 275 exposiciones). La función de preferencia usa referencia congelada más un ancla supervisada, con tasa de aprendizaje 2e-6, beta 0,1, peso del ancla SFT 0,25 y 163 pasos de optimizador en 4.202 segundos medidos. Se verificaron gradientes finitos y paridad tras recarga. El autor documenta además 52 experimentos sobre qué factores elevan o reducen la precisión en Android.

## Capacidades

- Predicción de la siguiente acción en Android a partir de un objetivo, una captura de pantalla y el historial de acciones observables.
- Clasificación de la operación en `CLICK`, `TYPE` y `OPEN_APP`.
- Grounding en pantalla: localización del punto sobre el que actuar (evaluado sin condicionamiento en los casos de clic).
- Generación de argumentos exactos para la acción, incluidos el texto de un `TYPE` y el identificador o nombre de una `OPEN_APP`.
- Entrada multimodal de imagen y texto (`image-text-to-text`), apta para capturas de pantalla de interfaz móvil.
- Capacidad de operar en modo de inferencia sin planificador ni modelo profesor externo.
- No se documentan capacidades de tool calling, function calling, visión general fuera de capturas de UI, audio ni razonamiento multi-paso autónomo.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: usar capturas de pantalla y el objetivo de la prueba para generar la siguiente acción esperada y compararla con la acción registrada de referencia, como hace el propio benchmark MDI-150 con acciones grabadas.
- Reconstrucción de flujos de usuario a partir de grabaciones: dado un historial de capturas, predecir cada acción intermedia y auditar qué operandos exactos (`TYPE`, `OPEN_APP`) emite el modelo en cada paso.
- Asistentes de accesibilidad en móvil: traducir un objetivo en lenguaje natural («Open Settings») a una acción concreta sobre la pantalla, sin necesidad de un planificador adicional en el dispositivo.
- Investigación comparativa sobre datos de preferencia para agentes de UI: el adaptador y su receta DPO (218 pares, 163 pasos) sirven como línea base reproducible para estudiar cómo afectan el ancla supervisada y el peso de retención a la precisión en grounding.
- Generación sintética de trazas de interacción: emplearlo como modelo de política para producir acciones plausibles y enriquecer conjuntos de datos de entrenamiento de agentes Android, con controles de calidad mediante la tolerancia de punto congelada.
- Evaluación offline de agentes de móvil: integrarlo en pipelines de scoring (análogos a los evaluadores de salida guardada del repositorio) para medir precisión de operación, grounding y acción exacta antes de desplegar un agente real.
- Ajuste adicional por dominio: como adaptador PEFT pequeño (3,1 M de parámetros entrenables) sobre un fundacional congelado, es adecuado como punto de partida para reentrenar en un catálogo de aplicaciones propio sin recargar los 4.146 millones de parámetros base.

## Benchmarks y rendimiento

Resultados declarados por el autor en MDI-150, un subconjunto congelado de 150 estados de acciones grabadas derivado de AndroidControl TRAIN (no es el test oficial; 70 CLICK, 40 TYPE, 40 OPEN_APP). El grounding se mide de forma incondicional sobre los 70 casos de CLICK. No son tasas de éxito de tareas autónomas.

| Modelo | Operacion | Grounding de punto | Accion exacta | Mediana host |
|---|---|---|---|---|
| Glacier 4B | 137/150 (91,33%) | 48/70 (68,57%) | 107/150 (71,33%) | 4457,7 ms |
| GUI-Owl 1.5 2B Instruct | 131/150 (87,33%) | 48/70 (68,57%) | 100/150 (66,67%) | 3188,7 ms |
| OS-Atlas-Pro-4B | 121/150 (80,67%) | 39/70 (55,71%) | 89/150 (59,33%) | 3521,6 ms |
| Laya-Android | 92/150 (61,33%) | 26/70 (37,14%) | No soporta generación de acción exacta | 63,2 ms |
| Qwen3-VL-4B-Instruct Q4_K_M | 8/150 (5,33%) | 0/70 | 7/150 (4,67%) | 2167,9 ms |

Notas del autor: Qwen produjo 135 salidas con formato inválido bajo el protocolo congelado, por lo que la comparación no es un ranking amplio de capacidades; Laya usa entradas auténticas de accesibilidad, no capturas de pantalla, y no puede generar cargas arbitrarias de `TYPE`/`OPEN_APP`; los tiempos de host no son latencia de teléfono; Atlas/Glacier se ejecutaron con modelo de lenguaje en NF4 y visión en BF16, y GUI-Owl en BF16 nativo.

Resultados adicionales declarados:

- Conjunto de retención separado de 120 estados para el checkpoint publicado: 92/120 en operación, 19/34 en grounding, 73/120 en acción exacta.
- OS-Atlas publica 84,69% de precisión de operación en AndroidControl; Mirror midió 52,5% con OS-Atlas-Pro-4B en 160 pasos retenidos, con protocolos no equivalentes (variante, partición, nivel de objetivo y evaluador).
- El adaptador previo a DPO alcanzó 112/160 en operación, 57/88 en grounding y 86/160 en paso sobre un subconjunto distinto de 160 pasos derivado de validación oficial (25 trayectorias), frente a 84/160, 40/88 y 59/160 del fundacional; no son resultados del checkpoint publicado.
- Reproducción en GPU superada en 10/10 casos predeclarados de MDI-150 con coincidencia de texto generado, acción parseada y puntuaciones.

## Requisitos de hardware

- La inferencia exige GPU CUDA según el autor (el repositorio `glacier` no documenta ruta en CPU).
- VRAM estimada: no disponible de forma explícita. Los datos de evaluación usan el modelo de lenguaje en NF4 y la visión en BF16 sobre un fundacional de 4.146 millones de parámetros más un adaptador de 3,1 millones; una cuantización NF4 del lineal base reduce el peso aproximadamente a 2–2,5 GB, aunque la memoria total (KV cache, activaciones de visión) no está publicada.
- GPUs recomendadas: no disponible. La evaluación se ejecutó en un host CUDA, con medianas de 3,5 s para el fundacional y 4,5 s para Glacier en el protocolo MDI-150, sin especificar la GPU.
- Encaje en GPU de consumo: no confirmado en la información disponible; con NF4 y 4,1B parámetros es plausible en tarjetas de 8–16 GB, pero no está verificado por el autor.
- Opciones de despliegue: el pipeline oficial es `huggingface_hub` + paquete `glacier` (`pip install -e .`), con `load_local` y `predict`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de host por caso en MDI-150 de 4457,7 ms (Glacier 4B), 3521,6 ms (OS-Atlas-Pro-4B), 3188,7 ms (GUI-Owl 1.5 2B) y 2167,9 ms (Qwen3-VL-4B Q4_K_M). El autor advierte que no equivalen a latencia en teléfono. El campo `inference: false` en la model card indica que no está soportada la inferencia genérica del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Operacion (MDI-150) | Accion exacta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Glacier 4B | 4.146 M congelados + 3,1 M adaptador | no disponible | 91,33% | 71,33% | Apache 2.0 | Adaptador en HF, base aparte |
| OS-Atlas-Pro-4B | 4.146 M | no disponible | 80,67% | 59,33% | no disponible en la ficha | Fundacional referenciado |
| GUI-Owl 1.5 2B Instruct | ~2B | no disponible | 87,33% | 66,67% | no disponible | No indicado |
| Laya-Android | no disponible | no disponible | 61,33% | no soportada | no disponible | No indicado |

La comparación debe interpretarse con cautela: cada sistema tiene entradas y protocolos distintos (capturas frente a accesibilidad, BF16 frente a NF4) y el conjunto MDI-150 no es el test oficial de AndroidControl.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador; sin el fundacional OS-Atlas-Pro-4B en la revisión exacta fijada no se puede ejecutar.
- La inferencia necesita GPU CUDA y el código del repositorio `glacier`; la model card marca `inference: false`, por lo que no funciona la inferencia directa del Hub.
- MDI-150 no es el test oficial de AndroidControl: es un subconjunto congelado de 150 estados de TRAIN. El autor detectó similitud visual heurística en 5/150 estados y el solapamiento con el preentrenamiento del fundacional es desconocido.
- Las métricas miden predicción de acciones grabadas, no éxito de tareas autónomas ni latencia real en dispositivo.
- El tamaño del entrenamiento es muy reducido (218 pares de preferencia, 163 pasos), lo que limita la generalización más allá de los dominios de AndroidControl y de los entornos ejecutables propios.
- Riesgo de alucinación de acciones o coordenadas fuera de pantalla; no hay datos publicados de calibración ni de tasas de acción inválida para Glacier.
- Idiomas soportados no disponibles; no hay evaluación multilingüe más allá de los objetivos en inglés de AndroidControl.
- Sesgos: no evaluados por el autor (cobertura de aplicaciones, sesgo de idioma o de dispositivo).
- Licencia Apache 2.0 en el adaptador; no está confirmada la licencia del modelo fundacional ni la del conjunto MDI-150 para uso comercial.
- Los resultados de DPO652 no son extrapolables a los adaptadores experimentales previos ni a las posteriores ejecuciones no incluidas en la publicación.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mirror-research/Glacier-4B
- Modelo fundacional: https://huggingface.co/OS-Copilot/OS-Atlas-Pro-4B (revisión 06b790b907d82f29bb317ba889e6888805953036)
- Conjunto de datos MDI-150: https://huggingface.co/datasets/mirror-research/MDI-150
- Código: https://github.com/mirror-research/glacier
- Releases: https://github.com/mirror-research/glacier/releases
- Paper referenciado en las etiquetas: arXiv 2410.23218
- Informe técnico: anunciado como próximamente, no disponible
