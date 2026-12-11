# hf-intelligence-index/qwen2.5-0.5b-invoice-extraction-lora

## Resumen

El modelo `qwen2.5-0.5b-invoice-extraction-lora` es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario hf-intelligence-index sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. Su proposito es muy concreto: extraer campos de cuentas a pagar (proveedor, numero de factura, fechas, importes, moneda y referencia de pedido) a partir del texto plano de facturas de proveedor y devolverlos como un objeto JSON estructurado. No es un modelo de proposito general, sino un ajuste fino especializado en una unica tarea de extraccion de informacion.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only denso de aproximadamente 500 millones de parametros, con una ventana de contexto de 32 768 tokens segun la documentacion publica de la familia Qwen2.5 (dato del modelo base, no del adaptador). El adaptador LoRA anade un numero reducido de parametros entrenables sobre las proyecciones lineales de ese modelo base, manteniendo los pesos originales congelados en fp16.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, entrenado sobre un dataset pequeno (450 facturas de entrenamiento y 50 de validacion) y con resultados de evaluacion que declaran un 100 % de coincidencia exacta en los 50 ejemplos reservados. Es util como referencia de como abordar extraccion estructurada con modelos pequenos y LoRA, pero no debe tomarse como un componente listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-0.5B-Instruct) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | Aproximadamente 500 millones en el modelo base; el adaptador LoRA anade un subconjunto no cuantificado en la informacion disponible (r=16, alpha=32) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base Qwen2.5-0.5B-Instruct (dato de la familia Qwen2.5; no se especifica en la model card del adaptador) |
| Tipos de cuantizacion | No disponible en la model card; el modelo base admite cuantizacion en 8 y 4 bits mediante herramientas estandar (no confirmado para este adaptador) |
| Idiomas soportados | Ingles (en) segun la model card |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors fp16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. El ajuste se realizo con LoRA de rango 16, alpha 32 y dropout 0.05 sobre todas las proyecciones lineales del modelo base, que se mantuvo congelado en fp16. El entrenamiento duro 3 epocas sobre el dataset `hf-intelligence-index/supplier-invoices`, compuesto por 450 facturas de entrenamiento y 50 reservadas para evaluacion. La unica entrada en produccion es el texto de la factura como mensaje de usuario, y la salida esperada es un objeto JSON con nueve campos: `supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount` y `total_amount`.

No se documenta en la model card el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO especificas para el adaptador. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla del propio ajuste LoRA. La generacion se realiza con decodificacion greedy (`do_sample=False`) y un limite de 160 tokens nuevos, lo que sugiere una salida corta y determinista adecuada para extraccion estructurada.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor en texto plano, devolviendo JSON con nueve campos definidos.
- Normalizacion de fechas al formato YYYY-MM-DD y de moneda a codigo ISO.
- Manejo de campos opcionales: `po_number` puede devolverse como cadena o como `null`.
- Generacion determinista con decodificacion greedy, adecuada para pipelines de extraccion reproducibles.
- Soporte de plantilla de chat del modelo base Qwen2.5-Instruct para formatear la entrada.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en el adaptador.

## Casos de uso

- Automatizacion de cuentas a pagar: el adaptador recibe el texto OCR de una factura de proveedor y devuelve los nueve campos en JSON, lo que permite poblar un ERP o un sistema de gestion financiera sin intervencion manual en el caso feliz.
- Preprocesamiento en pipelines de conciliacion de facturas: la salida estructurada (`supplier`, `invoice_number`, `total_amount`, `currency`) se puede cruzar con ordenes de compra y registros contables para detectar discrepancias.
- Extraccion por lotes en backend: al ser un modelo de 0,5B parametros, cabe en una GPU de consumo y permite procesar volumenes moderados de facturas con latencia baja, siempre que la calidad se valide sobre datos reales.
- Prototipado rapido de sistemas de extraccion de informacion: sirve como linea base para comparar con modelos mayores o con enfoques basados en reglas y expresiones regulares antes de invertir en infraestructura.
- Generacion de datos sinteticos etiquetados: dado que el formato de salida esta bien definido, se puede usar para etiquetar facturas de prueba y alimentar otros sistemas de evaluacion.
- Integracion en herramientas de contabilidad para pequenas empresas: un modelo de este tamano puede desplegarse en una sola GPU o incluso en CPU con cuantizacion, reduciendo el coste de infraestructura frente a alternativas de mayor tamano.
- Docencia y experimentacion con LoRA: el repositorio incluye `eval_predictions.json` y un ejemplo de uso, lo que lo hace util como caso de estudio de ajuste fino eficiente en tareas de extraccion.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la evaluacion sobre 50 facturas reservadas, segun la model card:

| Metrica | Resultado |
|---|---|
| Coincidencia exacta en los 9 campos | 100,0 % |
| Tasa de parseo JSON correcto | 100,0 % |
| Precision por campo: `supplier` | 100,0 % |
| Precision por campo: `invoice_number` | 100,0 % |
| Precision por campo: `invoice_date` | 100,0 % |
| Precision por campo: `due_date` | 100,0 % |
| Precision por campo: `po_number` | 100,0 % |
| Precision por campo: `currency` | 100,0 % |
| Precision por campo: `net_amount` | 100,0 % |
| Precision por campo: `tax_amount` | 100,0 % |
| Precision por campo: `total_amount` | 100,0 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los resultados anteriores proceden exclusivamente de la evaluacion interna del autor sobre un conjunto reservado de 50 ejemplos y no deben extrapolarse a dominios o formatos de factura distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA y el overhead de activaciones y cache KV, el consumo realista se situa en torno a 1,5-2,5 GB para contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El cuello de botella no sera la memoria sino la latencia por peticion.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM. Tambien puede ejecutarse en CPU con cuantizacion, aunque con mayor latencia.
- Opciones de despliegue: transformers con PEFT (el metodo documentado en la model card), y potencialmente vLLM, TGI o llama.cpp si se fusionan los pesos del adaptador con el modelo base y se convierten a los formatos correspondientes; no se documenta soporte nativo del adaptador en esas herramientas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con un modelo de 0,5B y salidas de hasta 160 tokens, se espera una latencia por peticion del orden de decenas a pocos cientos de milisegundos en GPU, pero es una estimacion no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-invoice-extraction-lora | ~0,5B (base) + LoRA | 32 768 (base) | Adaptador LoRA para extraccion de facturas | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | 32 768 | Modelo generalista de instrucciones | Apache 2.0 (segun la familia Qwen2.5) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32 768 | Modelo generalista de instrucciones | Apache 2.0 (segun la familia Qwen2.5) | Hugging Face, ampliamente usado |

La comparacion directa con otros adaptadores especializados en extraccion de facturas no esta disponible en la informacion proporcionada. Frente al modelo base sin ajustar, este adaptador anade la ventaja de un formato de salida fijo y entrenado, a costa de perder generalidad y de depender de un dataset pequeno y de un unico dominio.

## Limitaciones y advertencias

- El adaptador se entreno con solo 450 facturas y se evaluo con 50; el 100 % de coincidencia exacta en ese conjunto no garantiza el mismo rendimiento en facturas reales con formatos, idiomas o ruido OCR distintos.
- El dataset y la evaluacion son en ingles; el rendimiento en facturas en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: al ser un modelo de 0,5B, puede inventar valores en campos ausentes o mal formados, especialmente si el texto de entrada esta incompleto o corrupto.
- La licencia no esta especificada en la model card, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base (Qwen2.5-0.5B-Instruct) y la del adaptador antes de desplegarlo.
- El modelo tiene cero descargas y cero likes, y fue creado en diciembre de 2026 segun los metadatos; no hay evidencia de uso en produccion ni de validacion independiente.
- La salida esperada es JSON con nueve campos fijos; cualquier cambio en el esquema requiere reentrenamiento o postprocesamiento adicional.
- No se documentan sesgos especificos, pero al entrenarse sobre un dataset pequeno y probablemente homogeneo, puede heredar sesgos de ese conjunto (por ejemplo, hacia determinados formatos de factura o paises).
- El ejemplo de uso de la model card contiene un posible error tipografico en la extraccion del JSON (`reply.find("):reply.rfind(")`), que no debe copiarse literalmente; conviene implementar un parser robusto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-invoice-extraction-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
- Predicciones de evaluacion: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-invoice-extraction-lora/blob/main/eval_predictions.json
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de la familia Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
