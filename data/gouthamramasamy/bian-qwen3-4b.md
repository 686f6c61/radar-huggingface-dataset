# gouthamramasamy/bian-qwen3-4b

## Resumen

bian-qwen3-4b es un ajuste fino mediante LoRA de Qwen3-4B, desarrollado por el usuario gouthamramasamy, que traduce requisitos de negocio bancario en texto libre a Service Domains de BIAN v14, devolviendo JSON estructurado con nivel de confianza, justificación y operaciones de servicio coincidentes. BIAN (Banking Industry Architecture Network) es un estándar de arquitectura empresarial para el sector financiero, y este modelo actúa como la etapa B de un pipeline de recuperación y mapeo: recibe un requisito junto con 20 Service Domains candidatos en un formato de prompt fijo y selecciona el más adecuado.

El modelo resuelve un problema concreto de los arquitectos de soluciones y empresa: mapear descripciones de aplicaciones, requisitos funcionales o declaraciones de RFP al Service Landscape de BIAN sin hacerlo manualmente. Con 4.022 millones de parámetros y una ventana de contexto heredada de Qwen3-4B, se distribuye tanto como adaptador PEFT (safetensors) como en formato GGUF cuantizado Q8_0 para su uso con Ollama o llama.cpp. La licencia es Apache-2.0, lo que facilita su adopción comercial.

Su relevancia radica en que demuestra un caso de uso vertical muy específico con un conjunto de datos pequeño (~1.060 ejemplos) y una mejora medible en precisión top-1 (de 0,571 a 0,648) sobre el modelo base, a costa de una reducción del recall. Es un ejemplo de cómo el ajuste fino con QLoRA puede especializar un modelo pequeño para una tarea de clasificación estructurada con restricciones de esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B) con adaptador LoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; GGUF Q8_0 para inferencia |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only de 4.022 millones de parámetros. Sobre él se aplica un adaptador LoRA con r=16, alpha=32, aplicado a todas las proyecciones de atención y MLP. El entrenamiento se realizó con QLoRA en 4 bits, 2 épocas, learning rate 2e-4 con scheduler coseno, batch efectivo de 8 y cálculo de pérdida únicamente sobre la respuesta, con el modo de razonamiento (thinking) desactivado. Se usó Unsloth como framework de entrenamiento.

El conjunto de datos consta de aproximadamente 1.060 ejemplos de requisito a mapeo, anotados por el autor con Service Domains primarios y de soporte, justificación y confianza. Cada prompt de entrenamiento incluye los 20 candidatos devueltos por recuperación híbrida con BGE-M3, de modo que el modelo aprende a seleccionar el Service Domain correcto incluso cuando la recuperación lo sitúa en las posiciones 3 a 20. Los datos de entrenamiento no se han publicado. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generación de texto y clasificación estructurada: mapea requisitos de negocio bancario a Service Domains de BIAN v14.
- Salida en JSON con campos de confianza, justificación y operaciones de servicio coincidentes.
- Selección de Service Domain entre 20 candidatos proporcionados en el prompt, incluso cuando el correcto está en posiciones bajas de la recuperación.
- Capacidad de elegir el Service Domain correcto cuando la recuperación lo sitúa en las posiciones 3 a 10 (top-1 sube de 0,40 a 0,75 en el split de validación).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No se documentan capacidades de agente ni razonamiento multi-paso.
- Multilingüe: solo inglés.
- No se documentan capacidades de visión ni audio.
- Modo thinking desactivado durante el entrenamiento.

## Casos de uso

- Mapeo de requisitos de negocio a BIAN: un arquitecto de soluciones introduce un requisito en texto libre y el modelo devuelve el Service Domain de BIAN v14 correspondiente con justificación y confianza, acelerando el análisis inicial de encaje arquitectónico.
- Análisis de RFP: en procesos de licitación, el equipo puede procesar declaraciones de RFP y obtener un mapeo preliminar a Service Domains para priorizar el análisis manual.
- Documentación de aplicaciones existentes: a partir de descripciones de aplicaciones, el modelo sugiere qué Service Domains cubre cada sistema, útil para inventarios de arquitectura empresarial.
- Asistencia en diseño de soluciones: integrado en la herramienta bian-mapper, permite a los equipos de arquitectura explorar alternativas de mapeo antes de la revisión humana.
- Clasificación por lotes de requisitos: al ser un modelo de 4B con GGUF Q8_0, puede ejecutarse en hardware modesto para procesar lotes de requisitos y generar un borrador de mapeo que luego se revisa.
- Formación y onboarding: sirve como herramienta de apoyo para que nuevos arquitectos aprendan la relación entre requisitos funcionales y el Service Landscape de BIAN, mostrando la justificación de cada mapeo.
- Validación de pipelines de recuperación: al comparar las salidas del modelo con y sin lista de candidatos, los equipos pueden evaluar la calidad de su recuperación BGE-M3.

## Benchmarks y rendimiento

Evaluación sobre 91 requisitos anotados y no vistos durante el entrenamiento, con recuperación idéntica para ambos modelos.

| Métrica | Qwen3-4B (base) | bian-qwen3-4b |
|---|---|---|
| Precisión top-1 | 0,571 | 0,648 |
| Precisión | 0,571 | 0,810 |
| Recall | 0,726 | 0,510 |
| F1 | 0,639 | 0,626 |
| Service Domains alucinados | 0 | 0 |

En el split de validación, cuando la recuperación sitúa el Service Domain correcto en las posiciones 3 a 10, la precisión top-1 pasa de 0,40 a 0,75.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar Qwen3-4B en precisión completa o cuantizada; el GGUF Q8_0 ocupa aproximadamente 4,4 GB, por lo que se necesitan al menos 6-8 GB de VRAM para inferencia cómoda.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM usando el GGUF Q8_0; en 4-bit cabría en GPUs de 6 GB.
- Opciones de despliegue: Ollama (ollama pull goutham/bian-qwen3-4b), llama.cpp con el GGUF, vLLM o TGI con el adaptador PEFT sobre Qwen3-4B.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bian-qwen3-4b | 4.022 M | no disponible | Mapeo a BIAN v14 | Apache-2.0 | Hugging Face, Ollama |
| Qwen3-4B (base) | 4.022 M | no disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| Modelos de clasificación genéricos | variable | variable | Clasificación de texto | variable | variable |

No se dispone de información sobre otros modelos especializados en mapeo a BIAN en la documentación proporcionada.

## Limitaciones y advertencias

- Suele devolver un único Service Domain primario; los Service Domains de soporte (por ejemplo, Standing Order a Payment Order Initiation) a menudo se omiten, lo que reduce el recall frente al modelo base (0,510 frente a 0,726).
- Depende de la recuperación: si el Service Domain correcto no está entre los 20 candidatos (aproximadamente el 13% en el benchmark), el modelo no puede seleccionarlo.
- Solo cubre BIAN v14 y solo inglés.
- Sin la lista de candidatos y la restricción de esquema (por ejemplo, con ollama run directo), las salidas no están garantizadas como nombres válidos de Service Domains de BIAN.
- Es una ayuda a la decisión, no una autoridad: la salida debe ser revisada por alguien con conocimiento de BIAN.
- Riesgo de alucinación: el autor reporta 0 Service Domains alucinados en la evaluación, pero el riesgo persiste fuera del formato de prompt previsto.
- Los datos de entrenamiento no se han publicado, lo que limita la reproducibilidad.
- Licencia Apache-2.0 permite uso comercial, pero el contenido de BIAN v14 deriva de su Service Landscape (Apache-2.0) y el modelo base Qwen3-4B es de Alibaba Cloud (Apache-2.0); se debe mantener la atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gouthamramasamy/bian-qwen3-4b
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio bian-mapper: https://github.com/goutham200589/bian-mapper
- Código del prompt y esquema: https://github.com/goutham200589/bian-mapper/blob/main/src/bian_mapper/mapper.py
- Paquete en Ollama: ollama pull goutham/bian-qwen3-4b
