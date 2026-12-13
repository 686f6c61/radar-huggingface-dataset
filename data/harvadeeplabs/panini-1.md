# harvadeeplabs/Panini-1

## Resumen
Panini-1 es un modelo de traducción automática neuronal multilingüe de 1.791.080.448 parámetros (aproximadamente 1,8B) desarrollado por Asimov Super Intelligence (India). Resuelve el problema de la traducción de alta calidad entre el inglés y 14 lenguas indias, un ámbito tradicionalmente dominado por modelos mucho más grandes como NLLB-200. Su relevancia radica en que, con solo 1,8B de parámetros y una cuantización Q4_K_M de 1,35 GB, consigue resultados competitivos e incluso superiores en dominios específicos (IN22-Gen) frente a NLLB-200 Distilled 600M e IndicTrans2 1B.

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y apunta a una arquitectura propia denominada Laplace-1 (decoder-only causal), aunque los pesos se empaquetan bajo la clave de arquitectura `hunyuan-dense` por problemas de carga en `llama-server`. Dispone de una ventana de contexto de 8192 tokens y soporta 15 idiomas (inglés más 14 lenguas indias), incluyendo escrituras como devanagari, bengalí, tamil, árabe (urdu y sindhi, RTL) y gurmukhi.

La ficha describe sus especificaciones, arquitectura, capacidades de traducción e instrucciones, benchmarks publicados (chrF++ en FLORES+, IN22-Gen e IN22-Conv) y requisitos de despliegue. Es un modelo pensado para traducción y para seguir instrucciones estructuradas, no como un LLM de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laplace-1 (decoder-only causal personalizada); pesos GGUF empaquetados bajo la clave `hunyuan-dense` |
| Parametros totales | 1.791.080.448 (~1,79B, 354 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (max_tokens de generación: 4096) |
| Tipos de cuantizacion | Q4_K_M (4-bit K-quant medium, 1,35 GB); otros no disponibles |
| Idiomas soportados | 15: en, hi, bn, ta, te, mr, gu, ur, pa, kn, ml, or, as, sd, sa |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Otros datos: hidden size 2048, intermediate size 6144, 32 capas, 16 cabezas de consulta y 4 cabezas KV (GQA). Tamaño del repositorio: 2,7 GB.

## Arquitectura y entrenamiento
Panini-1 emplea una arquitectura causal decoder-only propia llamada Laplace-1, con 32 capas, dimensión oculta de 2048, tamaño intermedio de 6144 y atención con GQA (16 cabezas Q y 4 KV). Por incompatibilidad de carga de `llama-server` con la arquitectura nativa, los pesos se publican bajo la clave `hunyuan-dense` en GGUF; los pesos nativos de Laplace-1 se anuncian para los próximos meses.

El entrenamiento se describe como un proceso experimental de "Self-Development System" (SDS): un sistema interno basado en un harness ajustado sobre DeepSeek que orquesta un sistema ajustado sobre Gemma para construir el modelo desde cero en hardware de consumo (una NVIDIA RTX 3050 de 6 GB de VRAM, AMD Ryzen 5 5500 y 16 GB de RAM), con un tiempo de construcción de unas 5 horas. Se menciona un bucle de retroalimentación negativa con registro personalizado que captura desviaciones y actualiza la documentación de construcción. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF/DPO.

## Capacidades
- Traducción automática bidireccional entre inglés y 14 lenguas indias (en ↔ hi, bn, ta, te, mr, gu, ur, pa, kn, ml, or, as, sd, sa).
- Seguimiento de instrucciones de traducción en 7 modos, con una tasa de acierto global del 84,6% (11/13) según la suite publicada.
- Salida estructurada en JSON, XML, HTML y YAML (100% de acierto en los 4 casos de datos estructurados).
- Control de terminología (2/2) y fidelidad numérica/negación por defecto (2/2).
- Control de estilo (1/1) y de contexto (1/1) en las pruebas de instrucciones.
- Soporte de conversación multi-turno (etiqueta `conversational`).
- Capacidades multilingües con manejo de escrituras LTR y RTL (urdu, sindhi).
- No se documentan capacidades de visión, audio, tool calling ni razonamiento agéntico multi-paso.

## Casos de uso
- Traducción de documentación técnica del inglés a lenguas indias: el modelo traduce con contexto de hasta 8192 tokens, lo que permite procesar secciones completas y mantener coherencia terminológica, con control de terminología verificado en las pruebas.
- Localización de interfaces y contenido web: la salida estructurada en JSON, XML, HTML y YAML permite traducir cadenas dentro de ficheros de recursos manteniendo el formato, algo validado al 100% en la suite de 7 modos.
- Atención al cliente multilingüe en India: con soporte conversacional y 15 idiomas, puede gestionar respuestas en hindi, tamil, bengalí, etc., en despliegues ligeros (1,35 GB en Q4_K_M).
- Traducción de conversaciones informales: destaca en IN22-Conv, con +5,03 chrF++ frente a NLLB-200 600M en inglés→tamil, lo que lo hace adecuado para chats y mensajería.
- Despliegue en entornos con recursos limitados: su huella de 1,35 GB y su arranque en frío de 12,16 s (2,24× más rápido que NLLB-200 600M) permiten ejecutarlo en portátiles y servidores modestos vía llama.cpp.
- Traducción de contenido periodístico o administrativo: su mejor resultado en IN22-Gen (47,64 chrF++) lo sitúa como opción para dominios generales de origen indio.
- Traducción con control de estilo y formato: útil para adaptar registros (formal/informal) y preservar estructuras en pipelines de publicación automatizada.

## Benchmarks y rendimiento
Evaluación PES v1.0 sobre 900 segmentos emparejados por modelo (50 segmentos/dirección × 6 pares bidireccionales: eng_Latn ↔ hin_Deva, kan_Knda, tam_Taml) en FLORES+ (devtest), IN22-Gen (test) e IN22-Conv (test).

| Dataset (300 segs/modelo) | Panini-1 Q4_K_M (Greedy) | Panini-1 Q4_K_M (SysPrompt) | NLLB-200 600M (FP32) | IndicTrans2 1B (BF16) |
|---|---:|---:|---:|---:|
| FLORES+ (devtest) | 54,34 | 54,02 | 55,41 | 51,58 |
| IN22-Gen (test) | 47,64 | 47,64 | 46,91 | 43,52 |
| IN22-Conv (test) | 42,75 | 42,72 | 43,05 | 40,17 |

Otros datos publicados: en IN22-Conv inglés→tamil, 39,33 chrF++ frente a 34,30 de NLLB-200 600M (+5,03; p_holm = 0,034). Arranque en frío de 12,16 s frente a 27,28 s de NLLB-200 600M, con un delta de RAM del proceso Python de 0,10 GB frente a 1,72 GB. Tasa de seguimiento de instrucciones del 84,6% (11/13).

## Requisitos de hardware
- VRAM estimada: ~1,35 GB para el fichero Q4_K_M; en la práctica, unos 2 GB de VRAM/RAM para el proceso de inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM; el modelo fue construido en una RTX 3050 de 6 GB, por lo que cabe en GPUs de consumo como RTX 3050, RTX 4060, RTX 4090, así como en A100/H100 sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más.
- Opciones de despliegue: llama.cpp / `llama-server` (formato GGUF, con la clave `hunyuan-dense`), y herramientas compatibles con GGUF como Ollama; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: arranque en frío de 12,16 s; no se publican cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Panini-1 | 1,79B | 8192 | Apache-2.0 | GGUF | 47,64 chrF++ en IN22-Gen; arranque 12,16 s |
| NLLB-200 Distilled | 600M | no disponible | CC-BY-NC 4.0 (no comercial) | varios | 46,91 chrF++ en IN22-Gen; 55,41 en FLORES+ |
| IndicTrans2 | 1B | no disponible | MIT (según versión) | varios | 43,52 chrF++ en IN22-Gen; 51,58 en FLORES+ |

Panini-1 ofrece un equilibrio entre tamaño, licencia permisiva (Apache-2.0, uso comercial) y rendimiento en dominios de origen indio, aunque queda por detrás de NLLB-200 600M en FLORES+ y en IN22-Conv.

## Limitaciones y advertencias
- Modelo especializado en traducción; no es un LLM de propósito general y carece de capacidades documentadas de razonamiento, código, matemáticas, visión o tool calling.
- Riesgo de alucinación y de deriva terminológica en textos largos o muy técnicos; conviene validar la salida en producción.
- Ventana de contexto de 8192 tokens; textos más largos requieren segmentación.
- Los pesos GGUF usan la clave `hunyuan-dense` por incompatibilidad con la arquitectura nativa Laplace-1 en `llama-server`; pueden aparecer problemas de carga o comportamiento no nativo hasta la publicación de los pesos Laplace-1.
- Los benchmarks se limitan a 6 pares bidireccionales (hindi, kannada, tamil) y a tres datasets; el rendimiento en el resto de idiomas no está cuantificado en la información disponible.
- El origen experimental (SDS, construcción en 5 horas en hardware de consumo) aconseja una evaluación propia antes de usos críticos.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribución.
- Idiomas RTL (urdu, sindhi) pueden presentar problemas de formato en pipelines que no gestionen bidireccionalidad.
- No se documentan sesgos específicos; cabe esperar sesgos de los corpus de entrenamiento, no detallados.

## Enlaces
- Hugging Face: https://huggingface.co/harvadeeplabs/Panini-1
- Repositorio GitHub: https://github.com/harvatechs/Panini-1
- DOI: https://doi.org/10.57967/hf/12302
