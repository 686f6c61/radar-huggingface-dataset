# heartandkarma/sec-10k-auditor-1.5b-GGUF

## Resumen

`sec-10k-auditor-1.5b-GGUF` es un modelo de 1.5B parametros publicado por el usuario `heartandkarma`, derivado mediante fine-tuning LoRA de `Qwen/Qwen2.5-1.5B-Instruct` y distribuido en formato GGUF para su ejecucion en CPU con `llama.cpp` u Ollama. Su tarea es concreta: recibe un extracto de un filing de la SEC (10-K o 10-Q) junto con una extraccion numerica candidata y devuelve un veredicto en JSON estricto que clasifica el numero como respaldado por el documento, desviado por un factor de escala de unidad, fabricado o carente de una cualificacion material de nota al pie.

El modelo se ofrece como pesos libres bajo licencia Apache-2.0, pero el autor comercializa por separado el corpus etiquetado de evaluacion (`FilingAuditBench`) y los graders deterministas, de modo que los pesos por si solos no permiten puntuar filings propios. El autor advierte explicitamente de que no publica cifras de accuracy para este checkpoint concreto porque sus objetivos de entrenamiento son sinteticos, y remite a su modelo hermano `amber-enterprise-auditor-3b-GGUF` para los resultados de referencia del benchmark.

La relevancia practica reside en el nicho: la verificacion de cifras extraidas de documentos financieros es un problema de alucinacion numerica donde los LLM generalistas fallan con frecuencia, y este modelo propone un clasificador de veredictos pequeno, desplegable en CPU y con salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.5B (segun el nombre del modelo y el modelo base; recuento no verificado por el autor) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | GGUF cuantizado; el autor menciona Q4_K_M para el modelo hermano de 3B, no se detallan las variantes de este checkpoint |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (los pesos; el corpus de evaluacion y los graders se venden aparte) |
| Formato de pesos | GGUF (libreria `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros con licencia Apache-2.0. Sobre esa base se aplico un fine-tuning con LoRA durante 3 epocas sobre 1.010 filas descritas por el autor como "zero-leakage", es decir, sin fuga entre entrenamiento y evaluacion. El adaptador se fusiono en bf16 y posteriormente se cuantizo a GGUF para inferencia en CPU.

Los datos de entrenamiento son sinteticos: el autor indica que los objetivos de entrenamiento se generaron de forma sintetica y que, por tanto, cualquier metrica obtenida refleja el techo del generador y no la precision en documentos reales. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La innovacion tecnica destacable no esta en la arquitectura sino en la formulacion de la tarea: un clasificador de veredictos de 4 clases con salida JSON estricta, orientado a detectar errores de escala de unidad, cifras fabricadas y omisiones de cualificaciones materiales en notas al pie.

## Capacidades

- Generacion de texto y clasificacion de veredictos en JSON estricto sobre pares (extracto de filing, extraccion numerica candidata).
- Clasificacion en 4 clases: numero respaldado por el documento, desviado por escala de unidad, fabricado o falto de cualificacion material de nota al pie.
- Salida estructurada apta para integracion en pipelines automaticos de auditoria.
- Soporte de conversacion multi-turno heredado del modelo base (tag `conversational`).
- Capacidad multilingue limitada al ingles, segun la etiqueta de idioma del repositorio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Auditoria de extracciones numericas en pipelines de analisis financiero: el modelo recibe el fragmento del 10-K o 10-Q y la cifra extraida por otro sistema, y devuelve un veredicto JSON que permite descartar o marcar automaticamente las extracciones sospechosas antes de que lleguen a un analista.
- Deteccion de errores de escala de unidad: en filings financieros es habitual confundir miles con millones; el modelo clasifica explicitamente esta clase de error, lo que permite corregir de forma automatica cifras mal escaladas en tablas extraidas.
- Control de calidad en pipelines de RAG sobre documentos regulatorios: tras recuperar fragmentos de un filing y generar una respuesta con cifras, este auditor actua como verificador intermedio que comprueba si cada numero citado esta respaldado por el texto fuente.
- Marcado de cifras fabricadas en resumenes automaticos: antes de publicar un resumen generado de un 10-Q, el modelo revisa cada numero candidato y senala los que no aparecen en el documento original.
- Verificacion de cualificaciones de notas al pie: el modelo detecta cuando una cifra es correcta pero omite una cualificacion material de nota al pie, un caso frecuente en metricas ajustadas o no-GAAP.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU mediante `llama.cpp` u Ollama, es adecuado para auditorias por lotes en servidores sin GPU o en entornos de desarrollo local donde se procesan documentos de forma puntual.
- Filtrado previo en revisiones de cumplimiento: puede actuar como primera pasada sobre lotes de extracciones para priorizar la revision humana en los casos marcados como fabricados o con cualificacion ausente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Auditoria de extraccion numerica en filings SEC (veredicto de 4 clases) | FilingAuditBench held-out 200 (`heartandkarma/sec-10k-extraction-eval-200-sample`) | Exact verdict accuracy | 0,825 |
| Auditoria de extraccion numerica en filings SEC (veredicto de 4 clases) | FilingAuditBench held-out 200 (`heartandkarma/sec-10k-extraction-eval-200-sample`) | Macro F1 (4 clases) | 0,828143 |

El autor advierte en la propia model card de que no publica cifras de accuracy para este checkpoint concreto porque los objetivos de entrenamiento son sinteticos, y que los numeros de referencia del benchmark (90,0 % de exact verdict frente a 42,7 % sin ajuste, macro-F1 88,7, 13/13 dominios sobre 2.600 filas held-out) corresponden a su modelo hermano `amber-enterprise-auditor-3b-GGUF`, no a esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.5B parametros, las cuantizaciones GGUF habituales (Q4_K_M, Q5_K_M, Q8_0) ocupan del orden de 1 a 2 GB, aunque el autor no publica el desglose por cuantizacion de este checkpoint.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU mediante `llama.cpp` u Ollama, por lo que cualquier GPU consumer con unos pocos GB de VRAM es suficiente en la practica.
- Cabe en GPU consumer: si, dado el tamano de 1.5B parametros; el autor enfatiza la ejecucion en CPU.
- Opciones de despliegue: `llama.cpp`, Ollama (etiqueta `ollama` en el repositorio), y cualquier runtime compatible con GGUF; el repositorio declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 5,3 GB, lo que sugiere que incluye varias cuantizaciones del mismo checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sec-10k-auditor-1.5b-GGUF` | 1.5B | no disponible | 0,825 accuracy / 0,828 macro-F1 (declarado, no verificado) | Apache-2.0 (pesos) | GGUF en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1.5B | 32.768 tokens | no disponible para esta tarea concreta | Apache-2.0 | Hugging Face |
| `amber-enterprise-auditor-3b-GGUF` (modelo hermano del mismo autor) | 3B | 4.096 tokens en evaluacion | 90,0 % exact verdict, macro-F1 88,7 en 2.600 filas held-out (declarado) | Apache-2.0 | GGUF en Hugging Face, 1,93 GB en Q4_K_M |

No se dispone de datos publicados de otros auditores especializados de extraccion numerica en filings SEC para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Los objetivos de entrenamiento son sinteticos; el propio autor advierte de que cualquier metrica refleja el techo del generador y no la precision en documentos reales, y recomienda re-ejecutar el modelo sobre documentos propios desidentificados antes de confiar en el.
- Las cifras de benchmark del `model-index` estan marcadas como no verificadas.
- Los pesos Apache-2.0 no incluyen el corpus etiquetado held-out, los graders deterministas ni el desglose de aciertos por trampa; sin ese material no es posible puntuar filings propios con la misma metodologia.
- El autor comercializa el paquete de evaluacion (`FilingAuditBench`, 1.210 casos QA-PASS y 200 filas held-out publicadas) por 59 USD en USDC, con una licencia comercial incluida; conviene revisar las condiciones antes de un uso comercial del conjunto de evaluacion.
- El modelo es un clasificador de veredictos, no una herramienta de redaccion ni de anonimizacion; el autor lo indica explicitamente para su modelo hermano.
- Soporte limitado al ingles.
- Riesgo de alucinacion inherente al modelo base de 1.5B, mitigado parcialmente por la salida JSON estricta pero no eliminado.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a documentos reales.
- La model card incluye llamadas a la accion comerciales y enlaces de pago; deben tratarse como material promocional del autor, no como parte tecnica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/heartandkarma/sec-10k-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo hermano de 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Demo en vivo (Space): https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Arena de benchmarks 13-Model: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- Tienda de paquetes de evaluacion: https://amberprotocol.org/store
- API de pago por peticion: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
