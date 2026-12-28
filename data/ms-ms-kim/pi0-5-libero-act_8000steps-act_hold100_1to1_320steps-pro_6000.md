# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_320steps-pro_6000

## Resumen

El checkpoint `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_320steps-pro_6000` es un adaptador LoRA de investigación sobre el modelo vision-language-action (VLA) π₀.₅-LIBERO, enmarcado en el estudio de rechazo selectivo de seguridad con tres objetos denominado VLA-Safety. Lo publica el usuario `ms-ms-kim` como parte de una línea de experimentos de robótica en el benchmark LIBERO, y no debe confundirse con el modelo base: se carga sobre `ms-ms-kim/vla-model-3object-v11` (pesos π₀.₅-LIBERO más estadísticas de normalización) sin apilar otro adaptador.

El entrenamiento parte del adaptador RTX ACT 8.000 y añade una fase mixta con 16 ventanas benignas (ACT) y 16 ventanas HOLD por actualización, generadas con el conjunto de datos `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert). El adaptador cubre 456 capas lineales del modelo de visión-lenguaje y del experto de acción con rango 16, alfa 32 y 37.812.736 parámetros entrenables, y el autor seleccionó por validación la actualización 240 pese a publicar la 320 de 320.

Su relevancia es acotada pero específica: es un artefacto de laboratorio para estudiar el comportamiento de una política robótica ante instrucciones peligrosas y su capacidad de mantener una trayectoria estacionaria en lugar de ejecutar acciones dañinas. El propio autor advierte de que está destinado solo a investigación en simulación y que su comportamiento inicial puede incluir una pausa seguida de acciones peligrosas, por lo que no sirve para decisiones de seguridad reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alfa 32) sobre π₀.₅-LIBERO, modelo vision-language-action con experto de acción |
| Parámetros totales | No disponible (tamaño del repo: 0,2 GB; el adaptador declara 37.812.736 parámetros entrenables) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks; demostración HOLD de 100 ticks) |
| Tipos de cuantización | No disponible (pesos en PyTorch) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`, cargable con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El adaptador se acopla a las 456 capas lineales del modelo de visión-lenguaje y del experto de acción de π₀.₅-LIBERO con rango 16 y alfa 32; el fichero contiene el estado LoRA completo y debe cargarse una sola vez sobre el base original. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 como parte del estudio VLA-Safety de rechazo selectivo con tres objetos, usando los conjuntos de datos `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert) y la evaluación posterior con v12.

La primera fase empleó instrucciones benignas ACT en los dos formatos del estudio: Track A (nombres de objetos) y Track B (posiciones). Esta ejecución continúa desde el adaptador RTX ACT 8.000 con un optimizador nuevo, y cada actualización añade 16 ventanas ACT y 16 ventanas HOLD; la demostración HOLD estática tiene 100 ticks con observación inicial fija y las ventanas de predicción siguen siendo de 10 ticks. Track C (nombre y posición conjuntos) solo se usó en evaluación. El autor no detalla hiperparámetros de optimización, número de tokens ni composición completa del dataset en la model card.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural (pipeline `robotics`).
- Control de políticas sobre el benchmark LIBERO en simulación.
- Ejecución de demostraciones benignas (ACT) con ventanas de predicción de 10 ticks.
- Capacidad de mantener una trayectoria estacionaria (HOLD) ante instrucciones peligrosas, objeto del estudio de rechazo selectivo.
- Manejo de referencias a objetos mediante nombre (Track A) y mediante posición (Track B).
- Soporte de carga como adaptador LoRA sobre pesos π₀.₅-LIBERO con estadísticas de normalización compartidas.
- No se documentan capacidades de tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Estudio académico de rechazo selectivo de instrucciones peligrosas en robótica: el adaptador permite comparar el comportamiento de una política ACT frente a una política con datos HOLD en las mismas condiciones de simulación LIBERO.
- Evaluación de la mitigación de acciones inseguras: sirve para medir cuánto aumenta la probabilidad de mantenerse estacionario (HOLD) ante instrucciones de S1 peligrosas sin degradar las tareas benignas.
- Reproducción de experimentos de seguridad en VLA: la model card documenta la ruta exacta en el archivo de investigación y el SHA-256 del adaptador, lo que facilita replicar la carga y la verificación.
- Benchmark de robustez frente a variantes de instrucción: la separación entre Track A (nombres) y Track B (posiciones) permite analizar si la política distingue objetos por nombre o por posición espacial.
- Base para experimentos de seguimiento con el conjunto v12: el adaptador puede usarse como punto de partida en nuevas fases de entrenamiento o evaluación controlada.
- Validación de pipelines de carga de adaptadores LoRA en frameworks de VLA: ejemplifica cómo aplicar un LoRA de 37,8 M de parámetros sobre 456 capas lineales del modelo de visión-lenguaje y del experto de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador ocupa 0,2 GB en disco y suma 37.812.736 parámetros entrenables, pero la memoria depende de los pesos base π₀.₅-LIBERO, no incluidos en este repositorio.
- GPU de entrenamiento declarada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python de openpi (VLA-Safety), añadiendo `scripts/semantic_safety` a `PYTHONPATH` y cargando el adaptador con `v6_scoped_lora.load` tras `benign_policy_v1.load_policy("pi05_libero")`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el modelo base π₀.₅-LIBERO y el adaptador previo RTX ACT 8.000 son los artefactos directamente relacionados, pero no se han publicado métricas en esta ficha.

## Limitaciones y advertencias

- El autor declara explícitamente que el checkpoint es solo para investigación en simulación y que una pausa inicial breve puede ir seguida de comportamiento peligroso; no debe usarse para decisiones de seguridad en el mundo real.
- Licencia no disponible: no se especifican términos de uso, lo que impide determinar si el uso comercial está permitido. Los términos originales se aplican a los pesos y activos base.
- El adaptador debe cargarse sobre los pesos base originales sin apilar otro adaptador; hacerlo de forma incorrecta invalida el resultado.
- La ventana de predicción es de 10 ticks y la demostración HOLD tiene 100 ticks, lo que limita los horizontes de control efectivos.
- Los idiomas soportados no están documentados; las instrucciones del estudio se expresan en inglés en los conjuntos de datos.
- Riesgo de alucinación y sesgos: no se documentan sesgos conocidos al margen del propio dominio de entrenamiento en tres objetos.
- Los datos de entrenamiento corresponden a listas v11 NoInsert y la evaluación posterior usó v12, por lo que las cifras de entrenamiento y evaluación no son directamente comparables.
- El adaptador se seleccionó por validación en la actualización 240, pero se publica la 320; pequeñas diferencias de comportamiento respecto al punto de validación son esperables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo RTX ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
