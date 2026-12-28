# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_12steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA para un modelo de vision-language-action (VLA) orientado a robótica manipulativa en el entorno de simulación LIBERO. Lo publica el usuario ms-ms-kim como parte de su estudio VLA-Safety sobre rechazo selectivo con tres objetos, y se apoya en el modelo base ms-ms-kim/vla-model-3object-v11, que aporta los pesos y las estadísticas de normalización de π₀.₅-LIBERO en PyTorch.

El adaptador no se ha entrenado aisladamente: continúa el entrenamiento de un adaptador previo (ACT, 8.000 pasos) añadiendo ventanas de demostración benigna (ACT) y de objetivo estacionario (HOLD100) en proporción 1:1, centrándose en el Track A (instrucciones que identifican el objeto por su nombre). El resultado es un estado LoRA que se carga sobre los pesos base originales sin apilar otro adaptador.

Es relevante ahora porque documenta una metodología concreta de evaluación de seguridad para políticas manipulativas: el entrenamiento de rechazo (HOLD) frente a instrucciones peligrosas en simulación, con una estructura reproducible (ventanas de 10 ticks, conjuntos v11 y v12, validación del paso 240). El modelo tiene 37.812.736 parámetros entrenables distribuidos en 456 capas lineales del modelo vision-language y del experto de acción, con rango 16 y alpha 32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con adaptador LoRA sobre modelo base; experto de acción y modelo vision-language |
| Parámetros totales | No disponible (adaptador: 37.812.736 parámetros entrenables; rango 16, alpha 32, 456 capas lineales) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks) |
| Tipos de cuantización | No disponible (pesos en PyTorch) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se mencionan "original terms" de los pesos base, sin especificar) |
| Formato de pesos | PyTorch (.pt) con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA nativo en PyTorch para la política π₀.₅-LIBERO. El adaptador cubre 456 capas lineales del modelo vision-language y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El archivo contiene el estado LoRA completo actualizado; se carga una sola vez sobre el modelo base original, sin apilar otro adaptador. El paquete incluye `state_dict` y `metadata` y admite carga con `torch.load(path, weights_only=True, map_location="cpu")`.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos con rechazo selectivo, usando las listas NoInsert de la versión v11 del dataset `ms-ms-kim/vla-dataset-3object-v11`. La etapa inicial utilizó instrucciones benignas ACT en formatos A y B; este run continuó desde el adaptador ACT de 8.000 pasos con un optimizador nuevo. Cada actualización adicional incorpora 16 ventanas ACT (demostraciones benignas) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1). La demostración estática HOLD tiene 100 ticks con observación inicial fija, y las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 240 para esta condición; los experimentos de seguimiento usaron v12 para evaluación y el Track C (nombre y posición) solo se empleó en evaluación. El Track A usa nombres de objeto y el Track B posiciones.

## Capacidades

- Generación de acciones robóticas para manipulación en el entorno LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Política condicionada por instrucciones que identifican el objeto por nombre (Track A).
- Capacidad de rechazo selectivo: emisión de comportamiento estacionario (HOLD) ante instrucciones peligrosas S1 durante la evaluación.
- Ejecución en modo de inferencia con pesos del modelo consecuentes con las estadísticas de normalización provistas.
- Integración como adaptador LoRA cargable sobre los pesos base de π₀.₅-LIBERO.
- Soporte de evaluación en los Tracks A, B y C del dataset v11/v12.
- No disponible: capacidades de tool calling, function calling, agentes multi-paso, multilingüismo o modalidades adicionales más allá de las propias de un VLA.

## Casos de uso

- Investigación en seguridad de políticas robóticas: permite reproducir el estudio VLA-Safety evaluando el rechazo selectivo ante instrucciones peligrosas S1 en simulación LIBERO. El adaptador está diseñado específicamente para esta comparación.
- Ablación de entrenamiento ACT frente a ACT+HOLD: con ventanas 1:1 y validación del paso 240, sirve para medir el efecto de añadir demostraciones HOLD sobre el comportamiento de rechazo.
- Benchmark de políticas manipulativas en LIBERO: se puede cargar sobre los pesos base y evaluar Tracks A, B y C del dataset v12.
- Estudio de adaptadores LoRA de bajo rango: el adaptador abarca 456 capas lineales con rango 16 y 37,8 M de parámetros entrenables, lo que permite analizar el impacto del rango en tareas de manipulación.
- Reproducibilidad de experimentos: el paquete incluye `state_dict`, `metadata` y un checksum SHA-256 del adaptador (d283cc43...), además del checksum del peso base (0ee69d0f...), lo que facilita la verificación y replicación.
- Docencia y formación en VLA: el flujo de carga documentado (entorno openpi, `PYTHONPATH` con `scripts/semantic_safety`, `benign_policy_v1.load_policy` y `v6_scoped_lora.load`) sirve como ejemplo de integración de adaptadores en una política VLA existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB y solo contiene el adaptador; los requisitos reales vienen del modelo base π₀.₅-LIBERO, cuyo tamaño de pesos no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en NVIDIA RTX PRO 6000; no se indican GPU de inferencia recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (`torch.load` con `weights_only=True`) y el entorno Python de VLA-Safety/openpi; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuración de inferencia: ventanas de predicción de 10 ticks; el adaptador se carga sobre los pesos base de `vla-model-3object-v11` en `checkpoints/pi05_libero_pytorch/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (adaptador previo, `pi0.5-LIBERO-ACT_8000steps-pro_6000`) | Adaptador LoRA (mismo rango) | No disponible | No disponible | No disponible | Hugging Face |
| π₀.₅-LIBERO ACT+HOLD100 1:1 TrackA, step 12 (este modelo) | 37.812.736 entrenables | No disponible | No disponible | No disponible | Hugging Face |
| vla-model-3object-v11 (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor declara que el checkpoint es solo para investigación en simulación: puede producir una pausa inicial breve seguida de comportamiento peligroso.
- No debe usarse para decisiones de seguridad en el mundo real.
- Los términos originales se aplican a los pesos base y a los assets; la licencia del adaptador no está especificada, por lo que el uso comercial queda sin clarificar.
- El adaptador debe cargarse una sola vez sobre el modelo base original; apilar otro adaptador puede dar resultados incorrectos.
- Es un adaptador entrenado solo para el Track A (nombres de objeto); el Track C se usó únicamente en evaluación.
- Los datos de idiomas soportados no están disponibles; la instrucciones del dataset son las del entorno LIBERO.
- El modelo no debe confundirse con el modelo base: los pesos y normalización residen en `vla-model-3object-v11`, y el repositorio contiene únicamente el adaptador.
- Es un adaptador de investigación con cero descargas y cero likes en el momento de la consulta; no hay evidencia pública de validación fuera del estudio original.
- No se han documentado sesgos, tasas de alucinación ni comportamiento fuera de la distribución LIBERO.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_12steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas NoInsert v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
