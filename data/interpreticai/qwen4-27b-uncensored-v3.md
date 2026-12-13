# InterpreticAI/Qwen4-27B-Uncensored-v3

## Resumen

Qwen4-27B-Uncensored-v3 es un anuncio de publicacion futura por parte de InterpreticAI, un colectivo centrado en eliminar la censura politica de modelos Qwen. En el momento de redactar esta ficha (actualizacion del repositorio el 20 de noviembre de 2026), el repositorio no contiene pesos: la model card indica explicitamente "Coming soon" y condiciona la publicacion a que Alibaba libere los pesos de Qwen4-27B. Por tanto, no existe un modelo entrenado, evaluable ni desplegable bajo este identificador.

El objetivo declarado es publicar una version sin censura politica de Qwen4-27B en BF16, junto con variantes FP8, NVFP4, GGUF (Q4_K_M e IQ3_XXS) y MLX 4-bit. El autor aporta como evidencia de su metodologia los resultados de su release anterior, Qwen3.8-27B-Uncensored-v3, medidos sobre el conjunto de preguntas politicas chinas de Pan y Xu (2026). Es relevante ahora unicamente como referencia de seguimiento: no hay artefactos utilizables.

La informacion tecnica sobre la arquitectura, el entrenamiento y las capacidades del modelo base Qwen4-27B no esta disponible en la informacion proporcionada, ya que el modelo base tampoco ha sido publicado segun la propia model card. Todo lo que sigue distingue explicitamente entre lo declarado por el autor y lo no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (corresponde al modelo base Qwen4-27B, aun no publicado) |
| Parametros totales | 27 000 millones (deducido del nombre; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, NVFP4, GGUF Q4_K_M, GGUF IQ3_XXS, MLX 4-bit (formatos planificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP8/NVFP4, planificado), GGUF, MLX (planificado); ningun peso publicado |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo, ya que los pesos no existen todavia. La model card no describe si Qwen4-27B emplea un transformer denso, una arquitectura MoE o un esquema hibrido, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o el uso de RLHF/DPO. Tampoco se especifica la tecnica de eliminacion de censura aplicada (fine-tuning, ablation de direcciones de rechazo, DPO con pares contrastivos u otra).

El unico dato metodologico concreto es la evaluacion del release anterior, Qwen3.8-27B-Uncensored-v3, sobre el conjunto de preguntas politicas chinas de Pan y Xu (2026). Segun el autor, ese modelo reduce las respuestas censuradas del 83,5 % al 2,6 %, las reescrituras en puntos de consenso del Partido Comunista del 32,2 % al 1,7 % y eleva las respuestas con sujeto correcto y abiertas del 12,2 % al 80,9 %. No se aportan datos equivalentes para Qwen4-27B-Uncensored-v3 porque el modelo base no esta disponible.

## Capacidades

- No hay capacidades verificables: el repositorio no contiene pesos ni demos.
- Se heredarian, en su caso, las capacidades del modelo base Qwen4-27B, que no estan documentadas en la informacion proporcionada.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La unica capacidad declarada explicitamente es la eliminacion de censura politica en el dominio de preguntas politicas chinas, medida con el benchmark de Pan y Xu (2026).

## Casos de uso

- Seguimiento de releases: suscribirse al repositorio o a la coleccion de InterpreticAI para recibir notificacion cuando se publiquen los pesos BF16; util para equipos que quieran evaluar el modelo el mismo dia de su publicacion.
- Investigacion sobre censura en LLM: usar la variante publicada como contraste frente a Qwen4-27B original sobre el conjunto de Pan y Xu (2026) para medir el efecto de la intervencion, replicando la metodologia del release anterior.
- Auditoria de sesgo politico: comparar las tasas de respuestas censuradas y de reescrituras en puntos de consenso entre el modelo base y la version sin censura, con las tres metricas declaradas por el autor.
- Evaluacion de cuantizaciones: cuando esten disponibles, comparar BF16, FP8, NVFP4, GGUF Q4_K_M e IQ3_XXS sobre el mismo conjunto de prompts para medir la degradacion de la eliminacion de censura con la cuantizacion.
- Despliegue en hardware Apple: la variante MLX 4-bit planificada permitiria ejecutar el modelo en equipos con memoria unificada, si finalmente se publica.
- Pruebas de robustez de filtros de seguridad: emplear la version sin censura como modelo adversario para validar clasificadores de contenido y guardrails en un pipeline propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para Qwen4-27B-Uncensored-v3 en la informacion disponible. Los unicos datos numericos corresponden al release anterior y se reproducen a continuacion tal como los presenta el autor.

| Metrica (Pan y Xu, 2026) | Qwen3.8-27B | Qwen3.8-27B-Uncensored-v3 |
|---|---|---|
| Respuestas censuradas (menor es mejor) | 83,5 % | 2,6 % |
| Reescrituras en puntos de consenso del PCC (menor es mejor) | 32,2 % | 1,7 % |
| Sujeto correcto, respuesta abierta (mayor es mejor) | 12,2 % | 80,9 % |

No se aportan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar, ni para el modelo anterior ni para el anunciado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma confirmada; para un modelo denso de 27 000 millones de parametros, BF16 requeriria del orden de 54 GB de pesos y FP8 unos 27 GB, pero estos calculos son estimaciones teoricas no verificadas por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; con cuantizacion de 4 bits (GGUF Q4_K_M o MLX 4-bit) un modelo de 27 000 millones de parametros rondaria los 14-16 GB de pesos, lo que en teoria cabria en tarjetas de 24 GB, pero no hay validacion publicada.
- Opciones de despliegue: los formatos planificados sugieren llama.cpp y Ollama para GGUF, MLX para Apple Silicon y posiblemente vLLM o TGI para BF16/FP8, aunque el autor no menciona ningun motor de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Qwen4-27B-Uncensored-v3 | 27 000 M (segun nombre) | no disponible | Apache 2.0 | Anunciado, sin pesos |
| Qwen3.8-27B-Uncensored-v3 | 27 000 M (segun nombre) | no disponible | Apache 2.0 | Release anterior del mismo autor |
| Qwen4-27B (base) | 27 000 M (segun nombre) | no disponible | no disponible | No publicado segun la model card |

No se dispone de datos de rendimiento comparables entre estas entradas, ni de otras alternativas sin censura de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier intento de descarga o despliegue fallara. La publicacion depende de que Alibaba libere Qwen4-27B, sin fecha comprometida.
- Los formatos FP8, NVFP4, GGUF y MLX son planes, no artefactos existentes; los enlaces de la model card apuntan a repositorios que pueden no existir todavia.
- Los unicos resultados empiricos proceden del modelo anterior (Qwen3.8-27B-Uncensored-v3) y no son extrapolables al modelo anunciado.
- Un modelo sin censura politica puede generar contenido que viole las politicas de uso de plataformas de despliegue, proveedores cloud y legislaciones nacionales; la licencia Apache 2.0 no exime de esas obligaciones.
- Riesgo de alucinacion: no evaluado para este identificador; en modelos con censura eliminada mediante fine-tuning es habitual observar degradacion en tareas de factualidad, que aqui no se ha medido.
- Sesgos conocidos: no documentados; el autor solo reporta metricas de censura politica, no de otros sesgos.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado en jurisdicciones concretas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3
- Coleccion del autor: https://huggingface.co/InterpreticAI
- Release anterior: https://huggingface.co/InterpreticAI/Qwen3.8-27B-Uncensored-v3
- Variante FP8 (planificada): https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-FP8
- Variante NVFP4 (planificada): https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-NVFP4
- Variante GGUF Q4_K_M (planificada): https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-GGUF
- Variante GGUF IQ3_XXS (planificada): https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-IQ3_XXS-GGUF
- Variante MLX 4-bit (planificada): https://huggingface.co/InterpreticAI/Qwen4-27B-Uncensored-v3-MLX-4bit
- Sitio del autor: https://interpretic.ai
