# Holocortex/Smith-Pincette-Sprint

## Resumen

Smith-Pincette-Sprint es un modelo compacto de extraccion de spans (span extraction) disenado especificamente para la deteccion de informacion personal identificable (PII) y datos sensibles en texto. Lo desarrolla Holocortex y se publica bajo licencia Apache-2.0 como parte de la familia Smith-Pincette, que agrupa modelos orientados a enmascarar datos antes de que lleguen a logs, LLMs o terceros. La version v0.55 es una preview release, por lo que su API y comportamiento pueden cambiar.

El modelo se construye sobre el encoder `jhu-clsp/mmBERT-small` (MIT) al que se anaden cabezas de extraccion de spans propias, sumando 150,5 millones de parametros. Detecta 43 clases organizadas en grupos: identificadores gubernamentales, banca y pagos, credenciales (experimental), identidad digital, datos de persona, contacto y ubicacion, organizacion y salud, y fechas y numeros. La entrada puede ser de cualquier longitud, procesada en ventanas de 512 tokens con solapamiento de 128.

Su relevancia practica esta en que se distribuye como un unico grafo ONNX que corre con onnxruntime en CPU o GPU CUDA de forma totalmente local, sin necesidad de PyTorch. Devuelve spans con offsets de caracteres no solapados, lo que facilita el enmascaramiento reversible y la integracion en pipelines de privacidad. Es, por tanto, una pieza de infraestructura para redaccion de PII mas que un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabezas de extraccion de spans |
| Parametros totales | 150,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Cualquier longitud; procesada en ventanas de 512 tokens con solapamiento de 128 |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles y aleman como mejor cubiertos; otros idiomas en menor grado |
| Licencia | Apache-2.0 (encoder base MIT) |
| Formato de pesos | ONNX (`model.onnx`), con `tokenizer.json`, `config.json` y `calibrated_thresholds.json` |

## Arquitectura y entrenamiento

El modelo combina un encoder multilingue pequeno (`jhu-clsp/mmBERT-small`) con cabezas de extraccion de spans, empaquetado como un unico grafo ONNX. La decodificacion puntua hasta 64 candidatos por ventana, ajusta sus limites y elimina solapamientos quedando el de mayor puntuacion. Cada clase usa por defecto un umbral de 0,5, configurable de forma plana (por ejemplo 0,4) o mediante `calibrated_thresholds.json`.

Los datos de entrenamiento son mayoritariamente sinteticos: plantillas generadas para tickets, formularios, correos, chats, logs, contratos y facturas, rellenadas con valores sinteticos, mas documentos y chats escritos por Qwen3.8-27B en varios idiomas. Se complementa con texto publico etiquetado automaticamente (Wikipedia, FineWeb / FineWeb-2 y FineWeb-Edu, CC-News, arXiv, PubMed, Project Gutenberg y Stack Exchange). Las etiquetas provienen de los propios generadores y de anotacion automatica con modelos Apache-2.0. No se usaron datos de test de benchmarks para entrenar a proposito.

## Capacidades

- Deteccion de PII en 43 clases: identificadores gubernamentales (SSN, pasaporte, carnet, NIF), banca (tarjeta, IBAN, CVV, cuenta), identidad digital (IP, MAC, cripto, usuario), datos personales, contacto y ubicacion, organizacion y salud, fechas y numeros.
- Extraccion de spans exactos con offsets de caracteres `(start, end, label, score)` no solapados, adecuada para enmascaramiento reversible.
- Filtrado por subconjunto de etiquetas con `model.detect(text, labels={...})`.
- Enmascaramiento directo con `model.mask(text)`, sustituyendo valores por marcadores como `[PERSON]` o `[EMAIL]`.
- Procesamiento de entradas de cualquier longitud mediante ventanas de 512 tokens con solapamiento de 128.
- Ejecucion local con onnxruntime en CPU o GPU CUDA, sin PyTorch.
- Soporte documentado de CLI de enmascaramiento, lotes JSONL, enmascaramiento reversible para prompts de LLM y un servidor MCP local para agentes.
- Capacidades multilingues, con mejor cobertura en ingles y aleman.

## Casos de uso

- Redaccion de PII en logs de aplicacion: el modelo detecta correos, telefonos, IBAN o direcciones en lineas de log antes de persistirlas o enviarlas a un sistema de observabilidad, reduciendo el riesgo de filtraciones en almacenamiento.
- Saneamiento de prompts antes de enviarlos a un LLM: se aplica `model.mask` sobre el texto del usuario para sustituir datos personales por marcadores, y el enmascaramiento reversible permite restaurar los valores en la respuesta final.
- Atencion al cliente automatizada: en tickets y chats multi-turno, el modelo extrae y enmascara nombres, correos y numeros de tarjeta antes de que el contenido pase a un modelo generativo o a un panel de agentes.
- Cumplimiento y auditoria de datos: procesamiento por lotes JSONL de formularios, contratos y facturas para localizar campos sensibles y alimentar inventarios de datos o revisiones de cumplimiento (RGPD).
- Preprocesado en pipelines de datos: integrado como etapa previa en ETL o en pipelines de CI/CD que validan que no se filtran secretos o PII en artefactos y ficheros de configuracion (clases de credenciales, con cautela por su caracter experimental).
- Enmascaramiento en agentes y herramientas: el servidor MCP local permite que un agente enmascare datos sensibles antes de invocar herramientas externas o de registrar trazas de sus pasos.
- Anonimizacion de corpus para investigacion: redaccion de conjuntos de texto (correos, abstracts, posts) antes de compartirlos o publicarlos, con la salvedad de revisar los falsos negativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es de 150,5 M de parametros en formato ONNX, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU CUDA moderna (RTX 3060 en adelante, RTX 4090, A100, H100) acelera la inferencia; una CPU es suficiente para volumenes moderados.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: onnxruntime (CPU o CUDA), con la libreria `smith-pincette`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Smith-Pincette-Sprint | 150,5 M | Ventanas de 512 tokens, entrada ilimitada | Deteccion de PII, 43 clases | Apache-2.0 | ONNX |
| Smith-Pincette-Sensitive | no disponible | no disponible | Deteccion de PII, mismas 43 clases | Apache-2.0 (segun familia) | no disponible |
| jhu-clsp/mmBERT-small (encoder base) | no disponible | no disponible | Encoder multilingue general | MIT | safetensors / transformers |

La comparativa con otros detectores de PII de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo estadistico: perdera algunos valores sensibles y marcara como sensibles algunos inocuos. No debe usarse como unica salvaguarda cuando una filtracion tenga consecuencias legales o de seguridad.
- Las clases de credenciales (`password`, `secret_key`, `jwt_token`, `private_key`, `hostname_or_endpoint`) son experimentales y fallan en muchos casos, especialmente en lineas de configuracion y logs; no debe usarse como escaner de secretos.
- Devuelve como maximo 64 spans por ventana de 512 tokens: en texto muy denso (listas largas de clientes) se pierden valores; conviene dividir en registros mas pequenos.
- Mejor cobertura en ingles y aleman; otros idiomas funcionan en menor grado.
- Es una preview release (v0.55): se esperan cambios en modelos y API, y no hay soporte ni garantia.
- Licencia Apache-2.0 para el modelo; el encoder base es MIT. No se documentan restricciones adicionales para uso comercial, pero conviene verificar la licencia del encoder y de los datos de texto publico citados (Wikipedia CC BY-SA 4.0).
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y negativos en la deteccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Sensitive
- Modelo en Hugging Face (este modelo): https://huggingface.co/Holocortex/Smith-Pincette-Sprint
- Repositorio y ejemplos: https://github.com/holocortex/Smith-Pincette-Models
- Issues: https://github.com/holocortex/Smith-Pincette-Models/issues
- Encoder base: https://huggingface.co/jhu-clsp/mmBERT-small
- onnxruntime: https://onnxruntime.ai
- Licencia CC BY-SA 4.0 (Wikipedia): https://creativecommons.org/licenses/by-sa/4.0/
- Modelo Qwen citado: https://huggingface.co/Qwen
