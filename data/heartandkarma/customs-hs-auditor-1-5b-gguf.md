# heartandkarma/customs-hs-auditor-1.5b-GGUF

## Resumen

`customs-hs-auditor-1.5b-GGUF` es un modelo de 1.500 millones de parámetros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante ajuste fino con LoRA durante 3 épocas sobre 1.208 filas sintéticas, y distribuido en formato GGUF para su ejecución con `llama.cpp` u Ollama. Lo publica el usuario de Hugging Face `heartandkarma` bajo licencia Apache-2.0.

El modelo resuelve una tarea muy acotada de auditoría documental en comercio internacional: recibe un conjunto formado por factura comercial, conocimiento de embarque (bill of lading) y lista de empaque, y devuelve un veredicto en JSON estricto con una de cuatro clases (`clean_customs_ready`, `hs_code_misclassification_or_origin_conflict`, `quantity_weight_or_incoterms_mismatch` o `valuation_or_missing_mandatory_field`). Es relevante porque demuestra que un modelo de 1,5B puede ejecutarse en CPU con un esquema de salida fijo y alcanzar métricas altas en un dominio estrecho, aunque con la advertencia explícita de que los datos de evaluación son sintéticos y generados por el mismo generador que los de entrenamiento.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct (transformer decoder-only denso). El autor no publica la longitud de contexto efectiva del checkpoint ajustado, pero el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens de contexto nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B, segun el nombre del modelo y el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones de `llama.cpp`; el autor indica que se cuantizo con `llama.cpp` `b13171`, sin detallar los niveles Q4/Q5/Q8 disponibles en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de 1,5B parámetros con atención causal estándar. Sobre esa base se aplicó un ajuste fino con LoRA durante 3 épocas sobre 1.208 filas sintéticas descritas por el autor como "zero-leakage". El entrenamiento consistió en 225 pasos, con una duración de 8,0 minutos en una única NVIDIA A100 y una pérdida final de 0,0332. Tras el ajuste, los pesos se fusionaron a bf16 y se cuantizaron con `llama.cpp` en la versión `b13171`.

No se detalla en la información disponible la composición exacta del dataset de entrenamiento (proporción de cada clase de veredicto, plantillas utilizadas, ni si hubo etapas de RLHF o DPO adicionales). El autor indica que los objetivos de entrenamiento son generados sintéticamente y que, por tanto, cualquier métrica refleja el techo del generador más que la precisión en documentos reales. La innovación técnica destacable no está en la arquitectura sino en el formato de salida: el modelo emite siempre un único objeto JSON estricto con la clave `verdict`, lo que facilita su integración en pipelines deterministas de validación.

## Capacidades

- Clasificación de conjuntos documentales de aduanas (factura comercial, bill of lading y packing list) en cuatro clases de veredicto predefinidas.
- Generación de salida en JSON estricto con el esquema `{"verdict": "<clase>"}`, con una tasa declarada del 100,0% de JSON válido según esquema en la evaluación del autor.
- Detección de discrepancias de código HS, origen, cantidades, pesos, Incoterms, valoración y campos obligatorios ausentes.
- Ejecución en CPU mediante `llama.cpp` u Ollama, sin necesidad de GPU.
- Capacidad multilingüe limitada al inglés (`en`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- **Pre-validación de expedientes de importación en un ERP o TMS**: el modelo se integra como paso previo al despacho aduanero y devuelve un veredicto JSON que el sistema enruta a revisión manual o a aprobación automática según la clase detectada. Es adecuado por su salida estricta y su bajo coste de inferencia en CPU.
- **Auditoría por lotes de facturas y conocimientos de embarque**: al ejecutarse con `llama.cpp` en CPU, permite procesar colas de documentos en servidores sin GPU, filtrando primero los casos `clean_customs_ready` y escalando el resto a un revisor humano.
- **Control de calidad en un transitario o agente de aduanas**: se usa para detectar de forma sistemática conflictos de Incoterms o de origen entre documentos antes de presentar la declaración, reduciendo rechazos posteriores.
- **Generación de alertas en un pipeline de compliance**: el veredicto se mapea a códigos de error internos y se registra en el sistema de auditoría, aprovechando que la salida es un objeto JSON de una sola clave.
- **Prototipado y pruebas de concepto de automatización aduanera**: por su tamaño (1,5B) y su licencia Apache-2.0, sirve para validar flujos de extracción y clasificación antes de invertir en modelos mayores o en datos propios etiquetados.
- **Filtro de primera línea en plataformas de logística**: descarta expedientes claramente correctos y concentra la revisión humana en los que presentan conflictos de HS, valoración o campos ausentes.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor en la model card. No están verificados de forma independiente (`verified: false`) y se midieron sobre 200 filas sintéticas retenidas del dataset `heartandkarma/customs-bol-hs-eval-200-sample`.

| Metrica | Resultado | Base (Qwen2.5-1.5B-Instruct) |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 96,5% | 25,0% |
| Macro-F1 (4 clases) | 0,9648 | 0,1000 |
| JSON valido segun esquema | 100,0% | No disponible |
| Tasa de falso "clean" en filas defectuosas | 0,0% | 100,0% |

El autor advierte explícitamente de que todas las cifras se midieron sobre filas sintéticas producidas por el mismo generador que creó los datos de entrenamiento, sin ruido de OCR, sin páginas escaneadas y sin documentos reales de clientes, facturas de aduanas ni resoluciones de HS. Por tanto, las métricas reflejan el techo del generador y no deben interpretarse como precisión en producción. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: al ser un modelo de 1,5B en GGUF, las cuantizaciones de 4 bits ocupan del orden de 1 GB de pesos y las de 8 bits alrededor de 1,6 GB; el repositorio ocupa 2,6 GB en total, lo que sugiere que incluye varias cuantizaciones. La model card no detalla los niveles concretos incluidos.
- **GPU recomendadas**: el modelo está pensado para ejecutarse en CPU con `llama.cpp` u Ollama. Cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) puede cargarlo con holgura en cuantizaciones de 4 u 8 bits. En entornos de servidor, A100 o H100 no son necesarios para inferencia, aunque el autor usó una A100 para el ajuste fino.
- **Cabe en GPU consumer**: sí, en cualquier GPU con al menos 4 GB de VRAM, y también en CPU sin GPU dedicada.
- **Opciones de despliegue**: `llama.cpp`, Ollama, y cualquier runtime compatible con GGUF (por ejemplo, servidores de inferencia que acepten el formato GGUF). La model card menciona compatibilidad con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles en la información proporcionada. El único dato de rendimiento es el tiempo de entrenamiento (8,0 minutos en una A100 para 225 pasos), que no es representativo de la inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación se limita a características estructurales frente al modelo base y a alternativas genéricas de la misma categoría (modelos densos de 1,5B en GGUF para clasificación con salida estructurada).

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `customs-hs-auditor-1.5b-GGUF` | 1,5B | No disponible (base: 32.768) | 96,5% accuracy exacta, macro-F1 0,9648 (sintetico, no verificado) | Apache-2.0 | GGUF en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1,5B | 32.768 | 25,0% accuracy exacta, macro-F1 0,1000 (segun el autor) | Apache-2.0 | Pesos originales y GGUF de terceros |
| `amber-enterprise-auditor-3b-GGUF` (mencionado en la model card) | 3B | No disponible | 90,0% veredicto exacto, macro-F1 88,7, 13/13 dominios sobre 2.600 filas retenidas (segun el autor) | No especificada en la informacion disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- **Datos sinteticos**: todas las métricas se midieron sobre filas generadas por el mismo generador que produjo los datos de entrenamiento. No hay ruido de OCR, páginas escaneadas ni documentos reales, por lo que el rendimiento en producción puede degradarse de forma significativa. El autor recomienda reevaluar el modelo sobre documentos propios anonimizados antes de confiar en él.
- **Riesgo de alucinacion**: el modelo emite siempre un veredicto JSON válido, pero eso no garantiza que el veredicto sea correcto en documentos fuera de la distribución sintética. La tasa de falso "clean" del 0,0% solo está medida en el conjunto sintético.
- **Idioma**: soporta únicamente inglés. Documentos en castellano u otros idiomas no están cubiertos por la evaluación.
- **Contexto**: la model card no especifica la longitud de contexto efectiva del checkpoint ajustado; la referencia de 32.768 tokens corresponde al modelo base Qwen2.5-1.5B-Instruct.
- **Restricciones de licencia**: los pesos se publican bajo Apache-2.0, lo que permite uso comercial. Sin embargo, el autor comercializa por separado el conjunto de evaluación etiquetado, el grader determinista y el desglose por clase de error (paquete de pago en USDC). La licencia Apache-2.0 cubre los pesos, no esos artefactos de evaluación.
- **Alcance muy estrecho**: el modelo solo clasifica en cuatro clases predefinidas y no extrae campos, no resume documentos ni responde preguntas abiertas. Cualquier uso fuera de esa tarea no está soportado.
- **Repositorio con contenido comercial**: la model card incluye llamadas a la compra de paquetes de evaluación y enlaces a servicios de pago. No afecta a la licencia de los pesos, pero conviene tenerlo en cuenta al evaluar la trazabilidad del proyecto.
- **Métricas no verificadas**: los resultados del `model-index` figuran con `verified: false`; no hay una evaluación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/customs-hs-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/customs-bol-hs-eval-200-sample
- Arena de benchmarks GGUF (pagina estatica): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Paquete de evaluación de pago (USDC): https://amberprotocol.org/pay/pack-customs-bol-hs-eval
- Mega-bundle de evaluación: https://amberprotocol.org/pay/eval-mega-bundle-199
- Servidor MCP de registro de evaluación: https://amberprotocol.org/mcp
- API de pago por peticion: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
