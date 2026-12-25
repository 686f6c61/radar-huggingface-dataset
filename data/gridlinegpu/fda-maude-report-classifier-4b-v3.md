# gridlinegpu/fda-maude-report-classifier-4b-v3

## Resumen

`gridlinegpu/fda-maude-report-classifier-4b-v3` es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por GridlineGPU, que clasifica narrativas de informes de eventos adversos de dispositivos médicos del registro FDA MAUDE (openFDA). El adaptador recibe el texto libre de un informe y devuelve un objeto JSON con cuatro codigos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.

La version v3 se entrena con 20.184 ejemplos de entrenamiento y 500 de validacion procedentes de openFDA MAUDE, filtrados por fecha de corte de cada fabricante, y se evalua sobre 3.900 informes reservados de 13 fabricantes de dispositivos. La auditoria de fuga de datos reporta 0 solapamientos de identificadores, 0 solapamientos de hash de narrativa y 0 violaciones de fecha. El adaptador tiene 0,0 GB de tamano de repositorio porque solo almacena los pesos LoRA, no los del modelo base.

Es relevante porque demuestra un flujo de ajuste fino de bajo coste (1,26 USD en total para el entrenamiento y la evaluacion por lotes segun la model card) para una tarea regulatoria especializada, con evaluacion por fabricante y trazabilidad de fuga de datos. La licencia es Apache 2.0 y el idioma soportado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; parametros del adaptador no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card no detalla cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3.5-4B) |
| Libreria | peft |
| Pipeline | text-generation |
| Dataset de entrenamiento | gridlinegpu/fda-maude-classification-benchmark (openFDA MAUDE) |
| Tamano del repositorio | 0,0 GB |
| Descargas | 35 |
| Likes | 0 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA cargado mediante PEFT sobre el transformer Qwen/Qwen3.5-4B. La inferencia se realiza con el modelo base en precisión bfloat16 y el adaptador aplicado encima; la decodificacion recomendada es voraz (`do_sample=False`) con un maximo de 128 tokens nuevos y `enable_thinking=False` en la plantilla de chat. El adaptador espera un prompt de sistema (archivo `prompt_system.txt`, que incluye las listas de etiquetas permitidas) y la narrativa del informe como mensaje de usuario, y devuelve un unico objeto JSON validado contra `output_schema.json`, con las etiquetas permitidas listadas en `labels.json`.

Los datos provienen de openFDA MAUDE: 20.184 ejemplos de entrenamiento y 500 de validacion, con 13 fabricantes objetivo que aportan 7.479 ejemplos de entrenamiento y 185 de validacion. La evaluacion se realiza sobre 3.900 informes reservados (300 por fabricante), con deduplicacion exacta de texto que deja 2.709 narrativas unicas. La auditoria de fuga reporta 0 solapamientos de ID, 0 solapamientos de hash de narrativa y 0 violaciones de fecha respecto a la fecha de corte de cada fabricante. No se indica en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa. El coste total reportado de ajuste fino y evaluacion por lotes es de 1,26 USD.

## Capacidades

- Clasificacion de narrativas de eventos adversos de dispositivos medicos en cuatro campos: tipo de evento, problema del dispositivo, problema del paciente y especialidad médica.
- Salida estructurada en JSON validada contra un esquema (`output_schema.json`) y etiquetas permitidas (`labels.json`).
- Generacion de texto condicionada por prompt de sistema con listas de etiquetas.
- Decodificacion voraz determinista con modo de razonamiento desactivado (`enable_thinking=False`); la model card no describe un modo thinking activo para esta tarea.
- Soporte de idioma: solo ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Codificacion automatica de informes MAUDE en revision regulatoria: el adaptador transforma la narrativa en los cuatro codigos estructurados con 0/2.709 fallos de parseo y 0/2.709 campos invalidos en la evaluacion, lo que permite un prellenado consistente antes de la revision humana.
- Triage de eventos adversos por fabricante: con exactitudes por encima del 90% en tipo de evento en la mayoria de fabricantes evaluados, sirve para priorizar informes que requieren revision manual segun tipo de evento y problema de dispositivo.
- Analisis de tendencias de seguridad: al normalizar narrativas a etiquetas estandarizadas, se pueden agregar conteos por problema de dispositivo y especialidad a lo largo del tiempo sin depender de la variabilidad del texto de los informantes.
- Enrutamiento a especialistas: la etiqueta de especialidad (por ejemplo, Cardiovascular) permite dirigir informes a revisores o equipos adecuados; en la evaluacion, varias especialidades alcanzan el 100% en v3 (Beta Bionics, Defibtech, Keystone Dental, RxSight, CardioQuip, Treace Medical Concepts).
- Control de calidad de datos en pipelines openFDA: el adaptador puede detectar etiquetas incoherentes comparando su salida con los codigos presentados y marcar discrepancias para auditoria.
- Clasificacion por lotes de bajo coste: el coste de evaluacion reportado (0,20 USD para la evaluacion por lotes de la version v3) indica que es viable procesar volumenes de informes en pipelines batch con hardware modesto.
- Filtrado previo en investigacion de farmacovigilancia: para seleccionar subconjuntos de informes por especialidad o problema del dispositivo antes de un analisis estadistico sobre el registro MAUDE.

## Benchmarks y rendimiento

Exactitud (%, coincidencia con los codigos presentados por los informantes), evaluacion reservada de 3.900 informes (300 por fabricante), comparando v2 y v3:

| Fabricante | Grupo de solapamiento v2 | Tipo de evento | Problema del dispositivo | Problema del paciente | Especialidad |
|---|---|---:|---:|---:|---:|
| Dexcom | Sin fuga | 99,7 → 99,7 (+0,0) | 87,0 → 92,3 (+5,3) | 91,3 → 95,0 (+3,7) | 99,7 → 99,7 (+0,0) |
| Beta Bionics | Sin fuga | 89,0 → 98,7 (+9,7) | 40,0 → 91,3 (+51,3) | 98,7 → 97,0 (-1,7) | 98,7 → 100,0 (+1,3) |
| Philips Respironics | Sin fuga | 86,0 → 93,3 (+7,3) | 48,7 → 81,3 (+32,7) | 87,3 → 90,0 (+2,7) | 88,7 → 99,7 (+11,0) |
| Straumann Group | Sin fuga | 90,3 → 90,3 (+0,0) | 97,7 → 97,7 (+0,0) | 80,3 → 59,7 (-20,7) | 98,3 → 98,3 (+0,0) |
| Defibtech | Solapamiento | 98,3 → 97,3 (-1,0) | 39,7 → 82,7 (+43,0) | 97,7 → 99,7 (+2,0) | 99,3 → 100,0 (+0,7) |
| Prismatik Dentalcraft / Glidewell | Solapamiento | 92,3 → 94,7 (+2,3) | 74,7 → 72,0 (-2,7) | 87,0 → 47,3 (-39,7) | 99,3 → 96,9 (-2,4) |
| Kestra Medical Technologies | Solapamiento | 79,3 → 99,0 (+19,7) | 14,0 → 93,0 (+79,0) | 78,0 → 97,7 (+19,7) | N/A |
| Keystone Dental | Sin fuga | 100,0 → 93,0 (-7,0) | 98,3 → 98,3 (+0,0) | 1,0 → 76,7 (+75,7) | 100,0 → 100,0 (+0,0) |
| RxSight | Solapamiento | 96,0 → 98,0 (+2,0) | 66,7 → 76,3 (+9,7) | 88,7 → 92,3 (+3,7) | 100,0 → 100,0 (+0,0) |
| CardioQuip | Solapamiento | 99,7 → 99,0 (-0,7) | 100,0 → 100,0 (+0,0) | 99,0 → 96,7 (-2,3) | 99,7 → 100,0 (+0,3) |
| Treace Medical Concepts | Solapamiento | 98,0 → 99,0 (+1,0) | 90,0 → 95,7 (+5,7) | 85,0 → 87,3 (+2,3) | 98,7 → 100,0 (+1,3) |
| Curonix | Solapamiento | 88,0 → 98,0 (+10,0) | 42,3 → 47,3 (+5,0) | 56,7 → 88,0 (+31,3) | 0,0 → 95,0 (+95,0) |
| Caldera Medical | Solapamiento | 95,7 → 96,7 (+1,0) | 63,0 → 57,3 (-5,7) | 71,0 → 75,7 (+4,7) | 17,7 → 76,7 (+59,0) |

Notas de la evaluacion: Kestra Medical Technologies tiene cero filas de oro de especialidad elegibles, por lo que su celda de especialidad es N/A. Tasa de fallos de parseo: 0/2.709. Salidas con campo invalido o ausente: 0/2.709. La exactitud mide acuerdo con los codigos presentados por los informantes.

Pares fabricante/tarea por debajo del 70% en v3: Curonix, problema del dispositivo (47,3%); Prismatik Dentalcraft / Glidewell, problema del paciente (47,3%, frente al 87,0% en v2); Caldera Medical, problema del dispositivo (57,3%, frente al 63,0% en v2); Straumann Group, problema del paciente (59,7%, frente al 80,3% en v2).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base es Qwen3.5-4B y se ejecuta en bfloat16 segun el ejemplo de la model card, pero no se especifica la VRAM medida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el base de 4B en bfloat16 es del orden de decenas de GB de memoria cuando se anaden pesos y activaciones, pero no hay mediciones publicadas en la ficha.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `peft` (`PeftModel.from_pretrained`) y `apply_chat_template`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La decodificacion recomendada es voraz con `max_new_tokens=128` y `enable_thinking=False`.
- Coste de computo reportado: 1,06 USD para el ajuste fino y 0,20 USD para la evaluacion por lotes en Gridline, sobre el conjunto de evaluacion descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gridlinegpu/fda-maude-report-classifier-4b-v3 | Base 4B + adaptador LoRA | No disponible | Clasificacion MAUDE en 4 codigos | Apache 2.0 | Hugging Face, PEFT |
| gridlinegpu/fda-maude-report-classifier-4b (v2) | Base 4B + adaptador LoRA | No disponible | Clasificacion MAUDE en 4 codigos | No disponible en la informacion | Hugging Face, PEFT |
| Qwen/Qwen3.5-4B | 4B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de clasificacion de MAUDE en la informacion proporcionada. La comparativa v2/v3 de la propia familia se detalla en la seccion de benchmarks.

## Limitaciones y advertencias

- No apto para uso clinico: la model card indica explicitamente que no diagnostica, no evalua causalidad ni ofrece consejo medico, y que la salida requiere revision por una persona cualificada antes de cualquier uso regulatorio.
- Codifica los informes tal como lo hicieron sus informantes: la exactitud refleja acuerdo con los codigos presentados, no necesariamente la verdad clinica.
- Rendimiento desigual por fabricante y tarea: cuatro pares fabricante/tarea quedan por debajo del 70% en v3 (Curonix problema del dispositivo 47,3%; Prismatik/Glidewell problema del paciente 47,3%; Caldera Medical problema del dispositivo 57,3%; Straumann Group problema del paciente 59,7%). Tres de esos pares empeoran respecto a v2.
- Kestra Medical Technologies carece de filas de oro de especialidad elegibles, por lo que no hay evidencia de rendimiento en ese campo para ese fabricante.
- Solo ingles: las narrativas en otros idiomas no estan cubiertas.
- Dependencia del prompt de sistema exacto: el adaptador espera `prompt_system.txt` con las listas de etiquetas; cambiar el prompt o el formato de salida puede degradar el rendimiento y romper el parseo JSON.
- Licencia Apache 2.0: no se indican restricciones adicionales para uso comercial en la informacion disponible, pero las salvedades de uso clinico y regulatorio de la model card deben respetarse igualmente.
- Repositorio de 0,0 GB: contiene solo el adaptador; es necesario descargar el modelo base Qwen/Qwen3.5-4B y la libreria PEFT para poder ejecutarlo.
- Datos de cuantizacion, contexto y requisitos de hardware no estan documentados en la informacion disponible, por lo que no pueden confirmarse para produccion sin verificacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b-v3
- Version anterior (v2): https://huggingface.co/gridlinegpu/fda-maude-report-classifier-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/gridlinegpu/fda-maude-classification-benchmark
- Repositorio de benchmark: https://github.com/GridlineGPU/fda-maude-classification-benchmark
- Blog compartido: https://gridlinegpu.com/blog/fda-device-reports
- Sitio de Gridline: https://gridlinegpu.com
