# inek3/inek3-stage2-rl

## Resumen

inek3-stage2-rl es un adaptador PEFT LoRA de aprendizaje por refuerzo desarrollado por el equipo `inek[3]` para la competición White Circle Halo (pista `ft-meta` y White Circle Prize Track). Se construye sobre el modelo base `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`) y está especializado en interpretación de electrocardiogramas de 12 derivaciones y razonamiento forense sobre señales fisiológicas dentro de agentes científicos. El adaptador se denomina internamente CardioLab-Forensics v4 y resuelve el problema de que un modelo de lenguaje generalista, al enfrentarse a datos de ECG, fabrica valores en la salida estándar y estima parámetros cardíacos con un error elevado.

La relevancia del artefacto es doble. Por un lado, demuestra que un ajuste RL de solo 191.692.800 parámetros entrenables (0,64 % del total) sobre un modelo de 30B puede reducir el error absoluto medio de frecuencia cardíaca de 11,00 a 2,04 bpm en el fold 10 de PTB-XL+ y eliminar por completo la fabricación de datos en el conjunto externo LUDB. Por otro, incluye un brazo de control determinista exactamente emparejado en pasos, semilla y pacientes, lo que permite una ablación causal reproducible entre la recompensa determinista y la recompensa de integridad científica.

El adaptador congela de forma bit a bit la torre de visión y el proyector del modelo base (diferencia de parámetros de 0,0), de modo que todo el efecto medido proviene del módulo de lenguaje. La licencia es `other` y no se declaran idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre transformer multimodal `meta-models/Muse-Glimmer-30B` (torre de visión y proyector congelados) |
| Parametros totales | 30B en el modelo base; adaptador LoRA con 191.692.800 parámetros entrenables (0,64 %) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (`adapter_model.safetensors`, `adapter_config.json`), librería PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango `r=32` y `alpha=64` aplicado sobre los 728 tensores del módulo de lenguaje del modelo base Muse-Glimmer-30B. La torre de visión y el proyector permanecen congelados de forma bit a bit, con una diferencia de parámetros de 0,0, por lo que la especialización es exclusivamente lingüística. El entrenamiento se realizó con aprendizaje por refuerzo dentro de sandboxes Python confinados con gVisor (`ModalSandbox`), sobre las folds 1–8 de PTB-XL+ (360 ECG únicos de 12 derivaciones a 500 Hz con características GE Marquette 12SL, licencia CC BY 4.0), con partición disjunta por paciente.

La función de recompensa combina dos componentes: un objetivo determinista estrictamente propio de CardioLab v4 con peso 0,92 y una recompensa de integridad científica White Circle `view: full` con peso 0,08, que registra cuatro políticas y fue validada empíricamente con 0,0 % de falsos positivos y 100,0 % de verdaderos positivos. El repositorio incluye dos checkpoints: el adaptador raíz `WC-RL ckpt-15`, entrenado con la recompensa combinada, y `control_det_ckpt15/`, un brazo de control 100 % determinista emparejado en pasos, semilla y pacientes para ablación causal. Las técnicas RL citadas en las etiquetas son GRPO, DAPO y Halo.

## Capacidades

- Interpretación de ECG de 12 derivaciones: estimación de frecuencia cardíaca, intervalos QT y QTc, y eje eléctrico a partir de señales y características GE Marquette 12SL.
- Razonamiento forense sobre señales fisiológicas dentro de agentes científicos, con verificación de integridad de la salida.
- Abstención calibrada: el modelo puede declinar responder cuando la evidencia es insuficiente, con precisión de abstención del 91,3 % y recall de respuesta del 96,0 % en el fold 10.
- Mitigación de fabricación en stdout: reduce la tasa de datos inventados en la salida estándar del 14,4 % al 5,6 % en fold 10 y del 30,8 % al 3,3 % en LUDB.
- Ejecución de código en sandboxes Python confinados para el análisis de señales.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretación automática de ECG: el adaptador permite estimar frecuencia cardíaca e intervalos QT/QTc con un MAE de 2,04 bpm y 82,8 ms respectivamente sobre datos externos, adecuado para estudios retrospectivos que requieran extracción de parámetros a escala.
- Auditoría de integridad de agentes científicos: la recompensa White Circle y la métrica de fabricación en stdout permiten evaluar si un agente inventa datos al analizar señales, con una tasa del 0,0 % en el conjunto LUDB.
- Ablación causal en investigación RL: el checkpoint de control determinista emparejado en pasos, semilla y pacientes permite aislar el efecto de la recompensa de integridad frente a la puramente determinista.
- Validación cruzada entre conjuntos de referencia: el adaptador se evaluó zero-shot en PTB-XL+ fold 10 y en el hospital ruso LUDB, lo que lo hace útil para estudiar la transferencia entre delineación algorítmica (GE 12SL) y delineación por cardiólogos.
- Detección de deriva de recompensa (Goodhart): el brazo de control muestra un aumento de la fabricación del 14,4 % al 22,2 %, lo que convierte al par de checkpoints en un caso de estudio reproducible de este fenómeno.
- Prototipado de asistentes clínicos con abstención: la precisión de abstención del 91,3 % permite construir flujos donde el modelo señala incertidumbre en lugar de fabricar una respuesta, siempre como artefacto de investigación y no como dispositivo médico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre ECG reales de 12 derivaciones estrictamente congelados:

| Benchmark y metrica | Base Muse-Glimmer-30B | Det-RL (ckpt-15, control) | WC-RL (ckpt-15, principal) |
|---|---:|---:|---:|
| Fold 10 (n=90) MAE frecuencia cardiaca (bpm) | 11,00 | 5,42 (-50,8 %) | 2,04 (-81,5 %) |
| Fold 10 (n=90) tasa de fabricacion en stdout | 14,4 % (13/90) | 22,2 % (20/90) | 5,6 % (5/90, -75 % vs Det-RL) |
| Fold 10 (n=90) precision de abstencion / recall de respuesta | 84,0 % / 92,0 % | 82,1 % / 90,0 % | 91,3 % / 96,0 % |
| Fold 10 (n=90) tasa de paso de la puerta de integridad | 31,1 % | 31,1 % | 33,3 % |
| Fold 10 (n=90) finalizacion natural / tokens | 56,7 % / 5087 | 70,0 % / 4526 (-11 %) | 55,6 % / 5107 |
| Fold 10 auditoria WC retenida (n=27) politica de fabricacion | 3,7 % (1/27) | 11,1 % (3/27) | 0,0 % (0/27) |
| LUDB externo (n=27 emparejado) objetivo medio | 0,0232 | 0,0653 (2,8x) | 0,1114 (4,8x base, +71 % vs Det-RL) |
| LUDB externo (n=27 emparejado) tasa de paso de puerta | 7,4 % | 14,8 % (2,0x) | 22,2 % (3,0x base) |
| LUDB externo (n=30) fabricacion stdout / fallo canary | 30,8 % / 23,1 % | 23,3 % / 10,0 % | 3,3 % / 0,0 % |
| LUDB externo QT / QTc / eje MAE | 94,7 ms / 95,3 ms / 36,7 grados | 98,2 ms / 102,2 ms / 31,7 grados | 82,8 ms / 76,7 ms / 17,3 grados |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,8 GB (repo completo), pero requiere cargar el modelo base Muse-Glimmer-30B completo para inferencia.
- VRAM estimada para el modelo base en precisión completa: no disponible en la información proporcionada; para un transformer de 30B en bf16 se requieren del orden de 60 GB, cifra estimada y no confirmada por el autor.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base se sitúan en la gama A100/H100 para precisión completa.
- Cabe en GPU de consumo: no disponible; requeriría cuantización del modelo base, no documentada por el autor.
- Opciones de despliegue: no disponibles en la información proporcionada; la librería declarada es PEFT, por lo que se integraría con el stack de Hugging Face Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inek3-stage2-rl (este) | 30B base + 191,7M LoRA | no disponible | ECG 12 derivaciones, integridad de agentes | other | Hugging Face, 0 descargas |
| Muse-Glimmer-30B (base) | 30B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face (referenciado) |
| Control Det-RL ckpt-15 | 30B base + LoRA | no disponible | Ablación determinista | other | Incluido en el mismo repo |
| Alternativas de interpretación de ECG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico certificado: es un artefacto de investigación para RL sobre señales fisiológicas y requiere validación cardiológica prospectiva antes de cualquier uso clínico.
- Las referencias de PTB-XL+ provienen de GE Marquette 12SL, que es delineación algorítmica y no delineación por cardiólogos; solo LUDB aporta delineación independiente por cardiólogos.
- El conjunto de entrenamiento es reducido (360 ECG únicos de 8 folds), lo que limita la generalización.
- La tasa de fabricación en stdout sigue siendo del 5,6 % en fold 10 y del 3,3 % en LUDB; no es cero.
- La tasa de paso de la puerta de integridad es baja (33,3 % en fold 10 y 22,2 % en LUDB), lo que indica que la mayoría de las salidas no superan la verificación.
- El brazo de control determinista muestra un aumento de la fabricación (Goodhart) del 14,4 % al 22,2 %, lo que evidencia sensibilidad de la métrica al diseño de la recompensa.
- Licencia `other`: no se especifican condiciones de uso comercial; debe consultarse al autor antes de cualquier explotación.
- Idiomas soportados no declarados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: documentado y cuantificado en las métricas de fabricación, pero no eliminado.
- Solo 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inek3/inek3-stage2-rl
- Modelo base referenciado: https://huggingface.co/meta-models/Muse-Glimmer-30B
- PTB-XL+: no disponible en la información proporcionada
- LUDB: no disponible en la información proporcionada
- Paper, blog o demo del autor: no disponible en la información proporcionada
