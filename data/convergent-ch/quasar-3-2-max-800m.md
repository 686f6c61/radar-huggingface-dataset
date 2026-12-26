# Convergent-ch/Quasar-3.2-Max-800M

## Resumen

Quasar 3.2 Max 800M es un modelo de lenguaje conversacional en ingles de 805.400.064 parametros desarrollado por Convergent, un laboratorio independiente con sede en Suiza. Se trata de un modelo pequeno entrenado desde cero (no es un fine-tune de un modelo preexistente), pensado para ejecucion local en CPU y dispositivos con recursos limitados. La version 3.2 es una iteracion de Quasar 3.0 Max que mantiene arquitectura, tokenizador y formato de chat, pero amplia el preentrenamiento con 3,53B de tokens adicionales y aplica un nuevo ajuste fino conversacional.

La relevancia de este modelo radica en su enfoque: un modelo de 800M de parametros con licencia Apache 2.0, cuantizacion GGUF lista para usar, soporte de tool calling y un contexto de 2.048 tokens, orientado a despliegues on-device y entornos sin GPU. El autor reporta mejoras sustanciales respecto a 3.0 Max en aritmetica (del 49 % al 75 %) y tareas de Python (de 13/50 a 30/50) en su propia bateria de pruebas.

La arquitectura es un decoder estilo Llama con 30 capas, hidden size 1536, 24 cabezas de atencion y 8 cabezas KV, SwiGLU de 4096 y RoPE, con embeddings de entrada y salida compartidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 30 capas, hidden size 1536, 24 heads / 8 KV heads, SwiGLU 4096, RoPE |
| Parametros totales | 805.400.064 (embeddings de entrada y salida compartidos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Q8_0 (GGUF, 857 MB); pesos bf16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder de tipo Llama con 30 capas, dimension oculta de 1536, 24 cabezas de atencion con 8 cabezas KV (GQA), capa SwiGLU de 4096 y embeddings de entrada y salida atados. El tokenizador es un BPE de Convergent (heredado de Zynthos-1) con 32.768 tokens. La longitud de contexto es de 2.048 tokens.

El entrenamiento se desarrollo en tres etapas. La primera fue un preentrenamiento continuado de 3,53B de tokens partiendo del modelo base Quasar 3.0 (que ya habia visto 3,44B de tokens) junto con su estado del optimizador: 6.726 pasos de 524.288 tokens (256 secuencias de 2.048), con learning rate recalentado a 3e-4 durante 1.000 pasos y decaimiento lineal hasta 3e-5. La mezcla de datos fue 65 % FineWeb-Edu (crawls de 2025), 20 % FineMath-4plus y 15 % Cosmopedia v2, todo material nuevo para el modelo. La perdida de validacion final fue 2,7006 en FineWeb-Edu, 1,6779 en FineMath y 1,6583 en Cosmopedia. En bits por byte sobre 300 documentos retenidos de FineWeb-Edu, el modelo base alcanza 0,8179, por delante de SmolLM2-135M (0,8209) y muy por delante de Quasar 3.0 base (0,8425).

La segunda etapa fue un ajuste fino conversacional de todos los pesos sobre 100.531 secuencias empaquetadas de 2.048 tokens (6.282 pasos de 32 secuencias), dos epocas, learning rate 5e-5 con 30 pasos de warmup y decaimiento coseno al 10 %, con perdida solo en las respuestas del modelo. La mezcla fue de 95,6M de tokens de conversaciones, matematicas paso a paso, tareas de razonamiento, codigo en cinco lenguajes, uso de herramienta de busqueda web, comprension lectora y chats de persona, mas 71,2M de tokens de subconjuntos de SmolTalk (magpie-ultra, constraints, everyday conversations, summarizing, rewriting, OpenHermes, MetaMathQA, self-oss-instruct), Wikipedia en ingles simple y chats de identidad. Se filtraron conversaciones donde el asistente afirmaba ser de otra compania, rechazaba con "as an AI I can't" o interpretaba un papel. La perdida de validacion bajo de 1,763 a 1,141.

La tercera etapa fue un entrenamiento de preferencias con DPO sobre 552 pares de respuestas generadas por el propio modelo, construidos con plantillas de instruccion con restricciones verificables (numero de elementos de lista, frases, limites de palabras, respuestas si/no y de una palabra) y problemas de palabras generados. El modelo muestreo seis respuestas, un chequeo automatico las separo en aprobadas y fallidas, y se formo un par con una de cada. Se uso beta 0,1 mas un termino de verosimilitud sobre la respuesta elegida (peso 0,2), LoRA de rango 64, learning rate 3e-5, una epoca. El resultado final es una mezcla: el 25 % de un modelo entrenado con DPO promediado en los pesos del modelo ajustado.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas mas largas y completas que la version 3.0 Max.
- Razonamiento basico y matematicas paso a paso; la aritmetica subio del 49 % al 75 % en las pruebas del autor.
- Generacion de codigo, con mejora en tareas de Python de 13/50 a 30/50.
- Soporte de tool calling y function calling, con formato de llamada a herramientas incluido en el Modelfile de Ollama.
- Uso de herramienta de busqueda web: cuando se ofrece una herramienta `web_search` y la pregunta requiere datos, el modelo la invoca (20 de 20 preguntas factuales en las pruebas del autor); las operaciones aritmeticas las responde directamente (10 de 10).
- Capacidades de chat multi-turno con plantilla de chat propia (`apply_chat_template`).
- Comprension lectora y tareas de reescritura y resumen.
- Sin capacidades de vision, audio ni modo thinking declaradas.

## Casos de uso

- Asistente conversacional local en CPU: el modelo ocupa aproximadamente 1 GB en GGUF Q8_0 y requiere 4 GB de RAM minimo sin GPU, por lo que puede ejecutarse en portatiles, mini-PC o entornos embebidos para chat en ingles sin conexion.
- Atencion al cliente automatizada de dominio acotado: sus 2.048 tokens de contexto permiten conversaciones multi-turno breves; es adecuado para consultas frecuentes y guiones cerrados donde no se requiera conocimiento factual extenso.
- Agente con busqueda web: integrado con una herramienta `web_search`, el modelo decide cuando invocar la herramienta para preguntas factuales y responde directamente las aritmeticas, lo que lo hace util en pipelines de preguntas y respuestas con verificacion externa.
- Generacion de codigo en scripts ligeros: con soporte de codigo en cinco lenguajes y tool calling, puede integrarse en tareas de autocompletado o generacion de fragmentos en entornos de desarrollo con recursos limitados.
- Prototipado de pipelines de IA en CI/CD: al caber en CPU y ofrecer pesos GGUF, permite ejecutar pruebas de humo de aplicaciones de chat y tool calling en runners sin GPU.
- Educacion y tutoria basica de matematicas: entrenado con FineMath y MetaMathQA, puede resolver problemas aritmeticos paso a paso en ingles para entornos educativos offline.
- Investigacion sobre modelos pequenos entrenados desde cero: el autor publica curvas de perdida, mezclas de datos y detalles de DPO, lo que lo convierte en un caso de estudio reproducible para quienes investigan el escalado de modelos de menos de 1.000M de parametros.

## Benchmarks y rendimiento

Los datos disponibles provienen de la bateria propia del autor (60 prompts de chat, tres semillas) y de perdidas de validacion. No hay resultados publicados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Quasar 3.2 Max | Quasar 3.0 Max |
|---|---:|---:|
| Chequeos automaticos superados (de 111) | 79 | 73 |
| Preguntas de conocimiento (de 36) | 32 | 26 |
| Aritmetica | 75 % | 49 % |
| Tareas de Python | 30/50 | 13/50 |

| Metrica de validacion | Valor |
|---|---:|
| Perdida FineWeb-Edu (final) | 2,7006 |
| Perdida FineMath (final) | 1,6779 |
| Perdida Cosmopedia (final) | 1,6583 |
| Bits por byte en 300 documentos FineWeb-Edu | 0,8179 |

Comparacion en bits por byte (menor es mejor) sobre 300 documentos retenidos de FineWeb-Edu: SmolLM2-135M 0,8209; SmolLM2-360M 0,7552; Quasar 3.0 base 0,8425; Quasar 3.2 base 0,8179.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el GGUF Q8_0 (857 MB); alrededor de 1,6 GB para los pesos bf16 en safetensors.
- RAM minima: 4 GB, sin GPU requerida.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y despliegue on-device.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2 GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/Convergent-ch/Quasar-3.2-Max-800M`), llama.cpp (GGUF), Transformers con `AutoModelForCausalLM`, text-generation-inference y endpoints compatibles.
- Ajustes de muestreo recomendados por el autor: temperature 0.3, top_p 0.9, repeat_penalty 1.15.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Quasar 3.2 Max 800M | 805M | 2.048 | Apache 2.0 | en | Entrenado desde cero; GGUF Q8_0; tool calling |
| SmolLM2-135M | 135M | no disponible | no disponible | en | Bits por byte 0,8209 en FineWeb-Edu; entrenado con ~2T tokens |
| SmolLM2-360M | 360M | no disponible | no disponible | en | Bits por byte 0,7552 en FineWeb-Edu |
| Quasar 3.0 Max 800M | 805M | 2.048 | Apache 2.0 | en | Version anterior; 73/111 chequeos, aritmetica 49 % |

El modelo se situa entre SmolLM2-135M y SmolLM2-360M en bits por byte sobre FineWeb-Edu, pese a tener mas parametros que ambos, lo que refleja la diferencia de volumen de entrenamiento (7B de tokens frente a aproximadamente 2T en SmolLM2).

## Limitaciones y advertencias

- Modelo pequeno: el propio autor advierte que inventa hechos, recetas y numeros; cualquier dato importante debe verificarse.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion elevado en conocimiento factual, aunque mejora con busqueda web si se ofrece la herramienta.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo no incluye garantias.
- Entrenado con datos filtrados para evitar afirmaciones de identidad de otras companias y rechazos genericos, lo que puede limitar ciertos comportamientos conversacionales.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K), por lo que la evaluacion independiente es limitada.
- El rendimiento en tareas de codigo y matematicas, aunque mejorado, sigue siendo bajo en terminos absolutos (30/50 en Python, 75 % en aritmetica segun el autor).

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/quasar-3-2-max-800m
- Ejecucion local: https://convergent-web.vercel.app/run-locally
- Todos los modelos de Convergent: https://convergent-web.vercel.app/models
- Sobre Convergent: https://convergent-web.vercel.app/about
- Ollama: https://ollama.com/download
- Modelo base Quasar 3.0 Max: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
