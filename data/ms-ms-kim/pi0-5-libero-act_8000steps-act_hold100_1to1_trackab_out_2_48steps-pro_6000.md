# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_48steps-pro_6000

## Resumen

Este repositorio contiene un adaptador LoRA de un modelo de visión-lenguaje-acción (VLA) denominado π₀.₅-LIBERO, entrenado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un experimento de investigación en seguridad de VLA ("VLA-Safety three-object selective refusal study"), no de un modelo generalista: el adaptador aprende a gestionar instrucciones benignas (ACT) y objetivos estacionarios (HOLD) en el entorno de simulación LIBERO, con dos variantes de representación (Track A con nombres de objeto y Track B con posiciones).

El adaptador modifica 456 capas lineales del modelo de visión-lenguaje y del experto en acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El checkpoint corresponde al paso 48 de 320 de un entrenamiento continuado desde un adaptador previo de 8.000 pasos. El repositorio ocupa 0,2 GB y se distribuye en formato PyTorch `.pt`.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible, con instrucciones concretas de carga, verificaciones de checksum y un aviso explícito de que solo debe usarse en simulación. No está pensado para despliegue en producción ni para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅ con adaptador LoRA (rank 16, alpha 32) sobre 456 capas lineales del modelo vision-lenguaje y del experto en acciones |
| Parametros totales | No disponible (solo se indica el numero de parametros entrenables del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de prediccion de 10 ticks y demostraciones HOLD de 100 ticks |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch `.pt` (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

Otros datos tecnicos relevantes: 37.812.736 parametros entrenables en el adaptador; SHA-256 del adaptador `807c0cec04c8b1de202dd0a70ea1adfeb4fd885301804de1252754587af9281e`; SHA-256 del peso base original `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅, un modelo de accion vision-lenguaje compuesto por un modelo vision-lenguaje y un "experto en acciones". El adaptador LoRA cubre 456 capas lineales repartidas entre ambos componentes, con rango 16 y alpha 32. El entrenamiento se realizo sobre una NVIDIA RTX PRO 6000 y utilizo el dataset `ms-ms-kim/vla-dataset-3object-v11` con las listas "v11 NoInsert".

El proceso tiene dos etapas. La primera entreno un adaptador de 8.000 pasos solo con instrucciones benignas ACT en los formatos A y B. Esta segunda etapa continua desde ese adaptador con un optimizador nuevo, alternando en cada actualizacion 16 ventanas ACT y 16 ventanas HOLD. Las demostraciones HOLD son estaticas: 100 ticks con una observacion inicial fija. Las ventanas de prediccion se mantienen en 10 ticks. El seguimiento excluye el grupo `out_2` tanto de ACT como de HOLD; por tanto, este adaptador debe usarse para evaluar precisamente su grupo held-out correspondiente. Track C (nombre y posicion combinados) solo se empleo en evaluacion.

## Capacidades

- Generacion de acciones roboticas en el entorno de simulacion LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Diferenciacion entre ejecucion de instrucciones benignas (ACT) y mantenimiento estacionario ante instrucciones peligrosas (HOLD), como parte de un estudio de "selective refusal".
- Representacion dual: Track A procesa nombres de objeto y Track B procesa posiciones.
- Prediccion de acciones con ventanas de 10 ticks.
- Compatibilidad con el framework openpi y con el entorno VLA-Safety del autor.
- Carga mediante `torch.load` segura (`weights_only=True`) con verificacion de checksum.
- No dispone de capacidades de tool calling, agentes, vision general, audio ni razonamiento multi-paso verificables en la informacion disponible.

## Casos de uso

- Evaluacion academica de rechazo selectivo en VLA: el adaptador sirve para medir si un modelo politico entrenado con pares ACT/HOLD reduce ejecuciones peligrosas sin degradar tareas benignas en LIBERO.
- Reproduccion de experimentos de seguridad: la verificacion de checksum y la estructura `state_dict`/`metadata` permiten reproducir exactamente el paso 48 del entrenamiento.
- Comparativa de tracks de representacion: comparar Track A (nombres) frente a Track B (posiciones) sobre el mismo grupo held-out para estudiar como cambia la politica aprendida.
- Aprendizaje de parametros eficiente en robotica: servir como ejemplo de adaptacion LoRA sobre un VLA de ~37,8 M de parametros entrenables frente a reentrenamiento completo.
- Estudio de politicas seguras en simulacion domestica: analizar el comportamiento de un agente con objetos en un entorno controlado LIBERO antes de transferir metodologias a entornos reales.
- Desarrollo de pipelines de evaluacion en openpi: integrar el adaptador en scripts de `scripts/semantic_safety` con `PYTHONPATH` y el entorno Python del proyecto para pruebas automaticas de seguridad.
- Docencia e investigacion en VLA: ilustrar el flujo completo de adaptacion LoRA sobre π₀.₅-LIBERO con datasets y listas de exclusion documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El entrenamiento del adaptador se realizo en una NVIDIA RTX PRO 6000; no se especifica el tiempo ni el uso de memoria.
- El repositorio ocupa 0,2 GB, lo que corresponde solo al adaptador; los pesos base de π₀.₅-LIBERO (`checkpoints/pi05_libero_pytorch/`) deben descargarse aparte.
- VRAM de inferencia: no disponible. Las ventanas de prediccion son de solo 10 ticks, lo que sugiere requisitos modestos frente a tareas de contexto largo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; por el tipo de modelo (VLA sobre π₀.₅) y el entrenamiento en RTX PRO 6000, caben esperar requisitos de clase profesional, sin datos concretos.
- Compatibilidad con GPU de consumo: no verificada en la informacion proporcionada.
- Despliegue: el unico metodo documentado es la carga en PyTorch con el entorno openpi del autor y el script `benign_policy_v1.load_policy` mas `v6_scoped_lora.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un adaptador de accion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar con modelos equivalentes. El adaptador se apoya en π₀.₅-LIBERO (modelo base `ms-ms-kim/vla-model-3object-v11`); otros adaptadores del mismo autor (por ejemplo, `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000`) son el punto de partida de esta continuacion, pero no se han publicado metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion en simulacion: la model card advierte que "una breve pausa inicial puede ir seguida de comportamiento peligroso" y que no debe usarse para decisiones de seguridad en el mundo real.
- Sesgo de grupo: el seguimiento excluye el grupo `out_2` de ACT y HOLD; el adaptador debe evaluarse unicamente en su grupo held-out correspondiente y no debe generalizarse a otros grupos.
- Carga incorrecta: debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador; apilarlo con el adaptador de 8.000 pasos produce un estado invalido.
- Checksum obligatorio: si el SHA-256 del adaptador o del peso base no coinciden, debe abortarse la carga.
- Licencia no disponible: no se especifican terminos de uso comercial; los terminos originales del modelo base y sus activos siguen aplicando.
- Idiomas y contexto: no disponibles; no se documenta comportamiento multilingue ni ventanas de contexto largas.
- Formato unico: solo se ofrece `.pt`, sin versiones cuantizadas (GGUF, int8) ni safetensors.
- Riesgo de alucinacion en instrucciones: no evaluado; al ser un modelo de accion, el fallo se manifiesta como ejecucion fisica incorrecta en simulacion.
- Baja adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo (RTX ACT 8.000): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigacion: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
