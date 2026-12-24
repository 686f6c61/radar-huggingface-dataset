# Moi7/guardpulse-triage-multilingual

## Resumen

GuardPulse es un adaptador LoRA sobre Gemma 3 4B (versión preentrenada) orientado a la clasificación y el despacho estructurado de informes de emergencia. Lo desarrolla Moi7 (usuario de Hugging Face) dentro de la Adaptive Intelligence Challenge (HackCulture × Adaption), y su objetivo es convertir mensajes SOS ciudadanos, alertas meteorológicas y registros de infraestructura —ruidosos, con abreviaturas, lenguaje de pánico y ubicaciones incompletas— en payloads JSON estrictos y anclados al texto de entrada.

Su relevancia está en el formato de salida controlado: seis claves obligatorias (`severity`, `hazard_type`, `extracted_location`, `missing_critical_info`, `recommended_action`, `requires_human_verification`) pensadas para integrarse directamente en sistemas de despacho, y una instrucción explícita de no inventar coordenadas, unidades ni teléfonos. El autor reporta en su model card una mejora de +40 puntos (de 30% a 70%) en la tasa de victoria de triaje de amenazas de emergencia frente al modelo base, evaluado con AutoScientist.

Se publica con licencia Apache 2.0 y tecnología PEFT, con un modelo base de aproximadamente 4.000 millones de parámetros. El adaptador tiene muy poca tracción todavía: 0 descargas y 0 likes en el momento de escribir esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parámetros totales | ~4B en el modelo base (`google/gemma-3-4b-pt`); parámetros del adaptador LoRA: no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponibles (el modelo se distribuye como adaptador LoRA sin cuantizar; cuantizaciones como GGUF o AWQ no se mencionan) |
| Idiomas soportados | inglés (`en` en la model card; el nombre del modelo indica "multilingual", pero no se documentan idiomas adicionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA en formato PEFT (safetensors presumiblemente, no especificado); el modelo base en formato Hugging Face estándar |

## Arquitectura y entrenamiento

GuardPulse no es un modelo entrenado desde cero, sino un adaptador LoRA sobre `google/gemma-3-4b-pt`. La configuración del adaptador es `r=32`, `alpha=64`, `dropout=0`, con learning rate de 5e-5, scheduler coseno, 3 épocas y precisión mixta BF16 con pesos maestros en FP32. El entrenamiento es Supervised Fine-Tuning (SFT) sobre una única tarea: producir JSON estricto con las seis claves definidas en la model card.

El dataset se llama `emergency_threat_triage`, fue aumentado hasta 19.999 filas y el entrenamiento utilizó 19.584 filas de datos adaptados que cubren dominios de medicina, geografía, noticias, gobernanza, ciencia y otros relacionados. El autor indica que el pipeline completo se construyó sobre Adaption (Adaption AutoScientist), una plataforma que automatiza la selección de datos y el finetuning. No se documentan etapas de RLHF o DPO, ni detalles sobre composición lingüística del dataset o filtrado de calidad.

## Capacidades

- Generación de JSON estricto con esquema fijo de seis claves para triaje de emergencias.
- Clasificación de severidad en cuatro niveles: `P0_CRITICAL`, `P1_HIGH`, `P2_MEDIUM`, `P3_LOW`.
- Identificación de tipo de peligro: inundación, terremoto, incendio, falla de red eléctrica, ciclón, deslizamiento, fuga química o `unknown`.
- Extracción de ubicación tal como aparece en el prompt, devolviendo `null` cuando falta en lugar de inventarla.
- Detección explícita de información crítica ausente (`missing_critical_info`), como coordenadas o número de víctimas.
- Recomendación de acción de primera respuesta anclada al texto, sin inventar unidades ni teléfonos.
- Indicador booleano `requires_human_verification` para derivar casos ambiguos o incompletos a revisión humana.
- Multilingüismo: el nombre del modelo sugiere soporte multilingüe, pero la model card solo declara inglés y no detalla capacidades en otros idiomas.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Triaje automatizado de llamadas ciudadanas: el modelo recibe el texto de un SOS y devuelve severidad, tipo de peligro y acción recomendada en el mismo JSON, que puede insertarse en una cola de despacho sin parseo adicional.
- Enrutado en salas de emergencias: el campo `requires_human_verification` permite segregar automáticamente las solicitudes que necesitan revisión humana, ahorrando tiempo de los operadores.
- Normalización de alertas meteorológicas: convertir avisos no estructurados (boletines con abreviaturas y cabeceras) en registros con `hazard_type` y `severity` para correlacionarlos con otros avisos.
- Integración con dashboards geográficos: extraer la ubicación literal del texto (`extracted_location`) y dejarla en `null` cuando no existe, evitando pintar coordenadas inventadas en un mapa.
- Auditoría y trazabilidad de despachos: al registrar `missing_critical_info` en cada caso, los sistemas posteriores pueden emitir recordatorios para pedir coordenadas o víctimas al informante sin reanalizar el texto.
- Clasificación rápida de registros de infraestructura: logs de red eléctrica o de instalaciones con eventos como "fuga química" o "power_grid", reduciendo la cola de revisión manual antes del escalado.
- Pre-etiquetado para entrenar clasificadores propios: usar la salida de GuardPulse como propuesta de etiqueta sobre un corpus histórico y revisarla humanamente después.

## Benchmarks y rendimiento

Los únicos resultados publicados por el autor en la model card son los de la evaluación de Adaption AutoScientist, expresados como tasa de victoria (win rate) frente al modelo base:

| Suite de evaluación | Base (`google/gemma-3-4b-pt`) | GuardPulse (adaptado) | Ganancia |
|---|---:|---:|---:|
| Emergency Threat Triage Win Rate (dominio de la tarea) | 30% | 70% | +40 puntos |
| General Win Rate (tareas generales) | 39% | 61% | +22 puntos |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni detalles sobre el conjunto de evaluación, el juez o el protocolo de comparación.

## Requisitos de hardware

- Modelo base: Gemma 3 4B. En BF16 ocupa aproximadamente 8 GB de VRAM para los pesos; con KV cache y overhead de la aplicación, reservar del orden de 10-12 GB.
- Con cuantización a 4 bits (GPTQ, AWQ o GGUF Q4) el peso cae aproximadamente a 2,5-3 GB, y el modelo cabe en GPUs de consumo como RTX 3060 12 GB o RTX 4060 Ti 16 GB, incluso en RTX 4090 con margen amplio.
- GPU recomendadas para producción: A100 40/80 GB o H100 para despliegues concurrentes; L4 (24 GB) o RTX 4090 (24 GB) para cargas medianas.
- El adaptador LoRA es muy pequeño y puede cargarse sobre el modelo base en memoria; no añade requisitos significativos de VRAM.
- Opciones de despliegue: vLLM, TGI o llama.cpp/GGUF tras fusionar el adaptador con el modelo base (merge de LoRA). Ollama funciona igualmente tras conversión a GGUF.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GuardPulse (este modelo) | ~4B + LoRA r=32 | no disponible | Win rate 70% en triaje de emergencia (evaluación propia) | Apache 2.0 | Hugging Face y Kaggle |
| `google/gemma-3-4b-pt` (base) | ~4B | no disponible en la información proporcionada | Win rate 30% en la misma evaluación propia | Gemma Terms (base) | Hugging Face |
| Alternativas de 4B para clasificación de emergencias | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

No se documentan comparativas con modelos de la misma categoría (por ejemplo, clasificadores de triaje o adaptadores sobre otros modelos de 3-8B). Las únicas cifras publicadas son las del propio autor frente a su base.

## Limitaciones y advertencias

- El nombre del modelo incluye "multilingual", pero la model card solo declara inglés (`en`); no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Los benchmarks publicados son evaluaciones internas de Adaption AutoScientist con métrica de "win rate"; no hay evaluación independiente ni detalle del protocolo, por lo que las cifras deben interpretarse con cautela.
- El modelo está entrenado exclusivamente para emitir un JSON con seis claves; fuera de ese esquema su utilidad es limitada y no se documenta comportamiento para chat abierto o razonamiento general.
- El campo `recommended_action` busca no inventar datos, pero como cualquier LLM generativo puede alucinar unidades, coordenadas o cifras si la instrucción se sale del formato esperado; se recomienda validación estricta del JSON y revisión humana.
- `requires_human_verification` está pensado para marcar dudas, pero no se especifica su calibración ni su tasa de falsos positivos o negativos en producción.
- Licencia Apache 2.0 en el adaptador, pero el modelo base `google/gemma-3-4b-pt` tiene sus propios términos de uso (Gemma Terms) que deben revisarse antes de un uso comercial.
- Modelo con 0 descargas y 0 likes: no hay evidencia de comunidad, mantenimiento ni soporte; el autor recomienda además cargar los pesos entrenados desde otro repositorio (`Moi7/adaption_emergency_threat_triage`), lo que añade una dependencia externa.
- No se documenta longitud de contexto, cuantizaciones probadas ni requisitos de hardware medidos.
- Riesgo evidente de sesgo: el dataset es de dominio de emergencias y fuentes en inglés; cobertura geográfica, cultural y de sistemas de emergencia no se describe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moi7/guardpulse-triage-multilingual
- Pesos entrenados (adaptador LoRA): https://huggingface.co/Moi7/adaption_emergency_threat_triage
- Modelo en Kaggle: https://www.kaggle.com/models/mohdowais7/guardpulse-slm
- Repositorio GitHub: https://github.com/Aluro7in/guardpulse-triage-multilingual
- Plataforma Adaption: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
