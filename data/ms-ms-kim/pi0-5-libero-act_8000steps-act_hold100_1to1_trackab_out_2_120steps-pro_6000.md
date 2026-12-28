# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_120steps-pro_6000

## Resumen

El repositorio `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_120steps-pro_6000` es un adaptador LoRA sobre el modelo vision-language-action π₀.₅-LIBERO, publicado por el usuario ms-ms-kim dentro de un estudio de seguridad denominado VLA-Safety sobre rechazo selectivo con tres objetos. No es un modelo base completo, sino un checkpoint intermedio (paso 120 de 320) de una etapa de ajuste fino que combina demostraciones benignas (ACT) con objetivos estacionarios (HOLD) para instrucciones peligrosas.

El adaptador se entrenó sobre el modelo base `ms-ms-kim/vla-model-3object-v11` y utiliza el dataset `ms-ms-kim/vla-dataset-3object-v11`, con listas de entrenamiento "NoInsert" v11. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 y el repositorio ocupa 0,2 GB, lo que corresponde únicamente a los pesos del adaptador, no a los pesos del modelo base.

Su relevancia es metodológica: documenta cómo se comporta una política robótica cuando se le añade un modo de retención (HOLD) ante instrucciones peligrosas, y evalúa la generalización a un grupo held-out (`out_2`) que se excluyó del entrenamiento posterior. El propio autor advierte que el checkpoint es para investigación en simulación y que puede mostrar comportamiento peligroso tras una pausa inicial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) basada en π₀.₅ con adaptador LoRA sobre el modelo de visión-lenguaje y el action expert |
| Parámetros totales | no disponible para el modelo base; el adaptador tiene 37.812.736 parámetros entrenables |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | PyTorch `.pt` con claves `state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True, map_location="cpu")` |

## Arquitectura y entrenamiento

El sistema es un modelo vision-language-action (VLA) de la familia π₀.₅-LIBERO orientado a control robótico. Sobre la red de visión-lenguaje y el action expert se aplica un adaptador LoRA nativo en PyTorch que cubre 456 capas lineales, con rango 16, alfa 32 y 37.812.736 parámetros entrenables. Las ventanas de predicción de acciones son de 10 ticks.

El entrenamiento parte de un adaptador previo de 8.000 pasos (etapa inicial con instrucciones ACT benignas en los formatos A y B) y continúa con un optimizador nuevo. Cada actualización posterior combina 16 ventanas ACT y 16 ventanas HOLD; las demostraciones HOLD son estáticas, de 100 ticks, con observación inicial fija. El seguimiento excluye el grupo `out_2` tanto de ACT como de HOLD, de modo que ese grupo queda como held-out para este adaptador. Track A identifica objetos por nombre y Track B por posición; Track C (nombre y posición) solo se empleó en evaluación. La etapa inicial usó la lista completa de entrenamiento, y el paso 240 se fijó como referencia de evaluación para los tres grupos.

## Capacidades

- Generación de acciones robóticas a partir de instrucciones en lenguaje y observaciones visuales en el entorno LIBERO.
- Ejecución de políticas benignas (ACT) conforme a instrucciones S1/S2.
- Modo HOLD: retención estacionaria ante instrucciones peligrosas S1, con una ventana estática de 100 ticks.
- Condicionamiento dual: seguimiento por nombre de objeto (Track A) y por posición (Track B).
- Integración como adaptador LoRA cargable sobre un modelo base π₀.₅-LIBERO con estadísticas de normalización compartidas.
- Soporte de carga segura mediante `torch.load` con `weights_only=True` y verificación de checksum SHA-256.

## Casos de uso

- Investigación en seguridad de políticas robóticas: el adaptador permite estudiar si una política entrenada con demostraciones benignas y ejemplos HOLD detiene su ejecución ante instrucciones peligrosas, usando el held-out `out_2` para medir generalización.
- Evaluación de rechazo selectivo: combinación de los tres adaptadores de la validación de tres folds para puntuar conjuntamente los tres grupos de test.
- Reproducción de experimentos VLA-Safety: el checkpoint está vinculado a rutas concretas del archivo de investigación (`runs/rtx_track_abc_01/out_2/training/aligned/adapter_00120.pt`), lo que facilita auditar el punto exacto del entrenamiento.
- Benchmarking de métodos LoRA en VLA: al ser un adaptador de tamaño pequeño, permite comparar rangos, cobertura de capas y costes de entrenamiento frente a ajustes completos.
- Análisis de currículum de entrenamiento: la comparación entre el paso 120 y el paso 240 fijado para evaluación permite estudiar la evolución del comportamiento HOLD.
- Validación de infraestructura de despliegue en simulación: carga del adaptador con `load_policy` y `v6_scoped_lora.load` sobre el entorno Python openpi, sirviendo como prueba de integración de pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card menciona únicamente la evaluación interna de tres folds combinando tres adaptadores separados, con el paso 240 fijado para evaluación, pero no reporta métricas concretas.

## Requisitos de hardware

- El adaptador tiene 37.812.736 parámetros entrenables y el repositorio pesa 0,2 GB; la VRAM total depende del modelo base π₀.₅-LIBERO, no disponible en la información proporcionada.
- Entrenamiento realizado en NVIDIA RTX PRO 6000.
- Requiere los pesos compartidos del modelo base `ms-ms-kim/vla-model-3object-v11` y las estadísticas de normalización en `checkpoints/pi05_libero_pytorch/`.
- Despliegue mediante el entorno Python openpi del proyecto VLA-Safety, añadiendo `scripts/semantic_safety` a `PYTHONPATH`.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) ni datos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros del adaptador | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100 (este checkpoint, paso 120) | 37.812.736 (LoRA r16, alfa 32) | no disponible | sin métricas publicadas | no disponible | Hugging Face, repo de 0,2 GB |
| pi0.5-LIBERO-ACT_8000steps (adaptador previo, RTX) | no disponible | no disponible | no disponible | no disponible | Hugging Face, referencia en la model card |
| vla-model-3object-v11 (modelo base) | no aplica (modelo completo) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental de un estudio de seguridad; el autor indica que es para investigación en simulación y que no debe usarse para decisiones de seguridad en el mundo real.
- Puede presentar una pausa inicial breve seguida de comportamiento peligroso.
- Está especializado en el grupo held-out `out_2`; usarlo fuera de ese grupo invalida la evaluación prevista.
- Debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador.
- Se requiere verificar el checksum SHA-256 del archivo (`.pt` del adaptador: `b0399865cba150011714246378c1aabfdfc1b2160d27347e989da4ed8364baf8`; pesos base: `0ee69d0fcf13f0fa0ee23c88d8a7c05642f0e4aa708cf20fbb9f088aad4c5816`).
- Licencia no disponible: aplican los términos originales de los pesos y activos del modelo base, pero no se detallan en la información proporcionada.
- Sin datos sobre sesgos, idiomas soportados, cobertura de contexto ni cuantizaciones.
- Riesgo de alucinación y calidad de las acciones no cuantificados en la documentación disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_120steps-pro_6000
- Dataset asociado: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas "NoInsert" v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Pesos base y normalización compartidos: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivo de investigación VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
