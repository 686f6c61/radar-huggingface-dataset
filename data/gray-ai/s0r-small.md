# gray-ai/s0r-small

## Resumen

S0R-small es un detector de secretos y datos personales (PII) en formato ONNX, desarrollado por gray-ai como componente del proyecto Gray Local, una herramienta de inspeccion local de peticiones. El modelo resuelve el problema de identificar credenciales, contrasenas y datos personales no estructurados dentro de texto antes de que las peticiones abandonen la maquina del usuario, lo que permite aplicar politicas de privacidad en el propio dispositivo.

Tecnicamente es un modelo de clasificacion de tokens (token-classification) derivado por cuantizacion del modelo LiquidAI/LFM2.5-Encoder-350M-PII-Detector, de la familia LFM2 de Liquid AI. El repositorio ocupa aproximadamente 0,2 GB y distribuye pesos ONNX pensados para inferencia en CPU mediante onnxruntime-node, junto con el tokenizer, la configuracion de etiquetas y los metadatos de severidad.

Su relevancia actual es acotada pero concreta: cubre un nicho de seguridad y privacidad (deteccion de secretos y PII on-device) con un modelo pequeno que puede ejecutarse sin GPU. La licencia es LFM Open License v1.0, con atribucion obligatoria al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (derivado de LFM2.5-Encoder-350M-PII-Detector) |
| Parametros totales | 350M en el modelo base; no disponible el recuento exacto tras la cuantizacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ONNX cuantizados (el tag indica base_model:quantized); no se detalla el esquema exacto |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia LFM2, heredado del detector de PII LiquidAI/LFM2.5-Encoder-350M-PII-Detector, que cuenta con unos 350 millones de parametros. Sobre esa base, gray-ai ha aplicado un proceso de cuantizacion y exportacion a ONNX para permitir inferencia en CPU con onnxruntime-node, orientada a ejecucion local en el dispositivo.

La tarea es clasificacion de tokens con etiquetas de secretos y PII, organizadas por niveles de severidad segun los metadatos de labels.json. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino con RLHF o DPO en la informacion proporcionada. El repositorio incluye tokenizer.json, config.json y labels.json como artefactos de soporte.

## Capacidades

- Deteccion de secretos no estructurados: credenciales, contrasenas, claves de API y tokens embebidos en texto libre.
- Deteccion de datos personales (PII) mediante clasificacion a nivel de token.
- Clasificacion por niveles de severidad, a partir de la metadata de etiquetas del repositorio.
- Inferencia local en CPU mediante onnxruntime-node, sin necesidad de GPU.
- Integracion con el flujo de Gray Local para inspeccionar peticiones antes de que salgan de localhost.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Inspeccion de peticiones salientes en herramientas de desarrollo: el modelo se ejecuta sobre el texto de cada request para bloquear o marcar credenciales antes de que se envien a un servicio externo, aprovechando su ejecucion local en CPU.
- Prevencion de fugas de claves en asistentes de codigo: se puede insertar como etapa previa al envio de prompts que contengan fragmentos de configuracion, ficheros .env o logs con secretos.
- Cumplimiento de privacidad en pipelines de datos: deteccion de PII en textos antes de almacenarlos o compartirlos, con etiquetado por severidad para priorizar la revision.
- Redaccion automatica en registros y telemetria: marcado de campos con datos personales para su anonimizacion antes de la escritura en sistemas de logging.
- Filtro en pasarelas de API internas: capa de deteccion de secretos en el trafico entre microservicios, ejecutable en el propio host sin infraestructura GPU.
- Auditoria de repositorios y documentacion: analisis de ficheros de texto para localizar credenciales hardcodeadas antes de publicar o compartir el contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU mediante onnxruntime-node.
- GPU recomendadas: no disponibles; no se documenta soporte GPU.
- Compatibilidad con GPU de consumo: no relevante para el formato distribuido (ONNX para CPU).
- Opciones de despliegue: onnxruntime-node dentro de Gray Local; el repositorio se descarga y verifica por SHA-256 con el comando `gray s0r download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Huella en disco: aproximadamente 0,2 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gray-ai/s0r-small | 350M (base) | No disponible | Deteccion de secretos y PII (token-classification) | LFM Open License v1.0 | Hugging Face, ONNX |
| LiquidAI/LFM2.5-Encoder-350M-PII-Detector | 350M | No disponible | Deteccion de PII (token-classification) | No disponible en esta ficha | Hugging Face |
| Modelos NER genericos tipo BERT-base | ~110M | 512 tokens tipicos | NER general | Variable (Apache 2.0 en muchos casos) | Hugging Face |

La comparacion con modelos NER genericos es aproximada: s0r-small esta especializado en secretos y PII con niveles de severidad, mientras que un NER generico no cubre credenciales de forma nativa. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Es un modelo derivado y cuantizado; la cuantizacion puede degradar la precision de deteccion respecto al modelo base.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No se especifica la longitud de contexto, lo que limita la planificacion para entradas largas.
- Riesgo de falsos positivos y falsos negativos inherente a la clasificacion de tokens; requiere validacion en el dominio de uso.
- La licencia LFM Open License v1.0 impone condiciones y atribucion (NOTICE incluido); debe revisarse antes de uso comercial o redistribucion.
- El modelo esta pensado como componente de Gray Local; su uso fuera de ese ecosistema requiere integrar manualmente onnxruntime y el tokenizer.
- No hay benchmarks publicados que permitan estimar su precision real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gray-ai/s0r-small
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-PII-Detector
- Repositorio de Gray Local: https://github.com/megaeth-labs/gray
