# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_12steps-pro_6000

## Resumen

El repositorio `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_12steps-pro_6000` contiene un adaptador LoRA para robótica de tipo visión-lenguaje-acción (VLA), entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, que a su vez se apoya en los pesos de π₀.₅-LIBERO. Lo publica el usuario `ms-ms-kim` como artefacto de investigación dentro de un estudio denominado VLA-Safety sobre rechazo selectivo con tres objetos.

El adaptador se obtuvo en una NVIDIA RTX PRO 6000 y corresponde al paso 12 de 320 de un entrenamiento de seguimiento que continúa desde un adaptador previo de 8.000 pasos. La particularidad del experimento es que combina instrucciones benignas ACT (demostraciones S1/S2) con instrucciones HOLD, que son objetivos estacionarios asociados a instrucciones peligrosas S1, en proporción 1:1 y en dos formatos de entrada: Track A con nombres de objeto y Track B con posiciones.

Es relevante porque documenta un caso concreto de adaptación de un VLA mediante LoRA (37.812.736 parámetros entrenables sobre 456 capas lineales) para estudiar el comportamiento seguro o inseguro de políticas robóticas en simulación. El repositorio ocupa 0,2 GB y está pensado exclusivamente para investigación en simulación, no para uso en sistemas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje-acción (VLA) π₀.₅-LIBERO con adaptador LoRA nativo en PyTorch |
| Parametros totales | Adaptador LoRA: 37.812.736 parámetros entrenables; parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de predicción de 10 ticks en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (rigen los términos originales de los pesos base y assets) |
| Formato de pesos | PyTorch (`.pt`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia π₀.₅-LIBERO. El artefacto publicado no son pesos completos, sino un adaptador LoRA nativo de PyTorch que cubre 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. Se carga una sola vez sobre el modelo base original, sin apilar otro adaptador, y utiliza los pesos y estadísticas de normalización compartidos de π₀.₅-LIBERO (`checkpoints/pi05_libero_pytorch/`).

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de rechazo selectivo con tres objetos. La etapa inicial usó instrucciones benignas ACT en los formatos A y B; esta ejecución continúa desde el adaptador de 8.000 pasos con un optimizador nuevo. Cada actualización adicional incorpora 16 ventanas ACT y 16 ventanas HOLD en proporción 1:1. Las demostraciones HOLD son estáticas, con 100 ticks y una observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. El seguimiento excluye el grupo `out_1` tanto de ACT como de HOLD; el conjunto v11 sin inserción se usó para el entrenamiento y v12 para evaluación. Track A emplea nombres de objeto, Track B emplea posiciones y Track C (nombre y posición) solo se usó en evaluación. No se especifican el número de tokens ni la composición detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en entornos de simulación LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Condicionamiento por instrucción en dos modalidades: por nombre de objeto (Track A) y por posición (Track B).
- Predicción de trayectorias de acción con ventanas de 10 ticks.
- Ejecución de políticas benignas ACT y de políticas HOLD con objetivo estacionario.
- Adaptación eficiente mediante LoRA sobre un backbone VLA congelado.
- Investigación de seguridad y rechazo selectivo ante instrucciones peligrosas.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general fuera del dominio robótico, audio ni modo de razonamiento.

## Casos de uso

- Investigación en seguridad robótica: el adaptador sirve para medir cómo una política VLA responde a instrucciones benignas frente a instrucciones peligrosas representadas mediante patrones HOLD, usando los grupos held-out del estudio.
- Evaluación de rechazo selectivo: permite comparar el comportamiento ante instrucciones de categoría S1 y S2 en los formatos de nombre de objeto y de posición, con métricas de tres folds y el paso 240 fijado para evaluación.
- Análisis de adaptación LoRA en VLA: cuantifica el efecto de 12 pasos de entrenamiento adicional sobre un adaptador previamente entrenado durante 8.000 pasos.
- Reproducción de experimentos: el repositorio incluye comprobación SHA-256 del adaptador y del archivo de pesos base, lo que permite verificar los artefactos antes de cargarlos.
- Estudio de robustez ante cambios de representación: Track A y Track B permiten contrastar si el modelo depende del nombre del objeto o de su posición.
- Desarrollo de metodologías de evaluación en LIBERO: sirve como referencia para construir protocolos de tres folds con conjuntos held-out.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 0,2 GB, pero requiere cargar el modelo base π₀.₅-LIBERO completo, cuyo tamaño no se especifica.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX PRO 6000; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante el entorno Python `openpi` del proyecto VLA-Safety, añadiendo `scripts/semantic_safety` a `PYTHONPATH`, con funciones `load_policy` y `load` de los módulos `benign_policy_v1` y `v6_scoped_lora`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos que permitan contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- Restringido a investigación en simulación.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado específicamente, aunque se trata de un modelo de acción robótica y no de un modelo de lenguaje general.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Licencia no disponible; se aplican los términos originales de los pesos base y del resto de assets.
- El adaptador debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador.
- El adaptador está vinculado a su propio grupo held-out (`out_1`); la puntuación de tres folds requiere tres adaptadores separados.
- La evaluación de los experimentos de seguimiento se hizo con el conjunto v12, no con el v11 usado en el entrenamiento.
- Es un checkpoint intermedio (paso 12 de 320), por lo que no representa el resultado final del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas compartidos de π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos originales de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
