# Consentify/fortress-rizzo-pii

## Resumen

fortress-rizzo-pii es una conversion a ONNX del modelo rizzo-pii-0.3B, un modelo de clasificacion de tokens (token classification) orientado a la deteccion de informacion personal identificable (PII) y reconocimiento de entidades nombradas (NER) en textos legales en italiano. Lo publica el usuario Consentify como copia convertida para su aplicacion Consentify Fortress, y el modelo original pertenece a Rizzo AI Academy (Simone Rizzo). El modelo base es jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, afinado para la tarea de etiquetado de entidades.

La relevancia del repositorio radica en que ofrece dos variantes cuantizadas en ONNX Runtime (fp16 e int8) listas para despliegue en entornos de inferencia ligeros, algo que el repositorio original no proporciona: el autor original solo publica fp32. Esto facilita la integracion en pipelines de anonimizacion y cumplimiento del RGPD en documentos juridicos italianos, donde la deteccion fiable de PII es un requisito operativo.

El repositorio ocupa 1,0 GB e incluye los ficheros model-fp16.onnx (615,8 MB), model-int8.onnx (308,6 MB), tokenizer.json (34,4 MB) y config.json (3,1 KB). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | No disponible (el nombre del modelo original sugiere 0,3B, no confirmado en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (convert_float_to_float16) e int8 dinamica QUInt8 (quantize_dynamic) |
| Idiomas soportados | Italiano (segun la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (model-fp16.onnx, model-int8.onnx); tokenizer.json y config.json en JSON |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, concretamente una adaptacion de jhu-clsp/mmBERT-base, afinado para clasificacion de tokens con etiquetas de PII y NER. La tarea es token-classification, por lo que el modelo asigna una etiqueta a cada token de la secuencia de entrada para delimitar entidades como nombres, direcciones, identificadores fiscales u otros datos personales en documentos legales italianos.

El repositorio de Consentify no entrena el modelo: solo convierte la version fp32 oficial (onnx/model.onnx + onnx/model.onnx_data) a dos formatos. La conversion fp16 se realizo con onnxruntime.transformers.float16.convert_float_to_float16 (onnxruntime 1.32.0) e incluye los pesos externos en un unico fichero autonomo. La conversion int8 se hizo con onnxruntime.quantization.quantize_dynamic usando QUInt8, ya que la cuantizacion dinamica QInt8 rompe estos BERT int8 segun la model card. No hubo fine-tuning posterior. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de informacion personal identificable (PII) en textos en italiano.
- Reconocimiento de entidades nombradas (NER) orientado a documentos legales.
- Clasificacion a nivel de token (token-classification) con etiquetas por entidad.
- Soporte de inferencia via ONNX Runtime con dos precisiones (fp16 e int8).
- Orientado a flujos de anonimizacion y cumplimiento del RGPD.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es un modelo exclusivamente de clasificacion de tokens.

## Casos de uso

- Anonimizacion de contratos y documentos juridicos italianos: el modelo etiqueta tokens correspondientes a nombres, direcciones o identificadores para sustituirlos antes de almacenar o compartir el documento, cumpliendo requisitos del RGPD.
- Redaccion de expedientes legales: integrado en un pipeline previo a la revision humana, marca las entidades sensibles para que el revisor las oculte o las trate de forma restringida.
- Cumplimiento normativo en bufetes y asesorias: procesamiento por lotes de documentacion de clientes para detectar PII antes de enviarla a sistemas externos o de terceros.
- DLP (prevencion de fuga de datos) en correo y repositorios documentales: el modelo actua como filtro que detecta PII en el texto antes de que salga de la organizacion, usando la variante int8 para reducir huella de memoria.
- Enmascaramiento en pipelines de entrenamiento de modelos: se usa para eliminar datos personales de corpus legales italianos antes de reutilizarlos en tareas de analisis o modelado.
- Despliegue en aplicaciones de escritorio o moviles: las variantes ONNX fp16 e int8 permiten ejecutar la deteccion en local con ONNX Runtime sin GPU dedicada, lo que encaja con la app Consentify Fortress.
- Preprocesado en sistemas de gestion documental (DMS): el modelo etiqueta entidades en el momento de la ingesta para clasificar y proteger documentos sensibles de forma automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la conversion fp16 resulto fiel a la fp32 en pruebas internas y que la int8 pierde aproximadamente un 2 % de las entidades en textos italianos reales, sin cifras concretas de precision, recall o F1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de fichero, la variante fp16 (615,8 MB) y la int8 (308,6 MB) son compatibles con entornos de CPU y GPU de gama baja.
- GPU recomendadas: no se especifican. Al ser un modelo de ~0,3B en ONNX, cabe en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con mas de 1 GB de VRAM libre, y en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (libreria declarada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fortress-rizzo-pii (este) | No disponible (~0,3B segun nombre) | No disponible | Token classification PII/NER en italiano | MIT | ONNX en Hugging Face |
| rizzoaiacademy/rizzo-pii-0.3B | ~0,3B (segun nombre) | No disponible | Token classification PII/NER en italiano | MIT | Original fp32 en Hugging Face |
| jhu-clsp/mmBERT-base | No disponible | No disponible | Encoder multilingue base | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado al italiano; no se documenta soporte para otros idiomas.
- La cuantizacion int8 pierde aproximadamente un 2 % de entidades en textos italianos reales segun la model card; debe medirse en el caso de uso concreto antes de usarla en produccion.
- No se publican metricas de precision, recall ni F1, por lo que el rendimiento real es desconocido.
- Es un modelo de clasificacion de tokens, no un generador: no debe esperarse razonamiento, generacion ni tool calling.
- La model card advierte explicitamente de que no ofrece promesas de rendimiento y recomienda medir las conversiones sobre datos propios.
- El repositorio es una copia convertida por un tercero (Consentify); la responsabilidad sobre el modelo original recae en Rizzo AI Academy.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright y el texto de la licencia.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un clasificador, el riesgo principal es la clasificacion incorrecta de entidades (falsos positivos y negativos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Consentify/fortress-rizzo-pii
- Modelo original: https://huggingface.co/rizzoaiacademy/rizzo-pii-0.3B
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
