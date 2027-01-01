# kalyan-ks/Robust-PII-Guard-Small

## Resumen

Robust-PII-Guard-Small es un modelo de clasificación de tokens (token-classification) especializado en la detección y redacción de información personal identificable (PII), desarrollado por el usuario de Hugging Face kalyan-ks. Se trata de un fine-tuning de jhu-clsp/ettin-encoder-68m, un encoder de arquitectura ModernBERT con 68 millones de parámetros y una ventana de contexto de 8.000 tokens, orientado a su uso como guardrail de privacidad en pipelines de LLM y RAG.

El modelo resuelve un problema concreto: detectar PII en texto en inglés sin sobrerredactar falsos positivos (números que parecen identificadores pero no lo son, direcciones de empresa, correos `noreply@`, precios, códigos de pedido, versiones de software). Cubre 39 categorías unificadas de PII (79 etiquetas BIO) en formatos estadounidenses e internacionales, y está entrenado sobre el dataset kalyan-ks/Robust-PII-Dataset con 48.000 instancias de entrenamiento repartidas en 65 dominios y 33 tipos de documento.

Es relevante ahora porque los modelos abiertos de detección de PII de mayor tamaño suelen tener tasas de falsos positivos altas sobre texto limpio, y este modelo ofrece una alternativa compacta (68M parámetros, 0,3 GB de repo) que declara un PII-Detect Score de 91,55 sobre el conjunto de test de 5.000 instancias, con una tasa de falsos positivos del 1,40 % en documentos sin PII. La licencia MIT facilita su integración comercial y su despliegue local sin coste por API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), backbone jhu-clsp/ettin-encoder-68m |
| Parametros totales | 68.447.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.000 tokens (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER de PII) |
| Etiquetas | 39 categorías de PII, 79 etiquetas BIO |
| Modelo base | jhu-clsp/ettin-encoder-68m |
| Dataset de entrenamiento | kalyan-ks/Robust-PII-Dataset |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de jhu-clsp/ettin-encoder-68m, un encoder de la familia ModernBERT con 68 millones de parámetros y ventana de contexto de 8.000 tokens. La cabeza de clasificación emite etiquetas BIO sobre 39 categorías de PII (dirección, edad, importe, cuenta bancaria, routing bancario, grupo sanguíneo, identificador de cliente, fecha, fecha de nacimiento, identificador de dispositivo, cartera digital, discapacidad, carné de conducir, titulación académica, correo electrónico, etnia o religión, género, coordenadas geográficas, identificador de plan de salud, identificador institucional, dirección IP, matrícula, dirección MAC, estado civil, información médica, nacionalidad, documento nacional de identidad, etc.).

El entrenamiento se realizó sobre kalyan-ks/Robust-PII-Dataset, un corpus en inglés con reparto 50 % Estados Unidos y 50 % internacional, compuesto por 48.000 instancias de entrenamiento en 65 dominios especializados y 33 tipos de documento. La model card destaca el entrenamiento "decoy-aware": junto a los spans de PII se incluyen señuelos contextuales (líneas de ayuda 1-800, direcciones de oficina, correos `noreply@`, precios) y estructurales (números de tarjeta o identificador inválidos, códigos médicos, identificadores de pedido, versiones de software), con el objetivo de reducir el sobremascarado. No se indica en la información disponible si hubo etapas de RLHF, DPO ni qué esquema exacto de optimización se empleó.

## Capacidades

- Detección y etiquetado de 39 categorías de PII con esquema BIO (79 etiquetas).
- Cobertura de identificadores personales, de contacto, financieros, gubernamentales, clínicos y de credenciales, en formatos de EE. UU. e internacionales.
- Redacción y enmascarado de entidades detectadas, con baja tasa de falsos positivos sobre texto limpio.
- Robustez declarada en texto plano, chats multi-turno, notas clínicas, formularios, tablas y logs técnicos (JSON, SQL, logs de servidor).
- Entrada de hasta 8.000 tokens gracias al backbone ModernBERT.
- Compatibilidad con el pipeline `token-classification` de transformers y con endpoints.
- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas conversacionales.
- No dispone de tool calling, capacidades de agente, visión ni audio.
- Multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Guardrail de privacidad en pipelines de LLM: el modelo se sitúa antes de la llamada a un API externo para enmascarar correos, teléfonos, identificadores o datos clínicos en el prompt del usuario, con 8.000 tokens de contexto para prompts y chunks largos.
- Protección de chunks en RAG: antes de enviar fragmentos recuperados al modelo generativo o a un proveedor externo, se ejecuta la inferencia sobre cada chunk para sustituir entidades PII manteniendo intactos identificadores de ticket y códigos de sistema.
- Redacción de notas clínicas y documentación sanitaria: clasificación de información médica, identificadores de plan de salud y datos demográficos con la baja tasa de falsos positivos declarada (1,40 % en documentos limpios), útil para cumplimiento HIPAA.
- Saneado de logs técnicos y JSON/SQL: detección de IP, direcciones MAC, correos y coordenadas en logs de servidor y consultas, preservando versiones de software, códigos de pedido y precios mediante el entrenamiento decoy-aware.
- Anonimización de datasets de entrenamiento: ejecución local y sin coste de API sobre grandes corpus para eliminar PII antes de publicar o compartir datos, como paso previo a auditorías GDPR.
- Enmascarado en atención al cliente automatizada: procesado de conversaciones multi-turno y formularios de soporte para retirar datos personales antes del archivado o del envío a terceros.
- Filtro de salida en herramientas de análisis: revisión de respuestas generadas por modelos antes de registrarlas en sistemas de trazabilidad o de mostrarlas en paneles internos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por terceros) sobre el test set de Robust PII Detect Bench, 5.000 instancias de kalyan-ks/Robust-PII-Dataset:

| Metrica | Valor |
|---|---|
| PII-Detect Score (Overall) | 91,55 |
| Char-F2 | 95,05 |
| Strict F1 | 81,74 |
| Macro F1 | 77,32 |
| Decoy FPR (Entity) | 1,24 % |
| Clean Doc FPR | 1,40 % |

Comparación declarada por el autor con otros detectores de PII de pesos abiertos sobre el mismo banco (PII-Detect Score):

| Modelo | PII-Detect Score |
|---|---|
| Robust-PII-Guard-Small | 91,55 |
| openai/privacy-filter | 65,91 |
| cisco-ai/pii-scanner | 57,59 |
| antoniogr7/pii-identifier-v0.1 | 55,32 |
| Horizon-Labs/pii-redactor-small | 53,61 |
| perplexity-ai/PII-Tracer | 52,40 |
| Protegrity/protegrity-pii | 51,79 |
| ettin-68m-nemotron-pii | 51,19 |
| NVIDIA/GLiNER-PII | 43,60 |

La model card declara la posición #5 del ranking del banco; no se han publicado en la información disponible datos de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación de tokens.

## Requisitos de hardware

- VRAM estimada: al tratarse de un encoder de 68M parámetros (unos 0,27 GB en fp32 y aproximadamente 0,14 GB en fp16), la inferencia cabe con holgura en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: no es necesario acelerador dedicado; funciona en CPU y en cualquier GPU consumer. Una RTX 4090, A100 o H100 solo aportan ventaja en procesamiento por lotes de alto volumen.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 2 GB de VRAM o más, incluidas integradas modernas.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), endpoints de Hugging Face, exportación a ONNX y despliegue con servidores de inferencia estándar (TGI, vLLM como encoder). No se indica disponibilidad de GGUF en la información proporcionada.
- Latencia y throughput estimados: no disponibles. El contexto de 8.000 tokens y el tamaño de 68M parámetros apuntan a latencias de milisegundos por documento en CPU y de decenas de miles de tokens por segundo en GPU, pero son estimaciones orientativas, no datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PII-Detect Score (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robust-PII-Guard-Small | 68M (Ettin/ModernBERT) | 8.000 tokens | 91,55 | MIT | Hugging Face, transformers |
| ettin-68m-nemotron-pii | 68M (mismo backbone) | no disponible | 51,19 | no disponible | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 65,91 | no disponible | no disponible |
| cisco-ai/pii-scanner | no disponible | no disponible | 57,59 | no disponible | Hugging Face |
| NVIDIA/GLiNER-PII | no disponible | no disponible | 43,60 | no disponible | Hugging Face |
| Horizon-Labs/pii-redactor-small | no disponible | no disponible | 53,61 | no disponible | Hugging Face |

Todas las puntuaciones proceden de la model card del autor y no están verificadas por terceros; los datos de parámetros, contexto, licencia y disponibilidad de los modelos comparados no se detallan en la información proporcionada, por lo que solo se rellenan cuando la model card los menciona.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al entrenarse con un corpus repartido 50/50 entre EE. UU. e internacional, el rendimiento puede variar en documentos con convenciones nacionales poco representadas.
- Riesgo de alucinación: bajo, por ser un modelo discriminativo de etiquetado; sin embargo, puede emitir etiquetas de PII incorrectas sobre falsos positivos residuales (Decoy FPR del 1,24 % y Clean Doc FPR del 1,40 % declarados).
- Idioma: solo inglés; no apto para otros idiomas ni para código mixto fuera de los dominios cubiertos.
- Contexto: 8.000 tokens; documentos más largos deben fragmentarse por ventanas y recomponer las etiquetas BIO resultantes.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y aviso de copyright.
- Caveats de producción: las métricas proceden del propio autor y no han sido verificadas por terceros; el modelo es una pieza de un sistema de privacidad, no una garantía de cumplimiento normativo por sí solo, y conviene combinarlo con reglas deterministas para identificadores con formato fijo (tarjetas, IBAN, SSN) y con revisión humana en dominios regulados.
- El modelo tiene 62 descargas y 0 likes en la información disponible, lo que implica poca validación comunitaria.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/kalyan-ks/Robust-PII-Guard-Small
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset de entrenamiento: https://huggingface.co/datasets/kalyan-ks/Robust-PII-Dataset
- Repositorio de documentación, paper o blog del autor: no disponible en la información proporcionada
