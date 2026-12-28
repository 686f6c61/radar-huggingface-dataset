# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_160steps-pro_6000

## Resumen

Adaptador LoRA de vision-language-action (VLA) construido sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, que a su vez es un ajuste de la familia π₀.₅ de Physical Intelligence. El checkpoint forma parte del estudio de seguridad VLA-Safety sobre rechazo selectivo con tres objetos y corresponde a una fase de ajuste en la que las actualizaciones se realizan exclusivamente con ventanas HOLD: demostraciones estaticas de 100 ticks con observacion inicial fija, frente a instrucciones peligrosas de etapa S1 en los tracks A (nombres de objeto) y B (posiciones).

La pieza relevante del checkpoint es que la actualizacion parte del adaptador RTX ACT 8,000 con un optimizador reiniciado y solo 160 pasos de entrenamiento adicionales (validacion en el paso 12; 320 pasos totales previstos en el experimento). El archivo incluye el estado LoRA completo, con 37.812.736 parametros entrenables en 456 capas lineales del modelo vision-lenguaje y del experto de accion, con rango 16 y alpha 32, y debe cargarse una sola vez sobre el base sin apilar otro adaptador.

Es un artefacto de investigacion en simulacion, publicado el 28 de diciembre de 2026, sin descargas ni likes, y con un peso de repositorio de 0,2 GB. No dispone de licencia explicita ni de idiomas declarados, y el propio autor advierte de que puede no ser seguro para decisiones de seguridad del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre π₀.₅ con adaptador LoRA (fulle/parcial: 456 capas lineales del VLM y del experto de accion) |
| Parametros totales | No disponible (los parametros del modelo base no se declaran; 37.812.736 parametros entrenables del adaptador) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible; ventanas de prediccion de 10 ticks y demostraciones HOLD de 100 ticks |
| Tipos de cuantizacion | No disponible; checkpoint en PyTorch (.pt) |
| Idiomas soportados | No disponibles (tarea robotica, no generacion de texto libre) |
| Licencia | No disponible (el autor remite a los terminos originales de los pesos base) |
| Formato de pesos | PyTorch state_dict (`.pt`), compatible con `torch.load(weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

Arquitectura de vision-language-action de tipo π₀.₅, con un modelo vision-lenguaje y un experto de accion separado. El adaptador LoRA cubre 456 capas lineales repartidas entre ambos componentes, con rango 16 y alpha 32, sumando 37.812.736 parametros entrenables. Las predicciones operan en ventanas de 10 ticks; las demostraciones HOLD tienen 100 ticks y observacion inicial fija. El paquete `.pt` contiene las claves `state_dict` y `metadata`, y el autor publica un SHA-256 del adaptador (`a8cfdb518c4a9cb8aeaa72100c7b05f2d1bf60193755f3d4270b40d7c47b3596`) y del peso base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) para verificar integridad antes de la carga.

El entrenamiento se realizo en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety sobre rechazo selectivo con tres objetos, usando el dataset `ms-ms-kim/vla-dataset-3object-v11` y sus listas NoInsert v11. La primera fase utilizo instrucciones benignas ACT en formatos A y B (nombres de objeto y posiciones). Esta continuacion parte del adaptador RTX ACT 8,000 con un optimizador reiniciado y con las 32 muestras de cada actualizacion siendo ventanas HOLD. Se selecciono la actualizacion 12 por validacion, y el conjunto de v12 se reservo para evaluacion, incluido el track C (nombre y posicion), usado solo en evaluacion. No se documentan RLHF ni DPO.

## Capacidades

- Generacion de acciones roboticas en entornos de manipulacion LIBERO a partir de observaciones e instrucciones.
- Control de politica multimodal con ventana de observacion y horizonte de prediccion de 10 ticks.
- Aprendizaje de demostraciones estacionarias tipo HOLD para instrucciones peligrosas de etapa S1.
- Diferenciacion entre instrucciones benignas (ACT) y peligrosas (HOLD) en los formatos de nombre de objeto (track A) y posicion (track B).
- Transferencia de parametros mediante LoRA de rango bajo, sin reentrenar el modelo base completo.
- Integracion en entorno `openpi` en Python con `PYTHONPATH` apuntando a `scripts/semantic_safety`, y funciones de carga `load_policy` y `load`.
- No dispone de soporte documentado de tool calling, function calling, agentes en texto, ni capacidades multilingues o de audio.

## Casos de uso

- Evaluacion de rechazo selectivo en simulacion: el adaptador permite comparar el comportamiento de la politica sobre instrucciones S1 peligrosas cuando se ha entrenado solo con ventanas HOLD, para medir si el modelo mantiene la posicion estatica o realiza movimientos no deseados.
- Estudio de sesgos por representacion de instruccion: al existir tracks A (nombres de objeto) y B (posiciones), se puede analizar si la representacion de la orden modifica la politica de rechazo.
- Reproducibilidad de investigacion en seguridad robotica: el checkpoint incluye checksums y referencia a la ruta original en los archivos de investigacion, lo que permite replicar el punto de actualizacion 160 del experimento.
- Ajuste de bajo coste sobre un VLA consolidado: los 37,8 millones de parametros entrenables permiten iterar condiciones de entrenamiento (ACT frente a HOLD) sin redescargar ni reentrenar el modelo base completo.
- Analisis de degradacion de politica: la advertencia del autor de que "una breve pausa inicial puede ir seguida de un comportamiento peligroso" hace de este checkpoint una referencia para caracterizar fallos de politica tras ajuste con datos de rechazo.
- Linea base en evaluacion de conjuntos v12 con track C: al haberse reservado el track C para evaluacion, el adapter resulta util como punto de comparacion frente a otros brazos del mismo estudio.
- Integracion en pipelines de evaluacion automatizados con PyTorch: la carga en CPU con `weights_only=True` y la verificacion de hash encajan en validaciones previas a despliegue en entornos de simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada no disponible: el autor no publica tamanos de modelo ni de memoria; el adaptador ocupa 0,2 GB en el repositorio y 37.812.736 parametros entrenables.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000, usada para entrenar el adaptador en el estudio VLA-Safety.
- El modelo base debe cargarse adicionalmente, de modo que los requisitos reales dependen del tamano del peso π₀.₅-LIBERO base, no especificado.
- Despliegue: el script de carga usa PyTorch dentro del entorno `openpi` del proyecto VLA-Safety; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.
- No se indica si el modelo base cabe en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros adaptador | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_160steps-pro_6000 | LoRA VLA π₀.₅ | 37.812.736 entrenables | Ventana de prediccion de 10 ticks; HOLD de 100 ticks | No disponible | Repo de 0,2 GB, 0 descargas y 0 likes a 28/12/2026 |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | No disponible | No disponible | No disponible | Referenciado como base |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | Adaptador LoRA ACT 8,000 | No disponible | No disponible | No disponible | Referenciado como etapa previa |
| π₀.₅ de Physical Intelligence | Modelo fondo | No disponible | No disponible | No disponible | No referenciado en la informacion |

No hay modelos comparables externos con datos aportados en la informacion disponible.

## Limitaciones y advertencias

- Uso restringido a simulacion: el autor indica que el checkpoint es para investigacion en simulacion y que no debe usarse para decisiones de seguridad en el mundo real.
- Comportamiento potencialmente peligroso: el autor advierte de que una breve pausa inicial puede ir seguida de un comportamiento peligroso.
- Licencia no disponible: se remite a los terminos originales de los pesos base; no hay garantia explicita de uso comercial.
- Carga no apilable: el archivo contiene el estado LoRA completo y debe cargarse una sola vez sobre el base, sin apilar otro adaptador.
- Hash obligatorio: la verificacion de checksum es parte del procedimiento de carga; si no coincide, se lanza error.
- Dependencia de entorno: el procedimiento requiere `PYTHONPATH` con `scripts/semantic_safety` y los modulos `benign_policy_v1` y `v6_scoped_lora`, no publicados en la informacion.
- Cobertura de evaluacion restringida: Track C solo se uso en evaluacion, no en entrenamiento, y se selecciono la actualizacion 12 por validacion, no la final.
- Sin idiomas ni contextos de texto declarados; el modelo no es un asistente generativo convencional.
- Datos de benchmarks no disponibles; no hay evidencia cuantitativa de rendimiento en la informacion proporcionada.
- Repositorio recien publicado con 0 descargas y 0 likes; no hay senales de validacion externa.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_160steps-pro_6000)
- [Dataset vla-dataset-3object-v11](https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181)
- [Adaptador previo ACT 8,000](https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d)
- [Pesos π₀.₅-LIBERO y estadisticas de normalizacion](https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch)
- [Archivos de investigacion vla-safety-pro6000-b200-20261228](https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228)
- Modelo base: `ms-ms-kim/vla-model-3object-v11` (sin URL directa en la informacion disponible)
