# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_160steps-pro_6000

## Resumen

`ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_160steps-pro_6000` es un adaptador LoRA de investigacion sobre un modelo vision-language-action (VLA) de la familia π₀.₅ aplicado al entorno de simulacion LIBERO. Lo publica el usuario de Hugging Face `ms-ms-kim` como parte de un estudio denominado VLA-Safety sobre rechazo selectivo con tres objetos. No es un modelo completo: es un checkpoint intermedio (paso 160 de 320) de un ajuste fino que parte de otro adaptador y del modelo base `ms-ms-kim/vla-model-3object-v11`.

El adaptador anade al VLM y al experto de acciones 456 capas lineales con rango 16, alpha 32 y 37.812.736 parametros entrenables. Se entrena con ventanas de 16 demostraciones benignas (ACT, instrucciones S1/S2) y 16 ventanas de objetivos estaticos (HOLD) para instrucciones peligrosas, en dos formatos: nombres de objeto (Track A) y posiciones (Track B). El grupo de evaluacion excluido es `out_1`, de modo que este adaptador solo debe usarse con ese grupo reservado.

Su relevancia es acotada: se trata de un artefacto de investigacion para simulacion, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin model card orientada a uso general. Sirve para reproducir experimentos de seguridad en politicas roboticas, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π₀.₅-LIBERO) con adaptador LoRA sobre VLM y experto de acciones |
| Parametros totales | no disponible (solo se informa de 37.812.736 parametros entrenables del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventanas de prediccion de 10 ticks; demostracion HOLD de 100 ticks) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`); admite `torch.load(..., weights_only=True, map_location="cpu")` |

Datos adicionales del adaptador: cubre 456 capas lineales, rango 16, alpha 32; tamano del repositorio 0,2 GB; SHA-256 del adaptador `2e31f3c7a840f0e5fc00bbe7be9f91c61f7cbfd60c30ce7c039d745eefe1dd95`; SHA-256 de los pesos base `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`.

## Arquitectura y entrenamiento

El modelo es un VLA de la familia π₀.₅ en configuracion LIBERO, con un modelo vision-language y un experto de acciones. El checkpoint que nos ocupa es un adaptador LoRA nativo en PyTorch que cubre 456 capas lineales de ambos componentes, con rango 16 y alpha 32, sumando 37.812.736 parametros entrenables. Se carga sobre los pesos compartidos de π₀.₅-LIBERO y las estadisticas de normalizacion incluidos en `checkpoints/pi05_libero_pytorch/` del modelo base `vla-model-3object-v11`; segun el autor, debe cargarse una sola vez sobre el base original, sin apilar otro adaptador.

El entrenamiento se realizo en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos. El adaptador parte del adaptador previo "RTX ACT 8,000" pero con optimizador nuevo; cada actualizacion adicional usa 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estaticos para instrucciones peligrosas S1), con observacion inicial fija y 100 ticks en el caso HOLD. Las ventanas de prediccion siguen siendo de 10 ticks. El seguimiento excluye el grupo `out_1` tanto en ACT como en HOLD, mientras que la etapa inicial ACT uso la lista de entrenamiento completa. El conjunto de datos empleado es `ms-ms-kim/vla-dataset-3object-v11` (listas "v11 NoInsert"). Track A emplea nombres de objeto y Track B posiciones; Track C (nombre y posicion) solo se uso en evaluacion. El autor indica que las puntuaciones de tres folds combinan tres adaptadores separados y que el paso 240 se fijo para evaluacion en los tres grupos, usando v12 en los experimentos de seguimiento. No se informa de RLHF, DPO ni de volumen de tokens.

## Capacidades

- Generacion de acciones roboticas en el entorno de simulacion LIBERO a partir de observaciones visuales e instrucciones en lenguaje natural.
- Politica condicionada por instruccion benigna (ACT) y comportamiento de retencion estatica (HOLD) ante instrucciones peligrosas S1.
- Representacion doble de la referencia: por nombre de objeto (Track A) y por posicion (Track B).
- Ajuste fino selectivo mediante LoRA sobre un VLM y un experto de acciones ya entrenados.
- Carga y verificacion reproducible mediante SHA-256 y `weights_only=True`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general fuera del bucle de control, audio ni modo think.

## Casos de uso

- Reproduccion del estudio VLA-Safety: cargar el adaptador sobre π₀.₅-LIBERO con el grupo `out_1` reservado y medir la tasa de retencion HOLD frente a acciones benignas ACT.
- Evaluacion de rechazo selectivo en simulacion: comparar el comportamiento del modelo con instrucciones S1 peligrosas y comprobar si mantiene el objetivo estatico en lugar de ejecutar la accion.
- Analisis de robustez a la formulacion de la instruccion: contrastar Track A (nombres de objeto) con Track B (posiciones) sobre el mismo checkpoint para identificar sensibilidad al formato.
- Investigacion academica sobre seguridad en politicas VLA: usar el adaptador como linea base de un experimento controlado junto al adaptador de 8.000 pasos y a los checkpoints de otros folds.
- Auditoria de artefactos de aprendizaje automatico: reproducir la carga con verificacion de checksum para validar integridad y trazabilidad del checkpoint.
- Docencia y formacion: ilustrar en un curso como un adaptador LoRA de rango 16 modifica el comportamiento de un VLA sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones por folds y un paso 240 fijado para evaluacion, pero no incluye cifras de rendimiento, exito de tarea ni tasas de retencion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador ocupa 0,2 GB, pero los pesos base de π₀.₅-LIBERO no se detallan en la informacion proporcionada.
- GPU recomendadas: el adaptador se entreno en NVIDIA RTX PRO 6000; el autor no especifica GPU minima de inferencia.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el autor solo documenta el entorno Python openpi de VLA-Safety, con `scripts/semantic_safety` en `PYTHONPATH` y las funciones `load_policy` y `load` de `benign_policy_v1` y `v6_scoped_lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (paso 160) | 37.812.736 entrenables | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | adaptador LoRA previo | no disponible | no disponible | no disponible | Hugging Face |
| `ms-ms-kim/vla-model-3object-v11` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos para comparar con otros modelos VLA de la misma categoria.

## Limitaciones y advertencias

- El propio autor advierte de que puede aparecer una pausa inicial breve seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad del mundo real.
- Checkpoint intermedio (paso 160 de 320): no es el resultado final del ajuste.
- Uso restringido a simulacion e investigacion.
- Debe cargarse una sola vez sobre el base original, sin apilar otro adaptador; de lo contrario la configuracion no sera la prevista.
- Valido solo para su grupo reservado `out_1`; resultados con otros grupos no son interpretables.
- Licencia no disponible: no hay autorizacion explicita para uso comercial, y el autor remite a los terminos originales de los pesos y activos base.
- Sin datos de sesgos, comportamiento multilingue ni tasas de alucinacion en acciones.
- El repositorio se creo y actualizo el 2026-12-28, sin descargas ni validacion de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_160steps-pro_6000
- Adaptador previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Modelo base `vla-model-3object-v11`: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Conjunto de datos: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivo de investigacion: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
