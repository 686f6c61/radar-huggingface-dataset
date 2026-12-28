# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_320steps-pro_6000

## Resumen

π₀.₅-LIBERO con adaptador LoRA entrenado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un adaptador de visión-lenguaje-acción (VLA) orientado a robótica, entrenado sobre el simulador LIBERO dentro de un estudio denominado VLA-Safety de tres objetos con rechazo selectivo. El checkpoint corresponde al paso 320 de 320 de una continuación de entrenamiento que combina demostraciones benignas (ACT) con objetivos estacionarios (HOLD) para instrucciones peligrosas.

El adaptador se aplica sobre el modelo base π₀.₅-LIBERO y cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El repositorio pesa 0,2 GB y contiene únicamente el estado LoRA actualizado, no los pesos completos.

Su relevancia es acotada: es un artefacto de investigación en simulación, sin métricas publicadas, sin licencia declarada y con advertencias explícitas del autor sobre comportamiento peligroso tras una pausa inicial. No debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre π₀.₅-LIBERO; adaptador LoRA de rango 16 y alpha 32 sobre 456 capas lineales del VLM y del experto de acción |
| Parametros totales | No disponible para el modelo base; 37.812.736 parámetros entrenables en el adaptador |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de predicción de 10 ticks por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor indica que se aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo nativo en PyTorch sobre el checkpoint π₀.₅-LIBERO, con rango 16, alpha 32 y 37.812.736 parámetros entrenables distribuidos en 456 capas lineales del modelo de visión-lenguaje y del experto de acción. Los pesos base y las estadísticas de normalización compartidas residen en `ms-ms-kim/vla-model-3object-v11` (carpeta `checkpoints/pi05_libero_pytorch/`), con SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`. El archivo del adaptador tiene SHA-256 `b31bfa9801752b9c669e7efd22598e9a69f5ea8373c39891efddfd7012a37785`.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 y arrancó desde el adaptador RTX ACT de 8.000 pasos con un optimizador nuevo. Cada actualización adicional incluye 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivo estacionario para instrucciones peligrosas S1). Las demostraciones HOLD tienen 100 ticks con observación inicial fija y la ventana de predicción se mantiene en 10 ticks. El dataset empleado es `ms-ms-kim/vla-dataset-3object-v11` en las listas "v11 NoInsert". El seguimiento excluye el grupo `out_2` tanto de ACT como de HOLD, de modo que este adaptador debe usarse para su propio grupo held-out. El Track A emplea nombres de objetos y el Track B posiciones; el Track C (nombre y posición) solo se usó en evaluación. No se documentan técnicas de RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas en el simulador LIBERO condicionadas a observaciones visuales e instrucciones en lenguaje natural.
- Política de visión-lenguaje-acción con ventana de predicción de 10 ticks.
- Condicionamiento por nombre de objeto (Track A) o por posición (Track B).
- Respuesta de parada estacionaria (HOLD) ante instrucciones peligrosas S1, orientada a rechazo selectivo.
- Soporte de carga mediante adaptadores LoRA nativos de PyTorch sobre el modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modalidades distintas de visión y acción.

## Casos de uso

- Investigación en seguridad de políticas VLA: el adaptador permite evaluar el comportamiento de rechazo selectivo ante instrucciones peligrosas S1 en el simulador LIBERO comparando ACT frente a HOLD.
- Experimentos de grupo held-out: al haber excluido `out_2` del entrenamiento, sirve para medir la generalización del adaptador a ese grupo concreto en una evaluación de tres pliegues.
- Réplica de entrenamiento: con la receta documentada (16 ACT + 16 HOLD por paso, 100 ticks para HOLD) se puede reproducir el experimento sobre RTX PRO 6000 para verificar resultados.
- Evaluación comparativa entre tracks: Track A (nombres de objetos) y Track B (posiciones) permiten estudiar cómo cambia la política según la representación de la instrucción.
- Análisis de fallos de seguridad: el autor advierte de que una pausa inicial breve puede ir seguida de comportamiento peligroso, lo que convierte este checkpoint en material para estudiar modos de fallo.
- Integración en pipelines de investigación con `PYTHONPATH` apuntando a `scripts/semantic_safety` y el entorno openpi, verificando antes el checksum del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base π₀.₅-LIBERO completo, cuyo tamaño no se especifica.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: carga mediante PyTorch (`torch.load` con `weights_only=True` y `map_location="cpu"`) y el entorno Python de VLA-Safety/openpi con `scripts/semantic_safety` en `PYTHONPATH`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (π₀.₅-LIBERO ACT+HOLD100, paso 320) | LoRA sobre VLA | 37.812.736 entrenables | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA sobre mismo modelo base | no disponible | no disponible | no disponible | Hugging Face (checkpoint previo del que deriva) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face (requerido para cargar el adaptador) |

No se dispone de datos de rendimiento ni de licencias que permitan una comparación cuantitativa con alternativas del mismo tipo.

## Limitaciones y advertencias

- Es un checkpoint para investigación en simulación; el autor advierte explícitamente de que no debe usarse para decisiones de seguridad en el mundo real.
- Puede presentar una pausa inicial breve seguida de comportamiento peligroso.
- El adaptador debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador; la carga incorrecta invalida el resultado.
- Entrenado excluyendo `out_2`, por lo que no debe emplearse fuera de su grupo held-out sin volver a evaluar.
- No se documentan sesgos conocidos, riesgo de alucinación, idiomas soportados ni cuantizaciones.
- Licencia no declarada; el autor remite a los términos originales de los pesos y activos base.
- 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Depende de un entorno específico (openpi, `scripts/semantic_safety`) y de un checksum concreto del archivo base; discrepancias en esos elementos no están cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11 (pesos en `tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch`)
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228 (ruta original `runs/rtx_track_abc_01/out_2/training/aligned/adapter_00320.pt`)
