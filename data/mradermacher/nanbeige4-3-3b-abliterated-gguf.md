# mradermacher/Nanbeige4.3-3B-Abliterated-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-GGUF es la distribucion en formato GGUF del modelo Nanbeige4.3-3B-Abliterated, una variante "abliterated" (sin las capas de rechazo alineadas) del modelo base Nanbeige 4.3 de 3B parametros, publicado por el usuario alfiwillianz y cuantizado por mradermacher. El modelo esta disenado para generacion de texto conversacional, tareas de agente y razonamiento multi-paso, con soporte para ingles y chino.

La arquitectura subyacente es un transformer con atencion "looped" (looped-transformer), una variante que reutiliza bloques de atencion en bucle para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Con 4.169.800.704 parametros reales en safetensors, el modelo se posiciona en la gama de 3-4B, lo que lo hace viable en GPUs de consumo.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes en modelos de su tamano: arquitectura looped, eliminacion de mecanismos de rechazo (abliteration) y cuantizaciones GGUF listas para usar con llama.cpp y Ollama. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion looped (looped-transformer) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con atencion looped, segun la etiqueta "looped-transformer" de la model card. Este diseno reutiliza bloques de atencion en multiples iteraciones, lo que incrementa la profundidad efectiva de la red sin multiplicar el numero de parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La variante "abliterated" implica que se han eliminado o neutralizado las capas o direcciones de activacion asociadas al rechazo de contenido, un proceso conocido como abliteration que modifica los pesos para reducir la tendencia del modelo a declinar peticiones. No se detalla la metodologia exacta de abliteration aplicada ni el impacto en el rendimiento general del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento multi-paso y tareas de agente (etiqueta "agent" en la model card).
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues limitadas a en y zh.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion.
- Vision, audio u otras modalidades: no disponible.
- Generacion de codigo y matematicas: no confirmado en la informacion disponible.

## Casos de uso

- Agentes conversacionales autonomos: el modelo esta etiquetado como "agent" y puede emplearse en bucles de razonamiento multi-paso para tareas de planificacion y ejecucion de acciones, aunque se recomienda validar el soporte real de tool calling antes de integrarlo en produccion.
- Atencion al cliente automatizada en ingles y chino: su naturaleza conversacional y su tamano compacto permiten desplegarlo en entornos con recursos limitados para gestionar dialogos multi-turno.
- Generacion de texto creativo sin restricciones de contenido: la variante abliterated reduce los rechazos, lo que la hace adecuada para escritura creativa, roleplay y generacion de contenido ficticio donde el modelo base podria declinar peticiones.
- Prototipado rapido en local: gracias a las cuantizaciones Q4_K_M (2,7 GB) y Q5_K_M (3,1 GB), puede ejecutarse en portatiles con GPU de 6-8 GB de VRAM para pruebas de concepto.
- Investigacion sobre alineacion y seguridad: util como caso de estudio para analizar el efecto de la abliteration en el comportamiento del modelo y en sus sesgos residuales.
- Fine-tuning sobre el modelo base: al estar disponible el safetensors original y la licencia Apache 2.0, puede servir como punto de partida para ajuste fino en tareas especificas en ingles o chino.
- Despliegue en entornos con restricciones de privacidad: al poder ejecutarse localmente con llama.cpp u Ollama, los datos no salen del dispositivo, lo que encaja en escenarios con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,9 GB; Q4_K_M ~2,7 GB; Q5_K_M ~3,1 GB; Q6_K ~3,5 GB; Q8_0 ~4,5 GB; f16 ~8,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para cuantizaciones altas; A100/H100 no necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 6 GB o mas de VRAM usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con aceleracion CUDA.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-GGUF | 4,17B | no disponible | Apache 2.0 | GGUF | Arquitectura looped, abliterated |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo denso estandar, ampliamente soportado |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community | safetensors, GGUF | Contexto largo, licencia con restricciones |
| Phi-3.5-mini-instruct | 3,82B | 131.072 tokens | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo |

Los datos de contexto y rendimiento de los modelos comparables provienen de sus fichas publicas; los del modelo Nanbeige no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ofensivo o inapropiado sin filtros. No es apto para aplicaciones orientadas al publico sin una capa de moderacion externa.
- Riesgo de alucinacion elevado en un modelo de 3-4B parametros; no se recomienda su uso en tareas que requieran alta precision factual sin verificacion.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificacion empirica.
- La model card no detalla el dataset de entrenamiento ni los sesgos conocidos; se desconoce la composicion de los datos y los sesgos potenciales en temas de genero, raza o religion.
- Aunque la licencia es Apache 2.0, la ausencia de garantias y la naturaleza abliterated del modelo trasladan al desplegador toda la responsabilidad sobre el contenido generado.
- El modelo base tiene solo 1 like y 1549 descargas, lo que indica una validacion comunitaria muy limitada; no hay evidencia de calidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/alfiwillianz/Nanbeige4.3-3B-Abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
