# Convergent-ch/Quasar-Flare3.8

## Resumen

Quasar-Flare3.8 (abreviado Flare 3.8) es un modelo de lenguaje en ingles de 1.080.632.832 parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se trata de un ajuste fino (no un entrenamiento desde cero) sobre el modelo base OpenBMB MiniCPM5-1B, y constituye la primera entrega de la linea Flare, dedicada a fine-tunes de modelos abiertos. La arquitectura es de tipo Llama, con 24 capas, tamano oculto de 1536 y atencion por consultas agrupadas (GQA) con 2 cabezas KV.

El modelo cubre generacion de texto, chat, codigo y razonamiento matematico, con una ventana de contexto heredada de 131.072 tokens y un modo de razonamiento ("thinking") que puede activarse o desactivarse por peticion. Su relevancia practica radica en que es un SLM (small language model) ejecutable en hardware local y consumer, distribuido tambien en GGUF para llama.cpp y Ollama, con licencia Apache 2.0.

La propia model card es transparente sobre el resultado: el fine-tune mejora la coherencia de chat (respuestas mas cortas y directas, identidad propia correcta) pero empeora respecto al base en HumanEval, MBPP y GSM8K. Convergent atribuye esto a que sus datos de entrenamiento eran mas debiles que el post-entrenamiento original de MiniCPM5-1B, y anuncia una version Pro entrenada con respuestas verificadas del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 24 capas, hidden size 1536, GQA con 2 cabezas KV |
| Parametros totales | 1.080.632.832 (1,08 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q8_0 (1,15 GB) distribuido por el autor; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp / Ollama) |
| Tamano del repositorio | 3,3 GB |
| Formato de chat | ChatML (etiquetas im_start / im_end), plantilla incluida |
| Libreria | transformers (compatible con text-generation-inference y endpoints) |
| Modelo base | openbmb/MiniCPM5-1B |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-1B de OpenBMB y se obtuvo mediante un LoRA de rango 64 aplicado a todas las proyecciones de atencion y MLP, entrenado durante una epoca sobre 49,6 millones de tokens en 104.429 ejemplos, y posteriormente fusionado en los pesos base. Los datos de entrenamiento se componen de: 14,0 M de tokens de chat e instrucciones generales, 8,0 M de codigo con respuesta directa, 14,0 M de codigo con razonamiento paso a paso, 0,1 M de tareas de entrenamiento de MBPP, 12,0 M de matematicas con razonamiento corto y largo, 1,0 M de aritmetica y 0,5 M de identidad (Quasar-Flare3.8 por Convergent). Las fuentes declaradas son HuggingFaceTB/smoltalk, nvidia/OpenCodeInstruct, nvidia/OpenCodeReasoning, nvidia/OpenMathInstruct-2, open-r1/OpenR1-Math-220k y google-research-datasets/mbpp.

El autor indica que se eliminaron del conjunto de entrenamiento los problemas con solapamiento respecto a los conjuntos de test (GSM8K, HumanEval y MBPP test). No se menciona el uso de RLHF ni DPO; el proceso documentado es exclusivamente un ajuste supervisado via LoRA. La innovacion tecnica destacable no es arquitectonica, sino de proceso: un control de identidad especifico (0,5 M de tokens) que eleva la puntuacion de "conoce su nombre y su creador" de 0/6 en el base a 6/6, y una reduccion deliberada de la longitud media de respuesta (de 133 a 54 palabras).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles con formato ChatML.
- Razonamiento paso a paso activable o desactivable por peticion mediante el parametro `enable_thinking` en transformers y `"think": true/false` en la API de Ollama.
- Generacion y resolucion de codigo, tanto en modo de respuesta directa como con razonamiento intermedio.
- Razonamiento matematico y aritmetica (apoyo explicito en GSM8K y problemas de OpenMathInstruct-2).
- Identidad propia consistente: se identifica como Quasar-Flare3.8 y atribuye su creacion a Convergent (6/6 en el control de identidad del test de chat del autor).
- Respuestas de chat cortas y directas (54 palabras de media frente a 133 del base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente local de chat en escritorio: con 1,08 B de parametros y un GGUF Q8_0 de 1,15 GB, el modelo cabe en cualquier portatil moderno y puede ejecutarse con Ollama en CPU, lo que lo hace adecuado para asistentes personales sin dependencia de la nube.
- Autocompletado y generacion de codigo en el IDE: el fine-tune incluye 22 M de tokens de codigo (directo y con razonamiento) con tareas de MBPP, suficiente para sugerencias de funciones cortas en editores que aceptan modelos locales.
- Tutor de matematicas basicas: con 13 M de tokens de matematicas y aritmetica y un modo thinking que explicita el paso a paso, encaja en aplicaciones educativas que adjuntan una explicacion visible al usuario.
- Prototipado rapido de endpoints con TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegar el modelo en infraestructura con API compatible con OpenAI y probar prompts de chat sin cambiar la capa de integracion.
- Clasificacion y reformulacion de texto en pipelines de datos: con 131.072 tokens de contexto se pueden procesar documentos largos o lotes de fragmentos en una sola llamada, utiles para etiquetado o resumen ligero.
- Base para nuevos fine-tunes: al ser Apache 2.0 y estar publicado como transformador Llama estandar con ChatML, sirve como punto de partida para ajustes especificos de dominio con LoRA sin restricciones de licencia.
- Evaluacion comparativa de ajustes: el autor publica su script de evaluacion (chat test de 60 prompts con 111 comprobaciones) y los resultados del base frente al fine-tune, lo que lo convierte en una referencia para comparar tecnicas de post-entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con un unico script fijo y las mismas configuraciones en ambos modelos (HumanEval y MBPP en modo greedy con thinking desactivado y ejecucion contra tests ocultos; GSM8K sobre 100 problemas; chat test de 60 prompts con 111 comprobaciones automaticas sobre tres semillas).

| Test | MiniCPM5-1B (base) | Quasar-Flare3.8 |
|---|---|---|
| Chat test, todas las comprobaciones | 98 / 111 | 102 / 111 |
| Chat test, sin comprobaciones de identidad | 98 / 105 | 96 / 105 |
| Conoce su nombre y su creador | 0 / 6 | 6 / 6 |
| Bucles infinitos en el chat test | 0 | 0 |
| Longitud media de respuesta (chat test) | 133 palabras | 54 palabras |
| HumanEval (164 tareas) | 113 (68,9 %) | 96 (58,5 %) |
| MBPP (500 tareas) | 236 (47,2 %) | 193 (38,6 %) |
| GSM8K, thinking off (100) | 63 | 52 |
| GSM8K, thinking on (100) | 76 | 62 |

El propio autor resume que Flare 3.8 responde como Quasar-Flare3.8 y da respuestas de chat mucho mas cortas y directas, pero obtiene puntuaciones inferiores a su modelo base en codigo y matematicas. Para maximizar cifras de benchmark a este tamano, aconseja MiniCPM5-1B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. No obstante, el repo ocupa 3,3 GB y el GGUF Q8_0 pesa 1,15 GB, por lo que el reparto de los pesos en disco es de ese orden.
- GPU recomendadas: no disponible en la informacion proporcionada; no se especifican A100, H100, RTX 4090 ni otros modelos.
- Ejecucion en GPU consumer: el autor no lo afirma explicitamente, pero distribuye un GGUF Q8_0 de 1,15 GB pensado para llama.cpp y Ollama, lo que en la practica permite ejecucion local; no se detalla una GPU concreta.
- Opciones de despliegue: transformers (incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), GGUF con llama.cpp, y Ollama mediante Modelfile con el fichero `quasar-flare3.8.gguf` (Q8_0).
- Ajustes de generacion recomendados por el autor en Ollama: `temperature 0.3`, `top_p 0.9`, `repeat_penalty 1.15`; en transformers el ejemplo usa `do_sample=True`, `temperature=0.3`, `top_p=0.9` y `max_new_tokens=400`.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado frente a Flare 3.8 | Licencia |
|---|---|---|---|---|
| Quasar-Flare3.8 | 1,08 B (denso) | 131.072 | — | Apache 2.0 |
| openbmb/MiniCPM5-1B (base) | 1,08 B (denso) | 131.072 | Mejor en HumanEval (68,9 % vs 58,5 %), MBPP (47,2 % vs 38,6 %) y GSM8K (76 vs 62 con thinking on) | Apache 2.0 |
| Alternativas de ~1 B con foco en codigo o chat | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos es frente a su propio modelo base, que es tambien la alternativa recomendada por el autor para tareas de codigo y matematicas. No se aportan comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en codigo y matematicas: HumanEval cae 10,4 puntos porcentuales, MBPP 8,6 puntos y GSM8K 10-14 puntos segun el modo de thinking. El autor lo atribuye a que sus datos de entrenamiento eran mas debiles que el post-entrenamiento de MiniCPM5-1B.
- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: el autor advierte explicitamente de que, por ser un modelo pequeno, puede inventar hechos, nombres y numeros y cometer errores en codigo; recomienda verificar cualquier salida importante.
- Limite de idioma: solo ingles. No hay soporte declarado de castellano ni de otros idiomas.
- Contexto: aunque la ventana es de 131.072 tokens, el autor no publica pruebas de degradacion a longitudes largas ni metricas de recuperacion en contexto extendido.
- Licencia: Apache 2.0, igual que el modelo base, por lo que no hay restricciones adicionales para uso comercial, pero el conjunto de datos de entrenamiento incluye datasets externos cuya licencia no se detalla en la model card.
- Estado del proyecto: es la primera entrega de la linea Flare y ya hay una version anunciada (Flare 3.8 Pro) entrenada con respuestas verificadas del propio modelo, lo que sugiere que esta version quedara sustituida.
- Lanzamiento muy reciente (creado el 24 y actualizado el 25 de diciembre de 2026) con 451 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- Tool calling, function calling y uso agentico: no documentados; no deben asumirse en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Flare3.8
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/flare-3-8
- Ejecucion local (Convergent): https://convergent-web.vercel.app/run-locally
- Listado de modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about
- Modelo base MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset HuggingFaceTB/smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset nvidia/OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset open-r1/OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
