# heartandkarma/acord25-coi-auditor-1.5b-GGUF

## Resumen

acord25-coi-auditor-1.5b-GGUF es un modelo de lenguaje de 1.500 millones de parámetros derivado de Qwen/Qwen2.5-1.5B-Instruct mediante ajuste fino con LoRA y posterior fusión, especializado en auditar certificados de seguro ACORD 25 frente a requisitos contractuales de aseguramiento. Lo publica el usuario heartandkarma bajo licencia Apache-2.0 y se distribuye exclusivamente en formato GGUF (Q4_K_M y Q8_0) para su ejecución con llama.cpp u Ollama, incluso en CPU con aproximadamente 1 GB de RAM.

El modelo resuelve tres tareas concretas sobre documentos de seguros: emitir un veredicto de cumplimiento (compliant_verified u otras clases), extraer 12 campos del certificado en JSON y listar banderas de deficiencia como límites insuficientes, endosos ausentes, discrepancias de tomador o caducidad. Su relevancia radica en que un modelo base de 1,5B obtiene solo un 20,0% de exactitud de veredicto en el conjunto de evaluación publicado, mientras que esta versión ajustada alcanza un 82,5% con un 100% de JSON válido según esquema.

Se trata de un modelo de nicho: entrenado sobre certificados y requisitos sintéticos y ficticios, no sustituye asesoramiento legal ni opinión de cobertura, y su tarjeta advierte explícitamente de que no se publica cifra de precisión para este checkpoint concreto más allá de la evaluación de 200 filas liberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct con ajuste fino LoRA fusionado) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA (adaptador) y posteriormente se fusionaron los pesos, dando lugar a un checkpoint merged en bf16 del que se generaron las cuantizaciones GGUF Q4_K_M y Q8_0. La librería declarada es llama.cpp y el pipeline es text-generation.

Los datos de entrenamiento son sintéticos y generados artificialmente: la tarjeta indica que los objetivos de entrenamiento proceden de un generador sintético, por lo que cualquier métrica refleja el techo del generador más que la precisión en el mundo real. El conjunto de evaluación publicado, acord25-coi-eval-200-sample, contiene 200 filas retenidas con 0 case_id compartidos y 0 SHA-256 de texto canónico compartidos con las 1.308 filas de entrenamiento, según eval/provenance.json. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el enfoque de ajuste fino orientado a una tarea de clasificación y extracción estructurada (JSON) en un modelo pequeño, con énfasis en la tasa de falsos aprobados en cumplimiento.

## Capacidades

- Clasificación de cumplimiento de certificados de seguro ACORD 25 frente a un requisito de aseguramiento escrito, con veredicto exacto.
- Extracción estructurada de 12 campos del certificado en formato JSON, con esquema validado (100% de JSON válido según esquema en la evaluación publicada).
- Detección y listado de banderas de deficiencia: límites insuficientes, endosos ausentes, discrepancias de tomador y caducidad.
- Generación de texto conversacional en inglés (hereda la naturaleza instructiva de Qwen2.5-1.5B-Instruct).
- Soporte de ejecución en CPU mediante llama.cpp y Ollama, con endpoints compatibles.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso más allá de la tarea de auditoría.

## Casos de uso

- Auditoría automatizada de certificados de seguro en procesos de alta de subcontratistas: el modelo recibe el texto del ACORD 25 y el requisito contractual, devuelve un veredicto de cumplimiento y las banderas de deficiencia, permitiendo filtrar expedientes antes de revisión humana.
- Extracción de campos para sistemas de gestión documental: el modelo convierte el certificado en JSON con 12 campos (tomador, aseguradora, límites, fechas, endosos), integrándose en pipelines que alimentan bases de datos de pólizas.
- Verificación de límites de cobertura en compras: dado un requisito de límite mínimo, el modelo señala shortfalls de límite y endosos ausentes, reduciendo el riesgo de aprobar pólizas insuficientes.
- Control de caducidad y renovaciones: el modelo detecta fechas de vencimiento y banderas de expiración, útil para alertas proactivas en carteras de proveedores.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ~1 GB de RAM en GGUF Q4_K_M, es adecuado para auditorías por lotes en servidores sin GPU o en el borde.
- Prototipado y evaluación interna: sirve como base para construir un pipeline de compliance con revisión humana, dado su formato JSON consistente y su licencia Apache-2.0 sin archivos restringidos.
- Integración en flujos de CI/CD documentales: el modelo puede actuar como primer filtro determinista sobre documentos de seguros antes de un grader o validador aritmético en Python.

## Benchmarks y rendimiento

Resultados publicados en la tarjeta para el split retenido de 200 filas (decodificación greedy, scorer oficial):

| Modelo | Exactitud de veredicto | Macro-F1 | JSON valido segun esquema | Tasa de falsos aprobados compliant | Exactitud de extraccion de campos |
|---|---|---|---|---|---|
| Base Qwen/Qwen2.5-1.5B-Instruct | 20.0% | 0.092593 | 83.0% | 84.0% | 95.6% |
| acord25-coi-auditor-1.5b (merged bf16) | 82.5% | 0.808374 | 100.0% | 23.3% | 100.0% |
| Baseline de reglas determinista | 86.5% | 0.849891 | 100.0% | 6.7% | 100.0% |

La tarjeta indica que no se publica cifra de precisión para este checkpoint específico más allá de esta evaluación, y que los números de referencia del flagship (90,0% de veredicto exacto, macro-F1 88,7, 13/13 dominios sobre 2.600 filas retenidas) corresponden a amber-enterprise-auditor-3b-GGUF, no a este modelo. El desglose por clase aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1 GB de RAM en CPU con GGUF Q4_K_M; Q8_0 requiere algo más de memoria (el repositorio ocupa 2,6 GB en total).
- GPU recomendadas: no se especifican en la información; por tamaño, cualquier GPU consumer con 2-4 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en CPU.
- Opciones de despliegue: llama.cpp, Ollama (ollama run hf.co/heartandkarma/acord25-coi-auditor-1.5b-GGUF:Q4_K_M), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acord25-coi-auditor-1.5b-GGUF | 1.5B | No disponible | 82,5% veredicto exacto, macro-F1 0,808, 23,3% falsos aprobados | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 20,0% veredicto exacto, macro-F1 0,093, 84,0% falsos aprobados | Apache-2.0 | Hugging Face |
| amber-enterprise-auditor-3b-GGUF | 3B | 4.096 (evaluado) | 90,0% veredicto exacto, macro-F1 88,7, 13/13 dominios | Apache-2.0 | GGUF en Hugging Face |
| Baseline de reglas determinista | No aplica | No aplica | 86,5% veredicto exacto, macro-F1 0,850, 6,7% falsos aprobados | No aplica | Logica incluida en el pack |

## Limitaciones y advertencias

- Entrenado sobre certificados y requisitos sintéticos y ficticios: la precisión en documentos reales no está validada y debe re-evaluarse con documentos propios desidentificados.
- No es asesoramiento legal ni opinión de cobertura; su salida debe revisarse antes de cualquier decisión de cobertura.
- Tasa de falsos aprobados del 23,3%: un porcentaje relevante de certificados no conformes se certifica como compliant_verified, lo que supone un riesgo comercial directo.
- El baseline determinista supera al modelo en veredicto exacto (86,5% frente a 82,5%) y en falsos aprobados (6,7% frente a 23,3%), por lo que el modelo no es la mejor opción para la decisión final.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Longitud de contexto no disponible; la evaluación del flagship se realizó a 4.096 tokens, pero no se confirma para este checkpoint.
- Licencia Apache-2.0 permite uso comercial, pero los datos etiquetados de evaluación, el grader determinista y las trampas plantadas no se incluyen y se venden por separado (69 USD el pack ACORD25, 199-249 USD el bundle de 13 dominios).
- La tarjeta incluye llamadas a pago en USDC y enlaces comerciales; conviene tratarlos como información del autor y no como requisito técnico.
- No es una herramienta de redacción o anonimización: es un clasificador de veredicto y extractor de campos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/acord25-coi-auditor-1.5b-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/acord25-coi-eval-200-sample
- Demo en vivo: https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Modelo flagship 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Arena de benchmarks: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Tienda de packs de evaluación: https://amberprotocol.org/store
- Servidor MCP: https://amberprotocol.org/mcp
- API por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
