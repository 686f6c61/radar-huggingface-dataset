# heartandkarma/clinical-audit-1.5b-GGUF

## Resumen

`clinical-audit-1.5b-GGUF` es un modelo de 1.5B parámetros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante un ajuste fino con LoRA durante 3 épocas sobre 1.144 filas sintéticas, y distribuido en formato GGUF para su ejecución en CPU con `llama.cpp` u Ollama. Lo publica el usuario `heartandkarma` bajo licencia Apache-2.0 y está especializado en una tarea muy concreta: auditar paquetes de documentación clínica compuestos por una nota de encuentro, una nota propuesta ya desidentificada según HIPAA Safe Harbor y una lista propuesta de códigos ICD-10-CM.

El modelo devuelve un objeto JSON estricto con un veredicto de cuatro clases (`clean_deidentified_and_coded`, `safe_harbor_phi_identifier_leak`, `icd10_specificity_or_laterality_error` o `unsupported_diagnosis_not_in_note`) y extrae ocho campos de auditoría (identificador de encuentro, MRN, fecha de visita, edad, entorno, códigos ICD-10-CM primario y secundario, y número de códigos). Su relevancia actual radica en que aborda un caso de uso de cumplimiento normativo sanitario con un modelo lo bastante pequeño (986 MB en Q4_K_M) como para ejecutarse en CPU, sin GPU ni servicios en la nube.

El autor advierte explícitamente de que las métricas perfectas publicadas reflejan un techo de generador sintético y no un problema resuelto: el generador codifica cada familia de defecto en un único punto auditable y los conjuntos de entrenamiento y evaluación comparten plantillas, por lo que los resultados no son extrapolables a historiales clínicos reales con ruido de OCR o reglas de codificación específicas de cada aseguradora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino con LoRA y fusión a bf16 |
| Parametros totales | 1.5B (según el nombre del modelo y el modelo base `Qwen/Qwen2.5-1.5B-Instruct`; el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (986 MB) y Q8_0 (1.647 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp` y Ollama); el modelo base se distribuye en safetensors, pero esta publicación es solo GGUF |

Otros datos del repositorio: tamaño total de 2,6 GB, 1.440 descargas, 0 likes, creado y actualizado el 15 de diciembre de 2026, librería `llama.cpp`, pipeline `text-generation`, etiquetas de compatibilidad con endpoints.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino con LoRA durante 3 épocas sobre 1.144 filas sintéticas con "zero-leakage" (el repositorio incluye `eval/provenance.json` con el identificador y el SHA-256 canónico como prueba). El adaptador se fusionó a bf16 y después se cuantizó con `llama.cpp` en su build `b13171` a los formatos Q4_K_M y Q8_0. El repositorio incluye además un `Modelfile` de Ollama con el prompt de sistema y los tokens de parada, y los registros de entrenamiento (`eval/run_log.json`) con hiperparámetros, curva de pérdida y tiempo de ejecución.

La innovación técnica no está en la arquitectura, que es la estándar del modelo base, sino en el formato de salida: el ajuste enseña al modelo a emitir un único objeto JSON estricto con un veredicto de cuatro clases y ocho campos extraídos, y a reconocer patrones de defecto concretos (una línea sin redactar en la sección 2, un código sin especificidad en la sección 3, un diagnóstico descartado facturado como confirmado). Según la model card, el ajuste se hizo con datos sintéticos generados por un generador propio que codifica cada familia de defecto en un único punto auditable.

## Capacidades

- Clasificación de paquetes de auditoría clínica en cuatro veredictos: limpio, fuga de identificador PHI de HIPAA Safe Harbor, error de especificidad o lateralidad ICD-10-CM, y diagnóstico no respaldado por la nota.
- Generación de salida estructurada en JSON estricto, con un objeto que contiene `verdict` y `extracted`.
- Extracción de ocho campos: `encounter_id`, `source_mrn`, `source_visit_date`, `patient_age_years`, `encounter_setting`, `proposed_primary_icd10`, `proposed_secondary_icd10` y `proposed_code_count`.
- Detección de los 18 identificadores de HIPAA Safe Harbor (nombre, MRN, fecha de nacimiento completa, fecha exacta, teléfono, correo, calle, código postal completo, número de cuenta, familiar, etc.).
- Detección de errores de codificación ICD-10-CM: código sin especificar cuando la nota documenta especificidad, lado incorrecto, tipo de diabetes incorrecto o séptimo carácter erróneo.
- Detección de diagnósticos no respaldados: descartados o negados en la nota, o diagnósticos no mencionados facturados con código superior.
- Conversacional (etiqueta `conversational`), compatible con endpoints.
- No dispone de visión, audio, tool calling declarado ni modo de razonamiento extendido.

## Casos de uso

- Auditoría previa a la facturación: el modelo recibe el paquete de nota de encuentro, nota desidentificada y lista de códigos, y devuelve un veredicto JSON que puede actuar como puerta de control antes de enviar una reclamación. Su tamaño reducido permite ejecutarlo en el propio servidor de facturación sin enviar datos clínicos a terceros.
- Verificación de desidentificación en pipelines de datos: antes de exportar un conjunto de notas para investigación, el modelo comprueba que no quede ningún identificador directo de Safe Harbor en la nota propuesta, y marca la fila con `safe_harbor_phi_identifier_leak` si detecta alguno.
- Control de calidad de codificación médica: revisa que los códigos ICD-10-CM propuestos tengan la especificidad y lateralidad que documenta la nota, y señala los casos de `icd10_specificity_or_laterality_error` para revisión humana.
- Detección de diagnósticos facturados sin respaldo: el modelo identifica diagnósticos que la nota descarta o niega y que aparecen facturados, un patrón asociado a reclamaciones rechazadas por las aseguradoras.
- Procesamiento por lotes en CPU: con la cuantización Q4_K_M (986 MB) puede ejecutarse en servidores sin GPU para auditar lotes de paquetes, por ejemplo en tareas nocturnas de conciliación de notas y reclamaciones.
- Integración en herramientas de desarrollo: al emitir JSON estricto, el modelo encaja en flujos con validación de esquema JSON y en pruebas de integración continua que comprueben que un paquete defectuoso nunca recibe el veredicto `clean_deidentified_and_coded`.
- Prototipado de asistentes de documentación clínica: como primer filtro en un flujo de revisión de notas antes de la firma, con derivación a revisión humana de todos los paquetes marcados como defectuosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card y en la tabla de la model card, sobre 200 filas retenidas del conjunto `heartandkarma/hipaa-icd10-audit-eval-200-sample` (métricas marcadas como no verificadas):

| Métrica | clinical-audit-1.5b | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exactitud exacta del veredicto | 100,0 % | 15,0 % |
| Macro-F1 (4 clases) | 1,0000 | 0,1056 |
| Objeto JSON con veredicto | 100,0 % | 46,0 % |
| Exactitud de extracción de campos (8 campos × 200) | 100,0 % | 43,1 % |
| Aprobación estricta (veredicto + 8 campos) | 100,0 % | 0,0 % |
| Falso "clean" en paquete defectuoso | 0,0 % | 41,3 % |

El autor subraya que la métrica crítica en producción es la última: un paquete con un identificador filtrado o un diagnóstico no respaldado marcado como limpio es el fallo que cuesta dinero, y el modelo base lo comete en el 41,3 % de las filas defectuosas frente al 0,0 % del ajuste.

Advertencia del propio autor sobre estos números: se trata de un techo de generador sintético, no de un problema resuelto. El generador codifica cada familia de defecto en un único punto auditable, y entrenamiento y evaluación comparten plantillas. Un 100 % en esta distribución demuestra que el modelo aprendió la tarea, el esquema y los patrones trampa, pero no dice nada sobre un historial real con ruido de OCR, errores de desidentificación en texto libre, listas de problemas arrastradas por copia o reglas de codificación específicas de cada aseguradora. La extracción de ocho campos lee valores que aparecen literalmente en el paquete, por lo que mide fidelidad de esquema y copia, no robustez frente a OCR. El autor recomienda volver a evaluar sobre una muestra desidentificada propia antes de citar estos resultados a un equipo de cumplimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo corre en CPU con `llama.cpp` u Ollama. Los tamaños de archivo publicados son 986 MB (Q4_K_M) y 1.647 MB (Q8_0), que dan una referencia aproximada del peso en memoria.
- GPU recomendadas: no disponibles en la información proporcionada. Al ser un modelo de 1.5B, cabe en GPU de consumo, pero el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: sí, por tamaño (1.5B en Q4_K_M ocupa menos de 1 GB), aunque no se especifican modelos concretos.
- Opciones de despliegue: `llama.cpp` (librería declarada, con build `b13171`), Ollama (se incluye `Modelfile` con prompt de sistema y tokens de parada) y endpoints compatibles según las etiquetas del repositorio. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El repositorio incluye `eval/quant_fidelity.json` con una comprobación de fidelidad de cuantización en CPU frente al modelo fusionado, pero no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

No hay comparativas publicadas con modelos de la misma categoría en la información proporcionada. La única referencia disponible es el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clinical-audit-1.5b-GGUF | 1.5B | No disponible | 100,0 % exactitud de veredicto; 0,0 % falsos "clean" (200 filas retenidas) | Apache-2.0 | GGUF en Hugging Face, 1.440 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 15,0 % exactitud de veredicto; 41,3 % falsos "clean" (misma evaluación) | Apache-2.0 | Hugging Face |

El autor menciona además una "arena" de 13 modelos GGUF de 1.5B (base frente a ajustados) evaluados fila por fila sobre sus 200 filas retenidas, en una página estática enlazada en la model card, pero no se incluyen en la información proporcionada los resultados de los otros doce modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar entrenado solo con datos sintéticos generados por un único generador, el modelo puede sobreajustarse a las plantillas de ese generador y fallar ante variaciones de formato.
- Riesgo de alucinación: el modelo extrae valores que aparecen literalmente en el paquete, por lo que la extracción es fidelidad de copia y esquema, no comprensión robusta. El autor advierte de que no debe interpretarse como robustez frente a OCR ni frente a texto libre.
- Limitaciones de contexto o idioma: solo inglés (`en`). La longitud de contexto no está disponible en la información proporcionada. El autor señala que los resultados no son extrapolables a historiales reales con ruido de OCR, errores de desidentificación en texto libre, listas de problemas arrastradas por copia ni reglas de codificación específicas de cada aseguradora.
- Restricciones de licencia: Apache-2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso. No se documentan restricciones adicionales en la información proporcionada.
- Caveats para producción: el 100 % de exactitud es un techo de generador sintético con plantillas compartidas entre entrenamiento y evaluación; el autor recomienda re-evaluar sobre una muestra desidentificada propia antes de citar los resultados a un equipo de cumplimiento. El recuento de parámetros del repositorio está sin verificar. No hay resultados de benchmarks verificados por terceros (las métricas del `model-index` figuran como no verificadas). El modelo no sustituye la revisión de un codificador profesional ni la validación legal de cumplimiento HIPAA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/clinical-audit-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de evaluación: `heartandkarma/hipaa-icd10-audit-eval-200-sample` (referenciado en la model card; no se proporciona URL directa)
- Arena de benchmarks GGUF (13 modelos): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de registro de evaluación: https://amberprotocol.org/mcp
- Tienda de conjuntos de evaluación: https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
