# kmliy/table_clean_1129_groot_n17_lamonly

## Resumen

GR00T N1.7 lamonly (table_clean) es un checkpoint de robótica de manipulación entrenado por el usuario kmliy sobre la base Isaac-GR00T N1.7 (NVIDIA), un modelo visión-lenguaje-acción (VLA) orientado a control de robots. El modelo resuelve una tarea concreta de manipulación de mesa: recoger restos de comida, cuencos, tazas y cucharas y depositarlos en los contenedores correspondientes, partiendo de dos cámaras RGB (frontal y de muñeca) y un estado de 6 dimensiones (5 ejes de brazo más pinza).

La variante "lamonly" aplica un entrenamiento en dos etapas: primero se alinea el VLM (Cosmos-Reason2-2B, primeras 16 capas) para predecir latent actions de un modelo LAM de referencia (TC1, gap 30), y después se afina el DiT nativo de GR00T con el VLM congelado. El repositorio incluye además un baseline sin la primera etapa, un modelo de 100k pasos, dos iteraciones de RECAP con datos reales del robot Thor y utilidades de evaluación en bucle abierto.

El interés actual del modelo es acotado pero técnico: es un caso documentado de entrenamiento VLA sobre un robot de bajo coste (SO101), con informes de evaluación abiertos, comparación baseline/lamonly y análisis de fluidez del controlador. No es un modelo de propósito general: es un artefacto de investigación reproducible con pesos en fp32/bf16 y scripts de entrenamiento y evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Cosmos-Reason2-2B (primeras 16 capas) + DiT de acción de GR00T N1.7; etapa 1 añade cabeza de lectura de atención y cabeza latente |
| Parámetros totales | 3B (GR00T-N1.7-3B); la cabeza de etapa 1 suma 39,6M parámetros |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 para stage-1 y fp32 para stage-2) |
| Idiomas soportados | no disponible (la tarea se especifica con una frase en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo con safetensors; checkpoints completos de GR00T) |

## Arquitectura y entrenamiento

El modelo parte de Isaac-GR00T N1.7, que combina un backbone VLM (Cosmos-Reason2-2B) con un transformer de difusión (DiT) que genera chunks de acción. En la etapa 1 ("lamonly") se toman las primeras 16 capas del VLM y se entrenan para predecir las latent actions de un modelo LAM de referencia (TC1, gap 30) sobre el conjunto table_clean; se añaden una cabeza de lectura de atención y una cabeza latente de 39,6M parámetros en fp32. En la etapa 2 se afina el DiT nativo de GR00T con el VLM congelado, 25k pasos y batch 64. El baseline sigue la misma etapa 2 pero sin la etapa 1.

El entrenamiento usa demostraciones y datos aumentados del robot SO101 con dos cámaras de 640×480, estado de 6 dimensiones y una frase de tarea fija. La iteración RECAP r1 incorpora 33 episodios reales del robot Thor (4 reservados para inspección), con corrección de codo de −4,4° y sin entrenar con fotogramas negativos; se probó la pista de "advantage" del artículo y no funcionó en estos datos. La variante r1g añade aumentos de posición de cámara (traslación, zoom y rotación aleatorios) durante 20k pasos. El modelo genera chunks de 16 acciones con 4 pasos de denoising; el autor documenta que aumentar a 8 o 16 empeora el error.

## Capacidades

- Control de manipulación robótica: genera chunks de 16 acciones (5 articulaciones de brazo en movimiento relativo convertido a absoluto, más pinza absoluta en escala 0–100).
- Percepción multimodal: dos cámaras RGB (frontal y muñeca) de 640×480 más estado proprioceptivo de 6 dimensiones.
- Condicionamiento por lenguaje: ejecuta la tarea descrita en una frase fija en inglés ("Clear the table: dump the food scraps into the metal basin and put the bowls, cups and spoons into the plastic bin.").
- Predicción de latent action: la cabeza de etapa 1 permite predecir la latent action z a partir del backbone VLM.
- Aprendizaje por imitación con datos reales: las variantes RECAP incorporan correcciones humanas y fotogramas de políticas de alto rendimiento.
- Robustez parcial a desplazamiento de cámara: la variante r1g reduce el error ante un desplazamiento del 10 % de la cámara frontal (4,02° frente a 4,89° del modelo base).
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito; es un policy de robot, no un asistente.

## Casos de uso

- Manipulación de mesa en robot SO101: el modelo recibe las dos cámaras y el estado y emite acciones para recoger restos, cuencos, tazas y cucharas; es su caso de uso nativo y el único validado en el repositorio.
- Investigación en aprendizaje por imitación VLA: sirve como referencia reproducible con baseline, curvas de validación y scripts de evaluación en bucle abierto para comparar variantes de preentrenamiento latente.
- Estudio de alineación VLM-acción: la etapa 1 (latent action) y la comparación con el baseline permiten medir si el preentrenamiento latente mejora la política final (en los datos del autor, solo a 5k y 10k pasos; a 25k no hay diferencia).
- Evaluación de fluidez de controladores: el informe mide inversiones de dirección de velocidad (14,6/s con política frente a 4,4/s con humano) y propone poner a cero el ruido inicial del cabezal de acción; útil para equipos que depuren temblores en políticas de difusión.
- Aprendizaje con datos reales de despliegue (RECAP): el flujo de recoger correcciones humanas, etiquetar motivos de intervención y reentrenar es aplicable a otros robots de bajo coste con la misma pila.
- Monitorización de progreso de tareas: el autor usa Qwen3-VL-32B sobre la cámara frontal para contar objetos restantes fuera del contenedor (32 de 33 episodios coinciden con la etiqueta del operador); patrón reutilizable como verificador externo sin entrenamiento.
- Aumento de datos para robustez de cámara: la variante r1g demuestra un método de augmentación (traslación, zoom, rotación) para tolerar montajes de cámara imprecisos en producción.

## Benchmarks y rendimiento

Evaluación en bucle abierto sobre 40 episodios × 8 fotogramas no vistos (error absoluto medio, MAE):

| Modelo | MAE brazo | MAE pinza |
|---|---|---|
| Baseline 25k (sin etapa 1) | 3,99° | 2,27 |
| lamonly 25k | 3,94° | 2,57 |
| Mantener pose actual (referencia) | 6,38° | 2,93 |
| lamonly 100k (batch 16) | 4,12° | 2,61 |

Comparativa RECAP r1 (fotogramas con corrección humana de r1):

| Métrica | lamonly 25k | recap_r1f 10k |
|---|---|---|
| MAE brazo en fotogramas corregidos | 5,90° | 5,40° |
| Coseno entre dirección predicha y corrección humana | 0,11 | 0,20 (+0,09 [−0,01, +0,17]) |
| MAE brazo / pinza en evaluación antigua | 3,94° / 2,57 | 4,01° / 2,66 |

Robustez a cámara desplazada un 10 % a la derecha (MAE brazo): stage2_lamonly_25k 4,89°, recap_r1f_10k 4,76°, recap_r1g_20k 4,02°. No hay resultados en bucle cerrado (robot real) publicados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de etapa 1 completo (bf16) ocupa 6,5 GB; los modelos de etapa 2 en fp32 ocupan 12 GB cada uno, por lo que se necesita al menos 12–16 GB de VRAM para cargar uno en fp32, o menos si se convierte a bf16/fp16.
- GPU recomendadas: no disponible en la información; por tamaño, una GPU de 24 GB (RTX 4090, L4, A10) debería bastar para un checkpoint de etapa 2 en fp32; A100/H100 para entrenamiento o para cargar varios modelos a la vez.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB si se reduce precisión; no confirmado por el autor.
- Opciones de despliegue: servidor oficial de GR00T (`gr00t/eval/run_gr00t_server.py --model-path ... --embodiment-tag NEW_EMBODIMENT`), carga como policy de Isaac-GR00T, y exportación a TensorRT documentada en los scripts (`scripts/deployment/trt/trt_model_forward.py`). No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a un policy VLA).
- Latencia y throughput: no disponible. El autor indica 4 pasos de denoising por chunk de 16 acciones y advierte que subir a 8 o 16 empeora el error.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T N1.7 lamonly (este) | 3B | no disponible | MAE brazo 3,94° (bucle abierto, table_clean) | no disponible | Hugging Face, repo de 55 GB |
| GR00T N1.7 baseline (mismo repo) | 3B | no disponible | MAE brazo 3,99° | no disponible | Hugging Face |
| Isaac-GR00T N1.7 original (NVIDIA) | 3B | no disponible | no disponible en esta información | no disponible | Repositorio oficial de NVIDIA |
| Modelo LAM TC1 (referencia de etapa 1) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros VLA (OpenVLA, π0, RT-2) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado para "table_clean" con una frase de tarea fija; no generaliza a otras tareas sin reentrenamiento.
- Sin validación en robot real: todos los resultados son en bucle abierto; el propio autor indica que hay que hacer A/B en máquina para saber si las mejoras de RECAP sirven.
- Fluidez limitada: la política invierte la dirección de velocidad 14,6 veces por segundo (frente a 4,4 del humano); el ruido de muestreo del cabezal de acción es 3–4 veces la vibración de las acciones grabadas. El autor propone poner a cero el ruido inicial, pero solo lo ha medido en bucle abierto.
- Sin ganancia clara del preentrenamiento latente a 25k pasos: lamonly y baseline empatan (3,94° frente a 3,99°); la ventaja aparece solo a 5k y 10k.
- La pista de "advantage" del artículo RECAP no funcionó en estos datos; la iteración r1 es imitación sin fotogramas negativos.
- Licencia no declarada: no se puede confirmar el uso comercial; además hereda las condiciones de Isaac-GR00T y Cosmos-Reason2, que deben verificarse por separado.
- Idiomas: la instrucción de tarea está en inglés; no hay soporte multilingüe documentado.
- Sesgos y alucinación: no evaluados; en un policy VLA el riesgo se manifiesta como acciones erróneas (agarres fallidos, colisiones), no como texto inventado.
- Dependencia de la pila Isaac-GR00T N1.7 (commit 708617f citado) y de la configuración de modalidad SO101 incluida; cambios de versión pueden romper la carga.
- El repositorio mezcla pesos, informes y código; los checkpoints de etapa 2 no incluyen optimizer, lo que limita reanudar entrenamientos exactamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kmliy/table_clean_1129_groot_n17_lamonly
- Repositorio Isaac-GR00T (NVIDIA): no disponible en la información proporcionada
- Informe completo: `results/REPORT.md` dentro del repositorio
- Informe RECAP r1: `recap_r1/REPORT_R1_SCORING.md` dentro del repositorio
- Resultados y registro de ejecución: `results/tables.md`, `results/summary.json`, `results/RUNLOG.md`
- Código de progreso y resultados: `recap_r1/code/recap_code_20261204c_progress.tar.gz`, `recap_r1/results/progress_20261204.tar.gz`
- Paper o blog del autor: no disponible
