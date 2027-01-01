# litetune/qwen3-0.6b-onnx-genai

## Resumen
Repositorio de conversión y cuantización de `Qwen/Qwen3-0.6B` para ONNX Runtime GenAI 0.20.0, publicado por el proyecto litetune. Incluye dos variantes listas para ejecución en CPU: `cpu-fp32/` (2,42 GB) y `cpu-int8/` (878 MB), pensadas para despliegue on-device sin GPU.

El modelo base, Qwen3-0.6B, es un transformer de 0,6 mil millones de parámetros con ventana de contexto de 32 768 tokens y un modo dual: razonamiento explícito o respuesta directa, controlable mediante `/no_think` en el prompt. La conversión mantiene la licencia Apache 2.0 y añade formatos ONNX listos para `onnxruntime-genai`, lo que reduce la fricción para integrar el modelo en aplicaciones móviles, web o de escritorio.

Es relevante porque大約 878 MB en int8 cabe cómodamente en dispositivos de consumo y navegadores, con una pérdida medida nula frente al original en la prueba de clasificación de emociones reportada (32,1 % frente a 32,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada del modelo base `Qwen/Qwen3-0.6B` |
| Parametros totales | 0,6B (0.6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnxruntime-genai`, `model.onnx.data`) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6B parámetros con ventana de contexto de 32 768 tokens y modo dual de razonamiento (thinking / non-thinking). Este repositorio no publica detalles adicionales de entrenamiento; se limita a documentar el proceso de conversión.

La conversión se realizó con `litetune convert onnx` (versión 0.13.3) sobre la revisión `c1899de2` de `Qwen/Qwen3-0.6B` y se verificó con `litetune verify` sobre ONNX Runtime GenAI 0.20.0. La verificación comprueba que las respuestas no sean vacías, repetitivas ni tokens especiales, y que el runtime y el modelo original rendericen los mismos tokens de prompt. El modelo base no detalla en esta ficha número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades
- Generación de texto y razonamiento en dos modos: con bloque de razonamiento (etiquetas think) o directo mediante `/no_think`.
- Contexto largo de 32 768 tokens.
- Clasificación y seguimiento de instrucciones simples (evidencia en la prueba de emociones).
- Ejecución on-device en CPU con `onnxruntime-genai`.
- Soporte multilingüe: no documentado en esta ficha.
- Tool calling / function calling: no documentado.
- Capacidades de visión o audio: no disponibles (modelo solo texto).

## Casos de uso
- Clasificación de texto en el dispositivo: usar `cpu-int8/` para etiquetar comentarios o reseñas en seis clases (alegría, tristeza, amor, ira, miedo, sorpresa) directamente en el terminal, con 878 MB de huella.
- Asistente embebido en aplicaciones móviles o de escritorio: integrar las carpetas ONNX en iOS, Android, Flutter o web siguiendo la guía de litetune, aprovechando el modo `/no_think` para respuestas rápidas.
- Generación de texto offline: resúmenes o respuestas a preguntas en entornos sin conectividad, con 32 768 tokens de contexto.
- Prototipado de pipelines con `onnxruntime-genai`: validar integración de modelos Qwen3 en CPU antes de escalar a variantes mayores.
- Fine-tuning e iteración local: partir del `cpu-fp32/` para experimentos con `litetune` y publicar después la variante int8 verificada.
- Extracción de información estructurada en flujos de bajo coste: tareas de etiquetado y extracción simple en servidores sin GPU.

## Benchmarks y rendimiento
Prueba de calidad reportada por el autor sobre 1 000 frases de `dair-ai/emotion` con instrucción de responder con una de seis palabras de emoción, todas con `/no_think`:

| Modelo | Accuracy | Cambio vs. original |
|---|---|---|
| Original (`Qwen/Qwen3-0.6B`, fp32 en Transformers) | 32,0 % | — |
| `cpu-fp32/` | 32,0 % | sin diferencia clara (todas las respuestas idénticas) |
| `cpu-int8/` | 32,1 % | sin diferencia clara (+0,1 puntos) |

Intervalos de confianza al 95 % (original − archivo): `cpu-fp32/` +0,0000 [−0,0038, +0,0038]; `cpu-int8/` −0,0010 [−0,0076, +0,0052]. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia solo CPU según la model card; no se documenta soporte GPU/CUDA.
- Huella en disco: 2,42 GB (`cpu-fp32/`) y 878 MB (`cpu-int8/`).
- Probado en un Apple M5 Pro con ONNX Runtime GenAI 0.20.0.
- Cabe en GPUs de consumo y en dispositivos de gama media gracias a la variante int8.
- Despliegue con `onnxruntime-genai == 0.20.0` (Python) y librerías nativas para Android, iOS, web y Flutter documentadas por litetune.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| `litetune/qwen3-0.6b-onnx-genai` | 0,6B | 32 768 | Apache 2.0 | ONNX Runtime GenAI (CPU) |
| `Qwen/Qwen3-0.6B` (original) | 0,6B | 32 768 | Apache 2.0 | safetensors (Transformers) |
| Otros derivados ONNX de Qwen3-0.6B | 0,6B | 32 768 | depende del conversor | ONNX |

Los dos primeros comparten arquitectura y licencia; la diferencia es el formato (ONNX int8/fp32 para CPU frente a safetensors para Transformers). No se dispone de datos comparativos con terceros.

## Limitaciones y advertencias
- Tamaño 0,6B: precisión limitada en razonamiento complejo, matemáticas y código.
- Riesgo de alucinación habitual en modelos de este tamaño; validar en producción.
- La prueba de calidad es de clasificación de emociones (32 % de precisión sobre 6 clases), no evalua otras capacidades.
- Idiomas soportados no documentados; asumir cobertura principal del modelo base Qwen3.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base exige mantener avisos de copyright.
- `max_length` en `onnxruntime-genai` cuenta prompt y respuesta juntos; cuidar el presupuesto con contexto de 32 768.
- El modo thinking consume más tokens; usar `/no_think` cuando la latencia importe.

## Enlaces
- Repositorio: https://huggingface.co/litetune/qwen3-0.6b-onnx-genai
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio litetune: https://litetune.dev/models/qwen3-0-6b
- Documentación de apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Guía de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Repositorio litetune: https://github.com/DenisovAV/litetune
- Dataset de la prueba: `dair-ai/emotion`
