# militresearch/nullify-68m

## Resumen

Nullify 68M es un modelo de clasificación de tokens (token classification) especializado en la detección y redacción de información personal identificable (PII) y datos sensibles en texto en inglés. Lo desarrolla originalmente Sriram / Null Velocity bajo el identificador `rbsriram/nullify-68m`; la ficha que nos ocupa es un espejo verificado y sin modificar publicado por militresearch bajo licencia Apache 2.0. El modelo deriva del encoder `jhu-clsp/ettin-encoder-68m`, un transformer tipo ModernBERT de 68,4 millones de parámetros, y se distribuye tanto en safetensors como en exportación ONNX.

El problema que resuelve es concreto: permitir la detección local de PII antes de enviar datos a LLM en la nube. Con 8,5 ms por mensaje en la CPU de un portátil y sin dependencia de GPU, ofrece una alternativa de bajísimo coste frente a filtros de privacidad basados en modelos de 0,6B a 1,5B parámetros. Devuelve posiciones exactas de cada span (offsets de puntos de código Unicode), lo que facilita la redacción determinista.

Su relevancia actual radica en la combinación de tamaño reducido, latencia muy baja y resultados competitivos en benchmarks de privacidad: 86,6 de F1 oficial en Privacy-Bench, por encima de sistemas como PII-Tracer 0,6B (77,8) o el OpenAI Privacy Filter 1,5B (73,3). El contexto de entrada es de 1.024 tokens, con procesamiento por ventanas cortadas en límites de línea para textos más largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base Ettin) para token classification |
| Parametros totales | 68.434.485 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (ventanas con corte en límites de línea para entradas mayores) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; exportación ONNX incluida) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un fine-tuning del checkpoint `jhu-clsp/ettin-encoder-68m` (MIT). La tarea es token classification con etiquetas nativas como `NAME_GIVEN`, `NAME_FAMILY`, `EMAIL`, `PHONE`, `ADDRESS`, `ID`, `USERNAME`, `URL`, `IP`, `SECRET`, `ORGANIZATION`, `DATE` y `LOCATION`. El pipeline incluye una capa de post-procesado (`nullify.py`) que agrupa las dos mitades del nombre en un único span `PERSON` y aplica perfiles de redacción (`default` deja visibles fechas y lugares; `all` enmascara todas las clases).

El entrenamiento se realizó sobre tres conjuntos de datos: `nvidia/Nemotron-PII`, `gretelai/gretel-pii-masking-en-v1` y `mks-logic/SPY`. No se dispone de información sobre el número exacto de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO; al tratarse de un modelo encoder de clasificación, es esperable un entrenamiento supervisado con anotaciones de spans, pero este dato no está confirmado en la información disponible. El repositorio incluye un adaptador de evaluación (`eval/piitrace_adapter.py`) que mapea las etiquetas nativas al espacio de etiquetas de PII-TRACE, lo que explica la diferencia entre el rendimiento "raw" y el rendimiento con post-procesado compartido.

## Capacidades

- Detección de entidades PII con devolución de offsets exactos (`start`, `end` en puntos de código Unicode, semántica half-open), etiqueta, puntuación y texto.
- Agrupación de nombres y apellidos contiguos en un único span `PERSON`, con las partes accesibles bajo el campo `parts`.
- Enmascaramiento configurable mediante perfiles: `default` (oculta persona, email, teléfono, dirección, ID, usuario, URL, IP, secreto y organización; deja visibles fecha y lugar) y `all` (oculta todas las clases).
- Procesamiento de entradas largas mediante ventanas de 1.024 tokens cortadas en límites de línea.
- Ejecución local con dos backends: PyTorch (transformers) u ONNX Runtime sin PyTorch.
- Clases cubiertas: nombres de persona, empresas y marcas, identificadores ligados a persona, cuenta, dispositivo, vehículo, banco o registro, credenciales y claves, fechas de calendario y lugares con nombre.
- Fuera de alcance: departamentos, roles, sustantivos genéricos y otros elementos no identificativos.
- No soporta tool calling, agentes ni generación de texto: es exclusivamente un modelo de etiquetado.

## Casos de uso

- Saneamiento previo a llamadas a LLM en la nube: interceptar el prompt del usuario, ejecutar `nf.mask(text)` y enviar al proveedor únicamente el texto redactado. La latencia de 8,5 ms por mensaje en CPU hace viable hacerlo en línea sin añadir fricción perceptible.
- Registro y auditoría de conversaciones: procesar logs de atención al cliente en lote para eliminar correos, teléfonos y direcciones antes de almacenarlos o compartirlos con equipos de analítica, cumpliendo requisitos de minimización de datos.
- Cumplimiento de RGPD en pipelines de datos: aplicar el perfil `all` sobre documentos antes de exportarlos a entornos de terceros, con offsets que permiten reconstruir o revertir la redacción de forma controlada.
- Detección de credenciales y secretos en repositorios y tickets: la clase `SECRET` (F1 84,5) permite marcar claves y tokens embebidos en texto libre antes de indexarlo en herramientas de búsqueda internas.
- Preprocesado en aplicaciones de soporte técnico: enmascarar automáticamente los datos del cliente en transcripciones de chat o correo antes de pasarlas a un sistema de resumen o clasificación.
- Anonimización de datasets para investigación: redactar corpus en inglés con PII antes de publicarlos o compartirlos con terceros, usando el adaptador de evaluación incluido para validar la cobertura.
- Filtro de privacidad en el edge: al caber en CPU y exportarse a ONNX, puede integrarse en portátiles, contenedores ligeros o dispositivos sin GPU donde un modelo de 0,6B o 1,5B no es viable.

## Benchmarks y rendimiento

Resultados publicados en la model card (batch size 1, float32, sin umbral, una pasada):

| Metrica | Nullify 68M | PII-Tracer 0.6B | OpenAI Privacy Filter 1.5B | GLiNER2 PII 307M |
|---|---:|---:|---:|---:|
| Privacy-Bench, F1 oficial | 86,6 | 77,8 | 73,3 | 84,6 |
| PII-TRACE, F1 exact-span, mismo post-procesado | 93,4 | 97,0 | 89,4 | 68,7 |
| PII-TRACE, F1 exact-span, salida por defecto | 92,7 | no disponible | no disponible | no disponible |
| PII-TRACE, F1 exact-span, salida raw | 66,4 | 96,8 | 89,4 | 60,9 |
| PII-TRACE, conversaciones limpias marcadas (de 50, menor es mejor) | 21 | 5 | 9 | 21 |
| RedactionBench, R-Score, ajuste por defecto | 0,539 | 0,601 | 0,536 | 0,445 |
| RedactionBench, R-Score, todas las clases enmascaradas | 0,446 | no disponible | no disponible | no disponible |
| RedactionBench, 101 documentos reales, contenido a ocultar oculto (default / todas) | 68,7% / 77,9% | no disponible | 69,3% | no disponible |

Resultados de referencia en Privacy-Bench con el mismo scorer: Tonic Identity Synthesis 92,5; Tonic Textual 92,1; Claude Opus 5 88,3; Claude Sonnet 5 87,0; GPT-6 astra 86,8; GPT-5.6 sol 86,1; GPT-5.6 terra 84,8; Presidio 82,8; GLiNER2 75,1.

Precisión, recall y F1 por clase en el conjunto de test retenido (239 documentos):

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| EMAIL | 97,6 | 100 | 98,8 |
| NAME_GIVEN | 98,3 | 98,8 | 98,6 |
| NAME_FAMILY | 97,6 | 98,2 | 97,9 |
| DATE | 100 | 95,5 | 97,7 |
| URL | 88,9 | 100 | 94,1 |
| ADDRESS | 94,7 | 90,0 | 92,3 |
| PHONE | 89,7 | 87,5 | 88,6 |
| IP | 84,6 | 88,0 | 86,3 |
| SECRET | 96,8 | 75,0 | 84,5 |
| USERNAME | 100 | 73,1 | 84,4 |
| LOCATION | 88,2 | 78,9 | 83,3 |
| ID | 59,3 | 95,2 | 73,1 |
| ORGANIZATION | 55,8 | 92,8 | 69,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (68,4M parámetros, aproximadamente 274 MB de pesos); el repositorio completo ocupa 0,5 GB.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (RTX 3060 en adelante) ejecuta el modelo con holgura; A100 o H100 no aportan ventaja significativa por el tamaño.
- Cabe en cualquier GPU consumer e incluso en CPU de portátil: la model card reporta 8,5 ms por mensaje en CPU.
- Opciones de despliegue: PyTorch con `transformers`, o ONNX Runtime sin necesidad de PyTorch. La librería declarada es `generic`, con el wrapper propio `nullify.py` incluido en el repositorio. No se documenta soporte nativo para vLLM, TGI o llama.cpp (no aplica a un encoder de clasificación).
- Latencia y throughput estimados: 8,5 ms por mensaje en CPU con batch size 1; el throughput en lote no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Privacy-Bench F1 | PII-TRACE F1 (post-procesado) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Nullify 68M | 68,4M | 1.024 | 86,6 | 93,4 | Apache 2.0 | Hugging Face (original y espejo) |
| PII-Tracer 0.6B | 600M (aprox.) | no disponible | 77,8 | 97,0 | no disponible | Hugging Face |
| OpenAI Privacy Filter 1.5B | 1.500M (aprox.) | no disponible | 73,3 | 89,4 | no disponible | no disponible |
| GLiNER2 PII 307M | 307M (aprox.) | no disponible | 84,6 | 68,7 | no disponible | Hugging Face |

Nullify destaca por tamaño y latencia, con un F1 oficial en Privacy-Bench superior al de los tres alternativos. En PII-TRACE con post-procesado compartido queda por detrás de PII-Tracer 0.6B (93,4 frente a 97,0) y por delante del OpenAI Privacy Filter y GLiNER2. En la métrica de falsos positivos sobre conversaciones limpias es el peor de los cuatro (21 de 50 marcadas), lo que debe tenerse en cuenta en entornos donde el ruido de redacción tenga coste.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas, incluido el castellano.
- Ventana de contexto de 1.024 tokens: textos más largos se procesan por ventanas, con posible pérdida de spans que crucen los cortes.
- Falsos positivos relativamente altos: 21 de 50 conversaciones limpias marcadas en PII-TRACE, el peor resultado del grupo comparado.
- Clases débiles: `ORGANIZATION` (F1 69,7, precisión 55,8) e `ID` (F1 73,1, precisión 59,3) generan redacciones incorrectas con frecuencia; conviene revisar su uso en producción.
- `SECRET` tiene recall del 75%: una de cada cuatro credenciales podría pasar sin enmascarar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de detección espuria: el modelo puede marcar cadenas inocuas como PII.
- El modelo es un espejo: la autoría y el mantenimiento corresponden a `rbsriram/nullify-68m`; las actualizaciones y correcciones deben seguirse en el repositorio original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ettin está bajo MIT y conviene conservar los avisos de licencia y NOTICE incluidos.
- No debe usarse como única barrera de cumplimiento normativo: es una herramienta de apoyo que requiere validación y auditoría humanas en flujos regulados.

## Enlaces

- Modelo espejo en Hugging Face: https://huggingface.co/militresearch/nullify-68m
- Modelo original: https://huggingface.co/rbsriram/nullify-68m
- Modelo base Ettin: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Adaptador de evaluación PII-TRACE: https://huggingface.co/rbsriram/nullify-68m/blob/main/eval/piitrace_adapter.py
- Dataset Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset Gretel PII masking: https://huggingface.co/datasets/gretelai/gretel-pii-masking-en-v1
- Dataset SPY: https://huggingface.co/datasets/mks-logic/SPY
