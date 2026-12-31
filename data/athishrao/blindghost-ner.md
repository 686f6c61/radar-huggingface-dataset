# athishrao/blindghost-ner

## Resumen
blindghost-ner es un modelo de clasificación de tokens (token classification) desarrollado por athishrao, derivado mediante fine-tuning de distilbert-base-cased. Su propósito es detectar secretos, nombres de personas y direcciones postales dentro de texto, pensado como componente de la herramienta Blindghost disponible en GitHub. El modelo está orientado a la redacción y anonimización local de información sensible (PII) y credenciales.

La relevancia del modelo radica en su enfoque de ejecución local y ligera: se distribuye en dos paquetes, uno para Apple Silicon vía CoreML (`blindghost-ner-blink-v1.tar.gz`) y otro para CPU vía ONNX INT8 (`blindghost-ner-onnx-v1.tar.gz`), lo que permite su uso en entornos sin GPU. Con un tamaño de repositorio de 0,2 GB y una licencia Apache 2.0, es adecuado para integraciones en pipelines de saneamiento de datos y auditoría de texto.

El autor advierte explícitamente que la detección es "best effort" y que el modelo puede omitir entidades, lo que lo posiciona más como una capa complementaria en flujos de privacidad que como un sistema determinista de seguridad.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder), fine-tune de distilbert-base-cased |
| Parámetros totales | no disponible (base distilbert-base-cased tiene ~66M, dato no confirmado en la ficha) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX); CoreML para Apple Silicon |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No se listan archivos de safetensors ni GGUF; se distribuyen paquetes comprimidos `blindghost-ner-blink-v1.tar.gz` (CoreML) y `blindghost-ner-onnx-v1.tar.gz` (ONNX INT8) |

## Arquitectura y entrenamiento
El modelo se basa en `distilbert-base-cased`, un transformer encoder con tokenización sensible a mayúsculas (cased), ajustado para la tarea de clasificación de tokens (NER). Al ser una variante destilada de BERT, hereda un diseño bidireccional estándar sin mecanismos MoE ni attention lineal.

El entrenamiento se realizó sobre datos sintéticos y el dataset `nvidia/Nemotron-PII` (licencia CC BY 4.0). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset sintético, ni si se emplearon técnicas como RLHF o DPO (no aplicables habitualmente a NER supervisado). La innovación práctica destacable es la doble distribución de artefactos: CoreML para Apple Silicon y ONNX INT8 para CPU, lo que facilita inferencia local sin GPU.

## Capacidades
- Detección de secretos (credenciales, claves y tokens) en texto.
- Detección de nombres de personas (PII).
- Detección de direcciones postales.
- Clasificación de tokens (NER) sobre secuencias de texto.
- Ejecución local en Apple Silicon mediante CoreML y en CPU Linux/Apple Silicon mediante ONNX INT8.
- No se indica soporte de tool calling, function calling, agentes, razónamiento multi-paso, visión ni audio.
- Capacidades multilingües: no disponibles (el backbone es cased, orientado a inglés en su entrenamiento estándar, aunque la ficha no lo confirma).

## Casos de uso
- Saneamiento de registros de texto antes de almacenarlos: el modelo etiqueta secretos y PII para su posterior redacción o tokenización, reduciendo el riesgo de fuga en logs.
- Auditoría de repositorios y documentación: integrado en scripts sobre ficheros de configuración o informes para localizar credenciales expuestas accidentalmente.
- Preprocesado en pipelines de anonimización para datasets de investigación, marcando nombres y direcciones antes de compartir datos.
- Integración en la herramienta Blindghost: uso nativo según el README del proyecto para la detección local de entidades sensibles.
- Procesado en equipos Apple Silicon sin GPU: el paquete CoreML permite ejecutar NER en portátiles Mac con latencia baja para documentos de tamaño moderado.
- Despliegue en servidores Linux CPU: el paquete ONNX INT8 permite correr el modelo en contenedores sin acelerador, apto para lotes de documentos.
- Filtrado previo en formularios o correos: marcado de nombres y direcciones para activar políticas de privacidad antes de enviar contenido a servicios externos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 0,2 GB; la inferencia con ONNX INT8 y CoreML está optimizada para CPU y Apple Silicon.
- No se requieren GPU dedicadas para los artefactos distribuidos; el modelo está pensado para ejecución en CPU.
- Compatibilidad: CoreML en Apple Silicon; ONNX INT8 en Apple Silicon y Linux, no en Intel Macs (según el README).
- Requiere una build de Blindghost posterior a v0.1.0 para el paquete ONNX.
- Opciones de despliegue: runtime CoreML y runtime ONNX (según paquetes del repositorio); no se indican soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| blindghost-ner | DistilBERT NER | no disponible | Apache 2.0 | Paquetes CoreML y ONNX INT8 | Orientado a secretos, nombres y direcciones |
| distilbert-base-cased (base) | DistilBERT genérico | no disponible | Apache 2.0 | Hugging Face | Backbone sin fine-tune NER |
| Modelos NER tipo spaCy/Transformers | NER | no disponible | variable | varios | Comparativa no disponible en la ficha |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias
- El autor indica que la detección es "best effort" y "will miss things": no garantiza cobertura completa de secretos ni PII.
- Riesgo de alucinación en etiquetado: al ser un clasificador de tokens, puede producir falsos positivos y falsos negativos; no hay métricas publicadas.
- Idiomas soportados no disponibles; el backbone es cased y su entrenamiento estándar se orienta a inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset `nvidia/Nemotron-PII` tiene licencia CC BY 4.0, que exige atribución.
- Requisito de versión: el paquete ONNX necesita una build de Blindghost posterior a v0.1.0.
- Compatibilidad limitada: el paquete ONNX no funciona en Intel Macs según el README.
- No se especifica longitud de contexto; textos largos pueden requerir troceado.
- No debe usarse como única barrera de seguridad para redacción de secretos en producción sin validación adicional.

## Enlaces
- Hugging Face: https://huggingface.co/athishrao/blindghost-ner
- Repositorio Blindghost: https://github.com/athishrao/blindghost
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Modelo base: https://huggingface.co/distilbert/distilbert-base-cased
