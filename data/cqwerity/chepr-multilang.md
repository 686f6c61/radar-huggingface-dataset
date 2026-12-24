# cqwerity/chepr-multilang

## Resumen

Chepr Multilang es una distribución en ONNX int8 del modelo de reconocimiento automático del habla GigaAM Multilingual v2, desarrollado originalmente por ai-sage (Giga). No es un modelo entrenado ni afinado por cqwerity: se trata de una copia sin modificaciones del export ONNX cuantizado de istupakov, publicada para que la aplicación de dictado Chepr disponga de una descarga estable.

El modelo resuelve transcripción de voz multilingüe en 23 idiomas mediante una arquitectura RNNT (transductor recurrente neuronal) empaquetada como encoder, decoder E2E (con mayúsculas y puntuación) y joint, todo en precisión int8. Es relevante ahora porque el repo pesa 0,8 GB y puede ejecutarse en local en equipos de consumo mediante el runtime de ONNX, lo que facilita el despliegue de dictado sin depender de servicios en la nube.

La ficha se redacta a partir únicamente de los metadatos y la model card disponibles; los detalles de entrenamiento, benchmarks y requisitos exactos de hardware no están publicados en esta distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transductor recurrente neuronal); encoder + decoder E2E + joint en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (única incluida en este repo) |
| Idiomas soportados | 23: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (se listan 22 en los tags; la card declara 23 códigos) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder, decoder E2E, joint y vocabulario en texto) |

## Arquitectura y entrenamiento

El modelo base es GigaAM-Multilingual-v2 de ai-sage, un sistema de reconocimiento del habla con arquitectura RNNT. Este repositorio contiene la exportación a ONNX y la cuantización a int8 realizada por istupakov (commit `27fc782e04d4781fc888876720889eba536a13a8`), limitada al encoder int8 y a la cabeza E2E que añade capitalización y puntuación; la versión FP32 y la cabeza sin procesar residen en el repositorio del exportador.

No se proporcionan en la model card datos sobre el número de tokens de entrenamiento, la composición del dataset, si existió RLHF o DPO, ni innovaciones técnicas adicionales. Cualquier afirmación sobre esos detalles requeriría consultar la documentación del modelo original.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 23 idiomas listados: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt y los restantes del encabezado de la card.
- Decodificación RNNT con cabeza E2E que devuelve texto capitalizado y puntuado directamente, sin postprocesado adicional.
- Ejecución en local mediante runtime ONNX, sin dependencia de servicios externos.
- Formato compacto en int8 (repo de 0,8 GB) adecuado para dispositivos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá del reconocimiento ni modo de razonamiento extendido.

## Casos de uso

- Dictado en aplicaciones de escritorio: integrar los tres grafos ONNX (encoder, decoder E2E, joint) con onnxruntime para transcribir voz en tiempo real con puntuación y mayúsculas ya incluidas.
- Aplicaciones de notas de voz multilingües: el modelo cubre ruso, inglés y lenguas túrquicas, caucásicas y europeas, útil en entornos con usuarios de habla diversa.
- Subtitulado y transcripción offline: la cuantización int8 permite procesar grabaciones en máquinas sin GPU dedicada.
- Asistentes por voz en movilidad: el tamaño reducido del repo (0,8 GB) facilita el empaquetado en aplicaciones de escritorio o móviles con runtime ONNX.
- Análisis de llamadas y reuniones en entornos con restricciones de privacidad: al ejecutarse en local no es necesario enviar audio a terceros.
- Procesamiento por lotes de archivos de audio: usar el encoder y el decoder E2E en pipelines de transcripción masiva sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en int8: no disponible; el repo completo ocupa 0,8 GB, lo que sugiere que cabe por debajo de esa cifra en memoria, pero no hay mediciones publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsible en cualquier GPU con soporte de ONNX Runtime; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma / cobertura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chepr Multilang (esta ficha) | RNNT int8 (ONNX) | 23 idiomas (ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt...) | ONNX | MIT | HF: cqwerity/chepr-multilang |
| GigaAM Multilingual v2 (base) | GigaAM | Mismos idiomas | original | MIT (según la card) | HF: ai-sage/GigaAM-Multilingual-v2 |
| Export ONNX de istupakov | RNNT (ONNX, FP32 e int8) | Mismos idiomas | ONNX | MIT (según la card) | HF: istupakov/gigaam-multilingual-v2-onnx |

Los tres comparten el mismo modelo base; la diferencia es el formato y la cuantización. No se dispone de datos para comparar con otros modelos ASR multilingües.

## Limitaciones y advertencias

- Este repositorio es una copia sin modificar de GigaAM Multilingual v2: no aporta mejoras sobre el modelo original.
- Solo incluye encoder int8 y cabeza E2E; la versión FP32 y la cabeza sin E2E no están presentes.
- No hay datos publicados de calidad (WER), sesgos o cobertura por idioma en esta distribution.
- La card lista 23 códigos de idioma en la cabecera pero los tags enumeran 22; conviene verificar la cobertura real.
- Licencia MIT según la card (Copyright (c) 2026 Giga); se debe conservar LICENSE.txt en redistribuciones.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cqwerity/chepr-multilang
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Export ONNX de referencia: https://huggingface.co/istupakov/gigaam-multilingual-v2-onnx
