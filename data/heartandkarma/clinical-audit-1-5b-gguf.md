# heartandkarma/clinical-audit-1.5b-GGUF

## Resumen

clinical-audit-1.5b es un modelo de 1.500 millones de parámetros especializado en auditar documentación clínica. Desarrollado por el usuario heartandkarma, parte de Qwen/Qwen2.5-1.5B-Instruct y se ha afinado mediante LoRA durante 3 épocas sobre 1.144 filas sintéticas sin fugas de datos. Su tarea es recibir un paquete de auditoría (nota de encuentro original, nota desidentificada propuesta según HIPAA Safe Harbor y lista de códigos ICD-10-CM propuestos) y devolver un veredicto en JSON estricto sobre si el paquete es correcto o presenta algún defecto.

El modelo clasifica en cuatro categorías: paquete limpio y bien codificado, fuga de identificador PHI de Safe Harbor, error de especificidad o lateralidad en ICD-10-CM, o diagnóstico no respaldado por la nota. Además extrae ocho campos estructurados (ID de encuentro, MRN, fecha de visita, edad, entorno, códigos ICD-10-CM primario y secundario, y número de códigos). Es relevante porque aborda un caso de uso concreto de cumplimiento normativo sanitario en un modelo pequeño que puede ejecutarse en CPU mediante llama.cpp u Ollama, sin necesidad de GPU.

La distribución se ofrece únicamente en GGUF (cuantizaciones Q4_K_M y Q8_0), con licencia Apache-2.0 y soporte exclusivo de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct con ajuste LoRA) |
| Parámetros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (configuración de ejemplo en llama.cpp) |
| Tipos de cuantización | Q4_K_M (986 MB), Q8_0 (1.647 MB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. Sobre esta base se aplicó un ajuste LoRA durante 3 épocas sobre un conjunto de 1.144 filas sintéticas sin fugas de datos (zero-leakage), tras lo cual se fusionó a bf16 y se cuantizó con llama.cpp (build b13171) a Q4_K_M y Q8_0.

Los datos de entrenamiento son sintéticos y generados por un generador propio que codifica cada familia de defecto en un lugar auditable: una línea sin redactar en la sección 2, un código sin especificidad en la sección 3, o un diagnóstico descartado facturado como confirmado. El autor advierte explícitamente que el conjunto de entrenamiento y el de evaluación comparten plantillas, por lo que la puntuación perfecta refleja el techo del generador sintético y no un problema resuelto en datos reales. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Clasificación de paquetes de auditoría clínica en cuatro veredictos: `clean_deidentified_and_coded`, `safe_harbor_phi_identifier_leak`, `icd10_specificity_or_laterality_error` y `unsupported_diagnosis_not_in_note`.
- Extracción de ocho campos estructurados: encounter_id, source_mrn, source_visit_date, patient_age_years, encounter_setting, proposed_primary_icd10, proposed_secondary_icd10 y proposed_code_count.
- Generación de salida en JSON estricto compatible con esquemas (structured output).
- Detección de identificadores PHI de HIPAA Safe Harbor (nombre, MRN, fecha de nacimiento completa, fecha exacta, teléfono, correo, dirección, código postal completo, número de cuenta, familiar).
- Detección de errores de especificidad o lateralidad en códigos ICD-10-CM (código sin especificar, lado incorrecto, tipo de diabetes incorrecto, séptimo carácter erróneo).
- Detección de diagnósticos no respaldados por la nota (descartados, negados o codificados sin mención).
- Ejecución en CPU mediante llama.cpp u Ollama.
- No se mencionan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría previa a facturación en entornos sanitarios: el modelo recibe la nota original, la nota desidentificada y la lista de códigos propuestos, y devuelve un veredicto JSON que permite bloquear paquetes con fugas de PHI o códigos no respaldados antes de enviarlos a un pagador. Es adecuado porque el fallo crítico en producción (marcar como limpio un paquete defectuoso) se reduce al 0,0 % en el conjunto de evaluación sintético.
- Verificación de desidentificación HIPAA Safe Harbor: integrado en un pipeline de preprocesado, el modelo comprueba que la nota desidentificada no conserva ninguno de los 18 identificadores directos, extrayendo además MRN y fecha de visita originales para trazabilidad.
- Control de calidad de codificación ICD-10-CM: el modelo detecta códigos sin especificidad o con lateralidad incorrecta comparando la nota clínica con los códigos propuestos, lo que permite corregir antes de la reclamación.
- Detección de diagnósticos no soportados: en revisiones de documentación clínica, el modelo identifica diagnósticos descartados o negados en la nota que aparecen facturados como confirmados.
- Extracción estructurada de metadatos de encuentro: los ocho campos extraídos (ID de encuentro, MRN, fecha, edad, entorno, códigos primario y secundario, número de códigos) pueden alimentar sistemas de registro o bases de datos de auditoría sin postprocesado adicional.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con llama.cpp u Ollama y ocupar 986 MB en Q4_K_M, el modelo puede desplegarse en estaciones de trabajo de hospitales o clínicas sin GPU dedicada.
- Prototipado de pipelines de cumplimiento: el formato JSON estricto facilita la integración con sistemas de reglas o colas de revisión humana, donde el veredicto del modelo actúa como primera capa de filtrado.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre el conjunto de evaluación `heartandkarma/hipaa-icd10-audit-200-sample` (200 filas retenidas):

| Métrica | Fine-tune (3 épocas) | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exact verdict accuracy | 100,0 % | 15,0 % |
| Macro-F1 (4 clases) | 1,0000 | 0,1056 |
| JSON object with a verdict | 100,0 % | 46,0 % |
| Field extraction accuracy (8 campos × 200) | 100,0 % | 43,1 % |
| Strict pass (veredicto + 8 campos) | 100,0 % | 0,0 % |
| Falso "clean" en paquete defectuoso | 0,0 % | 41,3 % |

El autor advierte que estas cifras representan el techo del generador sintético: entrenamiento y evaluación comparten plantillas, y la extracción de campos lee valores que aparecen literalmente en el paquete. No hay datos sobre robustez frente a ruido OCR, errores de desidentificación en texto libre o reglas de codificación específicas de aseguradoras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; por el tamaño de los archivos, Q4_K_M ocupa 986 MB y Q8_0 ocupa 1.647 MB en disco, y el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no disponible. El autor indica ejecución en CPU mediante llama.cpp u Ollama; no se especifican GPU concretas.
- Cabe en GPU de consumo: no se confirma en la información disponible, aunque el tamaño de los pesos (menos de 2 GB) es compatible con GPUs de consumo de gama media y alta.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), Ollama (mediante el Modelfile incluido).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia es el modelo base Qwen/Qwen2.5-1.5B-Instruct, cuyas métricas en la misma evaluación se incluyen en la sección de benchmarks (15,0 % de exact verdict accuracy frente al 100,0 % del fine-tune).

| Modelo | Parámetros | Contexto | Exact verdict accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-audit-1.5b | 1.500 M | 4.096 tokens | 100,0 % (sintético) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | 32.768 tokens (según documentación de Qwen) | 15,0 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados del 100 % son un techo del generador sintético, no un problema resuelto: entrenamiento y evaluación comparten plantillas, y el autor recomienda reevaluar sobre muestras desidentificadas propias antes de citar métricas a un equipo de cumplimiento.
- La extracción de los ocho campos lee valores que aparecen literalmente en el paquete; mide fidelidad de esquema y copia, no robustez frente a OCR.
- No se ha evaluado con ruido OCR, errores de desidentificación en texto libre, listas de problemas arrastradas o reglas de codificación específicas de aseguradoras.
- El modelo solo soporta inglés.
- Riesgo de alucinación: no se documenta de forma explícita, pero al ser un modelo de 1.500 M afinado sobre datos sintéticos, la generalización fuera de la distribución de entrenamiento no está garantizada.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo no sustituye la revisión de un profesional de cumplimiento sanitario.
- El contexto de ejemplo en llama.cpp es de 4.096 tokens; paquetes de auditoría más largos pueden requerir ajuste o truncado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/clinical-audit-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de evaluación: https://huggingface.co/datasets/heartandkarma/hipaa-icd10-audit-eval-200-sample
