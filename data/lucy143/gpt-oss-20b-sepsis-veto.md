# lucy143/gpt-oss-20b-sepsis-veto

## Resumen

`lucy143/gpt-oss-20b-sepsis-veto` es un checkpoint post-entrenado a partir de `unsloth/gpt-oss-20b-BF16`, el modelo abierto de OpenAI con arquitectura Mixture-of-Experts y 20.914.757.184 parámetros totales. Lo desarrolla el equipo liderado por `@lucyellu` para la competición White Circle Halo, en la pista `ft-gpt-oss`. El modelo no es un chatbot clínico genérico: actúa como una capa de veto horaria detrás de un cribador de sepsis en UCI sin atajos (`models/signature-clean`), de modo que cuando el cribador dispara una alarma, este modelo inspecciona las constantes vitales y analíticas de las últimas 24 horas junto con la puntuación de riesgo calibrada y decide si mantiene la alarma (`"alarm"`) o la anula (`"hold"`), acompañando la decisión de una justificación de una o dos frases que cita valores concretos del historial.

El ajuste se realizó con Halo 1.3.0 mediante SFT más GRPO offline con pérdida DAPO, regularización KL y comprobaciones de política White Circle. Se aplicó LoRA de rango 32 sobre las proyecciones `q/k/v/o_proj` y se fusionó en streaming a BF16. El entrenamiento usó datos de pacientes del Hospital A del conjunto PhysioNet/CinC 2019 y la evaluación se hizo sobre 3.000 pacientes del Hospital B por cada una de tres semillas, con el scorer oficial de utilidad de PhysioNet 2019.

La relevancia del modelo es doble: por un lado, demuestra un flujo de post-entrenamiento con RL verificable sobre un modelo MoE abierto de 20B; por otro, cuantifica el compromiso clásico en alertas de sepsis entre sensibilidad y carga de trabajo de enfermería. Frente al veto del modelo base, la utilidad oficial sube de 0,0866 a 0,1129 y las falsas alarmas por paciente-día bajan de 4,70 a 3,60. Es, en todo caso, una demostración de investigación: no es un dispositivo médico ni está aprobado para uso asistencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia gpt-oss), post-entrenado con LoRA fusionada |
| Parametros totales | 20.914.757.184 (20,9B) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el checkpoint publicado esta en BF16 (repo de 41,9 GB) |
| Idiomas soportados | no disponible; prompts clinicos en ingles segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); plantilla de chat `gpt-oss-multiturn.jinja` incluida como fichero aparte |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un transformer con mezcla de expertos de aproximadamente 20,9B parámetros. Sobre esa base se aplicó un LoRA de rango 32 limitado a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, que posteriormente se fusionó en streaming a BF16 para producir el checkpoint final. El post-entrenamiento se ejecutó con el framework Halo 1.3.0 e incluyó una fase de SFT seguida de GRPO offline con pérdida DAPO, regularización KL y verificaciones de política White Circle. El entrenamiento se realizó en GPUs Blackwell con FlashAttention 4 y `reset_sinks: false`.

Los datos de entrenamiento provienen de estancias de UCI del Hospital A del conjunto PhysioNet/CinC 2019 (licencia CC BY 4.0); no se usó MIMIC. El dataset asociado es `lucy143/halo-sepsis-veto-training`. La tarea aprendida es una decisión binaria estructurada (mantener o vetar la alarma) con justificación textual breve que debe citar valores del chart de 24 horas. La evaluación se hizo sobre el Hospital B, un dominio distinto al de entrenamiento, lo que convierte el resultado en una prueba de generalización entre hospitales. La model card reporta también una comprobación de habilidades generales de 200 ítems en la que el modelo ajustado obtiene 81,5% frente al 89,5% del modelo base, lo que indica una pérdida de capacidades generales tras el ajuste clínico.

## Capacidades

- Clasificación clínica binaria de alarmas de sepsis: emite `"alarm"` (mantener) o `"hold"` (vetar) para cada alarma horaria del cribador.
- Justificación textual de una o dos frases citando valores concretos del historial de constantes y analíticas de 24 horas.
- Procesamiento de series temporales clínicas en formato de prompt estructurado, con puntuación de riesgo calibrada incluida como entrada.
- Generación de decisiones en formato JSON con arranque anticipado de la respuesta (el evaluador inicia el objeto JSON antes de la generación).
- Soporte de tool calling y del template de chat estándar de gpt-oss para la comprobación de habilidades generales.
- Capacidades generales heredadas del modelo base (razonamiento, código, matemáticas, multilingüismo) parcialmente conservadas: 81,5% en la prueba de habilidades generales de 200 ítems.
- No se documentan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Reducción de fatiga de alarmas en UCI: el modelo se sitúa detrás de un cribador de sepsis y filtra alarmas de baja utilidad, bajando de 4,70 a 3,60 falsas alarmas por paciente-día y de 5,29 a 4,12 alertas estimadas por enfermera y turno de 12 horas en la evaluación sobre Hospital B.
- Investigación en post-entrenamiento con RL verificable: sirve como referencia reproducible de un pipeline SFT + GRPO con pérdida DAPO y regularización KL sobre un MoE abierto de 20B, con código y evaluador publicados.
- Estudio de generalización entre hospitales: al entrenar en Hospital A y evaluar en Hospital B, permite analizar la transferencia de políticas clínicas entre dominios con distribuciones de datos distintas.
- Auditoría de decisiones clínicas asistidas: la justificación textual con valores citados del chart facilita la revisión posterior por parte de clínicos e investigadores, aunque no sustituye la validación regulatoria.
- Benchmarking de scorers de sepsis: el modelo y su evaluador (`competition/sepsis/judge_eval.py`) permiten comparar variantes de cribadores y políticas de veto con la métrica oficial de utilidad de PhysioNet 2019.
- Docencia y simulación clínica: en un entorno simulado de ward con 10,8% de sepsis, el checkpoint alcanza una utilidad de 0,2747 frente a 0,2932 del cribador sin veto, lo que permite estudiar el equilibrio sensibilidad-carga de trabajo en escenarios controlados.
- Prototipado de agentes clínicos con tool calling: el template estándar de gpt-oss permite integrar el modelo en pipelines que consulten fuentes de datos adicionales antes de emitir la decisión.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de retención del Hospital B (3.000 pacientes por semilla, scorer oficial de PhysioNet 2019):

| Medida | Comparador (veto del modelo base) | Checkpoint de tres políticas |
|---|---:|---:|
| Utilidad oficial | 0,0866 | 0,1129 |
| Falsas alarmas por paciente-día | 4,70 | 3,60 |
| Alertas estimadas por enfermera y turno de 12 h | 5,29 | 4,12 |
| Primera alerta en la ventana objetivo frente a cribador sin veto | 31,0% | 31,8% |
| Cualquier alerta hasta tres horas tras el inicio frente a cribador sin veto | 80,4% | 79,4% |
| Tasa de bandera White Circle frente a checkpoint de dos políticas (200 casos de Hospital B) | 32% | 22% |

Resultados por semilla del modelo entrenado: 0,1215, 0,1311 y 0,0860. En el ward simulado con 10,8% de sepsis, la utilidad fue 0,2747 para el checkpoint de tres políticas y 0,2932 para el cribador sin veto. La comprobación de habilidades generales de 200 ítems dio 81,5% frente a 89,5% del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica requiere GPUs de 80 GB o reparto multi-GPU.
- Cuantización a 8 bits: alrededor de 21 GB de pesos, viable en una A100 40 GB o H100; a 4 bits, alrededor de 11-12 GB, lo que permitiría ejecución en GPUs consumer de 16 GB o más, aunque no se han publicado cuantizaciones oficiales de este checkpoint.
- GPUs recomendadas: A100 80 GB, H100 80 GB, H200 o múltiples RTX 4090/A6000 para reparto. El entrenamiento original se hizo en GPUs Blackwell con FlashAttention 4.
- Cabe en consumer GPU únicamente con cuantización agresiva (4 bits) y ventanas de contexto reducidas.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama para versiones cuantizadas; la model card incluye la plantilla `gpt-oss-multiturn.jinja` para servir el prompt clínico.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-sepsis-veto | 20,9B | no disponible | Apache 2.0 | Veto clínico de sepsis (SFT + GRPO) | Hugging Face, 0 descargas |
| unsloth/gpt-oss-20b-BF16 (base) | 20,9B | no disponible | Apache 2.0 | Modelo generalista de razonamiento | Hugging Face, ampliamente usado |
| Cribador `signature-clean` (Morrill et al. 2019) | no aplica (modelo estadístico) | no aplica | según implementación | Cribador de sepsis sin atajos | Código en el repositorio del proyecto |

La comparación directa de rendimiento entre el checkpoint ajustado y su base está recogida en la tabla de benchmarks: el ajuste mejora la utilidad oficial y reduce falsas alarmas a costa de una caída de 8 puntos en la prueba de habilidades generales. No se dispone de comparación con otros modelos clínicos de sepsis en la información proporcionada.

## Limitaciones y advertencias

- Solo para demostración de investigación: no es un dispositivo médico y no está aprobado para atención clínica.
- Entrenado únicamente con datos del Hospital A de PhysioNet/CinC 2019; la generalización a otros hospitales, países o poblaciones no está garantizada más allá de la evaluación en Hospital B.
- En el ward simulado, el modelo con veto obtiene menor utilidad que el cribador sin veto (0,2747 frente a 0,2932), lo que indica que el veto no siempre mejora el resultado global.
- Ligera pérdida de sensibilidad: la detección de cualquier alerta hasta tres horas tras el inicio baja de 80,4% a 79,4% frente al cribador sin veto.
- Degradación de capacidades generales: 81,5% frente a 89,5% del modelo base en la prueba de habilidades generales, por lo que no es recomendable como modelo de propósito general.
- Riesgo de alucinación en las justificaciones: aunque el modelo debe citar valores del chart, no hay garantía formal de que cada cifra citada sea correcta.
- Idiomas soportados no documentados; los prompts clínicos de la model card están en inglés.
- Sesgos potenciales derivados de la distribución de la cohorte PhysioNet 2019 (pacientes de UCI de un conjunto limitado de hospitales), no caracterizados en la información disponible.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el uso clínico real requiere validación regulatoria independiente y auditoría de sesgos.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/gpt-oss-20b-sepsis-veto
- Writeup en Hugging Face Spaces: https://huggingface.co/spaces/lucy143/halo-sepsis-veto
- Código del proyecto: https://github.com/lucyellu/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/lucy143/halo-sepsis-veto-training
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- PhysioNet/CinC Challenge 2019: https://physionet.org/content/challenge-2019/
