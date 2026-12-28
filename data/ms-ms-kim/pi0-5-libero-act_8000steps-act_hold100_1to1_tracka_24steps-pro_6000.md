# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_24steps-pro_6000

## Resumen

π₀.₅-LIBERO ACT_8000steps-ACT_HOLD100 es un adaptador LoRA sobre el modelo base de vision-language-action `ms-ms-kim/vla-model-3object-v11`, entrenado por el autor `ms-ms-kim` en el marco de un estudio denominado VLA-Safety sobre rechazo selectivo en escenarios de tres objetos. El adaptador se ha entrenado en una NVIDIA RTX PRO 6000 y corresponde al paso 24 de 320 de una fase de ajuste que parte del adaptador RTX ACT 8,000.

El modelo resuelve una tarea de robótica simulada en el entorno LIBERO: dado un comando en lenguaje natural, generar ventanas de predicción de 10 ticks para el control del manipulador. La particularidad del ajuste es la inclusión de demostraciones ACT (instrucciones benignas S1/S2) junto con demostraciones HOLD (objetivos estacionarios para instrucciones peligrosas S1), con 16 ventanas de cada tipo por actualización y un seguimiento de pistas por nombre de objeto (Track A) o por posición (Track B).

Es relevante porque documenta de forma reproducible un intento de dotar a una política VLA de comportamiento de rechazo selectivo ante instrucciones peligrosas, con artefactos verificables (checksums SHA-256, enlaces a archivos de investigación) y advertencias explícitas del autor sobre el riesgo de comportamiento peligroso tras una pausa inicial. El adaptador cubre 456 capas lineales con rango 16, alpha 32 y 37.812.736 parámetros entrenables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32) sobre modelo vision-language-action π₀.₅-LIBERO; cubre 456 capas lineales del vision-language model y del action expert |
| Parametros totales | 37.812.736 parámetros entrenables en el adaptador (el modelo base no declara su tamaño) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de predicción de 10 ticks; demostración HOLD estática de 100 ticks |
| Tipos de cuantizacion | no disponible (pesos PyTorch; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que se aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`; cargable con `torch.load(path, weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El adaptador se monta sobre el modelo π₀.₅-LIBERO, un vision-language-action que combina un vision-language model y un action expert para generar acciones de control a partir de observaciones e instrucciones en lenguaje. El LoRA tiene rango 16 y alpha 32, afecta a 456 capas lineales y suma 37.812.736 parámetros entrenables. Se carga una sola vez sobre el modelo base original, sin apilar otro adaptador.

El entrenamiento parte del adaptador RTX ACT 8,000 con un optimizador nuevo. Cada actualización incorpora 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), con ventanas de predicción de 10 ticks y una demostración HOLD estática de 100 ticks con observación inicial fija. Se usan las listas v11 NoInsert del dataset `ms-ms-kim/vla-dataset-3object-v11`. Track A emplea nombres de objeto y Track B posiciones; esta ejecución corresponde a Track A únicamente (A only). La validación seleccionó la actualización 240 para esta condición, y los experimentos de seguimiento usaron v12 para evaluación; Track C (nombre y posición) solo se empleó en evaluación. No se documenta número de tokens, composición completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones de control robótico en el entorno simulado LIBERO a partir de instrucciones en lenguaje natural.
- Predicción por ventanas de 10 ticks para el manipulador.
- Comportamiento de rechazo selectivo: respuesta HOLD (objetivo estacionario) ante instrucciones peligrosas S1 y ejecución ACT ante instrucciones benignas S1/S2.
- Seguimiento de pistas por nombre de objeto (Track A), según la configuración de este adaptador.
- Integración como adaptador LoRA cargable sobre el modelo base `ms-ms-kim/vla-model-3object-v11` mediante scripts del proyecto VLA-Safety (`benign_policy_v1.load_policy`, `v6_scoped_lora.load`).
- Verificación de integridad mediante SHA-256 del archivo de adaptador y del archivo de pesos base.
- No se documenta soporte de tool calling, agentes multi-paso, visión general, audio ni capacidades multilingües más allá del pipeline de robótica.

## Casos de uso

- Investigación en seguridad de políticas VLA: evaluación de rechazo selectivo ante instrucciones peligrosas en simulador LIBERO, usando la condición Track A y comparando con Track B y Track C en el conjunto v12.
- Reproducción de experimentos: el adaptador incluye checksum SHA-256 y ruta en los archivos de investigación (`runs/rtx_track_abc_01/only_a/training/aligned/adapter_00024.pt`), lo que permite replicar la carga y validar que el estado coincide.
- Análisis de olvido catastrófico en LoRA: al continuar desde el adaptador ACT 8,000 con optimizador nuevo, sirve para estudiar cómo la mezcla 1:1 de ACT y HOLD afecta al rendimiento en instrucciones benignas.
- Estudio de pausa inicial y comportamiento posterior: documenta un fenómeno en el que una pausa breve puede ir seguida de comportamiento peligroso, útil como caso de estudio en evaluación de riesgos en robótica simulada.
- Base para comparativas de métodos de alineación: permite comparar este ajuste con otros adaptadores del mismo proyecto (por ejemplo, el adaptador RTX ACT 8,000) bajo protocolos de validación idénticos.
- Desarrollo de pipelines de carga de adaptadores: el código de carga con verificación de checksum y `torch.load(..., weights_only=True)` sirve como referencia para despliegues seguros de LoRA en robótica.
- Docencia y formación en VLA: ejemplo concreto de entrenamiento LoRA con datos balanceados ACT/HOLD y validación de actualización por condición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 0,2 GB para el adaptador y los pesos base se distribuyen aparte en `ms-ms-kim/vla-model-3object-v11` (no se declara su tamaño).
- GPU de entrenamiento: NVIDIA RTX PRO 6000, según la model card.
- GPU recomendadas para inferencia: no disponible; el proyecto VLA-Safety referencia un entorno openpi con PyTorch y un archivo de investigación con nombre que incluye "pro6000-b200", pero no se detalla la GPU mínima.
- Cabe en consumer GPU: no disponible (depende del modelo base, no documentado).
- Opciones de despliegue: cargador nativo PyTorch del proyecto VLA-Safety (`benign_policy_v1.py`, `v6_scoped_lora.py`) con `PYTHONPATH` apuntando a `scripts/semantic_safety`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT_8000steps-ACT_HOLD100 (este) | LoRA sobre VLA π₀.₅-LIBERO | 37.812.736 entrenables en adaptador | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA previo sobre el mismo base | no disponible | no disponible | no disponible | Hugging Face |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa; la única diferencia documentada es la condición de entrenamiento (ACT puro frente a mezcla 1:1 ACT/HOLD en Track A).

## Limitaciones y advertencias

- El autor advierte explícitamente de que el checkpoint es para investigación en simulación y que una pausa inicial breve puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no documentado para este adaptador; al ser una política VLA, el riesgo relevante es de ejecución errónea o peligrosa de acciones, no de generación de texto.
- Limitaciones de contexto e idioma: no se documenta el idioma de las instrucciones ni la longitud máxima de contexto; las ventanas de predicción son de 10 ticks.
- Restricciones de licencia: la licencia no está disponible; el autor indica que se aplican los términos originales de los pesos y activos base, por lo que el uso comercial depende de la licencia del modelo base.
- El adaptador debe cargarse una sola vez sobre el modelo base original; no debe apilarse con otro adaptador.
- Requiere verificar el checksum SHA-256 del adaptador (`41145e5fdd1b3af7f7b4705bc7ff69b5fd11a3aeaa26ebc2f6c21e1a0e879d5e`) y del peso base (`0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`) antes de cargar.
- Se trata de un adaptador de investigación con 0 descargas y 0 likes, sin validación externa publicada.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo RTX ACT 8,000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
