# 17slever17/translate-plamo-3-sub-0.8b

## Resumen

Translate PLaMo 3 Sub 0.8B es un ajuste fino (finetune) del modelo PLaMo 3 Translate 0.8B de Preferred AI (pfnet), especializado en la traduccion de subtitulos, retransmisiones en directo y habla conversacional. Lo publica el usuario 17slever17 en Hugging Face y hereda la arquitectura y el tokenizador del modelo base, con 890.344.960 parametros totales segun los pesos en safetensors (aproximadamente 0,8B, de ahi el nombre).

El modelo resuelve un problema concreto: la traduccion automatica generica suele producir subtitulos rigidos y poco naturales cuando el texto de origen es coloquial, fragmentado o dependiente del contexto de turnos anteriores. Este finetune combina datos de subtitulos conversacionales con datos generales de traduccion para mejorar la naturalidad del estilo conversacional, aceptando opcionalmente segmentos previos (fuente y traduccion), genero del hablante e informacion de estilo en el campo de contexto.

Es relevante para desarrolladores que necesitan un motor de traduccion ligero, desplegable en CPU o GPU de consumo, con cobertura de 53 idiomas y un formato de prompt nativo propio (PFML3) que permite encadenar contexto conversacional. La mejora de calidad global es modesta segun el autor, pero el cambio cualitativo mas notable es la adaptacion al registro conversacional y a la fraseologia natural de subtitulos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3), segun modelo base; detalles internos no disponibles |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (573 MB); pesos originales en bfloat16 para Transformers |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (other) |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un finetune del PLaMo 3 Translate 0.8B, un transformer decoder-only de aproximadamente 0,8B parametros. No se detalla en la informacion disponible la composicion exacta de la arquitectura interna (numero de capas, dimension oculta, mecanismos de atencion) ni la longitud de contexto del modelo base. El tokenizador y la plantilla de prompt son los nativos de PLaMo (formato PFML3), con etiquetas especiales como `<|plamo:bos|>`, `<|plamo:tag|>`, `<|plamo:msg|>`, `<|plamo:key|>` y `<|plamo:val|>`.

El entrenamiento de ajuste fino combina datos de subtitulos conversacionales con datos generales de traduccion. El foco del ajuste se puso en ingles, ruso, espanol, aleman y japones, con datos multilingues adicionales. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de formato: el modelo acepta contexto conversacional (turnos previos fuente/traduccion alternados como mensajes user/assistant) y metadatos de genero y estilo del hablante, lo que permite condicionar el registro de la traduccion.

## Capacidades

- Traduccion automatica multilingue entre 53 idiomas, con herencia directa de la cobertura del modelo base.
- Traduccion de subtitulos y habla conversacional con fraseologia natural, objetivo principal del finetune.
- Traduccion contextual: acepta segmentos previos fuente y traducidos como historial de conversacion para mantener coherencia entre turnos.
- Condicionamiento por genero del hablante y estilo (por ejemplo, `gender: female`, `style: friendly`) en el campo de contexto.
- Generacion de texto autoregresiva estandar (pipeline `text-generation`), con decodificacion greedy recomendada en los ejemplos.
- Soporte de plantilla de chat nativa PLaMo (PFML3) mediante `apply_chat_template` con parametros `source_lang`, `target_lang` y `context`.
- Despliegue en llama.cpp/llama-server mediante GGUF, ademas de Transformers con `trust_remote_code`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado de video bajo demanda: el modelo traduce segmentos de subtitulo manteniendo coherencia con los turnos anteriores gracias al historial user/assistant, lo que reduce inconsistencias de terminologia y de tratamiento entre lineas consecutivas.
- Subtitulado en directo de retransmisiones: con cuantizacion Q4_K_M (573 MB) y decodificacion greedy, se puede desplegar en llama-server con `-ngl 99` para baja latencia por segmento en hardware modesto.
- Localizacion de series y peliculas: el condicionamiento por genero y estilo del hablante permite ajustar el registro (formal, amistoso) por personaje, util para doblaje y subtitulos con coherencia de voz.
- Traduccion de conversaciones de chat o soporte: el formato de contexto conversacional encaja con hilos de mensajes multi-turno donde el significado depende del mensaje previo.
- Procesamiento por lotes de corpus multilingues: la cobertura de 53 idiomas y el formato GGUF permiten ejecutar traduccion masiva en CPU o GPU de consumo sin infraestructura dedicada.
- Prototipado e integracion en pipelines de Transformers: la API `apply_chat_template` con `source_lang`/`target_lang` facilita integrar el modelo en servicios Python existentes con `trust_remote_code`.
- Traduccion de contenido generado por usuarios en comunidades internacionales: el modelo maneja registro coloquial y fragmentos informales, escenario donde la traduccion generica suele fallar.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 573 ejemplos de subtitulos reservados, decodificacion greedy en GGUF Q4_K_M. Los valores de Gemma 4 E2B proceden del benchmark de subtitulos previo del mismo autor.

| Modelo | chrF++ ↑ | BERTScore ↑ | COMET-DA ↑ | COMETKiwi ↑ | MetricX-24 Ref ↓ | MetricX-24 QE ↓ |
|---|---:|---:|---:|---:|---:|---:|
| PLaMo 3 Translate 0.8B Q4_K_M | 43,8223 | 0,835905 | 0,784057 | 0,744521 | 3,7963 | 3,0578 |
| Translate PLaMo 3 Sub 0.8B Q4_K_M | 43,9376 | 0,839780 | 0,790166 | 0,743799 | 3,5782 | 2,9569 |
| Gemma 4 E2B Q4_K_XL | 45,0172 | 0,836204 | 0,782135 | 0,732084 | 3,8652 | 3,3755 |

MetricX-24 Ref por idioma destino (menor es mejor):

| Modelo | Ruso ↓ | Ingles ↓ | Japones ↓ | Espanol ↓ | Aleman ↓ |
|---|---:|---:|---:|---:|---:|
| PLaMo 3 Translate 0.8B Q4_K_M | 4,858 | 3,884 | 2,012 | 4,157 | 2,386 |
| Translate PLaMo 3 Sub 0.8B Q4_K_M | 4,509 | 3,887 | 2,006 | 3,758 | 2,168 |

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 1,8 GB para pesos mas overhead de activaciones y cache KV; el tamano del repo es de 1,8 GB.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 0,6-1 GB, apto para CPU o GPU de gama baja.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bfloat16 (RTX 3060, RTX 4060, T4); para Q4_K_M basta una GPU integrada o CPU moderna. A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales con al menos 4 GB de VRAM en bfloat16 y en cualquier equipo con Q4_K_M.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, llama.cpp/llama-server con el GGUF (`llama-server -hf 17slever17/translate-plamo-3-sub-0.8b-GGUF:Q4_K_M -ngl 99 --port 8080`); no se documentan en la informacion disponible despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion greedy con `max_new_tokens=128` sugiere generaciones cortas por segmento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MetricX-24 Ref ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Translate PLaMo 3 Sub 0.8B | 890.344.960 | no disponible | 3,5782 | plamo-community-license | Hugging Face (Transformers y GGUF) |
| PLaMo 3 Translate 0.8B | no disponible | no disponible | 3,7963 | plamo-community-license | Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | 3,8652 | no disponible en la informacion | Hugging Face (Q4_K_XL) |

En chrF++ y BERTScore, Gemma 4 E2B obtiene valores ligeramente superiores (45,0172 frente a 43,9376), mientras que en las metricas neuronales COMET-DA y MetricX-24 el finetune de PLaMo obtiene mejores resultados. No se dispone de datos de contexto ni de parametros de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de calidad global frente al modelo base es modesta segun el propio autor; el beneficio principal es la adaptacion al estilo conversacional y de subtitulos.
- Riesgo de alucinacion y de traducciones inventadas en segmentos ambiguos o muy cortos, inherente a los modelos generativos de este tamano.
- No se documentan sesgos especificos, pero al ser un finetune de un modelo multilingue de 0,8B es esperable un sesgo hacia los idiomas con mas datos de entrenamiento (ingles, ruso, espanol, aleman, japones).
- La cobertura de 53 idiomas es heredada, pero la calidad por idioma puede variar notablemente y no se publican metricas por par de idiomas mas alla de los cinco idiomas del benchmark.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo personalizado del repositorio; conviene revisar el codigo antes de usarlo en produccion.
- Licencia plamo-community-license (other): es necesario revisar los terminos del enlace oficial antes de uso comercial o redistribucion; no es una licencia permisiva estandar tipo Apache o MIT.
- El formato de prompt PFML3 es propio de PLaMo; usar otra plantilla degrada la calidad.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su uso para tareas fuera de traduccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b
- Version GGUF: https://huggingface.co/17slever17/translate-plamo-3-sub-0.8b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Benchmark previo de subtitulos (Gemma 4 E2B): https://huggingface.co/17slever17/translate-gemma-4-sub-e2b#benchmark-results
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
