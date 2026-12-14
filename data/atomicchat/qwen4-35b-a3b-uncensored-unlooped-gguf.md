# AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Unlooped-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat. Se trata de una variante "uncensored" (sin los filtros de rechazo del modelo original) y "unlooped", una revision que, segun el autor, reduce la verbosidad y los bucles de generacion respecto a la version anterior Uncensored 1.8. El modelo base es un transformer con arquitectura mixture-of-experts (MoE) de 35B parametros totales y aproximadamente 3B parametros activos por token, lo que lo hace relativamente asequible en inferencia pese a su tamano.

La relevancia de esta ficha radica en que combina tres factores poco habituales: una ventana de contexto amplia (heredada de la familia Qwen4), un pipeline image-text-to-text (capacidades multimodales) y un proceso de cuantizacion con imatrix orientado a ejecucion local en llama.cpp. El autor publica ademas un LoRA opcional ("Boost", 4 MB) que, segun sus mediciones, mejora la precision y reduce el tiempo por peticion.

El repositorio ocupa 267,3 GB e incluye ocho variantes de cuantizacion. La licencia declarada es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks independientes; los datos de rendimiento provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal image-text-to-text |
| Parametros totales | 35B (metadatos del Hub: 56.376.690.560) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, ocho variantes (incluye AD-IQ4_XS); imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF opcional (4 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante publicada por AtomicChat introduce dos modificaciones respecto al modelo original: un proceso de "uncensoring" que elimina los comportamientos de rechazo, y la revision "unlooped", orientada a reducir la verbosidad y los bucles de generacion. La cuantizacion se realizo con imatrix (importance matrix) para preservar la calidad en precisiones bajas. El LoRA "Boost" se aplica sobre los pesos cuantizados y, segun el autor, corrige respuestas y acorta las salidas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas (evaluado en MMLU-Pro y BIG-Bench Hard por el autor).
- Matematicas (evaluado en MATH-500).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Ejecucion local en llama.cpp y en la aplicacion Atomic Chat.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite servir el modelo mediante una API local.
- Modo "uncensored": no aplica rechazos por contenido, lo que amplia el rango de respuestas pero elimina las salvaguardas del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia conversacional local sin filtros: el modelo puede mantener dialogos multi-turno en un equipo de sobremesa con GPU consumer, gracias a sus ~3B parametros activos y a las cuantizaciones de 4 bits (AD-IQ4_XS ocupa 35,43 GB en disco).
- Generacion de texto creativo y roleplay: la variante uncensored evita los rechazos que el modelo base aplicaria a contenido sensible, y la revision unlooped reduce los bucles y la verbosidad excesiva en salidas largas.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y resumir informacion de capturas, formularios o figuras combinadas con texto.
- Evaluacion de modelos y experimentacion en investigacion: útil para estudiar el efecto del uncensoring y del LoRA Boost sobre la precision y la longitud de salida, con conjuntos de prueba como MMLU-Pro y MATH-500.
- Despliegue de API local: el tag endpoints_compatible y la guia de servidor API del autor permiten exponer el modelo como servicio compatible con clientes OpenAI en una red interna.
- Prototipado de aplicaciones sobre Apple Silicon: existe una variante MLX de 4 bits publicada por el mismo autor para equipos Mac.
- Analisis de matematicas paso a paso: los resultados en MATH-500 (738 de 800 respuestas correctas con Boost, segun el autor) lo hacen adecuado para tutoria y verificacion de ejercicios.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor. Comparan Uncensored 1.8 (sin Boost) con Unlooped + Boost sobre subconjuntos de preguntas, agregando ocho cuantizaciones.

| Subconjunto | Correctas (1.8 → Unlooped) | Cambio de precision | Segundos medios | Limites alcanzados |
|---|---|---|---|---|
| MMLU-Pro (1.120) | 831 → 870 | +3,482 pp | 8,71 → 7,01 | 205 → 104 |
| MATH-500 (800) | 732 → 738 | +0,75 pp | 6,45 → 5,48 | 63 → 37 |
| BBH (480) | 462 → 459 | −0,625 pp | 3,10 → 2,84 | 4 → 5 |
| Total (2.400) | 2.025 → 2.067 | +1,75 pp | 6,83 → 5,67 | 272 → 146 |

El autor indica una reduccion del 19,1 % en tokens de salida y del 17,1 % en tiempo por peticion, y una caida del 46,3 % en respuestas que alcanzan el limite de 2.048 tokens (272 → 146 de 2.400). No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion recomendada AD-IQ4_XS ocupa 35,43 GB en disco, por lo que requiere al menos ~36 GB de VRAM o memoria unificada para cargarse completa; las variantes de menor precision del repositorio reducen este requisito, pero sus tamanos no estan detallados en la informacion disponible.
- GPU recomendadas: una A100 de 40 GB o 80 GB, una H100 o una RTX 4090 (24 GB) no bastan para la variante de 4 bits completa; en consumer seria necesario repartir capas entre GPU y RAM del sistema (offloading) o usar cuantizaciones mas agresivas.
- Apple Silicon: existe una variante MLX de 4 bits publicada por el mismo autor, pensada para memoria unificada de equipos Mac.
- Opciones de despliegue: llama.cpp (abrir la parte 1 del GGUF), la aplicacion Atomic Chat, servidor API local compatible con endpoints y MLX en Apple Silicon.
- Latencia y throughput: el autor reporta 5,67 segundos de media por peticion con Boost en su conjunto de prueba, frente a 6,83 segundos de la version 1.8. No se dispone de cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unlooped (este) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 | safetensors y otras |
| Qwen4-35B-A3B-Uncensored 1.8 | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Uncensored MLX AD-4bit | 35B | ~3B | no disponible | Apache 2.0 | MLX |

La comparativa se limita a variantes del mismo modelo base publicadas por AtomicChat; no se dispone de datos de modelos de otros fabricantes con los que contrastar rendimiento.

## Limitaciones y advertencias

- Al ser una variante uncensored, el modelo no aplica los filtros de rechazo del modelo original; puede generar contenido danino, ofensivo o ilegal, y su uso en produccion exige moderacion externa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks del autor son subconjuntos seleccionados y no equivalen a una evaluacion exhaustiva.
- Los datos de rendimiento proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.
- No se dispone de informacion sobre idiomas soportados ni sobre la longitud de contexto, lo que limita la planificacion de casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones del autor deben revisarse por si incorporan restricciones adicionales.
- El repositorio ocupa 267,3 GB; descargar todas las variantes es costoso en almacenamiento y ancho de banda.
- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo original; el LoRA Boost corrige parte de las respuestas erroneas segun el autor, pero su efecto no se ha validado externamente.
- El modelo se publico en diciembre de 2026 y cuenta con cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-Unlooped-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Guia de hardware para Qwen4 35B: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-locally
- Guia de servidor API local: https://atomic.chat/blog/guides/self-hosted-llm
- Aplicacion Atomic Chat: https://atomic.chat/downloads
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Version original Uncensored 1.8 GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/220263cd4e7087d6f95292b1facd6445b2326a07
- Version v6 GGUF + Repair: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/v6
- Variante MLX 4 bits para Apple Silicon: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- GGUF estandar de Qwen4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Coleccion Qwen4 de Atomic Chat: https://huggingface.co/collections/AtomicChat/qwen-4-35b-a3b-6b1266868eebb7a64cd95391
- API alojada en AI/ML API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
