# heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF

## Resumen

`heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF` es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario heartandkarma y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. Su objetivo es la extraccion de campos estructurados en JSON a partir de documentos financieros: facturas, recibos y extractos bancarios. Con 494 millones de parametros, esta disenado para ejecutarse en CPU o en hardware de muy baja capacidad, lo que lo hace adecuado para despliegues en el borde (edge) donde no hay GPU disponible.

El modelo se entrena sobre el dataset sintetico `heartandkarma/amber-fin-extract-2k` y hereda la arquitectura transformer densa de Qwen2.5-0.5B-Instruct. Su propuesta de valor es la especializacion en salida estructurada y el bajo coste computacional, no el rendimiento generalista. El autor no publica cifras de precision para este checkpoint concreto, y advierte explicitamente de que los datos de entrenamiento son generados sinteticamente, por lo que cualquier evaluacion refleja el techo del generador y no la precision en documentos reales.

La relevancia actual radica en la demanda de modelos pequenos y especializados que puedan ejecutarse localmente en entornos contables o de auditoria sin enviar documentos sensibles a la nube. El repositorio usa un acceso restringido manual (gating) que se aprueba a todos los solicitantes en pocas horas, sin anadir restricciones comerciales a la licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes concretas no detalladas en la model card) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parametros con atencion causal estandar. El ajuste fino se realizo sobre el dataset `heartandkarma/amber-fin-extract-2k`, un conjunto de 2.000 filas orientado a la extraccion de campos de facturas, recibos y extractos bancarios con salida en JSON. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco se especifica si el ajuste fue supervisado (SFT) o mediante otro metodo.

El autor etiqueta el proceso como "clean-room", lo que sugiere que el dataset se genero de forma sintetica y controlada. La model card advierte de que los objetivos de entrenamiento son generados sinteticamente, por lo que el rendimiento observado refleja el techo del generador y no la precision en documentos reales. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con salida estructurada en JSON.
- Extraccion de campos de facturas, recibos y extractos bancarios (invoice, receipt, bank-statement extraction).
- Parseo de documentos financieros orientado a contabilidad.
- Salida estructurada (structured output) disenada para integrarse en pipelines de extraccion.
- Ejecucion en CPU y en hardware de borde (edge) gracias al formato GGUF y al tamano reducido.
- Conversacional (hereda la naturaleza instruct del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas en un pipeline contable local: el modelo recibe el texto de una factura y devuelve un JSON con importes, fechas y proveedor, ejecutandose en CPU sin enviar datos a la nube.
- Parseo de recibos en dispositivos de borde: al ser un modelo de 0,5B en GGUF, puede desplegarse en mini-PC o portatiles sin GPU para procesar recibos de gastos en el momento.
- Conciliacion de extractos bancarios: extraccion de lineas de movimiento y saldos a JSON para su posterior volcado en hojas de calculo o sistemas de contabilidad.
- Auditoria de duplicados y cargos: el JSON estructurado generado puede alimentar comprobaciones deterministas de aritmetica y duplicados mediante scripts en Python.
- Preprocesado en flujos RPA (automatizacion robotica de procesos): el modelo actua como primer paso de extraccion antes de un validador deterministico, reduciendo el coste de OCR manual.
- Prototipado rapido de asistentes financieros internos: permite validar la viabilidad de un flujo de extraccion sin invertir en GPU ni en infraestructura en la nube.
- Clasificacion y normalizacion de documentos financieros en entornos con requisitos de privacidad: al ejecutarse 100% en local, cumple con politicas de no exfiltracion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay cifra de precision publicada para este checkpoint concreto y que, al ser los datos de entrenamiento sinteticos, cualquier evaluacion reflejaria el techo del generador. Las cifras que aparecen en la model card (90,0% de veredicto exacto, macro-F1 88,7, 13/13 dominios) corresponden al modelo `amber-enterprise-auditor-3b-GGUF`, no a este checkpoint de 0,5B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de pesos (494M parametros) y el formato GGUF, la inferencia en cuantizaciones de 4 bits ronda los 0,3-0,5 GB de memoria, y en 8 bits alrededor de 0,5-0,7 GB (estimacion basada en el tamano de los pesos, no en datos publicados).
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y hardware de borde.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual, aunque su diseno apunta a ejecucion en CPU.
- Opciones de despliegue: llama.cpp y Ollama (etiquetados explicitamente en el repositorio); el repo es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF | 494M | No disponible | No publicado para este checkpoint | Apache-2.0 | GGUF (gating manual, aprobacion automatica) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494M | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | Publico en HF |
| heartandkarma/amber-enterprise-auditor-3b-GGUF | 3B | 4.096 (evaluado) | 90,0% veredicto exacto, macro-F1 88,7, 13/13 dominios | Apache-2.0 | GGUF, 1,93 GB Q4_K_M |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de benchmarks para este checkpoint de 0,5B que permitan una comparacion cuantitativa con alternativas especializadas.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, por lo que el rendimiento en documentos reales puede diferir del observado en el conjunto de entrenamiento.
- No hay cifra de precision publicada para este checkpoint; el autor recomienda re-evaluarlo sobre documentos propios desidentificados antes de confiar en el.
- El modelo solo soporta ingles (`en`); no se documenta soporte multilingue.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de alucinacion en la extraccion de campos: al ser un modelo de 0,5B, la salida JSON puede contener valores inventados o mal formados; se recomienda validacion determinista posterior.
- El acceso al repositorio requiere solicitud manual (gating); aunque se aprueba a todos, introduce una dependencia operativa en pipelines automatizados.
- La model card promociona productos de pago (kits de evaluacion en USDC) que no forman parte de los pesos; no afectan a la licencia Apache-2.0 de los pesos, pero conviene tenerlo en cuenta al interpretar la documentacion.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B-Instruct hereda los sesgos del modelo base.
- Uso comercial permitido bajo Apache-2.0, sin restricciones adicionales segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/heartandkarma/invoice-receipt-bank-statement-0.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/heartandkarma/amber-fin-extract-2k
- Demo en vivo (Space): https://huggingface.co/spaces/heartandkarma/amber-finance-auditor-live
- Arena de benchmarks: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Modelo flagship 3B: https://huggingface.co/heartandkarma/amber-enterprise-auditor-3b-GGUF
- Servidor MCP: https://amberprotocol.org/mcp
- Tienda de kits de evaluacion: https://amberprotocol.org/store
