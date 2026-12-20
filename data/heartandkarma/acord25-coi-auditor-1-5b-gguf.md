# heartandkarma/acord25-coi-auditor-1.5b-GGUF

## Resumen

ACORD 25 COI Auditor 1.5B (GGUF) es un modelo de lenguaje de 1.500 millones de parámetros derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste fino con LoRA, publicado por el usuario heartandkarma. Su tarea concreta es auditar certificados de seguro ACORD 25 frente a un requisito de cobertura escrito: emitir un veredicto de cumplimiento, extraer los 12 campos del certificado en JSON y enumerar las banderas de deficiencia (carencias de límites, endosos ausentes, discrepancias de titular, caducidad).

El modelo se distribuye en formato GGUF (cuantizaciones Q4_K_M y Q8_0) bajo licencia Apache-2.0, sin archivos con acceso restringido, y está pensado para ejecutarse en CPU con aproximadamente 1 GB de RAM. Se orienta a flujos de automatización documental en el sector asegurador, no a asesoramiento legal ni a opiniones de cobertura.

Es relevante porque ilustra una tendencia de especialización vertical de modelos pequeños: en lugar de competir en capacidades generales, el ajuste fino convierte un modelo de 1,5B en un clasificador de veredictos y extractor estructurado para un formato documental muy concreto, desplegable en hardware modesto. Conviene señalar que el autor declara explícitamente que no publica cifras de precisión para este checkpoint concreto y que los datos de entrenamiento son sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1,5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5B parámetros, y se ajusta mediante LoRA sobre un conjunto de datos propio orientado a la auditoría de certificados ACORD 25. La model card menciona 1.308 filas de entrenamiento y un conjunto de evaluación retenido de 200 filas (heartandkarma/acord25-coi-eval-200-sample), con 0 case_ids compartidos y 0 hashes SHA-256 de texto canónico compartidos entre ambos, según el archivo de procedencia citado (eval/provenance.json). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de especialización: el ajuste convierte al modelo en un emisor de veredictos de cumplimiento y JSON estructurado con un esquema fijo de 12 campos. El autor advierte que los objetivos de entrenamiento son generados sintéticamente, por lo que cualquier métrica refleja un techo del generador y no precisión en el mundo real. No se describen técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación de cumplimiento: emite un veredicto sobre si un certificado ACORD 25 satisface un requisito de seguro escrito.
- Extracción estructurada: devuelve los 12 campos del certificado en formato JSON.
- Detección de deficiencias: enumera banderas como carencias de límites, endosos ausentes, discrepancias de titular y caducidad.
- Generación de texto conversacional (heredada del modelo base instruct).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: no se documentan modo de razonamiento, visión ni audio.

## Casos de uso

- Auditoría automatizada de certificados de seguro en corredurías: el modelo recibe el texto del ACORD 25 y el requisito contractual, y devuelve un veredicto y las deficiencias detectadas, reduciendo la revisión manual de documentos repetitivos.
- Validación previa a la contratación: integrar el modelo en el flujo de alta de proveedores para comprobar que el certificado cumple los límites y endosos exigidos antes de firmar.
- Extracción de campos a sistemas de gestión: convertir el contenido no estructurado del certificado en JSON con 12 campos para poblar bases de datos o CRM sin introducción manual.
- Triaje de cartera: procesar lotes de certificados en CPU para priorizar los que presentan caducidad próxima o carencias de límites, dado su bajo requisito de memoria (~1 GB).
- Control de renovaciones: detectar fechas de caducidad y emitir alertas en pipelines internos antes del vencimiento de la póliza.
- Demostración y evaluación en entornos sin GPU: al ejecutarse con llama.cpp u Ollama en CPU, sirve para prototipos y pruebas de concepto en equipos de desarrollo sin infraestructura acelerada.
- Filtro de primera pasada en revisión humana: marcar casos sospechosos para que un broker o suscriptor los revise, nunca como decisión final automatizada.

## Benchmarks y rendimiento

El autor declara explícitamente que no publica ninguna cifra de precisión para este checkpoint concreto, y advierte que sus objetivos de entrenamiento son sintéticos, por lo que cualquier puntuación reflejaría un techo del generador y no precisión real. La model card incluye una tabla de resultados con cabecera (exact verdict accuracy, macro-F1, schema-valid JSON, false-compliant approval rate, extraction field accuracy) pero sin filas de datos para este modelo en la información disponible.

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint. Las cifras que aparecen en la model card (90,0 % de veredicto exacto frente a 42,7 % sin ajuste, macro-F1 88,7, 13/13 dominios sobre 2.600 filas retenidas) corresponden al modelo amber-enterprise-auditor-3b-GGUF, no a este.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GB de RAM en CPU con la cuantización Q4_K_M; el repositorio completo ocupa 2,6 GB (incluye Q4_K_M y Q8_0).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 2-3 GB de VRAM puede alojar la cuantización Q4_K_M, aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp, Ollama (por ejemplo, `ollama run hf.co/heartandkarma/acord25-coi-auditor-1.5b-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acord25-coi-auditor-1.5b-GGUF | 1,5B | No disponible | Auditoría ACORD 25 (veredicto + JSON) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible | Modelo generalista instruct | Apache-2.0 | Hugging Face |
| amber-enterprise-auditor-3b-GGUF | 3B | 4.096 (evaluado) | Auditoría multi-dominio (13 suites) | Apache-2.0 | GGUF en Hugging Face |

El modelo base Qwen2.5-1.5B-Instruct es la alternativa directa sin especializar: más versátil pero sin el formato de salida ni el ajuste para ACORD 25. El modelo de 3B del mismo autor cubre 13 dominios y publica métricas propias, pero requiere más memoria y no está especializado exclusivamente en certificados de seguro. No se dispone de comparativas con otros auditores de COI de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es asesoramiento legal ni opinión de cobertura; su salida debe revisarse antes de cualquier decisión sobre pólizas.
- Entrenado con certificados y requisitos sintéticos y ficticios: el rendimiento en documentos reales no está medido y puede degradarse.
- El autor no publica ninguna cifra de precisión para este checkpoint; no hay evidencia cuantitativa de su exactitud.
- Riesgo de alucinación en la extracción de campos y en la enumeración de deficiencias, propio de un modelo de 1,5B.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Longitud de contexto no disponible; documentos extensos pueden truncarse.
- La model card incluye llamadas comerciales a la compra de corpus etiquetados y evaluadores deterministas (packs de pago en USDC); el modelo es gratuito, pero la evaluación completa no lo es.
- Uso comercial permitido por Apache-2.0, con la caveat de que la responsabilidad sobre decisiones de cobertura recae en el operador.
- Es un clasificador de veredictos, no una herramienta de redacción ni de anonimización, según la propia divulgación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/acord25-coi-auditor-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/acord25-coi-eval-200-sample
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo hermano de 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Arena de benchmarks: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Tienda de packs de evaluación: https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
