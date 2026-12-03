# AfkaraLP/LFM3-1.7B-gb80-GGUF

## Resumen

LFM3-1.7B-gb80-GGUF es la distribucion en formato GGUF del modelo AfkaraLP/LFM3-1.7B-gb80, un ajuste fino del modelo base LFM3 de Liquid AI (1.728.801.600 parametros) especializado en generar tweets imitando el estilo del youtuber de Hypixel Bedwars gb80 (@gamerboy80). El modelo lo publica el usuario AfkaraLP como proyecto de fan y parodia, sin vinculacion ni respaldo del creador original. Su proposito es el style transfer conversacional: dado un tema, reescribir o generar texto breve con el tono, formato y registro caracteristicos de este creador de contenido.

La relevancia de esta ficha es doble. Por un lado, ilustra el flujo tipico de cuantizacion de un modelo pequeno (1,7B) a GGUF para su ejecucion en llama.cpp y llama-server, con tres variantes de precision (BF16, Q8_0 y Q4_K_M). Por otro, documenta un caso de ajuste fino muy acotado: el modelo se entreno sobre solo 361 tweets reales, lo que condiciona fuertemente sus capacidades y sus limitaciones.

El contexto de entrenamiento del LFM3 base no se detalla en la informacion disponible, y la model card no especifica la longitud de contexto efectiva del ajuste. El modelo esta pensado exclusivamente para ingles y su uso esta restringido por la licencia LFM1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (lossless), Q8_0, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (licencia del modelo base; etiquetada como "other") |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de LFM3, la familia de modelos de Liquid AI, y se distribuye aqui como GGUF para su uso con llama.cpp. La model card no detalla la arquitectura interna del LFM3 base (numero de capas, tipo de atencion, mecanismos de decodificacion), por lo que esos datos figuran como no disponibles. El ajuste fino se realizo sobre 361 tweets reales de gb80, recogidos en el dataset AfkaraLP/gb80-tweets.

El entrenamiento utilizo tres configuraciones de prompt: un prompt de estilo largo en el 75% de los ejemplos, un prompt de una linea en el 15% y ningun prompt en el 10% restante. El modelo se entreno para responder sin razonamiento: la plantilla de chat embebida fuerza siempre el modo no-thinking mediante etiquetas think vacias, incluso si el cliente o el flag --reasoning on solicitan razonamiento. Si se abre una etiqueta think, el modelo recurre al razonamiento largo y fuera de estilo del modelo base. Los archivos se convirtieron y probaron con el commit 94be107 de llama.cpp (diciembre de 2026), que incorpora soporte para LFM3.

## Capacidades

- Generacion de texto breve en ingles con estilo imitado de gb80 (tweets, respuestas, parodias).
- Style transfer: reescritura de un texto dado en el registro del creador ("rewrite this like gb80: ...").
- Generacion de respuestas a tweets existentes ("how would gb80 reply to this").
- Modo conversacional con plantilla de chat embebida y system prompt opcional.
- Compatibilidad con la API de chat completions de llama-server (endpoints_compatible).
- No soporta tool calling ni function calling segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso (el modo thinking esta desactivado por diseno).
- Sin capacidades de vision, audio ni multilingues: solo ingles.

## Casos de uso

- Generacion de tweets de parodia: dado un tema ("gb80 tweet about X"), el modelo produce una publicacion breve con el formato y tono del creador. Adecuado porque el ajuste se entreno exactamente sobre esa tarea con prompts de estilo.
- Respuestas automatizadas en redes: pegar un tweet y pedir "how would gb80 reply to this" para obtener una respuesta en su registro, util en cuentas de fan o bots de entretenimiento.
- Reescritura estilistica de contenido corto: transformar un texto neutro en una version con el estilo del creador para experimentos de style transfer o generacion de variantes.
- Prototipado de bots conversacionales de nicho: desplegar un bot de comunidad con llama-server y la API compatible con OpenAI, aprovechando que el modelo cabe en cualquier GPU de consumo.
- Pruebas de cuantizacion y despliegue en llama.cpp: servir las variantes Q8_0 o Q4_K_M para evaluar calidad frente a BF16 en un caso de uso concreto y medir el impacto de la cuantizacion.
- Demostraciones educativas de fine-tuning: usar el par modelo base y ajuste fino como ejemplo de especializacion con un dataset pequeno (361 ejemplos) y su efecto en el estilo de salida.
- Evaluacion de limites de modelos pequenos: estudiar como un modelo de 1,7B entrenado con pocos datos mantiene el formato pero falla en el humor y la coherencia factual, como caso de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente ejemplos cualitativos de salida con temperatura 0,8:

| Prompt | Cuantizacion | Salida |
|---|---|---|
| gb80 tweet about pineapple pizza | Q8_0 | pineapple pizza is better than ham and cheese |
| what would gb post if his wifi died mid tournament | Q8_0 | Wifi died on me during bedwars. |
| make a gb80 tweet about hitting 1 million subs | Q4_K_M | One mil subs and I'm officially a god of bedwars |
| gb80 tweet about finals week lol | Q8_0 | Finals Week |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en BF16, 1,8 GB en Q8_0 y 1,1 GB en Q4_K_M (tamanos de archivo indicados en la model card; el consumo real anade overhead de contexto y del servidor).
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM para BF16, o 2-3 GB para Q4_K_M; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en equipos integrados con suficiente memoria.
- Opciones de despliegue: llama.cpp y llama-server (soporte LFM3 a partir del commit 94be107, diciembre de 2026). No se mencionan otros runners en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 1,7B con salidas cortas (max_tokens 80 en el ejemplo), la generacion es rapida en hardware de consumo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para comparar directamente con alternativas. La comparacion se limita a caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-gb80-GGUF | 1,73B | no disponible | lfm1.0 | GGUF en Hugging Face |
| LFM3-1.7B (base, Liquid AI) | no disponible en la informacion | no disponible | lfm1.0 | Hugging Face |
| Otros modelos de style transfer de 1-2B | no disponible | no disponible | variable | no disponible |

No se conocen en la informacion proporcionada otros modelos comparables de la misma categoria (imitacion de estilo de creadores de contenido en ingles), por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- Modelo no oficial de fan y parodia: no esta afiliado ni respaldado por gb80. Las salidas son inventadas y no son cosas que el creador haya dicho.
- Entrenado con solo 361 tweets: captura el formato y el tono, pero muchos chistes resultan planos o literales y el modelo a veces inventa hechos sobre la persona imitada.
- Riesgo de alucinacion factual sobre el creador y su entorno; no debe usarse como fuente de informacion sobre gb80.
- Solo ingles: no soporta castellano ni otros idiomas.
- Razonamiento desactivado por diseno: si se fuerza una etiqueta think abierta, el modelo recurre al razonamiento largo del modelo base y pierde el estilo.
- Licencia LFM1.0: es necesario revisar los terminos del modelo base para uso comercial; la model card no aclara condiciones especificas de explotacion comercial.
- Requiere una version de llama.cpp con soporte LFM3 (commit 94be107 o posterior); versiones anteriores no cargaran los archivos.
- Sesgos derivados del dataset: el estilo refleja el registro de un creador de contenido de videojuegos y puede incluir jerga, humor o referencias no apropiadas para todos los publicos.
- El repo ocupa 12,8 GB, aunque cada archivo individual es mucho menor (1,1-3,5 GB); conviene descargar solo la variante necesaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/AfkaraLP/LFM3-1.7B-gb80-GGUF
- Modelo base del ajuste fino: https://huggingface.co/AfkaraLP/LFM3-1.7B-gb80
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/gb80-tweets
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Licencia LFM1.0: incluida como archivo LICENSE en el repositorio del modelo
