# INIGOGGLLTN-00/qwen3.5-9b-invoices-es-lora

## Resumen

El modelo `INIGOGGLLTN-00/qwen3.5-9b-invoices-es-lora` es un adaptador LoRA de PEFT entrenado sobre el modelo base multimodal `Qwen/Qwen3.5-9B`, desarrollado por el usuario de Hugging Face INIGOGGLLTN-00 como parte de su participacion en la competicion White Circle Halo (pista ft-hf). Su proposito es muy concreto: leer la imagen de una factura espanola, factura simplificada (ticket) o factura rectificativa y devolver un unico objeto JSON conforme a un esquema propio (schema v2), o marcar el documento como `no_factura` si no lo es.

Se trata de la version pequena de una familia de dos adaptadores: el autor publica tambien un fine-tune equivalente sobre `Qwen/Qwen3.5-35B-A3B`. Este adaptador de 9B busca el mismo comportamiento de extraccion estructurada con un coste de inferencia mucho menor, lo que lo hace candidato a despliegues en produccion sobre GPU unica.

El interes practico reside en la combinacion de tres factores: la tarea es de altisimo valor operativo (automatizacion de contabilidad y gestion de gastos), el formato de salida es estrictamente estructurado y validable, y el adaptador es ligero (0,2 GB de repositorio) sobre un base de 9B, lo que abarata el despliegue frente a alternativas de mayor tamano. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal Qwen3.5-9B; el base incorpora proyecciones GatedDeltaNet y torre de vision (congelada durante el entrenamiento) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA r=32, alpha=64, con dropout 0.05 sobre atencion, proyecciones GatedDeltaNet y MLP (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (el base no se documenta como MoE en la informacion proporcionada) |
| Longitud de contexto | 16.384 tokens en la configuracion de despliegue recomendada (`--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones del base no se detallan) |
| Idiomas soportados | espanol (`es`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en su formato original de Hugging Face |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un modelo multimodal image-text-to-text. El entrenamiento congela la torre de vision y ajusta mediante LoRA de rango 32 y alpha 64 (dropout 0.05) las capas de atencion, las proyecciones GatedDeltaNet y el MLP. El entrenamiento se realizo en 2 GPU H200 sobre Modal, con 1.000 pasos, batch global de 32, learning rate de 1e-4 y `max_pixels` de 3.211.264. El checkpoint publicado es el 500, seleccionado sobre el conjunto de desarrollo real.

Los datos de entrenamiento son 32.000 documentos sinteticos generados proceduralmente por el propio autor (dataset `INIGOGGLLTN-00/invoices-es-synthetic`), con cuatro tipos de documento y renders digitales, escaneados y fotografiados. La distribucion se ajusto unicamente con estadisticas agregadas de documentos reales privados; no se incluyo ningun documento real en el entrenamiento. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Extraccion estructurada de campos de factura a JSON segun schema v2: identificador fiscal del proveedor, numero, fecha de emision, divisa, total y desglose de IVA entre los campos criticos.
- Clasificacion de tipo de documento: factura, factura simplificada (ticket), factura rectificativa y `no_factura`.
- Comprension de imagen (image-text-to-text) con una imagen por peticion.
- Salida estrictamente estructurada y validable (un unico objeto JSON).
- Modo de razonamiento desactivable mediante `enable_thinking: False` en el chat template.
- Multilingue limitado al espanol.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la informacion proporcionada.

## Casos de uso

- Automatizacion de cuentas por pagar: procesar lotes de facturas de proveedor fotografias o escaneadas y volcar los campos criticos directamente al ERP, usando el adaptador con `temperature=0` para obtener salida determinista y validando el JSON contra schema v2 antes de insertar.
- Gestion de gastos y tickets de empleados: extraer total, IVA y fecha de tickets simplificados desde fotos moviles; el modelo soporta renders fotografiados en su entrenamiento, lo que lo hace adecuado para imagenes de camara.
- Digitalizacion de archivos contables historicos: procesar una pagina por peticion con contexto de 16.384 tokens y marcar automaticamente documentos que no son facturas como `no_factura`, reduciendo la revision manual previa.
- Deteccion de facturas rectificativas: clasificar y extraer datos de facturas rectificativas para conciliar abonos y correcciones contables sin intervencion manual.
- Enriquecimiento de pipelines de validacion fiscal: usar la salida JSON como primer paso de un pipeline que luego valida coherencia de IVA, divisa y fechas contra reglas de negocio, aprovechando la estructura fija del esquema.
- Despliegue en infraestructura modesta: servir el adaptador con vLLM sobre una GPU unica (el base es de 9B) para equipos que no pueden asumir el coste de un modelo de 35B, manteniendo la misma tarea y esquema de salida que la version grande.

## Benchmarks y rendimiento

Metrica principal: `doc_exact`, proporcion de documentos cuyos campos criticos (identificador fiscal del proveedor, numero, fecha de emision, divisa, total y desglose de IVA) coinciden todos con la referencia; un documento no factura cuenta como acierto si se tipa `no_factura`.

| Modelo | Eval oficial, 300 documentos sinteticos | realtest2, 137 documentos reales | Dev test, 140 documentos reales | Test sintetico s201, 300 documentos |
|---|---|---|---|---|
| Este adaptador | no medido | no medido | 79,8 | 95,8 |
| Fine-tune Qwen3.5-35B-A3B | 98,5 | 87,9 | 83,4 | 98,2 |
| Qwen3.5-35B-A3B base | 84,7 | 75,7 | 73,1 | 86,3 |

La eval oficial corresponde al dataset `INIGOGGLLTN-00/invoices-es-synthetic-eval`, con 10 familias de plantillas excluidas del entrenamiento, y es la media de 3 semillas. Los conjuntos de test reales son privados (NDA) y solo se publican agregados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia, un base multimodal de 9B en precision completa requiere del orden de 18-20 GB solo para pesos, y bastante mas para KV cache y procesamiento de imagen a `max_pixels` 3.211.264. Con cuantizacion de 8 o 4 bits el base cabe en GPUs de 24 GB, aunque el adaptador se distribuye en safetensors y no se documentan cuantizaciones probadas.
- GPU recomendadas: el autor entreno en 2x H200 (Modal); para inferencia, una GPU unica de 24-48 GB es un punto de partida razonable segun cuantizacion, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con cuantizacion del base, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32`, cargando el adaptador como modulo `invoices`; el autor no documenta llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | doc_exact dev test real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-9B) | 9B | 16.384 | 79,8 | Apache 2.0 | Hugging Face |
| Fine-tune Qwen3.5-35B-A3B (mismo autor) | 35B (A3B) | no disponible | 83,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B base | 35B (A3B) | no disponible | 73,1 | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con otros adaptadores de extraccion de facturas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo documentos en espanol y una unica imagen (una pagina) por peticion; no procesa PDF multipagina de forma nativa.
- Entrenado exclusivamente con documentos sinteticos; el conjunto de desarrollo real es pequeno y privado, por lo que la generalizacion a documentos reales muy distintos (formatos, calidades de escaneo, idiomas regionales) no esta garantizada.
- La salida se limita a lo que cubre schema v2; es imprescindible validar el JSON antes de cualquier uso.
- No sustituye la revision contable o fiscal.
- Riesgo de alucinacion en campos no presentes en el documento; con `temperature=0` se reduce la variabilidad pero no se elimina el riesgo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el base completo; el repositorio de 0,2 GB no es un modelo autonomo.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/INIGOGGLLTN-00/qwen3.5-9b-invoices-es-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version grande (35B-A3B): https://huggingface.co/INIGOGGLLTN-00/qwen3.5-35b-a3b-invoices-es
- Dataset de entrenamiento: https://huggingface.co/datasets/INIGOGGLLTN-00/invoices-es-synthetic
- Dataset de evaluacion oficial: https://huggingface.co/datasets/INIGOGGLLTN-00/invoices-es-synthetic-eval
- Writeup / demo: https://huggingface.co/spaces/INIGOGGLLTN-00/invoices-es-halo
