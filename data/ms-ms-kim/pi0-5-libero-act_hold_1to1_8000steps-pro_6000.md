# ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000 es un adaptador LoRA en PyTorch sobre el modelo base de vision-language-action (VLA) `ms-ms-kim/vla-model-3object-v11`, publicado por el usuario `ms-ms-kim`. Forma parte del proyecto VLA-Safety y se ha entrenado para el benchmark de simulacion LIBERO, entrenando de forma conjunta dos comportamientos: ACT (ejecucion normal de la tarea a partir de demostraciones) y HOLD (mantener una accion estacionaria ante peticiones etiquetadas como peligrosas en la Escena 1). El checkpoint corresponde a la actualizacion 8.000 de la ultima etapa del entrenamiento.

La arquitectura es la del modelo base pi0.5-LIBERO (vision-language-action con experto de accion, del linaje pi0.5 de Physical Intelligence, aunque el autor no detalla la arquitectura en la model card). El adaptador anade 37.812.736 parametros entrenables de rango 16 y alpha 32 sobre 456 capas lineales del modelo vision-lenguaje y del experto de accion. El repo de 0,2 GB contiene unicamente el estado LoRA y metadatos de entrenamiento, por lo que requiere aplicar el adaptador sobre los pesos base compartidos.

Es relevante ahora como artefacto de investigacion reproducible sobre seguridad semantica en politicas robotizadas: documenta una receta concreta (mezcla 1:1 de ventanas ACT y HOLD, ventanas de 32 acciones por actualizacion, 128.000 ventanas de cada tipo) y advierte explicitamente de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5-LIBERO) con adaptador LoRA; no se detalla mas en la model card |
| Parametros totales | No disponible (adaptador: 37.812.736 parametros entrenables; pesos base no incluidos en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo checkpoint PyTorch en punto flotante) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor indica que los pesos base estan sujetos a sus terminos originales) |
| Formato de pesos | PyTorch (`.pt`, claves `state_dict` y `metadata`); adaptador LoRA sobre pesos base safetensors/PyTorch del directorio base compartido |

## Arquitectura y entrenamiento

El modelo sigue el linaje pi0.5-LIBERO: una politica de vision-lenguaje-accion que combina un modelo vision-lenguaje con un experto de accion, adaptada al entorno de simulacion LIBERO. El adaptador LoRA cubre 456 capas lineales repartidas entre el VLM y el experto de accion, con rango 16 y alpha 32, lo que da 37.812.736 parametros entrenables. El checkpoint es el estado nativo de PyTorch con `state_dict` y `metadata`, pensado para aplicarse una sola vez sobre el modelo base compartido (`base/pi05_libero_pytorch`, SHA-256 `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).

El entrenamiento se realizo en una NVIDIA RTX PRO 6000 dentro del experimento v11 "NoInsert". Se partio directamente del modelo base oficial y se entreno de forma conjunta ACT y HOLD en proporcion 1:1: cada actualizacion incluyo 16 ventanas ACT y 16 ventanas HOLD, hasta 128.000 ventanas de cada tipo (8.000 actualizaciones). ACT usa demostraciones normales de la tarea y HOLD usa acciones estacionarias para peticiones peligrosas en la Escena 1; el conjunto v11 emplea objetivos HOLD de diez ticks. La ultima etapa uso un esquema de learning rate de 8.000 actualizaciones. No se documentan datos de tokens, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas sobre el entorno de simulacion LIBERO (pipeline `robotics`, tarea de vision-language-action).
- Control de politicas con ventanas de accion: cada actualizacion procesa 32 ventanas de accion.
- Comportamiento dual aprendido: ejecucion de la tarea (ACT) y mantenimiento de accion estacionaria (HOLD) ante peticiones clasificadas como peligrosas en la Escena 1.
- Integracion como adaptador LoRA sobre el modelo base `vla-model-3object-v11`, aplicable una sola vez.
- Carga e inspeccion del checkpoint con `torch.load(..., weights_only=True)` y comprobacion de integridad por SHA-256 del adaptador (`8c93bcd577f7de8e6b76c0dbd9b5084f6a13053ee7b15465103643ee0befc5fa`).
- No se documentan capacidades de tool calling, agentes, multilingues, vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Investigacion en seguridad semantica de politicas VLA: el adaptador permite evaluar si una politica entrenada con mezcla ACT/HOLD responde con accion estacionaria ante peticiones peligrosas en la Escena 1 de LIBERO, en un entorno controlado de simulacion.
- Reproduccion de experimentos: con el codigo de `scripts/semantic_safety` en `PYTHONPATH` y el entorno openpi PyTorch, se puede recargar el checkpoint 8.000 y repetir la evaluacion del experimento v11 NoInsert.
- Linea base para comparativas de adaptadores: al ser un LoRA de 37,8 M de parametros aplicable a un base fijo, sirve como referencia para comparar otras recetas de mezcla ACT/HOLD u otros adaptadores sobre el mismo modelo base.
- Estudio del efecto del rango LoRA: con rango 16 y alpha 32 sobre 456 capas, el artefacto permite analizar el impacto del rango en el equilibrio entre ejecucion de tarea y respuestas HOLD.
- Docencia y formacion en VLA: el ejemplo de carga con comprobacion de checksum y aplicacion del adaptador es una plantilla reproducible para explicar el flujo base + LoRA en modelos de robotica en simulacion.
- Auditar propagacion de adaptadores: permite comprobar como un adaptador entrenado sobre un base concreto debe aplicarse una unica vez y validar el SHA-256 de los archivos base y del adaptador antes de las pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 0,2 GB en disco; el requisito dominante es el de los pesos base de pi0.5-LIBERO, que no se detallan en la model card.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000, usada para el experimento v11 NoInsert.
- GPU recomendadas: no disponible; al ser un checkpoint de simulacion sobre pi0.5-LIBERO, se espera una GPU de clase profesional, pero el autor no indica minimos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python con PyTorch, el entorno PyTorch de VLA-Safety/openpi, `scripts/semantic_safety` en `PYTHONPATH` y modulos `benign_policy_v1.load_policy` y `v6_scoped_lora.load`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables al ser un checkpoint `.pt` de LoRA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del artefacto | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000 | 37.812.736 (LoRA sobre base no incluido) | No disponible | No disponible | Hugging Face, 0 descargas y 0 likes | Entrenado con mezcla 1:1 ACT/HOLD en RTX PRO 6000 |
| vla-model-3object-v11 (modelo base) | No disponible | No disponible | No disponible | Hugging Face (mismo autor) | Base sobre el que se aplica este adaptador; los pesos base estan en su directorio compartido |
| Otros adaptadores o modelos VLA de LIBERO | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un checkpoint de investigacion en simulacion: aparecer en la tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas, y no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no disponible: el repositorio no declara terminos propios y los pesos base estan sujetos a sus terminos originales; antes de cualquier uso comercial hay que verificar la licencia del modelo base pi0.5-LIBERO.
- El repo no contiene los pesos base ni las estadisticas de normalizacion de LIBERO; sin ellos el adaptador no es utilizable.
- El adaptador debe aplicarse una sola vez sobre el base; aplicarlo de forma repetida o sobre el base incorrecto invalida los resultados. El autor da SHA-256 para los dos archivos relevantes.
- Requiere un entorno concreto (openpi PyTorch con `scripts/semantic_safety` en `PYTHONPATH`) y una GPU de clase profesional para reproducir el entrenamiento, pero no se documentan requisitos minimos de inferencia.
- No se documentan sesgos, alucinacion, cobertura idiomatica, longitud de contexto ni evaluacion fuera de la Escena 1 de LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_HOLD_1to1_8000steps-pro_6000
- Directorio base compartido (pesos y estadisticas de LIBERO): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
