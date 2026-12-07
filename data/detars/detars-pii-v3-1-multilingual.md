# DeTars/DeTars-PII-v3.1-Multilingual

## Resumen

DeTars PII v3.1 Multilingual es un checkpoint de extraccion de entidades nombradas (NER) especializado en deteccion de informacion personal identificable (PII), construido sobre la arquitectura GLiNER2. Lo desarrolla DeTars y se distribuye como un fine-tune del modelo base `fastino/gliner2-privacy-filter-PII-multi`. Con 307 millones de parametros, su proposito es identificar y extraer datos sensibles (correos, nombres, direcciones, identificadores) en flujos de texto antes de que se almacenen o procesen.

El modelo se enmarca en la familia GLiNER2, un paradigma de NER de tipo zero-shot que permite especificar las etiquetas de entidad en tiempo de inferencia mediante un prompt de tipos, en lugar de depender de un conjunto fijo de clases entrenadas. Esto lo hace especialmente util para pipelines de anonimizacion y cumplimiento normativo, donde las categorias de PII cambian segun la jurisdiccion o el caso de uso.

Es relevante ahora porque el ecosistema de proteccion de datos exige herramientas ligeras, desplegables en CPU y multilingues. El autor indica que este checkpoint es la rama multilingue del modelo DeTars PII 3.1, no el modelo completo, y que la ruta de produccion recomendada pasa por el paquete `detars-pii` y un bundle ONNX fijado, no por la API estandar de GLiNER2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (NER zero-shot basado en encoder transformer con prompt de tipos) |
| Parametros totales | 307.098.645 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; runtime ONNX en CPU para produccion) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint); ONNX (bundle de produccion referenciado) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER2, un enfoque de extraccion de entidades que combina un encoder de texto con un mecanismo de matching contra representaciones de etiquetas proporcionadas en inferencia. Esto permite detectar categorias de PII no vistas durante el entrenamiento simplemente declarandolas en el prompt de tipos. El checkpoint es un fine-tune del modelo `fastino/gliner2-privacy-filter-PII-multi`, orientado especificamente al filtrado de privacidad.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el repositorio incluye `release-checksums.json` para identificar los pesos fusionados y el adaptador, y que la ancestria del tokenizer se documenta en `LICENSE-MIT-Microsoft.txt`, lo que sugiere un tokenizer heredado de la familia Microsoft. El autor advierte que no es un checkpoint `AutoModelForTokenClassification` de Transformers y que requiere `gliner2==2.1.0` para el loader probado.

## Capacidades

- Extraccion de entidades PII en texto: correos electronicos, nombres, direcciones e identificadores, con umbral de confianza configurable y devolucion de spans.
- NER zero-shot: permite definir las etiquetas de entidad en tiempo de inferencia mediante un prompt de tipos.
- Soporte multilingue segun la denominacion del checkpoint (idiomas concretos no disponibles).
- Inferencia en CPU mediante el bundle ONNX de produccion, sin necesidad de Torch ni de la aplicacion DeTars.
- Salida con spans y umbrales ajustables (`threshold`, `include_spans`).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Anonimizacion previa a almacenamiento: el modelo extrae correos, nombres y direcciones de registros de texto para enmascararlos antes de persistirlos en bases de datos o lagos de datos, reduciendo la exposicion de PII.
- Cumplimiento de RGPD en pipelines de datos: integrado como etapa de filtrado, detecta identificadores personales en documentos ingeridos y genera registros de tratamiento con los spans detectados.
- Redaccion de documentos legales o medicos: permite localizar y sustituir datos de pacientes o partes antes de compartir expedientes entre departamentos o con terceros.
- Preprocesado para entrenamiento de modelos: limpia corpus multilingues de PII antes de usarlos en fine-tuning, mitigando riesgos de memorizacion de datos personales.
- Enmascarado en logs de aplicaciones: ejecutado en CPU sobre lineas de log, detecta correos y nombres de usuario para evitar fugas en sistemas de observabilidad.
- Moderacion y revision de contenido generado: verifica que las salidas de un LLM no contengan datos personales antes de mostrarlas al usuario final.
- Deteccion en atencion al cliente: filtra transcripciones de conversaciones para separar datos sensibles antes de analitica o QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307 millones de parametros, en FP16 requiere aproximadamente 0,6 GB de pesos; en FP32 alrededor de 1,2 GB. La memoria total depende del overhead del runtime y del tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; tambien A100/H100 para despliegues de alto throughput por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: runtime ONNX en CPU recomendado por el autor mediante el paquete `detars-pii`; API GLiNER2 con `gliner2==2.1.0`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeTars PII v3.1 Multilingual | 307 M | no disponible | NER zero-shot GLiNER2 para PII | Apache 2.0 | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi (base) | no disponible | no disponible | NER zero-shot GLiNER2 para PII | no disponible | Hugging Face |
| Microsoft Presidio (analizador) | no aplica (basado en reglas + spaCy) | no aplica | Reglas y modelos NER clasicos | MIT | Open source |

La comparacion con Presidio es cualitativa: Presidio combina reconocedores basados en reglas y modelos estadisticos, mientras que DeTars PII v3.1 emplea un unico modelo neural con etiquetas declaradas en inferencia. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Este checkpoint es la rama multilingue, no el modelo completo DeTars PII 3.1; el autor remite a la rama Han Address para direcciones en han.
- La API estandar de GLiNER2 no aplica el preprocesado de produccion y no es un reemplazo exacto del runtime ONNX completo.
- No es un checkpoint `AutoModelForTokenClassification` de Transformers; requiere la libreria `gliner2` en la version probada.
- Riesgo de falsos negativos y positivos segun el umbral configurado; el autor expone `threshold` como parametro ajustable.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion de entidades: no documentado; al ser un extractor, el riesgo se traduce en spans espurios.
- Cobertura idiomatica concreta no disponible pese a la denominacion multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a `LICENSE.md` para la atribucion de datos de entrenamiento, que conviene revisar antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeTars/DeTars-PII-v3.1-Multilingual
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Checkpoint Han Address: https://huggingface.co/DeTars/DeTars-PII-v3.1-Han-Address
- Bundle ONNX de produccion (v1): https://huggingface.co/DeTars/DeTars-PII-v1/tree/121f3ecb91f7a9ced30a8b397583af5377605795
