# gridlinegpu/fda-maude-report-classifier-4b-v3

## Resumen

El modelo `gridlinegpu/fda-maude-report-classifier-4b-v3` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por GridlineGPU. Su función es clasificar narrativas de eventos adversos de dispositivos médicos extraídas de la base de datos FDA MAUDE (Manufacturer and User Facility Device Experience) mediante openFDA, devolviendo un objeto JSON con cuatro códigos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.

La versión v3 se entrenó con 20.184 ejemplos de entrenamiento y 500 de validación, y se evaluó sobre 3.900 informes retenidos (300 por fabricante) de 13 fabricantes de dispositivos. El autor reporta una auditoría de fuga de datos con 0 solapamientos de identificadores, 0 solapamientos de hash de narrativas y 0 violaciones de fecha. El adaptador está pensado para tareas de codificación regulatoria asistida, no para uso clínico.

La relevancia actual reside en que automatiza una tarea de etiquetado estructurado sobre texto regulatorio en inglés con un coste de ajuste muy bajo (el autor reporta 1,26 USD en total para el fine-tune y la evaluación por lotes), lo que permite a equipos de calidad y asuntos regulatorios construir clasificadores propios sobre un modelo base abierto de 4B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-4B |
| Parametros totales | 4B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre `Qwen/Qwen3.5-4B`, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se carga con la librería `peft` y se combina con el modelo base en tiempo de inferencia; el repositorio del adaptador ocupa 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base.

El entrenamiento utilizó 20.184 ejemplos de entrenamiento y 500 de validación procedentes de openFDA MAUDE. De ellos, 13 fabricantes objetivo aportan 7.479 filas de entrenamiento y 185 de validación, con las filas de cada fabricante recibidas antes de su fecha de corte. La evaluación se realizó sobre 3.900 informes retenidos (300 por fabricante) con deduplicación exacta de texto que produjo 2.709 narrativas únicas. El autor reporta 0 fallos de parseo y 0 salidas con campos inválidos o ausentes sobre esas 2.709 narrativas. No se detalla en la información disponible si hubo RLHF, DPO u otras técnicas de alineación, ni el número de tokens de entrenamiento.

La inferencia se realiza con decodificación greedy (`do_sample=False`), `max_new_tokens=128` y `enable_thinking=False` en la plantilla de chat, lo que desactiva el modo de razonamiento del modelo base. El adaptador espera un system prompt específico contenido en `prompt_system.txt` (que incluye las listas de etiquetas) y la narrativa del informe como mensaje de usuario.

## Capacidades

- Clasificación estructurada de narrativas de eventos adversos de dispositivos médicos en cuatro campos: `event_type`, `device_problem`, `patient_problem` y `specialty`.
- Generación de salida en formato JSON conforme a un esquema (`output_schema.json`) con etiquetas restringidas por `labels.json`.
- Procesamiento de texto en inglés exclusivamente.
- Inferencia determinista mediante decodificación greedy, adecuada para pipelines de clasificación por lotes.
- No se reportan capacidades de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.
- El modelo base Qwen3.5-4B soporta modo de razonamiento (etiquetas think), pero el adaptador se usa con `enable_thinking=False`.

## Casos de uso

- Codificación regulatoria asistida de informes MAUDE: el modelo lee la narrativa de un evento adverso y devuelve los cuatro códigos en JSON, reduciendo el tiempo de etiquetado manual en equipos de asuntos regulatorios y calidad. Es adecuado porque se entrenó específicamente sobre informes openFDA MAUDE con las etiquetas que los propios reportantes utilizaron.
- Auditoría y control de calidad de codificaciones existentes: se puede pasar cada informe por el modelo y comparar su salida con los códigos archivados para detectar discrepancias o campos vacíos antes de una inspección regulatoria.
- Análisis de tendencias por fabricante: al clasificar lotes de informes de un fabricante concreto (por ejemplo, Dexcom o Philips Respironics), se pueden agregar los códigos de problema de dispositivo y especialidad para identificar patrones recurrentes.
- Triaje de informes entrantes: en un flujo de recepción de quejas post-comercialización, el modelo asigna especialidad y tipo de evento para enrutar cada informe al equipo correspondiente.
- Construcción de conjuntos de datos etiquetados: el modelo puede pre-etiquetar grandes volúmenes de narrativas MAUDE que después se revisan por personal cualificado, acelerando la creación de datasets propios.
- Investigación sobre clasificación de texto regulatorio: el adaptador sirve como línea base reproducible (con benchmark público en GitHub) para comparar enfoques de fine-tuning sobre Qwen3.5-4B en tareas de codificación de dispositivos médicos.
- Detección de problemas de dispositivo poco frecuentes: al agrupar por `device_problem` los informes de un fabricante, se pueden aislar categorías con baja precisión (como Curonix con 47,3 %) para revisión manual prioritaria.

## Benchmarks y rendimiento

Evaluación sobre 3.900 informes retenidos (300 por fabricante, 13 fabricantes), con 2.709 narrativas únicas tras deduplicación exacta. La precisión se mide como acuerdo con los códigos archivados por los reportantes. Se compara v2 (versión anterior) con v3.

| Fabricante | Grupo de solapamiento v2 | Event type | Device problem | Patient problem | Specialty |
|---|---|---:|---:|---:|---:|
| Dexcom | Sin fuga | 99,7 % → 99,7 % (+0,0) | 87,0 % → 92,3 % (+5,3) | 91,3 % → 95,0 % (+3,7) | 99,7 % → 99,7 % (+0,0) |
| Beta Bionics | Sin fuga | 89,0 % → 98,7 % (+9,7) | 40,0 % → 91,3 % (+51,3) | 98,7 % → 97,0 % (-1,7) | 98,7 % → 100,0 % (+1,3) |
| Philips Respironics | Sin fuga | 86,0 % → 93,3 % (+7,3) | 48,7 % → 81,3 % (+32,7) | 87,3 % → 90,0 % (+2,7) | 88,7 % → 99,7 % (+11,0) |
| Straumann Group | Sin fuga | 90,3 % → 90,3 % (+0,0) | 97,7 % → 97,7 % (+0,0) | 80,3 % → 59,7 % (-20,7) | 98,3 % → 98,3 % (+0,0) |
| Defibtech | Solapamiento | 98,3 % → 97,3 % (-1,0) | 39,7 % → 82,7 % (+43,0) | 97,7 % → 99,7 % (+2,0) | 99,3 % → 100,0 % (+0,7) |
| Prismatik Dentalcraft / Glidewell | Solapamiento | 92,3 % → 94,7 % (+2,3) | 74,7 % → 72,0 % (-2,7) | 87,0 % → 47,3 % (-39,7) | 99,3 % → 96,9 % (-2,4) |
| Kestra Medical Technologies | Solapamiento | 79,3 % → 99,0 % (+19,7) | 14,0 % → 93,0 % (+79,0) | 78,0 % → 97,7 % (+19,7) | N/A |
| Keystone Dental | Sin fuga | 100,0 % → 93,0 % (-7,0) | 98,3 % → 98,3 % (+0,0) | 1,0 % → 76,7 % (+75,7) | 100,0 % → 100,0 % (+0,0) |
| RxSight | Solapamiento | 96,0 % → 98,0 % (+2,0) | 66,7 % → 76,3 % (+9,7) | 88,7 % → 92,3 % (+3,7) | 100,0 % → 100,0 % (+0,0) |
| CardioQuip | Solapamiento | 99,7 % → 99,0 % (-0,7) | 100,0 % → 100,0 % (+0,0) | 99,0 % → 96,7 % (-2,3) | 99,7 % → 100,0 % (+0,3) |
| Treace Medical Concepts | Solapamiento | 98,0 % → 99,0 % (+1,0) | 90,0 % → 95,7 % (+5,7) | 85,0 % → 87,3 % (+2,3) | 98,7 % → 100,0 % (+1,3) |
| Curonix | Solapamiento | 88,0 % → 98,0 % (+10,0) | 42,3 % → 47,3 % (+5,0) | 56,7 % → 88,0 % (+31,3) | 0,0 % → 95,0 % (+95,0) |
| Caldera Medical | Solapamiento | 95,7 % → 96,7 % (+1,0) | 63,0 % → 57,3 % (-5,7) | 71,0 % → 75,7 % (+4,7) | 17,7 % → 76,7 % (+59,0) |

Kestra Medical Technologies tiene cero filas de referencia de especialidad elegibles, por lo que su celda de especialidad es N/A. Fallos de parseo: 0/2.709. Salidas con campo inválido o ausente: 0/2.709.

Cuatro pares fabricante/tarea quedan por debajo del 70 % en v3: Curonix en device problem (47,3 %), Prismatik Dentalcraft / Glidewell en patient problem (47,3 %, frente a 87,0 % en v2), Caldera Medical en device problem (57,3 %, frente a 63,0 % en v2) y Straumann Group en patient problem (59,7 %, frente a 80,3 % en v2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo base de 4B en bfloat16 se requiere aproximadamente 8 GB de VRAM solo para los pesos, más memoria para el contexto y el adaptador LoRA.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del modelo base, cabría en GPU de consumo con 12-16 GB o más (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPU de centro de datos (A100, H100).
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 12 GB de VRAM en bfloat16, aunque el autor no lo confirma.
- Opciones de despliegue: la model card muestra despliegue con `transformers` y `peft` (`AutoModelForCausalLM`, `PeftModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor reporta un coste de 0,20 USD para la evaluación por lotes de 3.900 informes en Gridline, pero no cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de comparación documentado es la versión anterior del mismo adaptador, `gridlinegpu/fda-maude-report-classifier-4b` (v2), cuyos resultados aparecen en la tabla de benchmarks anterior.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fda-maude-report-classifier-4b-v3 | 4B (base) + LoRA | no disponible | apache-2.0 | Hugging Face |
| fda-maude-report-classifier-4b (v2) | 4B (base) + LoRA | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- No apto para uso clínico: el modelo codifica informes tal como lo hicieron sus reportantes; no diagnostica, no evalúa causalidad ni ofrece consejo médico. Toda salida requiere revisión por personal cualificado antes de cualquier uso regulatorio.
- Riesgo de alucinación y errores de codificación: aunque se reportan 0 fallos de parseo y 0 campos inválidos sobre 2.709 narrativas, la precisión varía mucho por fabricante y tarea, con casos por debajo del 50 % (Curonix en device problem, 47,3 %; Prismatik Dentalcraft / Glidewell en patient problem, 47,3 %).
- Regresiones respecto a v2: varias celdas empeoran en v3, como Straumann Group en patient problem (-20,7 puntos), Prismatik Dentalcraft / Glidewell en patient problem (-39,7 puntos) y Caldera Medical en device problem (-5,7 puntos).
- Sesgo por fabricante: el rendimiento depende fuertemente del fabricante; fabricantes con pocos datos o patrones atípicos (por ejemplo, Kestra Medical Technologies con 14,0 % en device problem en v2) muestran resultados muy dispares.
- Limitación de idioma: solo inglés. No se reporta soporte multilingüe.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero el aviso de la model card restringe el uso clínico y regulatorio sin revisión humana.
- Dependencia del system prompt: el adaptador espera el contenido exacto de `prompt_system.txt` (con las listas de etiquetas); usar otro prompt puede degradar la salida.
- Modo de razonamiento desactivado: la inferencia debe hacerse con `enable_thinking=False`; no se documenta el comportamiento con el modo de razonamiento activado.
- Tamaño del repositorio: 0,0 GB, lo que indica que solo contiene el adaptador; es obligatorio descargar el modelo base `Qwen/Qwen3.5-4B` por separado.
- Datos de hardware, contexto y cuantización no disponibles, lo que dificulta planificar el despliegue en producción sin pruebas propias.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b-v3
- Versión anterior (v2): https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Benchmark, predicciones y pre-registros: https://github.com/GridlineGPU/fda-maude-classification-benchmark
- Artículo en el blog de Gridline: https://gridlinegpu.com/blog/fda-device-reports
- Web de Gridline: https://gridlinegpu.com
