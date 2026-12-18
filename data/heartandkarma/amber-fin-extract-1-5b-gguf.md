# heartandkarma/amber-fin-extract-1.5b-GGUF

## Resumen

`amber-fin-extract-1.5b-GGUF` es la version cuantizada en formato GGUF de `heartandkarma/amber-fin-extract-1.5b`, un ajuste fino de Qwen2.5-1.5B-Instruct orientado a extraccion estructurada de documentos financieros. El modelo convierte texto procedente de OCR con ruido (extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportista y recibos) en un unico objeto JSON estricto con importes expresados en centimos enteros, lo que evita errores de redondeo en flujos contables.

El desarrollo corre a cargo del usuario `heartandkarma`, que publica una familia de auditores financieros de 1,5B y 3B parametros bajo licencia Apache-2.0. La relevancia practica del modelo radica en su tamano reducido: con 1.543.714.304 parametros y cuantizaciones Q4_K_M (986 MB) y Q8_0 (1,65 GB), puede ejecutarse en CPU mediante `llama.cpp` u Ollama, lo que permite procesar documentos sensibles sin enviar datos a servicios externos.

La model card advierte explicitamente de que no se publica ninguna cifra de precision para este checkpoint concreto y de que los datos de entrenamiento son sinteticos, por lo que cualquier evaluacion debe repetirse sobre documentos propios antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de `llama-server` usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (986,0 MB) y Q8_0 (1646,6 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | heartandkarma/amber-fin-extract-2k |
| Libreria | gguf (compatible con Ollama y llama.cpp) |
| Tamano del repositorio | 5,7 GB |
| Descargas | 3.677 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, y se ajusta para una tarea de extraccion de campos con salida JSON restringida. La model card no detalla hiperparametros de entrenamiento, numero de tokens vistos ni si se aplico RLHF o DPO; solo indica que el dataset asociado es `heartandkarma/amber-fin-extract-2k` y que los objetivos de entrenamiento son de generacion sintetica.

La innovacion tecnica destacable no esta en la arquitectura sino en la convencion de salida: todos los importes se emiten como enteros en centimos dentro de un unico objeto JSON, lo que elimina la ambiguedad de separadores decimales y facilita comprobaciones aritmeticas deterministas posteriores con Python. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` y `llama-quantize` de `llama.cpp`. La model card menciona tambien un ecosistema de evaluacion (graders deterministas, paquetes de evaluacion de pago y un servidor MCP de solo lectura) que no forma parte de los pesos.

## Capacidades

- Extraccion de campos financieros a JSON estricto desde texto OCR con ruido.
- Normalizacion de importes a centimos enteros, sin punto decimal flotante.
- Procesamiento de extractos bancarios, confirmaciones de tarifas de transporte, facturas de transportista y recibos.
- Salida determinista con temperatura 0 y longitud maxima sugerida de 768 tokens.
- Compatibilidad con Ollama, `llama.cpp` (`llama-cli`, `llama-server`) y endpoints compatibles con la API de chat.
- Soporte de conversacion multi-turno heredado de la instruccion del modelo base.
- Capacidad multilingue limitada al ingles segun los metadatos del Hub.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de facturas de transportista en un pipeline contable: el modelo recibe el texto OCR de la factura y devuelve un JSON con numero de factura, fecha, transportista y conceptos en centimos, listo para insertar en un ERP sin conversion de tipos.
- Conciliacion de extractos bancarios: a partir del texto de un extracto, se obtienen los movimientos con importes enteros que permiten comparar saldos de cierre frente a exportaciones de QuickBooks o Xero con comprobaciones aritmeticas deterministas.
- Auditoria de recibos y deteccion de descuadres de impuestos: la salida en centimos permite recalcular base imponible e IVA en Python y marcar discrepancias de forma automatica.
- Procesamiento local de documentos sensibles: al ejecutarse en CPU con `llama-server` o Ollama, los documentos no salen de la infraestructura del usuario, lo que encaja con requisitos de confidencialidad financiera.
- Clasificacion y normalizacion previa en un pipeline de ingesta documental: el modelo actua como primer paso que convierte texto libre en estructura antes de pasarlo a un auditor de mayor tamano como `amber-enterprise-auditor-3b-GGUF`.
- Prototipado rapido en equipos sin GPU: con Q4_K_M en 986 MB, un portatil puede servir el modelo y validar el esquema JSON de salida antes de invertir en infraestructura.
- Verificacion de limites en documentos de seguros (formularios ACORD 25): la demo publica del autor incluye un preset de deteccion de limites insuficientes que ilustra el uso del modelo como extractor de campos tabulares.

## Benchmarks y rendimiento

La unica metrica publicada para este artefacto cuantizado es la validez del JSON, medida ejecutando el archivo Q4_K_M con `llama-server` sobre 24 documentos reservados en modo greedy:

| Metrica | Q4_K_M GGUF |
|---|---|
| JSON valido | 100,0% |

La model card indica explicitamente que no se publica ninguna cifra de precision para este checkpoint y que las cifras destacadas de la familia (90,0% de veredicto exacto frente a 42,7% del base, macro-F1 88,7, 13/13 dominios sobre 2.600 filas reservadas) corresponden al modelo `amber-enterprise-auditor-3b-GGUF`, no a este. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M y 1,7 GB para Q8_0, mas el espacio de la ventana de contexto (a 4.096 tokens, del orden de unos cientos de MB adicionales en funcion de la implementacion).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); tambien funciona en A100, H100 o L4 sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna; tambien cabe en Raspberry Pi 4/5 con 4 GB o mas de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/heartandkarma/amber-fin-extract-1.5b-GGUF:Q4_K_M`), `llama.cpp` (`llama-cli` y `llama-server`), y servidores compatibles con la API de chat; no se mencionan vLLM ni TGI para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la demo publica ejecuta el GGUF en CPU y que la generacion se limita a 768 tokens con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| amber-fin-extract-1.5b-GGUF | 1,54B | no disponible (ejemplo con 4096) | GGUF (Q4_K_M, Q8_0) | Apache-2.0 | Extraccion JSON financiera en centimos enteros |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion del base) | safetensors, GGUF comunitarios | Apache-2.0 | Instrucciones generales, sin especializacion financiera |
| heartandkarma/amber-enterprise-auditor-3b-GGUF | 3B | 4.096 en evaluacion | GGUF Q4_K_M (1,93 GB) | Apache-2.0 | Auditor de 13 dominios con veredicto y macro-F1 publicados |
| heartandkarma/amber-fin-extract-1.5b | 1,54B | no disponible | safetensors (modelo fuente) | Apache-2.0 | Version sin cuantizar del mismo ajuste fino |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de benchmarks cruzados con otras familias de extractores financieros.

## Limitaciones y advertencias

- No se publica ninguna cifra de precision para este checkpoint; los objetivos de entrenamiento son sinteticos, por lo que cualquier resultado refleja el techo del generador y no la precision en documentos reales.
- La model card recomienda reevaluar el modelo sobre documentos propios anonimizados antes de confiar en el.
- Idioma limitado al ingles; el rendimiento en documentos en castellano no esta documentado.
- Es un clasificador/extractor de veredictos, no una herramienta de redaccion: no debe usarse para ocultar o anonimizar datos personales.
- El esquema JSON de salida es estricto y esta orientado a centimos enteros; documentos con formatos monetarios no soportados o multiples divisas pueden requerir preprocesado.
- La model card incluye llamadas comerciales a kits de evaluacion de pago (29 a 199 USD en USDC) y a servicios de pago por peticion; estos no forman parte de los pesos Apache-2.0 y no son necesarios para usar el modelo.
- No se documenta soporte de tool calling nativo ni de agentes multi-paso; la integracion con flujos MCP se ofrece mediante un servidor externo del autor.
- Riesgo de alucinacion en campos ausentes del documento: al forzar una salida JSON, el modelo podria rellenar campos no presentes en el texto OCR.
- La longitud de contexto efectiva no esta declarada en la model card; el ejemplo de servidor usa 4.096 tokens, por lo que documentos largos deben trocearse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b-GGUF
- Modelo fuente sin cuantizar: https://huggingface.co/heartandkarma/amber-fin-extract-1.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Demo en vivo: https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Auditor de 3B de la misma familia: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Arena de benchmarks (13 modelos): https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- API de pago por peticion (x402): https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Tienda de paquetes de evaluacion: https://amberprotocol.org/store
