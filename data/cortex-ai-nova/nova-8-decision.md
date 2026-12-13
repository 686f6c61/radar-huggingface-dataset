# cortex-ai-nova/NOVA-8-Decision

## Resumen

NOVA-8-Decision es un ajuste fino (fine-tune) del modelo Clef-2 de Cloudflare, publicado por el usuario cortex-ai-nova bajo licencia Apache-2.0. Se trata de un modelo multimodal de decisión: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un solo pase hacia delante, probabilidades sobre las opciones permitidas. No genera texto libre ni requiere parseo de la salida, lo que lo convierte en una pieza adecuada para sistemas de enrutamiento, clasificación y toma de decisiones estructuradas.

El backbone es Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos, en precisión BF16, incluyendo su codificador visual. Sobre ese backbone, Clef-2 incorpora una cabeza de esquema conjunta que lee los estados ocultos finales y puntúa de forma conjunta las opciones de todas las preguntas del esquema. El repositorio de NOVA-8-Decision ocupa 113,9 GB y declara 56.823.261.843 parámetros reales en los safetensors, cifra que no coincide con la del backbone original y que conviene verificar antes de desplegar.

La relevancia de este modelo radica en su enfoque: sustituye la generación libre por una salida probabilística tipada y verificable, lo que simplifica la integración en producción y reduce el riesgo de alucinación en tareas de clasificación. Al estar construido sobre Qwen4, hereda capacidades multimodales (imagen y vídeo) y una ventana de contexto amplia, aunque el autor no documenta en la model card los detalles de entrenamiento del fine-tune ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta |
| Parametros totales | 56.823.261.843 (safetensors del repo); backbone declarado ~35B |
| Parametros activos | ~3B (backbone Qwen4-35B-A3B, segun nomenclatura) |
| Longitud de contexto | 16.384 tokens por defecto en `encode_record` (configurable) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone + `joint_head.safetensors`), tokenizer tiktoken |

## Arquitectura y entrenamiento

El modelo parte de Clef-2, que a su vez se construye sobre el backbone multimodal Qwen4-35B-A3B en BF16, incluyendo el codificador visual. Sobre la salida del backbone se añade una cabeza de esquema conjunta: un transformer que lee los estados ocultos finales y puntúa simultáneamente las opciones de todas las preguntas del esquema, produciendo un logit por opción permitida. La aplicación de softmax por pregunta convierte esos logits en probabilidades. El pipeline declarado es image-text-to-text y el modelo admite estados de texto, JSON, imágenes (PIL) y arrays de fotogramas de vídeo, que pueden compartir lote con registros solo de texto.

El esquema de entrada admite tres tipos de pregunta: `choice` (opciones con criterios), `score` (lista ordenada de descripciones) y `noul` (probabilidad de verdadero). El codificador de registros acepta `max_length` (16.384 tokens por defecto) y `max_state_tokens` para acotar la entrada. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card de Clef-2 tampoco detalla el proceso de entrenamiento de la cabeza conjunta más allá de su función.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades por opción para preguntas de tipo `choice`, `score` y `noul` en un solo pase.
- Entrada multimodal: acepta texto, JSON, imágenes y vídeo (fotogramas) como estado.
- Salida tipada sin generación libre: elimina el parseo de texto y reduce errores de formato.
- Puntuación conjunta de múltiples preguntas: la cabeza de esquema puntúa todas las preguntas del esquema de forma coordinada.
- Interfaz Jev/SystemOne: expone `systemone` para peticiones `POST /v1/systemone` con respuestas por ID de pregunta.
- Soporte de lotes mixtos: registros de texto y visuales pueden compartirse en un mismo lote.
- Capacidades multilingües: no disponible.
- Tool calling y agentes multi-paso: no disponible como capacidad declarada; el modelo está orientado a decisión puntual.

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia, un esquema `choice` con departamentos (facturación, técnico) y un `noul` de caída de servicio permiten asignar el ticket con probabilidades y umbral de confianza.
- Clasificación de documentos financieros: con estado JSON de una factura (proveedor, importe, estado) y preguntas `choice`/`noul`, se obtiene el estado y la comprobación de umbrales sin parseo posterior.
- Moderación y triaje de contenido: un esquema `score` con niveles de gravedad devuelve la distribución de probabilidad por nivel, útil para priorizar revisiones humanas.
- Extracción de decisiones sobre imágenes: con una imagen de recibo o formulario y una pregunta `noul` sobre legibilidad o validez, el modelo responde con probabilidad de verdadero.
- Enrutamiento de modelos (model routing): con RouterBench como referencia, el modelo puede decidir qué modelo o servicio debe atender una consulta según el estado y las opciones disponibles.
- Automatización de encuestas y formularios: preguntas `score` y `choice` sobre respuestas abiertas permiten codificar encuestas en categorías con confianza asociada.
- Verificación en pipelines CI/CD: como clasificador de estados de sistema (texto o capturas) para decidir si un despliegue cumple criterios definidos en un esquema.

## Benchmarks y rendimiento

Resultados de la benchmark interna Decision Index publicados en la model card de Clef-2 (el fine-tune NOVA-8-Decision no aporta cifras propias en la información disponible):

| Benchmark | Clef-2 | Clef | Baseten Bison 1 | LiquidAI D1.3 Ultra |
|---|---|---|---|---|
| BFCL (case exact accuracy) | 99,4 | 98,5 | 98,1 | 97,6 |
| ToolRet (nDCG@10) | 65,3 | 69,1 | 72,9 | 69,3 |
| API-Bank (accuracy) | 94,9 | 91,9 | 89,2 | 87,8 |
| BANKING77 (macro-F1) | 96,0 | 94,1 | 92,4 | 92,1 |
| CLINC150+OOS (macro-F1) | 99,0 | 97,4 | 97,5 | 94,4 |
| RouterBench (selected quality) | 80,0 | 79,7 | 79,8 | 79,5 |
| Home appliance simulator (case exact accuracy) | 87,5 | 80,7 | 100,0 | 84,1 |
| SGD/SGD-X (macro-F1) | 44,7 | 43,8 | 73,4 | 73,0 |

La model card advierte que los resultados de replay no constituyen una medición de calidad multimodal. No se han publicado resultados de benchmarks específicos de NOVA-8-Decision en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 113,9 GB en BF16; la inferencia en BF16 requiere del orden de 114 GB o más, según lote y longitud de contexto.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB; una sola GPU de 80 GB no es suficiente para el conjunto completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16; se necesitaría cuantización, que no está documentada en la información disponible.
- Despliegue: el código de referencia usa `transformers` con `load_release_model` y `offload_ngram_to_cpu=True`; SGLang figura como "coming soon"; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-8-Decision | 56,8B (safetensors) / backbone ~35B | 16.384 tokens por defecto | Decisión multimodal tipada | Apache-2.0 | Hugging Face |
| Clef-2 (base) | ~35B (Qwen4-35B-A3B) | 16.384 tokens por defecto | Decisión multimodal tipada | Apache-2.0 | Hugging Face |
| Clef | no disponible | no disponible | Decisión tipada | no disponible | Hugging Face |
| Baseten Bison 1 | no disponible | no disponible | Decisión/enrutamiento | no disponible | no disponible |
| LiquidAI D1.3 Ultra | no disponible | no disponible | Decisión/enrutamiento | no disponible | no disponible |

## Limitaciones y advertencias

- El fine-tune NOVA-8-Decision no documenta su proceso de entrenamiento, datos ni evaluación propia; los benchmarks mostrados corresponden a Clef-2.
- Existe una discrepancia entre los parámetros declarados en safetensors (56,8B) y el backbone Qwen4-35B-A3B (~35B); conviene verificar la integridad del repo antes de desplegar.
- El modelo no genera texto libre; no es adecuado para tareas de generación abierta, resumen o conversación.
- Riesgo de alucinación reducido por la salida tipada, pero las probabilidades pueden estar mal calibradas en dominios alejados del entrenamiento.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- La calidad multimodal no está medida: la model card advierte que los resultados de replay no miden calidad visual.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4 y Clef-2 deben verificarse por si imponen condiciones adicionales.
- El despliegue en BF16 exige hardware de gama alta (varios A100/H100); no hay cuantizaciones publicadas.
- SGLang figura como "coming soon"; las opciones de servido en producción son limitadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-8-Decision
- Modelo base Clef-2: https://huggingface.co/Cloudflare/clef-2
- Clef original: https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Decision Index (Space): https://huggingface.co/spaces/multimodalart/jev-decision-index
