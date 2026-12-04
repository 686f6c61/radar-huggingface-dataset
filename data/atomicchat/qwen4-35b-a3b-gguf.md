# AtomicChat/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba). El checkpoint original se distribuye bajo licencia Apache 2.0 y combina capacidades de procesamiento de imagen y texto, lo que se refleja en su pipeline `image-text-to-text`. La nomenclatura "35B-A3B" indica 35 mil millones de parametros totales con aproximadamente 3 mil millones de parametros activos por token, un diseno que busca reducir el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano.

La ficha que nos ocupa corresponde a la cuantizacion GGUF publicada por AtomicChat, el equipo detras de la aplicacion Atomic Chat para ejecutar modelos de pesos abiertos en local y sin conexion. Se trata de una conversion del checkpoint BF16 original a formato GGUF para su uso con llama.cpp, con seis variantes planificadas: Q8_0, AD-Q6_K, AD-Q5_K_M, AD-Q4_K_M, AD-IQ4_XS y AD-IQ3_S. El prefijo "AD" corresponde a la nomenclatura propia de AtomicChat para sus cuantizaciones.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo mediante cuantizacion agresiva, algo impensable con el checkpoint BF16 completo. El repositorio, sin embargo, se encontraba en estado "build in progress" en el momento de su publicacion (4 de diciembre de 2026), por lo que los archivos de pesos y las metricas de calidad aun no estaban disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal; detalles de la arquitectura base no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | ~3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, AD-Q6_K, AD-Q5_K_M, AD-Q4_K_M, AD-IQ4_XS, AD-IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp); origen BF16 |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen, con 35B parametros totales y aproximadamente 3B activos por token. La model card del repositorio de cuantizacion no detalla la arquitectura interna (tipo de atencion, numero de expertos, mecanismo de enrutamiento) ni los datos de entrenamiento del checkpoint original. Tampoco se especifica si hubo fases de RLHF o DPO, ni el numero de tokens de entrenamiento o la composicion del dataset.

La innovacion tecnica relevante en este repositorio es el proceso de cuantizacion: AtomicChat convierte el checkpoint BF16 original usando una revision fijada de llama.cpp (commit `72a780e6a6b5e64aee96379f67765760003d7948`) y evalua cada variante comparandola con el modelo BF16 sobre texto multilingue reservado, midiendo la divergencia KL media de la distribucion del siguiente token y el porcentaje de coincidencia top-1. Estos datos de calidad aun no estaban publicados.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidad de comprension visual ademas de generacion de texto.
- Generacion de texto y razonamiento: capacidades propias de la familia Qwen4, aunque no detalladas en la informacion disponible.
- Capacidades multilingues: la model card menciona evaluacion sobre "texto multilingue", pero no se enumeran los idiomas soportados.
- Inferencia local offline mediante llama.cpp, gracias al formato GGUF.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con comprension de imagenes: al ser un modelo `image-text-to-text` en formato GGUF, puede desplegarse en un portatil o estacion de trabajo para describir capturas, extraer texto de imagenes o responder preguntas sobre documentos escaneados sin enviar datos a la nube.
- Procesamiento de documentos en entornos con requisitos de privacidad: la ejecucion offline mediante llama.cpp permite analizar facturas, formularios o tickets con imagen y texto asociado sin salida de datos, adecuado para sectores regulados.
- Prototipado rapido de aplicaciones multimodales: las variantes Q4_K_M e IQ4_XS permiten iterar sobre un modelo de 35B en una unica GPU de consumo, reduciendo el coste frente a instancias en la nube.
- Investigacion sobre cuantizacion: el repositorio publica metodologia de evaluacion (KL media y coincidencia top-1), lo que lo hace util como referencia para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Despliegue en edge o dispositivos con VRAM limitada: la variante IQ3_S esta pensada para escenarios donde el espacio es critico, permitiendo ejecutar un modelo de 35B en configuraciones muy ajustadas a costa de mayor perdida de calidad.
- Integracion en la aplicacion Atomic Chat: el modelo esta empaquetado especificamente para el cliente de AtomicChat, por lo que sirve como modelo listo para usar en esa aplicacion de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se anadiran tamanos medidos y resultados de calidad a medida que cada variante pase la verificacion, pero en el momento de la consulta no habia datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del modelo (35B parametros), una cuantizacion Q8_0 requeriria del orden de 35-40 GB, Q4_K_M alrededor de 20-22 GB e IQ3_S en torno a 15-17 GB; estas cifras son estimaciones y no proceden de la model card.
- GPU recomendadas: no especificadas por el autor. Para Q8_0 seria necesario hardware profesional (A100 40/80 GB, H100); para Q4_K_M e inferiores, GPUs de consumo con 24 GB (RTX 3090, RTX 4090) o superiores.
- Cabe en GPU de consumo: probablemente las variantes Q4_K_M, IQ4_XS e IQ3_S en GPUs de 24 GB, sujeto a verificacion con los tamanos reales.
- Opciones de despliegue: llama.cpp (revision fijada `72a780e6a6b5e64aee96379f67765760003d7948`); compatible con frontends basados en llama.cpp como la propia aplicacion Atomic Chat. Soporte en vLLM, TGI u Ollama no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con ~3B parametros activos, se espera una velocidad de decodificacion superior a la de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, podria compararse con otros MoE multimodales de rango similar de la familia Qwen o de otros laboratorios, pero sin datos de benchmarks publicados no es posible establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Repositorio incompleto: en el momento de la consulta el repositorio estaba en construccion y no contenia archivos de pesos ni resultados de evaluacion; no es apto para uso en produccion hasta que se publiquen las variantes verificadas.
- Perdida de calidad por cuantizacion: las variantes de menor precision (IQ3_S, IQ4_XS) degradan la distribucion del siguiente token respecto a BF16; el grado exacto de degradacion no se ha publicado.
- Sesgos: no documentados en la informacion disponible; al no conocerse la composicion del dataset de entrenamiento, no es posible evaluar sesgos de genero, idioma o cultura.
- Riesgo de alucinacion: inherente a los modelos generativos; no cuantificado para este modelo.
- Idiomas: no se especifica la cobertura linguistica, lo que impide garantizar calidad fuera del ingles u otros idiomas mayoritarios.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Qwen y las dependencias de llama.cpp.
- Compatibilidad: requiere una revision concreta de llama.cpp; versiones anteriores pueden no cargar el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Checkpoint original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Revision de llama.cpp utilizada: https://github.com/ggml-org/llama.cpp/commit/72a780e6a6b5e64aee96379f67765760003d7948
- Aplicacion Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de AtomicChat: https://x.com/atomic_chat_hq
