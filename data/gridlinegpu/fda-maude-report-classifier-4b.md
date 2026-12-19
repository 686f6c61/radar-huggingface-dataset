# gridlinegpu/fda-maude-report-classifier-4b

## Resumen

`gridlinegpu/fda-maude-report-classifier-4b` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Gridline (gridlinegpu), que clasifica narrativas de eventos adversos de dispositivos médicos del sistema MAUDE de la FDA estadounidense (openFDA). A partir del texto libre de un informe, el modelo devuelve un objeto JSON con cuatro códigos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.

El adaptador se entrenó con 12.691 informes MAUDE de openFDA (10.000 recibidos entre enero de 2025 y mayo de 2026, más 2.691 de junio a septiembre de 2026), usando como etiquetas los códigos tal como los registraron los declarantes, sin etiquetado sintético. La versión publicada es la v2, la promovida en el caso de estudio de Gridline, con una precisión del 92,1 % en tipo de evento y del 73,6 % en problema del dispositivo sobre 1.200 informes de octubre y noviembre de 2026.

Su relevancia radica en que ofrece una alternativa autoalojada y de código abierto (Apache 2.0) para una tarea regulatoria concreta, con resultados superiores a modelos propietarios de mayor tamaño en el benchmark publicado por el autor. El aviso del propio autor es explícito: no es un modelo para uso clínico y su salida requiere revisión humana cualificada antes de cualquier uso regulatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA (rango 16, alpha 32, proyecciones de atención y MLP) |
| Parametros totales | 4B en el modelo base; parámetros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (`en`), narrativas en el estilo MAUDE de la FDA |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3.5-4B |
| Libreria | PEFT (compatible con Transformers) |
| Pipeline | text-generation |
| Dataset de entrenamiento | gridlinegpu/fda-maude-classification-benchmark (12.691 informes openFDA) |
| Salida | Objeto JSON con cuatro campos (`event_type`, `device_problem`, `patient_problem`, `specialty`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó a través de la API de fine-tuning de Gridline con sus ajustes por defecto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

Los datos de entrenamiento proceden de 12.691 informes MAUDE de openFDA: 10.000 recibidos entre enero de 2025 y mayo de 2026, más 2.691 de junio a septiembre de 2026. Ningún tipo de dispositivo supera el 5 % del conjunto y se eliminaron narrativas duplicadas. Las etiquetas son los códigos registrados en los propios informes, sin generación ni anotación por parte de modelos. Las narrativas están redactadas en el estilo de la FDA, con detalles personales y confidenciales redactados como `(b)(6)` y `(b)(4)`. El adaptador espera un prompt de sistema con las listas de etiquetas permitidas (`prompt_system.txt`) y la narrativa del informe como mensaje de usuario; la decodificación recomendada es greedy (`do_sample=False`) y con `enable_thinking=False`.

## Capacidades

- Clasificación estructurada de narrativas de eventos adversos en cuatro campos simultáneos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.
- Generación de salida JSON conforme a un esquema (`output_schema.json`), apta para consumo programático.
- Clasificación multietiqueta en la práctica: un informe con varios códigos registrados se considera correcto si la etiqueta coincide con cualquiera de ellos.
- Inferencia en modo no-thinking (el prompt de ejemplo desactiva las etiquetas think del modelo base).
- No dispone de capacidades de visión, audio, tool calling ni razonamiento agéntico; su función es exclusivamente de clasificación de texto.
- Soporte multilingüe limitado al inglés, restringido al estilo de redacción de MAUDE.

## Casos de uso

- Triaje automatizado de informes MAUDE en un equipo de vigilancia postcomercial: el modelo asigna los cuatro códigos en una sola pasada sobre la narrativa, lo que permite priorizar los informes que requieren revisión humana antes de su envío regulatorio.
- Preetiquetado en flujos de revisión humana: el JSON generado se presenta al revisor como propuesta editable, reduciendo el tiempo de codificación manual en informes con narrativas largas y terminología de la FDA.
- Detección de tendencias por especialidad médica: al clasificar la especialidad con un 81,9 % de precisión en el benchmark, permite agrupar informes por área clínica y detectar incrementos anómalos de eventos en dispositivos concretos.
- Monitorización de problemas de dispositivo: la salida de `device_problem` (73,6 % de precisión) sirve para construir alertas sobre categorías concretas, como "Detachment of Device or Device Component", en pipelines internos de calidad.
- Enriquecimiento de bases de datos de farmacovigilancia y vigilancia de dispositivos: el modelo convierte texto no estructurado en columnas categóricas normalizadas que se pueden indexar y consultar en un almacén de datos.
- Evaluación comparativa de proveedores de IA en tareas regulatorias: el benchmark público y las predicciones del autor permiten reproducir la comparación con modelos propietarios (Claude Opus 5.5, Claude Sonnet 5.5) en el mismo conjunto de 1.200 informes.
- Investigación académica sobre clasificación de eventos adversos: el adaptador y su benchmark sirven como línea base reproducible para experimentos con modelos de 4B en dominios regulados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.200 informes recibidos en octubre y noviembre de 2026 (posteriores a todos los datos de entrenamiento), precisión en porcentaje, temperatura 0:

| Modelo | Tipo de evento | Problema del dispositivo | Problema del paciente | Especialidad |
|---|---|---|---|---|
| **Este adaptador (v2)** | **92,1** | **73,6** | **86,3** | **81,9** |
| Claude Opus 5.5, effort medium | 91,0 | 51,4 | 81,0 | 81,0 |
| Claude Sonnet 5.5, effort high | 86,9 | 47,3 | 81,3 | 77,6 |
| qwen3.8-27b, zero-shot | 74,8 | 45,8 | 80,7 | 57,2 |

La precisión se mide como acuerdo con los códigos registrados por los declarantes. Los intervalos de confianza y las predicciones de cada modelo están en el repositorio del benchmark. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 4B parámetros; en bfloat16 se sitúa en torno a 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3070/4060 Ti o superiores); A100, H100 o L40S para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: Transformers + PEFT (flujo documentado por el autor), vLLM y TGI (con fusión previa del adaptador al modelo base), llama.cpp/Ollama (requiere conversión a GGUF del modelo base y fusión del adaptador).
- Latencia y throughput: no disponibles; no se han publicado mediciones en la información proporcionada. El autor indica decodificación greedy y `max_new_tokens=128`, lo que acota la longitud de salida por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en el benchmark MAUDE |
|---|---|---|---|---|---|
| gridlinegpu/fda-maude-report-classifier-4b | 4B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (PEFT) | 92,1 / 73,6 / 86,3 / 81,9 |
| Claude Opus 5.5 (effort medium) | No disponible | No disponible | Propietaria | API de Anthropic | 91,0 / 51,4 / 81,0 / 81,0 |
| Claude Sonnet 5.5 (effort high) | No disponible | No disponible | Propietaria | API de Anthropic | 86,9 / 47,3 / 81,3 / 77,6 |
| qwen3.8-27b, zero-shot | 27B | No disponible | No disponible en la información | No disponible en la información | 74,8 / 45,8 / 80,7 / 57,2 |

La comparativa se limita a los modelos evaluados por el autor en su benchmark. No se dispone de datos de otros adaptadores LoRA comparables para esta tarea en la información proporcionada.

## Limitaciones y advertencias

- No es apto para uso clínico: el modelo codifica informes tal como lo hicieron sus declarantes; no diagnostica, no evalúa causalidad ni ofrece consejo médico, y su salida requiere revisión por personal cualificado antes de cualquier uso regulatorio.
- Sesgo temporal: entrenado con informes hasta septiembre de 2026; la precisión en especialidad cae a medida que cambia la mezcla de dispositivos, por lo que el autor recomienda reentrenar con informes recientes.
- Una etiqueta por campo: los informes con varios códigos de problema de dispositivo o de paciente se consideran correctos si la etiqueta coincide con cualquiera de ellos, lo que puede sobreestimar el rendimiento real en informes multicódigo.
- Limitación idiomática: solo narrativas en inglés y en el estilo de redacción de MAUDE; no se ha validado en otros idiomas ni en textos clínicos generales.
- Riesgo de alucinación: el modelo genera JSON libre; conviene validar la salida contra `labels.json` y `output_schema.json` para descartar etiquetas fuera del conjunto permitido.
- Datos redactados: las narrativas de la FDA contienen redacciones `(b)(6)` y `(b)(4)`, y algunos informes de revisión bibliográfica citan al autor de correspondencia de un artículo publicado; el modelo puede verse afectado por esa información incompleta o sensible.
- Licencia Apache 2.0, igual que el modelo base Qwen3.5-4B; no se indica ninguna restricción adicional de uso comercial en la información disponible.
- El modelo no está respaldado por la FDA y los informes de eventos adversos por sí solos no establecen que un dispositivo causara el evento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del benchmark, predicciones y preregistros: https://github.com/GridlineGPU/fda-maude-classification-benchmark
- Caso de estudio en el blog de Gridline: https://gridlinegpu.com/blog/fda-device-reports
- Resultados completos, coste y metodología: https://gridlinegpu.com/benchmarks/fda-maude
- Dataset de benchmark: gridlinegpu/fda-maude-classification-benchmark (referenciado en la ficha del modelo)
- openFDA: https://open.fda.gov
