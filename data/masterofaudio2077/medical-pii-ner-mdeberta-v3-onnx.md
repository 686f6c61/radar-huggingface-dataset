# masterofaudio2077/medical-pii-ner-mdeberta-v3-onnx

## Resumen

medical-pii-ner-mdeberta-v3-onnx es la exportación a formato ONNX (fp32, opset 17) del modelo masterofaudio2077/medical-pii-ner-mdeberta-v3, un clasificador de tokens para detección de información personal identificable (PII) y datos clínicos en textos médicos multilingües. Lo desarrolla el usuario masterofaudio2077 y se distribuye como artefacto de servicio en CPU para el sistema open source PII Masking System, donde opera como equipo `mdeberta`. El modelo base del que parte es microsoft/mdeberta-v3-base, afinado para 36 etiquetas clínicas y de PII.

El problema que resuelve es la desidentificación de documentos clínicos: localizar nombres, fechas, identificadores, direcciones y otra información sensible para poder enmascararla antes de compartir o procesar el texto. Su relevancia actual radica en que ofrece un artefacto ONNX ejecutable en CPU con fidelidad verificada respecto al checkpoint original (diferencia máxima de logits de 1,7e-4 y argmax idéntico en 1.034 tokens de prueba), lo que facilita despliegues sin GPU.

La exportación no modifica el modelo: conserva tokenizador, configuración y pesos en fp32, y añade un manifest con el SHA-256 del grafo. El repositorio ocupa 1,1 GB y acumula 40 descargas. Está pensado para integrarse en pipelines de enmascaramiento y no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2 / mDeBERTa-v3-base), exportado a ONNX opset 17 |
| Parametros totales | no disponible (modelo base mdeberta-v3-base; el repo no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluado con secuencias de hasta 1.536 tokens) |
| Tipos de cuantizacion | fp32 (esta exportacion); el modelo fuente se distribuye en fp16 safetensors |
| Idiomas soportados | neerlandes (nl), frances (fr), aleman (de), espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx) con tokenizer.json, config.json y pii_config.json |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia DeBERTa-v2 (mDeBERTa-v3-base de Microsoft), adaptado a clasificación de tokens con 36 etiquetas clínicas y de PII, que en el grafo ONNX se materializan como 73 etiquetas BIO. La exportación a ONNX mantiene entradas dinámicas `input_ids` y `attention_mask` (batch y secuencia variables) y produce `logits` como salida. Los pesos del checkpoint fuente en fp16 se convierten exactamente a fp32; el manifest incluye el SHA-256 del grafo (`b561e1fd...`) y la revisión del checkpoint de origen (`e93f0cce...`).

El entrenamiento se realizó exclusivamente sobre 11.007 documentos sintéticos, según indica la model card. No se detalla en la información proporcionada el número de tokens, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un modelo de clasificación de tokens, es esperable un entrenamiento supervisado con anotaciones BIO, pero ese extremo no se confirma. La innovación destacable es la exportación ONNX verificada con paridad funcional frente a PyTorch y la incorporación de reglas regex con validación de checksum en la capa de plataforma, que elevan la recall en los benchmarks externos.

## Capacidades

- Clasificación de tokens para detección de PII y datos clínicos con 36 etiquetas (nombres, correos, fechas, edades, identificadores, instituciones, profesiones, género, etc.).
- Desidentificación y enmascaramiento de texto médico en cinco idiomas: neerlandés, francés, alemán, español e inglés.
- Ejecución en CPU mediante ONNX Runtime, con batch y longitud de secuencia dinámicos.
- Integración con reglas regex y arbitraje de la plataforma PII Masking System para mejorar la cobertura.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente extractivo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Desidentificación de informes clínicos antes de compartirlos con terceros: el modelo detecta nombres, fechas e identificadores y permite enmascararlos; su ejecución en CPU facilita el despliegue en entornos hospitalarios sin GPU.
- Preprocesado de corpus para investigación: se puede aplicar a lotes de documentos en español, alemán, francés, inglés o neerlandés para eliminar PHI antes de construir datasets de entrenamiento.
- Cumplimiento normativo en pipelines de datos: integrado como paso previo a la ingesta en almacenes analíticos, reduce el riesgo de exponer datos personales en registros.
- Anonimización en sistemas de mensajería o atención al paciente: el modelo puede filtrar PII en texto libre antes de que llegue a un modelo generativo o a un registro.
- Auditoría de textos ya publicados: permite revisar de forma automatizada si un documento contiene identificadores que deberían haberse eliminado.
- Servicio de enmascaramiento en CPU para entornos con recursos limitados: al ser ONNX fp32, se ejecuta en sesiones de 4 vCPU, como demuestra la evaluación realizada en Kaggle sin GPU.
- Extracción de entidades clínicas para indexación: las etiquetas clínicas detectadas pueden alimentar motores de búsqueda o sistemas de codificación, siempre con revisión humana.

## Benchmarks y rendimiento

Resultados externos zero-shot publicados en la model card (evaluación sobre el export ONNX, con scorer propio del proyecto; no comparables con puntuaciones oficiales de los benchmarks):

| Benchmark | Idioma | Documentos | Configuracion | Recall (IC 95%) | Precision | F1 | Recall por caracter | F1 tipado |
|---|---|---:|---|---|---:|---:|---:|---:|
| MEDDOCAN | es | 250 | solo checkpoint | 0,740 (0,725-0,753) | 0,802 | 0,770 | 0,860 | 0,670 |
| MEDDOCAN | es | 250 | + reglas regex | 0,764 (0,749-0,778) | 0,824 | 0,793 | 0,870 | 0,693 |
| MultiGraSCCo v2 | de | 63 | solo checkpoint | 0,475 (0,426-0,529) | 0,670 | 0,556 | 0,697 | 0,595 |
| MultiGraSCCo v2 | de | 63 | + reglas regex | 0,576 (0,534-0,622) | 0,727 | 0,643 | 0,761 | 0,662 |
| MultiGraSCCo v2 | en | 63 | solo checkpoint | 0,486 (0,439-0,534) | 0,673 | 0,565 | 0,666 | 0,570 |
| MultiGraSCCo v2 | en | 63 | + reglas regex | 0,616 (0,575-0,656) | 0,729 | 0,668 | 0,747 | 0,675 |
| MultiGraSCCo v2 | fr | 63 | solo checkpoint | 0,485 (0,430-0,541) | 0,660 | 0,559 | 0,598 | 0,594 |
| MultiGraSCCo v2 | fr | 63 | + reglas regex | 0,604 (0,558-0,651) | 0,715 | 0,655 | 0,667 | 0,682 |
| MedDeID Dutch synthetic | nl | 300 | solo checkpoint | 0,392 (0,371-0,412) | 0,603 | 0,475 | 0,617 | 0,470 |
| MedDeID Dutch synthetic | nl | 300 | + reglas regex | 0,425 (0,405-0,445) | 0,621 | 0,505 | 0,642 | 0,494 |

La model card indica además un F1 de span de 0,910 en el split sintético en dominio, frente a los 0,77 de MEDDOCAN y 0,48 de MedDeID, lo que refleja una brecha considerable entre el dominio sintético y el texto clínico real.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo fp32 ocupa aproximadamente 1,1 GB de pesos, por lo que se puede ejecutar con menos de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) puede alojarlo; también A100 o H100 para lotes grandes, aunque el modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU: la evaluación publicada se realizó en una sesión de 4 vCPU sin GPU.
- Opciones de despliegue: ONNX Runtime (ruta usada por el proyecto), con posibilidad de servir mediante frameworks compatibles con ONNX; no se documenta integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| medical-pii-ner-mdeberta-v3-onnx | no disponible (base mdeberta-v3-base) | no disponible | nl, fr, de, es, en | Apache 2.0 | NER clínico y PII, ONNX CPU |
| microsoft/mdeberta-v3-base | no disponible en la informacion | no disponible | multilingüe | MIT (modelo base) | Encoder multilingüe sin ajuste a PII |
| Modelos NER clínicos en español basados en RoBERTa/BETO | no disponible | no disponible | es | variable | NER clínico, normalmente solo español |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Brecha entre dominio sintético y real: F1 de 0,910 en el split sintético frente a 0,77 en MEDDOCAN y 0,48 en MedDeID; conviene revisar manualmente la salida enmascarada antes de liberar un documento.
- Puntos débiles conocidos en MEDDOCAN: las menciones de género (letras "H" y "M") no se cubren, y las instituciones y profesiones se detectan mal; nombres, correos, fechas, edades e identificadores se cubren con solapamiento de 0,87 a 1,00.
- Riesgo de falsos negativos en textos clínicos reales, especialmente en neerlandés, donde la recall es la más baja (0,425 con reglas).
- Los resultados publicados no son comparables con las puntuaciones oficiales de los benchmarks: la evaluación es zero-shot y usa el scorer propio del proyecto, no el script oficial.
- El modelo se entrenó solo con documentos sintéticos; puede generalizar mal a estilos de redacción, abreviaturas o formatos no representados.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía alguna sobre la idoneidad para cumplimiento normativo; la desidentificación debe validarse en cada contexto regulatorio.
- No es un modelo generativo: no debe emplearse para tareas de razonamiento, código o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/medical-pii-ner-mdeberta-v3-onnx
- Modelo fuente: https://huggingface.co/masterofaudio2077/medical-pii-ner-mdeberta-v3
- Repositorio del proyecto PII Masking System: https://github.com/yassienashrafwasfy/PII-Masking-System
- Documentación de benchmarks del proyecto: https://github.com/yassienashrafwasfy/PII-Masking-System/blob/main/docs/benchmarks.md
- Benchmark MEDDOCAN: https://zenodo.org/records/4279322
- Benchmark MultiGraSCCo v2: https://zenodo.org/records/19489040
- Benchmark MedDeID Dutch synthetic: https://huggingface.co/datasets/stighellemans/meddeid-dutch-synthetic-benchmark
