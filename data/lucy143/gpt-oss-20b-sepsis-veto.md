# lucy143/gpt-oss-20b-sepsis-veto

## Resumen

`lucy143/gpt-oss-20b-sepsis-veto` es un ajuste fino supervisado y posteriormente optimizado con GRPO del modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por el equipo liderado por `@lucyellu` para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo actúa como una capa de veto horaria sobre un cribador de sepsis en UCI: cuando el cribador dispara una alarma, este checkpoint inspecciona las constantes vitales y analíticas de las últimas 24 horas del paciente junto con la puntuación de riesgo calibrada y decide si mantener la alarma (`"alarm"`) o anularla (`"hold"`), acompañando la decisión de una justificación de una o dos frases que cita valores concretos del historial clínico.

El modelo hereda la arquitectura `gpt_oss` del base de OpenAI con aproximadamente 20.900 millones de parámetros, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, mecanismo de atención). El ajuste se realizó con LoRA de rango 32 sobre las proyecciones `q/k/v/o_proj`, fusionado en streaming a BF16, y entrenado con el framework Halo 1.3.0, que combina SFT con GRPO offline usando pérdida DAPO, regularización KL y comprobaciones de política White Circle.

Su relevancia es doble: por un lado, demuestra un flujo de post-entrenamiento clínico completo (SFT + RL con verificación de políticas) sobre un modelo abierto de 20B; por otro, publica resultados en un hospital held-out (Hospital B) distinto del de entrenamiento (Hospital A) usando el scorer oficial de PhysioNet 2019, lo que aporta evidencia de generalización cruzada entre centros. El modelo se distribuye bajo licencia Apache 2.0 y está pensado exclusivamente como demostración de investigación, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer `gpt_oss` (detalles internos no disponibles) |
| Parámetros totales | 20.914.757.184 (≈20,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, LoRA fusionado en streaming) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16` y aplica un ajuste LoRA de rango 32 sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, fusionado posteriormente a BF16 en streaming para producir un checkpoint denso. El entrenamiento se ejecutó con Halo 1.3.0 en GPUs Blackwell, con `reset_sinks: false` y FlashAttention 4. La receta combina una fase de SFT seguida de GRPO offline con pérdida DAPO, regularización KL y comprobaciones de política White Circle, que actúan como filtro de seguridad durante el RL.

Los datos de entrenamiento provienen de estancias de UCI del dataset PhysioNet/CinC 2019 (licencia CC BY 4.0) del Hospital A; no se usó MIMIC. El cribador subyacente (`models/signature-clean`) se reconstruyó a partir de Morrill et al. 2019 eliminando variables de tiempo de estancia, recuentos de mediciones y divisiones por missingness, de modo que el veto no puede apoyarse en atajos administrativos. La evaluación se realizó sobre 3.000 pacientes del Hospital B para cada una de tres semillas, usando el scorer oficial de utilidad de PhysioNet 2019. El prompt clínico se renderiza con la plantilla `gpt-oss-multiturn.jinja`, incluida en el repositorio, y la generación de la decisión JSON se inicia antes de la generación para forzar el formato de salida.

## Capacidades

- Decisión binaria de veto clínico (`"alarm"` / `"hold"`) sobre alarmas de sepsis en UCI, con justificación de una o dos frases citando valores del historial.
- Lectura e interpretación de constantes vitales y analíticas de una ventana de 24 horas junto con una puntuación de riesgo calibrada.
- Generación de salida estructurada en JSON compatible con pipelines clínicos automatizados.
- Capacidades generales heredadas del base `gpt-oss-20b`: generación de texto, razonamiento y soporte de tool calling a través de la plantilla de chat estándar.
- Soporte de conversación multi-turno mediante la plantilla `gpt-oss-multiturn.jinja`.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card no las documenta).

## Casos de uso

- **Reducción de fatiga de alarmas en UCI**: el modelo se sitúa detrás de un cribador de sepsis y filtra alarmas de baja probabilidad, reduciendo las alarmas falsas por paciente-día de 4,70 a 3,60 en el Hospital B según la evaluación publicada. Es adecuado porque su salida incluye una justificación trazable que el personal puede auditar.
- **Auditoría de cribadores existentes**: permite evaluar si un cribador concreto genera alarmas accionables o ruido, comparando la tasa de veto sobre cohorts retrospectivas antes de desplegar el cribador en producción.
- **Investigación en post-entrenamiento clínico**: sirve como referencia reproducible (código en GitHub, evaluador `judge_eval.py`) para estudiar cómo el RL con verificación de políticas afecta a la precisión clínica y a la tasa de flags de seguridad.
- **Generación de informes clínicos breves**: la capacidad de producir una justificación de una o dos frases citando valores del chart puede reutilizarse para resúmenes de turno o notas de alerta en sistemas de monitorización.
- **Simulación de escenarios de ward**: con una prevalencia simulada del 10,8%, el modelo permite estudiar el equilibrio entre sensibilidad y carga de trabajo de enfermería (5,29 a 4,12 alertas por enfermera y turno de 12 horas frente al veto del modelo base).
- **Evaluación cruzada entre hospitales**: el checkpoint está entrenado en el Hospital A y evaluado en el Hospital B, por lo que es útil como banco de pruebas para medir deriva de dominio en modelos clínicos antes de trasladarlos a un centro nuevo.
- **Prototipado de asistentes clínicos con tool calling**: la plantilla de chat estándar permite integrar el modelo en flujos de agente que consulten registros o calculadoras de riesgo, aunque con las limitaciones de contexto no documentadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el Hospital B (3.000 pacientes por semilla, scorer oficial de PhysioNet 2019):

| Medida | Comparador (veto del modelo base) | Checkpoint de tres políticas |
|---|---:|---:|
| Utilidad oficial | 0,0866 | **0,1129** |
| Alarmas falsas por paciente-día | 4,70 | **3,60** |
| Alertas estimadas por enfermera y turno de 12 h | 5,29 | **4,12** |
| Primera alerta en la ventana objetivo | 31,0% | **31,8%** |
| Cualquier alerta hasta tres horas tras el inicio | 80,4% | **79,4%** |
| Tasa de flag White Circle (200 casos, Hospital B) | 32% (checkpoint de dos políticas) | **22%** |

El modelo entrenado obtuvo utilidad de 0,1215, 0,1311 y 0,0860 en las tres semillas. En la comprobación de habilidades generales de 200 ítems alcanzó un 81,5%, frente al 89,5% del modelo base (degradación de 8 puntos). En el ward simulado con prevalencia del 10,8%, la utilidad fue de 0,2747 para el checkpoint de tres políticas y de 0,2932 para el cribador sin veto.

## Requisitos de hardware

- **VRAM estimada en BF16**: el repositorio ocupa 41,9 GB, por lo que la inferencia en BF16 requiere aproximadamente 42 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- **GPU recomendadas**: A100 80 GB, H100 80 GB o dos A100 40 GB en paralelo. El entrenamiento se realizó en GPUs Blackwell.
- **GPU de consumo**: no cabe en una RTX 4090 (24 GB) en BF16; sería necesaria cuantización a 8 o 4 bits, cuyos formatos no están documentados en la información disponible.
- **Despliegue**: vLLM o TGI para servido en BF16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clínico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucy143/gpt-oss-20b-sepsis-veto` | 20,9B | no disponible | Utilidad 0,1129 en Hospital B (mejor que el veto del base, 0,0866) | Apache 2.0 | Hugging Face, 23 descargas |
| `unsloth/gpt-oss-20b-BF16` (base) | 20,9B | no disponible | Utilidad 0,0866 como veto; 89,5% en habilidades generales | Apache 2.0 | Hugging Face |
| Checkpoint de dos políticas (mismo equipo) | 20,9B | no disponible | Tasa de flag White Circle del 32% frente al 22% del de tres políticas | Apache 2.0 | No publicado como checkpoint independiente en la información disponible |

No se dispone de comparación con otros modelos clínicos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **No es un dispositivo médico**: la model card indica explícitamente que es una demostración de investigación y no está aprobado para atención clínica.
- **Riesgo de alucinación**: las justificaciones de una o dos frases pueden citar valores del chart de forma incorrecta; no hay verificación automática de la fidelidad de las citas.
- **Degradación de habilidades generales**: el 81,5% frente al 89,5% del base en la comprobación de 200 ítems indica una pérdida de 8 puntos por el post-entrenamiento clínico.
- **Sesgo de dominio**: entrenado solo con datos del Hospital A y evaluado en el Hospital B; el comportamiento en otros centros, poblaciones o sistemas de registro es desconocido.
- **Dependencia del cribador**: el veto está calibrado contra `models/signature-clean`; usarlo con otro cribador o con puntuaciones de riesgo distintas invalida las garantías publicadas.
- **Contexto e idiomas no documentados**: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide planificar su uso en entornos multilingües o con historiales largos.
- **Ausencia de datos MIMIC**: la evaluación no cubre MIMIC, el corpus clínico más habitual, lo que limita la comparabilidad con otros trabajos.
- **Cuantización no publicada**: no hay GGUF ni versiones cuantizadas, lo que restringe el despliegue en hardware de consumo.
- **Licencia Apache 2.0**: permite uso comercial, pero el aviso de "no dispositivo médico" debe respetarse en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/gpt-oss-20b-sepsis-veto
- Dataset de entrenamiento: https://huggingface.co/datasets/lucy143/halo-sepsis-veto-training
- Writeup de la competición: https://huggingface.co/spaces/lucy143/halo-sepsis-veto
- Código: https://github.com/lucyellu/halo/tree/work
- Demo en vivo: https://catching-sepsis-sooner.lovable.app
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
