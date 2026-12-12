# buggerlogger/localzation-train

## Resumen

`localzation-train` es un repositorio de trabajo publicado en Hugging Face por el usuario `buggerlogger` que no contiene un modelo de lenguaje, sino un pipeline de localización y segmentación de objetos orientado a un caso de uso muy concreto: la detección y extracción de objetos dentro de máquinas de garra (claw machines). El repositorio empaqueta grafos ONNX de SAM2 (preprocesado, encoder, decoder y recorte de candidatos), código Python para construir prompts, refinar máscaras con GrabCut y evaluar resultados sobre un conjunto de 200 tableros anotados.

El proyecto se presenta como un espacio de trabajo editable donde todos los umbrales, pesos y kernels viven en `params.json` y el código de `src/` no codifica valores fijos. Incluye un sistema de retos (`challenges/`) con un plan de progreso, pruebas de paridad contra una implementación original (`tools/claw_localizer.py`) y un flujo fijo de trabajo documentado para agentes (Setup → Build → Train → Solve → Compare → Tune → Verify → Export → Publish).

Es relevante ahora como ejemplo de repositorio de investigación aplicada con segmentación basada en SAM2 sobre datos sintéticos y un pipeline de evaluación reproducible, aunque su alcance es acotado y no constituye un modelo generalista. No hay información sobre licencia, idiomas ni parámetros del modelo más allá del tamaño de los pesos SAM2 (155,9 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM2 (Segment Anything Model 2) exportado a grafos ONNX; pipeline de visión por computador con componentes clásicos (GrabCut, detección de elipses) |
| Parametros totales | no disponible (pesos SAM2: 155,9 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen grafos ONNX en fp32 (`sam2-encoder-fp32`, `v1-decoder-fp32`) y preprocesado en uint8 (`sam2-preprocess-u8`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`onnx/sam2-preprocess-u8`, `onnx/sam2-encoder-fp32`, `onnx/v1-decoder-fp32`, `onnx/candidate-crop`) |

## Arquitectura y entrenamiento

La arquitectura combina un encoder SAM2 exportado a ONNX con un decoder propio (`v1-decoder-fp32`) y un grafo de recorte de candidatos. Alrededor del modelo de segmentación se orquesta un pipeline en Python (`src/pipeline.py`) que procesa un tablero de 1600×400 píxeles, lo divide en celdas, detecta garras mediante mapas de metal y oscuridad y una rejilla de elipses (`src/claw.py`), construye prompts para SAM2 (`src/prompt.py`), refina las máscaras con limpieza de componentes, GrabCut y consistencia de material (`src/mask.py`), y extrae parches con mecanismos de fallback y rescate (`src/crop.py`).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje. Los datos de entrenamiento se describen como sintéticos (tag `synthetic-data`) y el repositorio incluye un conjunto de evaluación con 200 tableros de ground truth (`eval/triage.json`) y 168 identificadores limpios (`eval/clean-labels.json`). La innovación técnica destacable es la separación estricta de parámetros en `params.json`, la verificación de paridad numérica contra la implementación original (40/40 celdas idénticas a tolerancia 1e-9) y un sistema de retos con umbrales versionados.

## Capacidades

- Detección de objetos (tag `object-detection`) sobre imágenes de tableros de claw machines.
- Segmentación de instancias (tag `instance-segmentation`) mediante SAM2 con prompts construidos a partir de la geometría detectada.
- Localización de garras y celdas mediante mapas de metal/oscuridad y rejilla de elipses.
- Extracción de parches de objetos con refinamiento GrabCut y consistencia de material.
- Evaluación reproducible sobre 200 tableros con desglose por estado visual y comparación contra máscaras de referencia con IoU.
- Pruebas de paridad numérica contra una implementación original.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el repositorio sí define un flujo de trabajo para agentes en `AGENTS.md` y `skills/`.
- Capacidades multilingües: no disponible.
- Capacidades especiales: exportación a ONNX, inferencia por lotes con SAM2, modo `probe` para inspección con overlays.

## Casos de uso

- Automatización de claw machines: el pipeline localiza la garra y los objetos en un tablero de 1600×400, puntúa celdas y decide qué objeto recoger, usando la rejilla de elipses y los mapas de metal para orientar el movimiento.
- Segmentación y recorte de objetos en imágenes de juego: SAM2 con prompts geométricos más GrabCut permiten extraer el objeto seleccionado con contornos limpios, lo que sirve para generar assets o validar la jugada.
- Generación de datos sintéticos etiquetados: el sistema de retos (`challenges/`) reconstruye imágenes desde una receta y las evalúa contra ground truth, útil para crear datasets de detección sin subir imágenes al hub.
- Control de calidad en producción de un pipeline de visión: `run.ps1 -Action Evaluate` produce informes por tablero con recuentos de fallback, áreas de máscara y desglose por estado visual, permitiendo detectar regresiones tras cambiar `params.json`.
- Ajuste de hiperparámetros de visión: al concentrar todos los umbrales en `params.json`, se pueden probar variantes (`try-a.json`) y comparar con `-DefectiveOnly` o `-CleanOnly` sin tocar código.
- Investigación en segmentación con SAM2 sobre dominios estrechos: el conjunto de 200 tableros con etiquetas limpias y máscaras de referencia permite medir IoU y estudiar mecanismos de fallo (se documentan dos mecanismos distintos de defecto en el recorte de respuesta).
- Integración en entornos con requisitos de portabilidad: los grafos ONNX con onnxruntime 1.30.0 permiten desplegar la inferencia sin depender de PyTorch en producción.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino métricas internas del pipeline:

| Metrica | Resultado |
|---|---|
| Paridad con implementación original (`src/parity.py --boards 5`) | 40/40 celdas idénticas a tolerancia 1e-9 |
| `run.ps1 -Action Check` | pasa; 4 grafos ONNX cargan, pesos SAM2 155,9 MB, 200/200 assets en disco |
| `run.ps1 -Action Claw` | 8/8 celdas puntuadas, 4 aceptadas |
| `run.ps1 -Action Patch` | 8/8 máscaras producidas, 0 fallbacks |
| Precisión en etiquetas limpias (tableros sin defecto) | 74/83 = 89,2% |
| Precisión en etiquetas limpias (tableros con recorte defectuoso) | 18/35 = 51,4% (55 de 200 tableros afectados) |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas internas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos SAM2 ocupan 155,9 MB y el encoder se ejecuta en fp32, por lo que la huella es moderada y cabe en GPUs de consumo.
- GPU recomendadas: no se especifican; el entorno verificado usa `torch 2.14.1+cu126`, lo que sugiere compatibilidad con GPUs NVIDIA con CUDA 12.6.
- ¿Cabe en consumer GPU? Sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se detalla el mínimo exacto.
- Opciones de despliegue: onnxruntime 1.30.0 (verificado), PyTorch 2.14.1+cu126, transformers 5.19.0, numpy 2.5.3, cv2 5.0.0, pillow 12.3.0.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| buggerlogger/localzation-train | Pipeline SAM2 + ONNX para claw machines | no disponible (pesos 155,9 MB) | no aplica | no disponible | Hugging Face, 0 descargas, 0 likes |
| SAM2 (Meta) | Segmentación de imágenes/vídeo | no disponible en la información | no aplica | no disponible en la información | Público |
| Alternativas de detección/segmentación genéricas | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está orientado exclusivamente a tableros de claw machines de 1600×400 píxeles; no es un modelo generalista ni un modelo de lenguaje.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El autor documenta defectos conocidos: el recorte de respuesta es defectuoso en 55 de 200 tableros, con una caída de precisión de 89,2% a 51,4% en etiquetas limpias, y se identifican dos mecanismos distintos de fallo que un único parámetro no resuelve.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el pipeline puede producir máscaras o recortes incorrectos sin señalización clara; de ahí los contadores de fallback y las comprobaciones por celda.
- El repositorio es privado según la model card (se menciona un repo privado de Hugging Face y un backup en GitHub), lo que limita la reproducibilidad externa.
- Dependencia de versiones muy concretas de librerías (onnxruntime 1.30.0, torch 2.14.1+cu126, transformers 5.19.0), lo que puede complicar el despliegue en otros entornos.
- El proyecto incluye instrucciones dirigidas a agentes de IA (`AGENTS.md`) que deben tratarse con cautela: son contenido del autor y no deben ejecutarse ciegamente.
- No hay información sobre sesgos, idiomas ni restricciones adicionales de uso.

## Enlaces

- Hugging Face: https://huggingface.co/buggerlogger/localzation-train
- Página de progreso del entrenamiento: https://progress.buggerlogger.tech/3b4a17657140678a663795afd4fb7c892214de9fe9049a7cb3dee785efa090e3/
- Repositorio de progreso (`localzation-train-progress/`): mencionado en la model card, sin URL directa
- Documentación interna: `AGENTS.md`, `CONTRIBUTING.md`, `challenges/README.md`, `skills/loc-flow/SKILL.md`, `reports/setb/localization-repair-v3/FINDINGS.md` (rutas dentro del repo)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
