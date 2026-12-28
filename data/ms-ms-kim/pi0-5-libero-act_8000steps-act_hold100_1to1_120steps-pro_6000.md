# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_120steps-pro_6000

## Resumen

`ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_120steps-pro_6000` es un adaptador LoRA entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, una variante de π₀.₅ orientada a manipulación robótica en el entorno de simulación LIBERO. Lo publica el usuario `ms-ms-kim` como parte de un estudio de seguridad de modelos visión-lenguaje-acción (VLA) denominado VLA-Safety, centrado en la negativa selectiva ante instrucciones peligrosas sobre tres objetos.

El adaptador continúa un entrenamiento previo (etapa ACT, 8.000 pasos) y añade una mezcla balanceada 1:1 de ventanas de demostración benignas (ACT) y demostraciones estáticas de rechazo (HOLD, con objetivo estacionario durante 100 ticks) para instrucciones peligrosas. Contiene el estado LoRA completo sobre 456 capas lineales del modelo visión-lenguaje y del "action expert", con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables. El checkpoint publicado corresponde al paso 120 de 320; la validación del autor seleccionó el paso 240 para esta condición.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino un artefacto de investigación para estudiar cómo un policy VLA aprende a rechazar instrucciones inseguras en simulación. No está pensado para uso en robots reales ni para decisiones de seguridad del mundo físico. El repositorio ocupa 0,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π₀.₅ (modelo visión-lenguaje con action expert) más adaptador LoRA nativo en PyTorch |
| Parametros totales | Del adaptador LoRA: 37.812.736 entrenables; los parámetros del modelo base no se detallan en la información disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin cuantización documentada) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible; se indica que aplican los términos originales de los pesos y activos del modelo base |
| Formato de pesos | `.pt` (archivo PyTorch con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo base es una variante de π₀.₅ para manipulación robótica en LIBERO, con una arquitectura visión-lenguaje-acción que combina un modelo visión-lenguaje y un módulo específico de acción ("action expert"). Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32 que cubre 456 capas lineales, tanto del modelo visión-lenguaje como del action expert. El archivo publicado contiene el estado LoRA completo y debe cargarse una sola vez sobre la base original, sin apilar otro adaptador.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 como parte del estudio VLA-Safety de negativa selectiva con tres objetos, usando las listas "v11 NoInsert" del dataset `ms-ms-kim/vla-dataset-3object-v11`. ACT denota demostraciones benignas S1/S2 y HOLD denota objetivos estacionarios para instrucciones peligrosas S1. El track A usa nombres de objetos y el track B usa posiciones; el track C (nombre y posición) solo se empleó en evaluación. Cada actualización añade 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estática tiene 100 ticks con observación inicial fija y las ventanas de predicción siguen siendo de 10 ticks. Esta ejecución arrancó con un optimizador nuevo desde el adaptador ACT de 8.000 pasos. La evaluación de experimentos posteriores se hizo con la versión v12 del dataset.

## Capacidades

- Generación de acciones robóticas en tareas de manipulación del entorno LIBERO, condicionada por observación visual e instrucción en lenguaje natural.
- Política de rechazo selectivo mediante comportamiento HOLD (mantener objetivo estacionario) ante instrucciones peligrosas sobre objetos.
- Diferenciación entre instrucciones benignas y peligrosas en dos formatos: nombre de objeto (track A) y posición (track B).
- Capacidad multimodal de entrada: visión e instrucción textual, propia de la arquitectura VLA.
- Carga mediante adaptador LoRA sobre el modelo base, con verificación de checksum SHA-256.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento extendido ni soporte multilingüe en la información proporcionada.

## Casos de uso

- Estudio académico de negativa selectiva: el adaptador permite comparar el comportamiento del policy ante instrucciones benignas (ACT) y peligrosas (HOLD) en simulación, midiendo la tasa de rechazo correcto frente a falsos rechazos.
- Evaluación de seguridad de modelos VLA: se usa como punto de partida para experimentos que analizan si el modelo mantiene el objetivo estacionario ante ordenes peligrosas durante 100 ticks con observación fija.
- Investigación de ablaciones de formato de instrucción: los tracks A y B permiten estudiar diferencias de comportamiento según se especifique el objeto por nombre o por posición.
- Reproducibilidad de experimentos: el checksum y la estructura `state_dict`/`metadata` facilitan la réplica de resultados en el entorno openpi del proyecto VLA-Safety.
- Análisis de seguridad de adaptadores LoRA: sirve para estudiar cómo un adaptador pequeño (37,8 M de parámetros entrenables) modifica la política de un modelo base grande sobre un subconjunto concreto de estímulos.
- Generación de datos comparativos para el seguimiento v12: el checkpoint se evalúa con la versión v12 del dataset, lo que permite contrastar políticas entrenadas con listas v11 frente al conjunto de evaluación posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en el repositorio; requiere además el modelo base `ms-ms-kim/vla-model-3object-v11` y las estadísticas de normalización compartidas en `checkpoints/pi05_libero_pytorch/`.
- VRAM para inferencia: no disponible de forma explícita; el entrenamiento del adaptador se realizó en una NVIDIA RTX PRO 6000.
- GPU recomendadas: no se especifican; el autor cita RTX PRO 6000 para el entrenamiento.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python openpi de VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH`, scripts `benign_policy_v1.load_policy` y `v6_scoped_lora.load`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_120steps-pro_6000` (este) | 37,8 M entrenables en LoRA sobre base VLA π₀.₅ | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | No disponible | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (checkpoint previo de la misma serie) |
| `ms-ms-kim/vla-model-3object-v11` | No disponible | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (modelo base) |

No se dispone de datos comparativos frente a otros modelos VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigación para simulación; el autor advierte explícitamente de que una breve pausa inicial puede ir seguida de comportamiento peligroso.
- No debe usarse para decisiones de seguridad en el mundo real ni en robots físicos.
- La licencia no está especificada; aplican los términos originales de los pesos y activos del modelo base, por lo que el uso comercial queda sin aclarar.
- El checkpoint publicado corresponde al paso 120, pero la validación seleccionó el paso 240 para esta condición; puede no ser el mejor punto de la ejecución.
- El track C (nombre y posición) solo se usó en evaluación, por lo que el entrenamiento no cubre ese formato de instrucción.
- La demostración HOLD emplea una observación inicial fija y 100 ticks estacionarios; la generalización fuera de ese régimen no está documentada.
- El repositorio tiene 0 descargas y 0 likes, y se publicó el mismo día de la consulta; no hay validación externa de la comunidad.
- Riesgo de alucinación, sesgos y limitaciones de idioma: no evaluados en la información disponible.
- Debe cargarse una sola vez sobre la base original sin apilar otro adaptador y verificando el SHA-256 del archivo antes de la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_120steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Pesos y estadísticas π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo ACT 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
