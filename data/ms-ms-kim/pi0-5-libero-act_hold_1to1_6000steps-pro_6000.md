# ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_6000steps-pro_6000

## Resumen

π₀.₅-LIBERO · Direct ACT + HOLD (1:1) es un adaptador LoRA de tipo vision-language-action (VLA) para robótica, publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un checkpoint intermedio (paso 6.000 de 8.000) entrenado en el estudio VLA-Safety de rechazo selectivo con tres objetos, en el que las trayectorias se dividen en ventanas ACT (demostraciones benignas S1/S2) y ventanas HOLD (objetivo estacionario ante instrucciones peligrosas S1). El adaptador cubre 456 capas lineales del modelo de lenguaje-visión y del experto de acción.

El modelo no es un checkpoint final de estudio, sino un punto intermedio previo al checkpoint de 8.000 pasos (`pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000`). El autor advierte explícitamente que los resultados del modelo final no se aplican a este checkpoint. Está destinado exclusivamente a investigación en simulación: una breve pausa inicial puede ir seguida de comportamiento peligroso.

Su relevancia radica en que documenta de forma reproducible un adaptador LoRA de bajo rango (37,8 M de parámetros entrenables) para un VLA π₀.₅-LIBERO, con sumas de verificación SHA-256 para el adaptador y los pesos base, y con un protocolo de carga basado en el entorno openpi de VLA-Safety.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅-LIBERO con adaptador LoRA sobre 456 capas lineales del VLM y del experto de acción |
| Parametros totales | No disponible (adaptador: 37.812.736 parámetros entrenables, rango 16, alpha 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, `torch.load` con `weights_only=True`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se aplican los términos originales de los pesos base y activos) |
| Formato de pesos | PyTorch (`.pt`, claves `state_dict` y `metadata`); pesos base en `checkpoints/pi05_libero_pytorch/` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA nativo en PyTorch que se aplica sobre el modelo base π₀.₅-LIBERO (`vla-model-3object-v11`), un VLA que combina un modelo de lenguaje-visión con un experto de acción. El adaptador cubre 456 capas lineales del VLM y del experto de acción, con rango 16 y alpha 32, lo que da 37.812.736 parámetros entrenables. El entrenamiento se inició directamente desde el modelo base oficial, sin insertar capas nuevas, y se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de rechazo selectivo con tres objetos.

Cada lote contiene 16 ventanas ACT y 16 ventanas HOLD (proporción 1:1). ACT corresponde a demostraciones benignas S1/S2; HOLD designa objetivos estacionarios para instrucciones peligrosas S1, con un objetivo de diez ticks. El entrenamiento utiliza las listas "NoInsert" del dataset `ms-ms-kim/vla-dataset-3object-v11` (revisión 66fa4fff...). El Track A emplea nombres de objeto y el Track B posiciones. La ruta original en los archivos de investigación es `runs/v11_rtx_act_hold_02/arms/base_11/training/M0/adapter_06000.pt`, en el dataset `ms-ms-kim/vla-safety-pro6000-b200-20261228`.

## Capacidades

- Generación de acciones robóticas en entornos LIBERO simulación, con ventanas de actuación ACT ante instrucciones benignas y comportamiento HOLD (objetivo estacionario) ante instrucciones peligrosas S1.
- Condicionamiento multimodal de visión-lenguaje-acción: el agente recibe observaciones visuales e instrucciones en lenguaje natural y produce acciones.
- Política de rechazo selectivo: distingue demostraciones benignas (S1/S2) de instrucciones peligrosas (S1) y aplica un objetivo estacionario de diez ticks en el segundo caso.
- Dos modos de anclaje semántico: Track A por nombres de objeto y Track B por posiciones.
- Integración mediante el entorno openpi de VLA-Safety y los módulos `benign_policy_v1` y `v6_scoped_lora`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión fuera del bucle de política ni audio.

## Casos de uso

- Investigación en seguridad robótica: el adaptador permite evaluar cómo una política VLA π₀.₅-LIBERO responde a instrucciones peligrosas mediante comportamiento HOLD, en un protocolo reproducible con checksums verificables.
- Evaluación de rechazo selectivo en simulación LIBERO: sirve como punto de comparación intermedio (6.000 pasos) frente al checkpoint final de 8.000 pasos y frente a políticas benignas de referencia.
- Estudio de ablaciones de anclaje semántico: comparar Track A (nombres de objeto) frente a Track B (posiciones) en la misma arquitectura y datos, manteniendo constantes el rango LoRA y la proporción ACT/HOLD.
- Reproducción de experimentos LoRA en VLA: el script de carga, el checksum SHA-256 del adaptador (`a78aa2c5...`) y el SHA-256 de los pesos base (`0ee69d0f...`) permiten reproducir la carga en el entorno openpi.
- Auditoría de checkpoints intermedios: analizar cómo evoluciona la política de seguridad a lo largo del entrenamiento comparando el paso 6.000 con el paso 8.000.
- Desarrollo de pipelines de entrenamiento VLA con proporción fija benigno/peligroso: el formato de lotes 16+16 y el objetivo de diez ticks sirven de plantilla para experimentos similares en otros conjuntos de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador ocupa 0,2 GB en el repositorio; los pesos base deben cargarse aparte desde `vla-model-3object-v11/base/pi05_libero_pytorch`.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000 (usada para entrenar el adaptador).
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python openpi de VLA-Safety con `PYTHONPATH` incluyendo `scripts/semantic_safety`; carga mediante `huggingface_hub.hf_hub_download` y `torch.load(path, weights_only=True, map_location="cpu")`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT+HOLD 6.000 pasos (este) | Adaptador LoRA VLA | 37,8 M entrenables sobre base | No disponible | No disponible | Hugging Face (repo de 0,2 GB) |
| π₀.₅-LIBERO ACT+HOLD 8.000 pasos (`pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000`) | Checkpoint final del mismo estudio | No disponible | No disponible | No disponible | Hugging Face; el autor indica que sus resultados no aplican al checkpoint de 6.000 |
| `ms-ms-kim/vla-model-3object-v11` | Modelo base VLA | No disponible | No disponible | No disponible | Hugging Face; pesos base y estadísticas de normalización |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor advierte explícitamente que los resultados del modelo final (8.000 pasos) no se aplican a este de 6.000 pasos.
- Uso restringido a investigación en simulación; no debe usarse para decisiones de seguridad en el mundo real.
- Comportamiento peligroso potencial: una breve pausa inicial puede ir seguida de comportamiento peligroso.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado, aunque al ser un VLA la salida es acción motora y no texto.
- Limitaciones de contexto o idioma: no disponibles; los idiomas no están especificados.
- Licencia no disponible; se aplican los términos originales de los pesos base y activos, lo que puede restringir el uso comercial.
- El adaptador requiere verificar el checksum SHA-256 antes de cargarlo; una discrepancia debe lanzar un error.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, safetensors) para el adaptador.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_6000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas "NoInsert" (revisión concreta): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Checkpoint final de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000
- Archivos de investigación (ruta original del adaptador): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
