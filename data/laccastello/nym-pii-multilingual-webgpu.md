# LAccastello/nym-pii-multilingual-webgpu

## Resumen

`nym-pii-multilingual-webgpu` es una conversion a FP16 en formato ONNX del modelo `Wismut/nym-pii-multilingual`, un clasificador de tokens (token classification) multilingue para deteccion de informacion personal identificable (PII) y reconocimiento de entidades nombradas (NER). Lo publica el usuario LAccastello y esta pensado para ejecutarse integramente en el navegador sobre GPU mediante Transformers.js y WebGPU, sin enviar datos a servidores externos.

El modelo original es un fine-tune de `jhu-clsp/mmBERT-base` (arquitectura ModernBERT multilingue) y se distribuye en fp32 (1,2 GB) y en int8 para CPU. Como int8 no funciona bien sobre WebGPU, este repositorio aporta la conversion a FP16 (616 MB) manteniendo pesos y etiquetas sin cambios: solo se modifica el formato numerico. Es relevante porque permite anonimizacion de documentos sensibles en el cliente, con la latencia y la privacidad que exige un flujo de trabajo legal o sanitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (este repo, ONNX); FP32 e INT8 en el repo original |
| Idiomas soportados | multilingue, espanol |
| Licencia | MIT |
| Formato de pesos | ONNX (fp16), con tokenizer de 256k entradas |
| Tamano del repo | 0,6 GB |
| Pipeline | token-classification |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (familia mmBERT-base de JHU CLSP) especializado en etiquetado de tokens para PII/NER. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF/DPO; la model card indica que parte de las etiquetas de los datos de entrenamiento fueron generadas automaticamente.

La innovacion tecnica de este repositorio concreto es la conversion a FP16 mediante `onnxruntime.transformers.float16.convert_float_to_float16` con `keep_io_types=True`, de modo que las entradas y los logits permanecen en fp32 y el codigo cliente no cambia. Se descarto una variante q4f16 por ser mas lenta en WebGPU y menos precisa. El tokenizer incluido es el original (vocabulario de 256k entradas); el del directorio `int8/` del repo base esta podado (198.804 entradas) y no es compatible con estos pesos.

## Capacidades

- Deteccion de PII y reconocimiento de entidades nombradas a nivel de token (token classification).
- Soporte multilingue con enfasis en espanol.
- Ejecucion en navegador sobre WebGPU con `shader-f16` (Chrome, Edge o Safari recientes).
- Compatibilidad con Transformers.js mediante `AutoTokenizer` y `AutoModelForTokenClassification`.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de etiquetado.

## Casos de uso

- Anonimizacion de documentos legales en el navegador: el modelo etiqueta nombres, identificadores y datos sensibles en contratos o sentencias antes de que el usuario los comparta, sin salida de datos a un servidor. Es el escenario para el que se creo (pipeline nesiadocs).
- Cumplimiento de privacidad en formularios web: redaccion automatica de campos con PII en el cliente antes de enviar la peticion, aprovechando la ejecucion local en WebGPU.
- Preprocesado de historiales clinicos o administrativos: deteccion de identificadores de pacientes o ciudadanos para aplicar redaccion previa a un pipeline de analitica.
- Revision de logs y tickets de soporte: etiquetado de correos, telefonos y direcciones en texto libre para su enmascarado antes de almacenarlos.
- Redaccion de datasets para investigacion: limpieza de corpus multilingues antes de publicarlos o compartirlos con terceros.
- Filtrado previo a modelos generativos: eliminar PII de prompts antes de enviarlos a un LLM en la nube, actuando como capa de defensa en profundidad.

## Benchmarks y rendimiento

La model card incluye una prueba de calidad sobre dos corpus legales ficticios en espanol (134 elementos sensibles, 39 que deben permanecer visibles). Es una muestra pequena y el autor la presenta como comprobacion de cordura, no como benchmark.

| Version | Tamano | Fugas (pipeline completo) | Sobrerredaccion | Fugas, solo reglas + modelo (/134) |
|---|---|---|---|---|
| fp32 original | 1230 MB | 0 | 0 | 9 |
| int8 original (CPU) | 376 MB | 0 | 0 | 9 |
| fp16 (este repo) | 616 MB | 0 | 0 | 9 |

El 96 % de las detecciones en fp16 coinciden con fp32; el resto son tokens fronterizos donde el redondeo cambia la etiqueta. Velocidad medida en un MacBook con Apple M4 (navegador), documento de 6.685 palabras: int8 en CPU (WASM) 31,7 s frente a fp16 en WebGPU ≈ 9,4 s (3,4x mas rapido).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 616 MB en FP16, por lo que el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU y `shader-f16` (Chrome, Edge o Safari recientes); en el ejemplo del autor, Apple M4.
- Cabe en GPU de consumo: si, al tratarse de un encoder de ~600 MB en FP16.
- Opciones de despliegue: Transformers.js con `device: 'webgpu'` y `dtype: 'fp16'`; alternativa int8 sobre CPU (WASM) del repo original si no hay WebGPU.
- Latencia y throughput: ≈ 9,4 s para un documento de 6.685 palabras en Apple M4 con WebGPU (fp16); 31,7 s con int8 en CPU (WASM).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nym-pii-multilingual-webgpu (este) | no disponible | no disponible | MIT | ONNX fp16, WebGPU |
| nym-pii-multilingual (original) | no disponible | no disponible | MIT | ONNX fp32 (1,2 GB) e int8 (376 MB) |
| mmBERT-base (base) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de deteccion de PII.

## Limitaciones y advertencias

- La deteccion automatica no es una garantia: el autor recomienda usarla como una capa mas con revision humana.
- Parte de las etiquetas de entrenamiento fueron generadas automaticamente, lo que puede introducir sesgos o errores sistematicos.
- El modelo no declara cumplimiento con ninguna normativa (RGPD, HIPAA, etc.).
- Requiere un navegador con WebGPU y `shader-f16`; sin ello hay que recurrir al modelo int8 en CPU.
- El tokenizer debe tomarse de este repositorio (vocabulario de 256k); el del directorio `int8/` del repo base no es compatible.
- La evaluacion de calidad se basa en dos corpus legales ficticios pequenos, no en un benchmark estandar.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LAccastello/nym-pii-multilingual-webgpu
- Modelo base: https://huggingface.co/Wismut/nym-pii-multilingual
- Modelo base de arquitectura: https://huggingface.co/jhu-clsp/mmBERT-base
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
