# lucy143/gpt-oss-20b-sepsis-veto

## Resumen

Qualm es un ajuste fino supervisado y posteriormente optimizado con GRPO del modelo `unsloth/gpt-oss-20b-BF16`, desarrollado por Lucy Lu (lucy143) para la competición White Circle Halo en la categoría `ft-gpt-oss`. El modelo actúa como un "segundo lector" o veto clínico horario detrás de un cribador de sepsis en unidades de cuidados intensivos (UCI): cuando el cribador dispara una alarma, Qualm inspecciona las constantes vitales y analíticas de las últimas 24 horas junto con la puntuación de riesgo calibrada y decide si mantenerla (`alarm`) o vetarla (`hold`), acompañando la decisión de una justificación de una o dos frases que cita valores concretos del historial.

El objetivo es reducir la fatiga de alarmas en entornos de UCI sin sacrificar sensibilidad: según la model card, el checkpoint reduce las alarmas falsas por paciente-día de 4,70 a 3,60 y las alertas estimadas por enfermera en un turno de 12 horas de 5,29 a 4,12, manteniendo la primera alerta en ventana objetivo en torno al 31,8 % frente al 31,0 % del cribador sin veto. La relevancia actual radica en que demuestra un pipeline completo de post-entrenamiento (SFT + GRPO offline con pérdida DAPO, regularización KL y comprobaciones de política White Circle) aplicado a un dominio clínico de alto riesgo sobre un modelo abierto de 20 mil millones de parámetros.

El modelo se distribuye con licencia Apache 2.0, un tamaño de repositorio de 41,9 GB y pesos en safetensors. Está construido sobre la arquitectura gpt-oss de OpenAI, aunque la información disponible no detalla los parámetros totales ni la longitud de contexto exacta del checkpoint resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gpt-oss (transformer, base `unsloth/gpt-oss-20b-BF16`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `unsloth/gpt-oss-20b-BF16` y aplica un LoRA con rango 32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, fusionado en streaming a BF16. El post-entrenamiento se realizó con Halo 1.3.0, que combina SFT con GRPO offline usando pérdida DAPO, regularización KL y comprobaciones de política White Circle. El entrenamiento se ejecutó en hardware Blackwell con `reset_sinks: false` y FlashAttention 4.

Los datos de entrenamiento provienen de estancias de UCI de PhysioNet/CinC 2019 (licencia CC BY 4.0) del denominado Hospital A, y la evaluación se realizó sobre el Hospital B. No se usó MIMIC. El cribador subyacente (`models/signature-clean`) se reconstruyó a partir de Morrill et al. 2019 eliminando el tiempo de estancia en UCI, los recuentos de mediciones y las divisiones por valores faltantes, para evitar atajos. El modelo se sirve con la plantilla Harmony del modelo base, lo que permite razonar antes de responder con esfuerzo medio por defecto; el repositorio incluye además una plantilla `gpt-oss-multiturn.jinja` específica para el prompt clínico.

## Capacidades

- Decisión binaria de veto clínico: emite `alarm` o `hold` sobre alarmas de sepsis generadas por un cribador externo.
- Justificación textual de una o dos frases citando valores concretos del historial de 24 horas.
- Razonamiento previo a la respuesta mediante la plantilla Harmony (canal de razonamiento con esfuerzo medio por defecto).
- Procesamiento de series temporales clínicas estructuradas: constantes vitales y analíticas de cabecera de 24 horas.
- Integración con puntuaciones de riesgo calibradas externas como entrada adicional.
- Capacidades generales heredadas del modelo base gpt-oss-20b (generación de texto, razonamiento, código), verificadas con una prueba de habilidades generales de 200 ítems en la que obtuvo un 93,0 % frente al 92,5 % del base.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reducción de fatiga de alarmas en UCI: el modelo se coloca como segunda capa tras un cribador de sepsis y veta alarmas de baja probabilidad, reduciendo las alarmas falsas por paciente-día de 4,70 a 3,60 según la evaluación en Hospital B.
- Priorización de alertas por turno de enfermería: al estimar 4,12 alertas por enfermera en un turno de 12 horas frente a 5,29 sin veto, permite planificar la carga de trabajo asistencial de forma más realista.
- Auditoría clínica de decisiones de alarma: la justificación textual con valores citados del historial facilita la revisión posterior por parte de equipos de calidad asistencial.
- Investigación en cribado de sepsis: sirve como referencia reproducible para estudiar el efecto del veto sobre sensibilidad y utilidad en cohortes independientes (Hospital B).
- Desarrollo de pipelines de post-entrenamiento clínico: el código y la receta Halo (SFT + GRPO con DAPO) son reutilizables para otros dominios de decisión binaria con justificación.
- Evaluación comparativa de modelos abiertos en tareas clínicas: el checkpoint y el evaluador (`judge_eval.py`) permiten reproducir experimentos con semillas fijas sobre el scorer oficial de PhysioNet 2019.
- Demostración interactiva: el espacio de Hugging Face y la demo en vivo permiten explorar el comportamiento del veto sin infraestructura propia.

## Benchmarks y rendimiento

Resultados en Hospital B (3.000 pacientes por semilla, tres semillas, scorer oficial de PhysioNet 2019):

| Medida | Comparador (veto del modelo base) | Checkpoint de tres políticas |
|---|---:|---:|
| Utilidad oficial | 0,0866 | 0,1129 |
| Alarmas falsas por paciente-día | 4,70 | 3,60 |
| Alertas estimadas por enfermera en turno de 12 h | 5,29 | 4,12 |
| Primera alerta en ventana objetivo (vs cribador sin veto) | 31,0 % | 31,8 % |
| Cualquier alerta hasta inicio + 3 h (vs cribador sin veto) | 80,4 % | 79,4 % |
| Tasa de bandera White Circle (vs checkpoint de dos políticas, 200 casos) | 32 % | 22 % |

Puntuaciones de utilidad por semilla: 0,1215, 0,1311 y 0,0860. En el entorno simulado de una planta con 10,8 % de sepsis, la utilidad fue de 0,2747 para el checkpoint de tres políticas y de 0,2932 para el cribador sin veto. Prueba de habilidades generales de 200 ítems: 93,0 % frente al 92,5 % del base en la misma configuración de 1× H100.

## Requisitos de hardware

- El repositorio ocupa 41,9 GB en BF16; el modelo base es de 20 mil millones de parámetros, por lo que la inferencia en BF16 requiere del orden de 40 GB de VRAM (estimación orientativa; el alcance del recuento de parámetros no está verificado).
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB. La evaluación del autor se realizó en 1× H100.
- En GPU de consumo (RTX 4090, 24 GB) sería necesario cuantizar; no se han publicado pesos GGUF ni cuantizaciones oficiales en la información disponible.
- Despliegue recomendado: vLLM con la imagen `halo:vllm-0.32.0-1.3.0`, añadiendo el plugin de parser de razonamiento (`--reasoning-parser-plugin /opt/gpt_oss_reasoning_parser.py --reasoning-parser openai_gptoss`), ya que la imagen desactiva el manejo nativo de gpt-oss de vLLM.
- Compatibilidad con llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| lucy143/gpt-oss-20b-sepsis-veto | no disponible (base de 20 B) | no disponible | Apache 2.0 | Veto clínico de sepsis con justificación |
| unsloth/gpt-oss-20b-BF16 (base) | 20 B | no disponible | Apache 2.0 | Modelo general de propósito general |
| Cribador `signature-clean` (Morrill et al. 2019) | no aplica (modelo estadístico) | no aplica | no disponible | Cribado de sepsis sin veto |

La comparación directa con otros modelos clínicos abiertos de la misma categoría no está disponible en la información proporcionada. El comparador natural es el propio modelo base, frente al que el checkpoint mejora en utilidad oficial (0,1129 vs 0,0866) y reduce alarmas falsas (3,60 vs 4,70 por paciente-día).

## Limitaciones y advertencias

- Demostración de investigación únicamente: no es un dispositivo médico ni está aprobado para uso asistencial.
- Entrenado con estancias de UCI de PhysioNet/CinC 2019 de un solo hospital (Hospital A) y evaluado en un segundo hospital (Hospital B); la generalización a otras instituciones no está demostrada.
- En el entorno simulado con 10,8 % de sepsis, la utilidad del checkpoint (0,2747) es inferior a la del cribador sin veto (0,2932), lo que indica que el veto puede degradar la utilidad global en escenarios de baja prevalencia.
- La sensibilidad se reduce ligeramente: cualquier alerta hasta inicio + 3 h baja del 80,4 % al 79,4 %.
- Variabilidad entre semillas notable: utilidad de 0,1215, 0,1311 y 0,0860, lo que sugiere inestabilidad del rendimiento.
- La plantilla de chat por defecto es la Harmony del base; si se sirve con vLLM sin el parser de razonamiento adecuado, el texto de razonamiento queda en la respuesta.
- Una plantilla anterior publicada por el autor forzaba un canal de razonamiento vacío y degradaba la aritmética; debe usarse la plantilla actual.
- Riesgo de alucinación en las justificaciones clínicas: el modelo cita valores del historial, pero no se ha validado la fidelidad de esas citas de forma independiente.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la model card está en inglés y el prompt clínico se renderiza en inglés.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero ello no exime del cumplimiento normativo sanitario (MDR/FDA) ni de las licencias de los datos de entrenamiento (PhysioNet CC BY 4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/gpt-oss-20b-sepsis-veto
- Dataset de entrenamiento: https://huggingface.co/datasets/lucy143/halo-sepsis-veto-training
- Writeup (Space): https://huggingface.co/spaces/lucy143/halo-sepsis-veto
- Código (rama work): https://github.com/lucyellu/halo/tree/work
- Demo en vivo: https://catching-sepsis-sooner.lovable.app
- GitHub del autor: https://github.com/lucyellu
- Perfil de Hugging Face: https://huggingface.co/lucy143
- X del autor: https://x.com/laissez_fairie
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
