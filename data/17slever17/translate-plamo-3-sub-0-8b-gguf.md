# 17slever17/translate-plamo-3-sub-0.8b-GGUF

## Resumen

Translate PLaMo 3 Sub 0.8B es un ajuste fino del modelo PLaMo 3 Translate 0.8B de Preferred Networks (PFN), especializado en traducción de subtítulos, retransmisiones en directo y habla conversacional. Lo publica el usuario 17slever17 en Hugging Face y se distribuye principalmente en formato GGUF cuantizado Q4_K_M (573 MB), pensado para ejecutarse con llama.cpp en hardware modesto. Con 890.344.960 parámetros reales, es un modelo compacto que prioriza velocidad y despliegue local sobre capacidad bruta.

El problema que aborda es la traducción de diálogo natural con contexto: el modelo acepta segmentos fuente y traducidos previos como historial alternado, además de metadatos de género del hablante y estilo (por ejemplo, "gender: female" y "style: friendly"). Esta combinación permite mantener coherencia de registro y concordancia de género gramatical entre turnos, algo relevante en subtitulado y transcripción de directos. Hereda la cobertura de 53 idiomas de PLaMo 3 Translate, si bien el ajuste fino se centró en inglés, ruso, español, alemán y japonés.

Es relevante ahora porque demuestra que un modelo de menos de mil millones de parámetros, cuantizado a 4 bits, puede alcanzar métricas de calidad de traducción cercanas a alternativas mayores (Gemma 4 E2B) con una velocidad muy superior: 867,7 tokens/s en una RTX 5070 Ti y 58,5 tokens/s en CPU Ryzen 5 5600. Para pipelines de subtitulado en tiempo real o traducción embebida, esa relación calidad/latencia es el argumento principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de PLaMo 3 Translate 0.8B; detalles internos no disponibles) |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (573 MB); pesos originales en bfloat16 para Transformers |
| Idiomas soportados | 53 idiomas, entre ellos ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (other) |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de PLaMo 3 Translate 0.8B de Preferred Networks, un transformer decoder-only de 0,8B parámetros del que no se detallan en la información disponible ni la composición del dataset original ni el número de tokens de entrenamiento. El ajuste fino de esta variante "Sub" combina datos de subtítulos conversacionales con datos de traducción general. Según la model card, la mejora global de calidad es modesta, pero el cambio cualitativo más visible es la mejor adaptación al estilo conversacional y a la formulación natural de subtítulos.

La innovación práctica está en el formato de prompt nativo de PLaMo (PFML3), que estructura la petición con etiquetas de dataset, contexto, entrada y salida, incluyendo códigos de idioma por segmento. El historial de subtítulos previos se pasa como mensajes alternados usuario/asistente, y el campo de contexto admite género y estilo del hablante. No se especifica si hubo RLHF, DPO u otras fases de alineación, ni detalles sobre decodificación especulativa o atención lineal.

## Capacidades

- Traducción de texto entre 53 idiomas, con foco reforzado en inglés, ruso, español, alemán y japonés.
- Traducción de subtítulos con contexto conversacional: acepta segmentos fuente y traducidos previos como historial.
- Control de género gramatical y estilo del hablante mediante el campo de contexto ("gender", "style").
- Traducción de habla conversacional y diálogo natural, con formulación adaptada a subtítulos.
- Formato de prompt nativo PFML3 con etiquetas estructuradas y códigos de idioma por segmento.
- Compatibilidad con llama.cpp y servidor HTTP compatible con endpoints, además de Transformers con `trust_remote_code`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado automático de vídeo bajo demanda: el modelo traduce cada segmento pasando los anteriores como historial, lo que mantiene coherencia de nombres, tratamiento y género entre líneas de un mismo diálogo.
- Traducción en directo de retransmisiones: con 867,7 tokens/s en una RTX 5070 Ti y 58,5 tokens/s en CPU, puede procesar segmentos de habla casi en tiempo real en un servidor modesto.
- Localización de series y películas: el control de estilo ("friendly", "formal") permite adaptar el registro por personaje sin reentrenar.
- Traducción de transcripciones de reuniones y podcasts: el historial alternado conserva el hilo de conversaciones multi-turno y la concordancia de género de los interlocutores.
- Despliegue embebido o en el borde: el GGUF Q4_K_M de 573 MB cabe en equipos sin GPU dedicada y se sirve con `llama-server`, útil para aplicaciones de escritorio o dispositivos con recursos limitados.
- Preprocesado multilingüe en pipelines de datos: traducir grandes volúmenes de texto a 53 idiomas con alta velocidad por token y bajo coste de hardware.
- Prototipado de productos de traducción: la API de chat con `apply_chat_template` y los parámetros de idioma fuente/destino facilitan integrar el modelo en servicios backend sin infraestructura pesada.

## Benchmarks y rendimiento

Evaluación sobre 573 ejemplos reservados de traducción de subtítulos con decodificación greedy:

| Modelo | chrF++ ↑ | BERTScore ↑ | COMET-DA ↑ | COMETKiwi ↑ | MetricX-24 Ref ↓ | MetricX-24 QE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| Translate PLaMo 3 Sub 0.8B | 43,9376 | 0,839780 | 0,790166 | 0,743799 | 3,5782 | 2,9569 |
| PLaMo 3 Translate 0.8B | 43,8223 | 0,835905 | 0,784057 | 0,744521 | 3,7963 | 3,0578 |
| Gemma 4 E2B | 45,0172 | 0,836204 | 0,782135 | 0,732084 | 3,8652 | 3,3755 |

MetricX-24 Ref por idioma destino (menor es mejor):

| Modelo | Ruso ↓ | Inglés ↓ | Japonés ↓ | Español ↓ | Alemán ↓ |
|---|---:|---:|---:|---:|---:|
| Translate PLaMo 3 Sub 0.8B | 4,509 | 3,887 | 2,006 | 3,758 | 2,168 |
| PLaMo 3 Translate 0.8B | 4,858 | 3,884 | 2,012 | 4,157 | 2,386 |
| Gemma 4 E2B | 4,108 | 3,270 | 3,522 | 3,646 | 2,948 |

Velocidad de generación (petición única, sin batching):

| Modelo | RTX 5070 Ti (tokens/s) ↑ | Ryzen 5 5600 (tokens/s) ↑ |
|---|---:|---:|
| Translate PLaMo 3 Sub 0.8B | 867,7 | 58,5 |
| Gemma 4 E2B | ~244,6 | ~17,2 |

## Requisitos de hardware

- VRAM estimada: en torno a 1 GB para el GGUF Q4_K_M (573 MB de pesos más overhead de contexto); aproximadamente 1,8 GB en bfloat16 para los pesos de Transformers.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; los benchmarks se publicaron en una RTX 5070 Ti. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño, pero escalan bien con batching.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Despliegue: llama.cpp y `llama-server` (comando documentado con `-hf ... -ngl 99`), Ollama si se importa el GGUF, y Transformers con `trust_remote_code` y `dtype=torch.bfloat16`.
- Latencia y throughput: 867,7 tokens/s en RTX 5070 Ti y 58,5 tokens/s en CPU Ryzen 5 5600, según datos del autor; no hay cifras publicadas para vLLM ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (MetricX-24 Ref ↓) | Velocidad RTX 5070 Ti | Licencia |
|---|---|---|---:|---:|---|
| Translate PLaMo 3 Sub 0.8B | 0,89B | no disponible | 3,5782 | 867,7 tok/s | plamo-community-license |
| PLaMo 3 Translate 0.8B | 0,8B (aprox.) | no disponible | 3,7963 | no disponible | plamo-community-license |
| Gemma 4 E2B | no disponible | no disponible | 3,8652 | ~244,6 tok/s | licencia Gemma (no verificada aquí) |

Frente a su modelo base, la variante Sub mejora en BERTScore, COMET-DA y MetricX-24 (tanto con referencia como sin ella), con un ligero retroceso en chrF++ y COMETKiwi. Frente a Gemma 4 E2B, pierde en chrF++ y en MetricX-24 para ruso, inglés y español, pero gana en japonés y alemán, y es aproximadamente 3,5 veces más rápida en GPU y 3,4 veces en CPU.

## Limitaciones y advertencias

- La mejora de calidad global respecto al modelo base es modesta según el propio autor; el beneficio principal es estilístico (subtítulos y conversación).
- El ajuste fino se centró en inglés, ruso, español, alemán y japonés; el rendimiento en el resto de los 53 idiomas puede ser inferior y no está documentado por idioma.
- Riesgo de alucinación y de deriva en traducciones largas: no se publican evaluaciones de fidelidad fuera del dominio de subtítulos.
- El control de género y estilo depende de que el campo de contexto se rellene correctamente; metadatos erróneos pueden producir concordancias incorrectas.
- La licencia plamo-community-license impone condiciones específicas para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- No se documentan sesgos conocidos, longitud de contexto ni comportamiento con entradas fuera de dominio; conviene validar con datos propios.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar código del repositorio; auditar antes en entornos sensibles.

## Enlaces

- Modelo GGUF: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b-GGUF
- Modelo Transformers: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b
- Modelo base original: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Licencia plamo-community-license: https://plamo.preferredai.jp/info/plamo-community-license-en
