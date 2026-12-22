# alpha-coder-great/al-rasheed-ai

## Resumen
Al-Rasheed-AI es un modelo de generacion de texto orientado a conversaciones y aprendizaje sobre el islam, desarrollado por el usuario alpha-coder-great. Se distribuye como un fine-tuning del modelo base meta-llama/Llama-3.2-3B-Instruct, empaquetado en formato GGUF con cuantizacion Q4_K_M, lo que facilita su ejecucion en local con herramientas como llama.cpp, Ollama o LM Studio.

El proyecto forma parte de una aplicacion mas amplia denominada "Al-Rasheed AI - The Complete Islamic Companion", que combina recursos islamicos con funciones de IA conversacional. El modelo esta pensado para responder preguntas sobre conceptos islamicos, temas coranicos y aprendizaje religioso en lenguaje accesible, con un enfoque offline-first.

Su relevancia actual radica en el creciente interes por asistentes especializados de dominio que puedan ejecutarse en hardware de consumo, sin depender de APIs externas. Con 3.200 millones de parametros y una ventana de contexto configurada por defecto en 8.192 tokens (aunque el metadata GGUF declara hasta 131.072), se posiciona como una opcion ligera para despliegues locales especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (28 capas, dim. de embedding 3072, 24 cabezas de atencion, 8 cabezas KV, dim. feed-forward 8192) |
| Parametros totales | 3.2B (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens en metadata GGUF; 8.192 recomendados como ajuste inicial |
| Tipos de cuantizacion | Q4_K_M (unica version publicada en el repo) |
| Idiomas soportados | Ingles declarado en la model card (tag `language: en`); no se declara soporte de arabe ni otros idiomas |
| Licencia | Llama 3.2 Community License (heredada del modelo base) |
| Formato de pesos | GGUF (`al-rasheed-ai-Q4_K_M.gguf`); tamano del repo 2.0 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Llama 3.2: transformer decoder-only con 28 capas, dimension de embedding de 3072, 24 cabezas de atencion con 8 cabezas key/value (GQA), dimension feed-forward de 8192 y vocabulario de 128.256 tokens. Estos datos provienen del metadata del archivo GGUF y coinciden con la arquitectura de Llama-3.2-3B-Instruct.

El modelo base es meta-llama/Llama-3.2-3B-Instruct, segun la informacion del repositorio. La model card advierte explicitamente de que el metadata GGUF no permite establecer de forma independiente el dataset de entrenamiento ni el procedimiento exacto de fine-tuning. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset islamico utilizado, ni si se aplicaron tecnicas de RLHF o DPO adicionales sobre el modelo base. Tampoco se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.).

## Capacidades
- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre conceptos islamicos.
- Explicacion de temas coranicos y referencias religiosas en lenguaje accesible.
- Conversaciones multi-turno con contexto configurable (8.192 tokens recomendados, hasta 131.072 en metadata).
- Ejecucion local en formato GGUF con llama.cpp, Ollama y LM Studio.
- Integracion con la aplicacion web Al-Rasheed AI como backend conversacional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El soporte multilingue no esta confirmado: la model card solo declara ingles, lo que limita su utilidad para usuarios araboparlantes sin validacion adicional.

## Casos de uso
- Asistente de aprendizaje islamico en local: el modelo puede gestionar conversaciones multi-turno sobre conceptos religiosos con 8.192 tokens de contexto, ejecutandose en un portatil con GPU de consumo gracias a la cuantizacion Q4_K_M (aproximadamente 2 GB).
- Integracion en la aplicacion Al-Rasheed AI: actua como backend conversacional de la app web del proyecto, respondiendo a consultas de usuarios sobre temas coranicos y practicas islamicas.
- Despliegue offline en dispositivos sin conexion: al distribuirse como GGUF, puede ejecutarse con llama.cpp u Ollama en entornos sin acceso a internet, util en mezquitas, escuelas o comunidades con conectividad limitada.
- Prototipado de asistentes de dominio religioso: sirve como base para desarrolladores que quieran construir sobre un modelo ya ajustado a tematica islamica, partiendo de Llama-3.2-3B-Instruct.
- Educacion y autoformacion: el modelo puede responder preguntas frecuentes sobre el islam en lenguaje sencillo, aunque la model card advierte de que no es una fuente religiosa autoritativa.
- Evaluacion de fine-tunings comunitarios: investigadores pueden analizar el comportamiento de un fine-tuning de dominio sobre un modelo base pequeno, comparando calidad y sesgos frente al Llama-3.2-3B-Instruct original.
- Chatbot de bajo coste en produccion: con 3.2B parametros y Q4_K_M, el coste de inferencia es minimo, adecuado para volumen alto de consultas en una tematica acotada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con cuantizacion Q4_K_M (el archivo GGUF ocupa unos 2 GB); en FP16 el modelo base de 3.2B requeriria unos 6,4 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090); en GPUs de datacenter (A100, H100) funciona sin problemas pero esta sobredimensionado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp a velocidad reducida.
- Opciones de despliegue: llama.cpp (`llama-cli -m al-rasheed-ai-Q4_K_M.gguf -cnv -c 8192`), Ollama, LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Al-Rasheed-AI | 3.2B | 131.072 (metadata), 8.192 recomendado | Llama 3.2 Community | GGUF Q4_K_M | Fine-tuning islamico de Llama-3.2-3B-Instruct |
| Llama-3.2-3B-Instruct | 3.2B | 131.072 | Llama 3.2 Community | safetensors, GGUF | Modelo base generalista, sin especializacion islamica |
| Qwen2.5-3B-Instruct | 3.1B | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa generalista con licencia mas permisiva |
| Gemma 2 2B Instruct | 2.6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Alternativa ligeras de Google, sin especializacion |

Al-Rasheed-AI se diferencia de sus comparables por la especializacion tematica islamica y por distribuirse exclusivamente en GGUF, lo que simplifica el despliegue local pero limita el acceso a pesos sin cuantizar. Frente a Qwen2.5-3B-Instruct, la licencia Llama 3.2 Community es mas restrictiva que Apache 2.0. Frente al modelo base Llama-3.2-3B-Instruct, el fine-tuning añade dominio islamico pero no se han publicado benchmarks que cuantifiquen la mejora ni el posible deterioro en tareas generales.

## Limitaciones y advertencias
- La model card advierte explicitamente de que las respuestas generadas no son autoritativas en materia religiosa y pueden contener errores; no debe usarse como fuente de fatwas ni como sustituto de eruditos cualificados.
- Sesgos conocidos: no se documentan analisis de sesgo del fine-tuning; al ser un modelo especializado en una unica tradicion religiosa, es esperable sesgo de dominio y posible falta de neutralidad en temas controvertidos.
- Riesgo de alucinacion: alto en un modelo de 3.2B cuantizado a Q4_K_M, especialmente en citas coranicas o hadices, donde una cita incorrecta puede ser especialmente problematica.
- Limitacion de idioma: la model card solo declara ingles; no hay confirmacion de calidad en arabe, lo que reduce su utilidad para el publico objetivo natural.
- Restricciones de licencia: hereda la Llama 3.2 Community License, con condiciones sobre uso comercial, atribucion y politicas de uso aceptable; revisar antes de desplegar en produccion.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto a los pesos originales; no se ofrecen versiones Q5, Q6 u Q8 para comparar.
- La model card reconoce que el metadata GGUF no permite verificar el dataset ni el procedimiento de fine-tuning, lo que dificulta la auditoria.
- El contexto efectivo recomendado es de 8.192 tokens, muy inferior al maximo declarado de 131.072; no hay evidencia de que el modelo mantenga calidad a contextos largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alpha-coder-great/al-rasheed-ai
- Aplicacion web Al-Rasheed AI: https://mkaramrashid2012-code.github.io/Al-Rasheed-AI/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
