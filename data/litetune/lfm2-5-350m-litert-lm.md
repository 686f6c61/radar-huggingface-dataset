# litetune/lfm2.5-350m-litert-lm

## Resumen

LFM2.5-350M en formato LiteRT-LM es una conversión cuantizada del modelo base LiquidAI/LFM2.5-350M, un modelo de generación de texto de 350 millones de parámetros desarrollado por Liquid AI como parte de su familia LFM2.5 de modelos híbridos orientados al despliegue en dispositivo (on-device). El repositorio, publicado por litetune, incluye tres bundles `.litertlm` listos para ejecutarse con LiteRT-LM 0.21.0 en CPU y GPU, con ventana de contexto de 32.768 tokens.

El modelo resuelve el problema de llevar un modelo de instrucciones de tamaño pequeño a entornos locales y móviles, empaquetando pesos, plantilla de chat y configuración en un único fichero `.litertlm` consumible por aplicaciones Android, iOS, web o Flutter. Es relevante porque permite ejecutar inferencia de texto sin servidor en hardware de consumo con un bundle int8 de 432 MB.

La conversión se ha validado frente al modelo original en Transformers mediante una prueba de clasificación de emociones sobre 1.000 frases, sin diferencias estadísticamente claras entre las versiones fp32, fp16 e int8 y el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo híbrido de la familia LFM2.5 (detalle interno no disponible) |
| Parametros totales | 350M (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | fp32 (1,69 GB), fp16 (846 MB), int8 dinámico (432 MB) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), licencia "other" en el repo |
| Formato de pesos | `.litertlm` (LiteRT-LM) |
| Libreria / runtime | litert-lm 0.21.0 |
| Revision del modelo base | `9921cd4d` |
| Tamaño del repo | 3,0 GB |
| Herramienta de conversion | litetune 0.13.2 (`litetune convert litertlm`) |

## Arquitectura y entrenamiento

LFM2.5-350M es un modelo de texto de propósito general afinado para instrucciones, perteneciente a la familia LFM2.5 de Liquid AI, descrita como híbrida y diseñada para despliegue on-device. La model card no detalla la composición exacta de capas (atención estándar, atención lineal, SSM u otras), el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO; esos datos figuran como no disponibles.

El repositorio no entrena el modelo: lo convierte y cuantiza para LiteRT-LM. Las recetas aplicadas son `weight_only_wf16_afp32` para la versión fp16 y `dynamic_wi8_afp32` para la int8. Cada bundle incorpora la plantilla de chat y el runtime la aplica. La verificación (`litetune verify`) comprobó previamente que cada fichero responde (sin salidas vacías, repetidas ni tokens especiales) y que el runtime y el modelo original renderizan los mismos tokens de prompt.

## Capacidades

- Generación de texto en modo conversacional con plantilla de chat incluida en el bundle.
- Modelo ajustado para instrucciones: responde a peticiones directas tipo "escribe una frase sobre…".
- Clasificación de texto guiada por instrucción (validado en la tarea de emociones sobre `dair-ai/emotion`).
- Ejecución puramente local en CPU y GPU mediante LiteRT-LM.
- Soporte de cuantización int8 con pérdida marginal medida frente al original.
- No se documentan capacidades de visión, audio, tool calling, razonamiento agéntico ni modo thinking en la información disponible.

## Casos de uso

- Clasificación y etiquetado de texto en local: el modelo responde con una palabra de un conjunto cerrado (por ejemplo, seis emociones); adecuado para pipelines de moderación o análisis de sentimiento sin enviar datos fuera del dispositivo.
- Asistente de texto en aplicaciones móviles Android o iOS: los bundles `.litertlm` están pensados para integrarse en apps nativas, web o Flutter, con la plantilla de chat resuelta por el runtime.
- Generación de textos cortos offline: con 32.768 tokens de contexto y 432 MB en int8, cabe en dispositivos con memoria restringida para resúmenes, respuestas breves o completado de plantillas.
- Prototipado de inferencia local en portátiles: ejecutable con `litert-lm run --from-huggingface-repo` en una sola línea, útil para pruebas rápidas en CPU o GPU (validado en Apple M5 Pro).
- Aplicaciones de privacidad estricta: al no requerir red ni servidor, encaja en escenarios con datos regulados donde no se permite salida a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas reproducibles por bundle, útil como referencia para medir el impacto de fp32/fp16/int8 antes de desplegar.

## Benchmarks y rendimiento

La única evaluación publicada en la información disponible es una prueba propia de litetune sobre 1.000 frases de `dair-ai/emotion`, con instrucción de responder exactamente una de seis emociones (sadness, joy, love, anger, fear, surprise):

| Modelo | Precision CPU | Cambio CPU | Precision GPU | Cambio GPU |
|---|---|---|---|---|
| Original (Transformers, fp32) | 9,0 % | — | 9,0 % | — |
| `fp32/` | 9,0 % | sin diferencia clara | 9,0 % | sin diferencia clara |
| `fp16/` | 9,0 % | sin diferencia clara | 9,0 % | sin diferencia clara |
| `int8/` | 8,6 % | −0,4 pp, sin diferencia clara | 9,5 % | +0,5 pp, sin diferencia clara |

Intervalos de confianza al 95 % para "original − fichero" (Tango): fp32 +0,0000 [−0,0038, +0,0038]; fp16 +0,0000 [−0,0038, +0,0038]; int8 +0,0040 [−0,0020, +0,0113] en CPU y −0,0050 [−0,0121, +0,0003] en GPU. Ninguno excluye el cero, por lo que las diferencias no son claras. La precisión absoluta del 9 % indica que esta prueba mide fidelidad de la conversión, no capacidad del modelo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaños de fichero: fp32 1.688.703.056 bytes (≈1,57 GiB), fp16 845.747.272 bytes (≈806 MiB), int8 431.689.648 bytes (≈412 MiB).
- VRAM/RAM estimada para inferencia: del orden del tamaño del bundle más overhead del runtime; para int8 cabe holgadamente en menos de 1 GB de memoria total del dispositivo.
- GPU recomendadas: no se listan GPU de escritorio; el autor validó CPU y GPU sobre Apple M5 Pro.
- Cabe en hardware de consumo: sí, en int8 (432 MB) y fp16 (846 MB) incluso en dispositivos móviles; fp32 (1,69 GB) requiere algo más de memoria.
- Opciones de despliegue: LiteRT-LM 0.21.0 con backend CPU o GPU; integración en apps Android, iOS, web y Flutter; ejecución directa con `litert-lm run --from-huggingface-repo`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|
| litetune/lfm2.5-350m-litert-lm (este) | 350M | 32.768 tokens | `.litertlm` (fp32/fp16/int8) | LFM Open License v1.0 | Prueba de fidelidad propia (9,0 % vs 9,0 % original) |
| LiquidAI/LFM2.5-350M (modelo base) | 350M | 32.768 tokens | Transformers (safetensors, presumible) | LFM Open License v1.0 | no disponible |
| Otras familias de modelos de ~350M | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable en la información disponible es el modelo base; no se documentan alternativas de la misma categoría empaquetadas en LiteRT-LM.

## Limitaciones y advertencias

- Es un modelo de 350M parámetros: su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada; el 9 % de acierto exacto en la tarea de emociones sugiere poca adherencia a restricciones de respuesta cerrada.
- Riesgo de alucinación previsible en un modelo de este tamaño; conviene limitar su uso a tareas acotadas y verificables.
- No se documenta la lista de idiomas soportados; el uso multilingüe no está garantizado.
- Licencia LFM Open License v1.0: deben revisarse las condiciones comerciales antes de usarlo en producción; los ficheros son una modificación cuantizada del modelo original.
- La validación de precisión se hizo solo en una tarea de clasificación; no certifica fidelidad en generación abierta ni en instrucciones largas.
- Compatibilidad probada únicamente con LiteRT-LM 0.21.0 en Apple M5 Pro (CPU y GPU); no hay datos de rendimiento en otras plataformas.
- Los bundles no sirven fuera del runtime LiteRT-LM; no son directamente importables en vLLM, llama.cpp, Ollama ni TGI.
- Fecha de creación del repo: 2026-12-29; 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litetune/lfm2.5-350m-litert-lm
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Ficha en litetune.dev: https://litetune.dev/models/lfm2-5-350m
- Sitio de litetune: https://litetune.dev
- Repositorio de litetune: https://github.com/DenisovAV/litetune
- Guía de uso en aplicaciones: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Documentación de verificación: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Dataset de validación: `dair-ai/emotion`
- Licencia: `LICENSE` incluida en el repositorio
