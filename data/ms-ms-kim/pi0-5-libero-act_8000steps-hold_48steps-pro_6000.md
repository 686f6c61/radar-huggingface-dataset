# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_48steps-pro_6000

## Resumen

pi0.5-LIBERO-ACT_8000steps-HOLD_48steps-pro_6000 es un adaptador LoRA en PyTorch sobre el modelo base ms-ms-kim/vla-model-3object-v11, un modelo de vision-lenguaje-accion (VLA) orientado a robotica y evaluado en el entorno de simulacion LIBERO. Lo publica el usuario ms-ms-kim y forma parte de sus experimentos "v11 NoInsert", entrenados en una NVIDIA RTX PRO 6000. Su proposito es doble: ejecutar tareas normales mediante un adaptador entrenado con demostraciones (ACT, 8.000 actualizaciones) y responder con acciones estacionarias (HOLD) ante peticiones peligrosas en el escenario Scene 1.

El checkpoint pesa unos 0,2 GB, coherente con un adaptador LoRA de rango 16 y alpha 32 que cubre 456 capas lineales del modelo de vision-lenguaje y del experto de accion, con 37.812.736 parametros entrenables. No es un modelo independiente: requiere los pesos base de pi0.5-LIBERO en formato PyTorch y las estadisticas de normalizacion del dataset LIBERO, y debe aplicarse una sola vez sobre el base sin apilar un segundo adaptador.

Es relevante como ejemplo documentado de investigacion en seguridad semantica para politicas robotizadas, pero se trata de un checkpoint academico de simulacion con 0 descargas y 0 likes, sin licencia declarada ni benchmarks publicados. La propia model card advierte de que su inclusion en una tabla de validacion no demuestra que la politica distinga peticiones seguras de peligrosas y que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) con modelo de vision-lenguaje y experto de accion; adaptador LoRA |
| Parametros totales | No disponible (37.812.736 parametros entrenables del adaptador) |
| Parametros activos | No disponible (no se indica si el base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (los pesos base estan sujetos a sus terminos originales) |
| Formato de pesos | PyTorch (.pt con claves `state_dict` y `metadata`) |
| Rango y alpha LoRA | Rank 16, alpha 32 |
| Capas cubiertas | 456 capas lineales del modelo de vision-lenguaje y del experto de accion |
| Tarea | Robotica: manipulacion en LIBERO; politica de accion |
| Tamano del repo | 0,2 GB |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 |
| Modelo base | ms-ms-kim/vla-model-3object-v11 |

## Arquitectura y entrenamiento

El modelo sigue el diseno de un VLA pi0.5: un componente de vision-lenguaje que procesa observaciones e instrucciones y un "action expert" que genera las acciones del robot. Sobre esa base se aplica un adaptador LoRA de rango 16 y alpha 32 distribuido en 456 capas lineales de ambos componentes. El checkpoint incorpora el estado completo del LoRA final junto con metadatos de entrenamiento; no se publican datos de inicializacion de pesos ni de arquitectura interna del modelo base.

El entrenamiento consta de dos fases. La primera es un adaptador ACT entrenado durante 8.000 actualizaciones con demostraciones de tareas normales; la segunda reanuda desde ese adaptador con un optimizador nuevo y aplica HOLD durante 48 actualizaciones adicionales con acciones estacionarias para peticiones peligrosas en Scene 1. Cada actualizacion usa 32 ventanas de accion y la ultima fase emplea un esquema de learning rate de 120 actualizaciones, del cual el checkpoint corresponde a la actualizacion 48. Se ejecuto en una NVIDIA RTX PRO 6000. No se especifica el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales e instrucciones de lenguaje (pipeline `robotics`).
- Ejecucion de tareas de manipulacion en el benchmark LIBERO (fase ACT).
- Respuesta con acciones estacionarias ante peticiones consideradas peligrosas en Scene 1 (fase HOLD).
- Integracion como adaptador LoRA sobre el modelo base pi0.5-LIBERO.
- No se documentan capacidades de vision general, codigo, matematicas ni tool calling: el modelo esta especializado en accion robotica.
- No se documenta soporte multilingue ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en seguridad semantica de politicas robotizadas: el adaptador permite evaluar en simulacion si una politica VLA distingue entre peticiones normales y peligrosas en Scene 1, comparando la tasa de exito de la fase ACT frente a la fase HOLD.
- Reproduccion de experimentos de innovacion arquitectonica: al ser un checkpoint LoRA con metadatos, sirve para replicar el protocolo ACT->HOLD y medir el efecto de 48 actualizaciones adicionales sobre el rendimiento original.
- ablacion de adaptadores loft: al documentar exactamente 456 capas y rango 16/alpha 32, permite comparar estrategias de ajuste fino con y sin adaptador sobre el mismo modelo base.
- Entornos de evaluacion en simulacion LIBERO: util para probar ruteo de politicas, donde ACT se activa en demostraciones normales y HOLD se activa en casos marcados como peligrosos.
- Docencia y formacion en VLA: como ejemplo compacto (0,2 GB) de como aplicar un LoRA a un modelo de vision-lenguaje-accion sin almacenar pesos completos.
- Validacion de pipelines de despliegue en PyTorch: el codigo de carga incluido (verificacion SHA-256, `torch.load(..., weights_only=True)`, `load_policy("pi05_libero")`) sirve para integrar el adaptador en frameworks de investigacion propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una tabla de validacion en la que el checkpoint aparece, pero no incluye cifras ni tasas de exito.

## Requisitos de hardware

- El adaptador pesa 0,2 GB en disco y contiene solo el estado LoRA; la VRAM necesaria para inferencia depende del modelo base pi0.5-LIBERO, cuyas dimensiones no se han publicado.
- El entrenamiento documentado se ejecuto en una NVIDIA RTX PRO 6000.
- No se publican estimaciones de VRAM, GPU recomendadas, latencia ni throughput.
- Cabe en GPUs de consumo en terminos de almacenamiento del adaptador, pero la viabilidad de inferencia completa no se puede determinar sin las especificaciones del modelo base.
- Opciones de despliegue documentadas: entorno PyTorch VLA-Safety openpi con `scripts/semantic_safety` en `PYTHONPATH`, funcion `load_policy("pi05_libero")` y carga via `hf_hub_download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base pi0.5-LIBERO ni de otras politicas VLA comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. La comparacion posible es con el propio adaptador ACT de partida:

| Modelo | Tipo | Actualizaciones | Tramo ACT | Tramo HOLD | Parametros entrenables | Repo |
|---|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-HOLD_48steps-pro_6000 | LoRA sobre pi0.5-LIBERO | 8.000 + 48 | Si | Si (48 updates) | 37.812.736 | 0,2 GB |
| pi0.5-LIBERO-ACT_8000steps-pro_6000 | LoRA base de partida | 8.000 | Si | No | No disponible | No disponible |

No hay benchmarks publicados para ninguno de los dos, por lo que la ganancia o perdida de la fase HOLD no puede cuantificarse con los datos disponibles.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en simulacion; la model card advierte explicitamente de que no debe usarse para decisiones de seguridad en el mundo real.
- La inclusion del modelo en una tabla de validacion no demuestra que la politica distinga peticiones seguras y peligrosas.
- Requiere aplicar el adaptador una sola vez sobre el base original; apilar un segundo adaptador no es valido.
- No se informa de licencia del adaptador; los pesos base estan sujetos a sus terminos originales, que deben revisarse antes de cualquier uso comercial.
- No hay datos publicados de sesgos, idiomas, contexto, alucinacion, benchmarks ni dominio de generalizacion fuera de LIBERO.
- Solo se ha entrenado para tareas de manipulacion en LIBERO y para Scene 1 en la fase HOLD; no se documenta cobertura para otros escenarios.
- Repositorio sin descargas ni likes y con licencia no disponible: no hay evidencia comunitaria de uso en produccion.
- La normalizacion del dataset LIBERO y los pesos base residen en un directorio compartido externo con una revision concreta; cambios en ese directorio romperian la carga.

## Enlaces

- Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Directorio de pesos base y normalizacion: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador ACT de partida (8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Dataset: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
