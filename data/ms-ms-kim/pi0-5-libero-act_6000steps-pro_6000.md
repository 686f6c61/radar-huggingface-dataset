# ms-ms-kim/pi0.5-LIBERO-ACT_6000steps-pro_6000

## Resumen
ms-ms-kim/pi0.5-LIBERO-ACT_6000steps-pro_6000 es un adaptador LoRA de tipo vision-language-action (VLA) construido sobre el modelo base ms-ms-kim/vla-model-3object-v11, una variante de π₀.₅-LIBERO para el benchmark de manipulacion robotica LIBERO. El checkpoint corresponde a la actualizacion 6.000 de una etapa de entrenamiento con planificador de tasa de aprendizaje de 8.000 actualizaciones, ejecutada en una NVIDIA RTX PRO 6000 por el autor ms-ms-kim.

El adaptador se centra en una tarea concreta: la politica ACT (ejecucion de tareas normales) frente a HOLD (acciones estacionarias ante peticiones peligrosas en la escena 1). Al ser un LoRA sobre un VLM mas un action expert, el repo ocupa solo 0,2 GB y requiere los pesos base compartidos y las estadisticas de normalizacion de LIBERO para funcionar.

Su relevancia es acotada: se trata de un checkpoint de investigacion en simulacion, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLM + action expert) con adaptadores LoRA |
| Parametros totales | no disponible (adaptador: 37.812.736 parametros entrenables; pesos base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los pesos base se rigen por sus terminos originales) |
| Formato de pesos | checkpoint PyTorch nativo (.pt) con claves `state_dict` y `metadata` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre π₀.₅-LIBERO, una politica vision-language-action que combina un modelo de vision-lenguaje con un modulo action expert encargado de producir las acciones del robot. El adaptador cubre 456 capas lineales repartidas entre el VLM y el action expert, con rango 16, alpha 32 y 37.812.736 parametros entrenables. El archivo publicado contiene unicamente el estado LoRA y los metadatos de entrenamiento; los pesos base y las estadisticas de normalizacion de LIBERO residen en el directorio base compartido `base/pi05_libero_pytorch` del repositorio ms-ms-kim/vla-model-3object-v11 (SHA-256 del modelo base: `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).

El entrenamiento se realizo en el marco del experimento v11 NoInsert sobre una NVIDIA RTX PRO 6000, con 32 ventanas de accion por actualizacion. El checkpoint corresponde a la actualizacion 6.000 de una etapa cuya tasa de aprendizaje se planifica a lo largo de 8.000 actualizaciones. ACT se entrena con demostraciones normales de tarea y HOLD con acciones estacionarias ante peticiones peligrosas en la escena 1. Los datos proceden del dataset ms-ms-kim/vla-dataset-3object-v11. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de acciones roboticas en simulacion LIBERO a partir de observaciones visuales y de lenguaje (politica vision-language-action).
- Ejecucion de tareas de manipulacion mediante la politica ACT entrenada con demostraciones normales.
- Respuesta con acciones estacionarias (HOLD) ante peticiones marcadas como peligrosas en la escena 1.
- Carga e inspeccion del checkpoint mediante `torch.load(path, map_location="cpu", weights_only=True)`.
- Integracion con el entorno PyTorch openpi de VLA-Safety, con `scripts/semantic_safety` en `PYTHONPATH`.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision general, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Investigacion academica en politicas VLA: el adaptador permite reproducir la actualizacion 6.000 del experimento v11 NoInsert sobre el modelo base π₀.₅-LIBERO, util para comparar curvas de entrenamiento en LIBERO.
- Evaluacion de seguridad semantica en simulacion: el par ACT/HOLD permite medir si la politica conserva la capacidad de detenerse ante peticiones peligrosas en la escena 1 tras el ajuste fino.
- Ablaciones de adaptadores LoRA: al cubrir 456 capas lineales con rango 16 y alpha 32, sirve como referencia cuantificada (37,8 M de parametros entrenables) frente a otros experimentos con distintas configuraciones de rango o inicializacion.
- Reproducibilidad de checkpoints: el autor publica hashes SHA-256 del adaptador (`0a6b317a285cfc70379306f2ad7ecaecf8f6c9c16c2d4d09d2370b61f2d8cd66`) y del modelo base, lo que permite verificacion end-to-end en pipelines de investigacion.
- Analisis de transferencia desde el VLM al action expert: al exponer `metadata` junto con `state_dict`, facilita estudiar que capas se adaptaron y con que magnitud en cada modulo.
- Comparacion entre etapas de entrenamiento: al estar asociado a una etapa con planificador de 8.000 actualizaciones, el checkpoint en el paso 6.000 permite situar el rendimiento en un punto intermedio (75 % del plan) frente al checkpoint final.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que la inclusion del checkpoint en una tabla de validacion del proyecto no demuestra que la politica distinga entre peticiones seguras y peligrosas.

## Requisitos de hardware
- Tamano del repo: 0,2 GB; el adaptador LoRA es el archivo principal, pero requiere descargar los pesos base del directorio compartido del repositorio ms-ms-kim/vla-model-3object-v11, cuyo tamano no se indica en la informacion disponible.
- Entrenamiento de referencia: NVIDIA RTX PRO 6000, segun la model card.
- VRAM estimada para inferencia: no disponible (depende del tamano de los pesos base de π₀.₅-LIBERO, no publicado aqui).
- GPU recomendadas: no disponibles; el unico dato aportado es la RTX PRO 6000 usada para entrenar.
- Encaje en GPU de consumo: no se puede confirmar con los datos disponibles.
- Opciones de despliegue: entorno PyTorch openpi de VLA-Safety con funciones `load_policy` y `load` de `benign_policy_v1` y `v6_scoped_lora`; soporte para vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_6000steps-pro_6000 | Adaptador LoRA VLA (ACT/HOLD) | 37,8 M entrenables (base no disponible) | no disponible | no disponible | Hugging Face (repo de 0,2 GB) |
| ms-ms-kim/vla-model-3object-v11 | Modelo base VLA | no disponible | no disponible | no disponible | Hugging Face (directorio base compartido) |
| Otras variantes π₀.₅-LIBERO o VLA de manipulacion | VLA | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes para comparar parametros, contexto, rendimiento o licencia frente a alternativas de la misma categoria.

## Limitaciones y advertencias
- Checkpoint de investigacion en simulacion: el autor advierte explicitamente de que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusion en una tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas; el HOLD solo se entrena para la escena 1.
- Es un adaptador LoRA: no funciona de forma autonoma; necesita los pesos base y las estadisticas de normalizacion de LIBERO del directorio compartido, sujetos a sus terminos originales.
- Licencia no disponible en la informacion proporcionada; antes de cualquier uso comercial hay que verificar los terminos de los pesos base de π₀.₅-LIBERO.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinacion ni limites de contexto.
- Estado de publicacion precario: 0 descargas y 0 likes en el momento de la consulta, lo que limita disponibilidad de referencias y soporte de terceros.
- Requiere un entorno de ejecucion especifico (openpi PyTorch de VLA-Safety con el módulo `scripts/semantic_safety`), lo que anade dependencias de proyecto mas alla de Hugging Face.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_6000steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio base shared (pesos y estadisticas LIBERO): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
