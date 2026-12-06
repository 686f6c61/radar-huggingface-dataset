# c41n3/open_llama_3b_v2-Q8_0-GGUF

## Resumen

Este repositorio contiene una cuantizacion en formato GGUF, concreta­mente en Q8_0, del modelo OpenLLaMA 3B v2 desarrollado originalmente por OpenLM Research. Se trata de una conversion automatica realizada con la herramienta GGUF-my-repo de ggml.ai y publicada por el usuario c41n3, cuyo unico proposito es facilitar la ejecucion del modelo original mediante llama.cpp y otras herramientas compatibles con GGUF, sin necesidad de convertir los pesos manualmente.

OpenLLaMA 3B v2 es un transformer decoder-only de 3.426.473.600 parametros, entrenado sobre una mezcla de RefinedWeb, Starcoderdata y RedPajama-Data-1T, y publicado bajo licencia Apache 2.0. La version v2 corrige problemas de la primera iteracion y emplea un tokenizador compatible con Llama. El contexto nativo del modelo original es de 2048 tokens, tal y como refleja el ejemplo de uso del servidor incluido en la model card.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B en hardware modesto con cuantizacion de 8 bits, manteniendo una calidad cercana al modelo en precision completa. No obstante, conviene tener presente que se trata de un modelo base de 2023, sin ajuste por instrucciones ni alineamiento, por lo que su utilidad practica en produccion es limitada frente a alternativas mas recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo Llama) |
| Parametros totales | 3.426.473.600 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun ejemplo de la model card) |
| Tipos de cuantizacion | Q8_0 (unica incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base OpenLLaMA 3B v2 es un transformer decoder-only con la arquitectura clasica de Llama, con atencion causal completa y sin mecanismos de atencion lineal ni capas SSM. Fue entrenado por OpenLM Research sobre una mezcla de tres datasets publicos: RefinedWeb (tiiuae), Starcoderdata (bigcode) y RedPajama-Data-1T (togethercomputer), tal y como declara la model card. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones; el modelo es un modelo base, no un modelo instruct.

La innovacion tecnica de este repositorio concreto no reside en el modelo en si, sino en el proceso de cuantizacion: la conversion a GGUF Q8_0 realizada mediante el espacio GGUF-my-repo de ggml.ai, que produce un fichero de aproximadamente 3,6 GB (coherente con 8 bits por parametro mas metadatos). La cuantizacion Q8_0 mantiene los pesos en enteros de 8 bits con escala por bloque, lo que reduce el uso de memoria frente a FP16 (que requeriria unos 6,8 GB) con una perdida de calidad muy pequena.

## Capacidades

- Generacion de texto autoregresiva en modo completado, sin soporte nativo de instrucciones.
- Razonamiento basico y respuesta a preguntas en formato few-shot, gracias a su entrenamiento sobre RefinedWeb y RedPajama.
- Generacion de codigo, favorecida por la inclusion de Starcoderdata en el corpus de entrenamiento.
- Capacidades matematicas limitadas, propias de un modelo base de 3B sin ajuste especifico.
- Soporte multilingue: no disponible (la model card no declara idiomas; el corpus es mayoritariamente ingles).
- Tool calling / function calling: no soportado de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no soportado de forma nativa.
- Modo thinking: no disponible.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado local de pipelines de generacion de texto: permite validar integraciones con llama.cpp en un portatil o en una GPU de gama media antes de migrar a modelos mayores, gracias a su tamano de 3,6 GB en Q8_0.
- Completado de codigo en entornos con recursos limitados: su entrenamiento con Starcoderdata le permite sugerir fragmentos de codigo en editores o scripts, siempre con supervision humana.
- Experimentacion academica y docencia: util para ilustrar el comportamiento de un modelo base frente a uno ajustado por instrucciones, con una huella de memoria asequible.
- Generacion de texto sintetico para pruebas: sirve para poblar entornos de test con texto plausible sin depender de APIs externas.
- Evaluacion de herramientas GGUF y llama.cpp: al ser un fichero Q8_0 estable, resulta adecuado para medir throughput y latencia de distintas configuraciones de hardware.
- Filtrado y clasificacion de texto mediante prompting few-shot: se puede emplear para etiquetar documentos en lotes pequenos cuando no se dispone de infraestructura para modelos mayores.
- Base para fine-tuning ligero: al estar bajo Apache 2.0 y tener 3B parametros, es candidato para ajustes con LoRA en tareas de dominio especifico antes de cuantizar de nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q8_0: aproximadamente 3,6-4,5 GB, incluyendo pesos y cache KV para contexto de 2048 tokens.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100; cualquier GPU con al menos 6 GB de VRAM puede ejecutarlo con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 6 GB o mas (GTX 1660 Super 6 GB, RTX 3050 8 GB, etc.). Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF (koboldcpp, llama-cpp-python). No es compatible directamente con vLLM ni TGI en su forma GGUF sin conversion previa a safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; dependera del hardware y de la longitud de contexto utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenLLaMA 3B v2 (este repo, Q8_0) | 3,43B | 2048 | Apache 2.0 | GGUF | Modelo base, sin instrucciones |
| OpenLLaMA 3B v2 (original) | 3,43B | 2048 | Apache 2.0 | Safetensors | Pesos en precision completa |
| Llama 2 7B | 6,74B | 4096 | Llama 2 Community License | Safetensors, GGUF | Mayor tamano y contexto; licencia mas restrictiva |
| TinyLlama 1.1B | 1,1B | 2048 | Apache 2.0 | Safetensors, GGUF | Menor y mas reciente, con version chat |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable y puede requerir prompting few-shot para tareas concretas.
- Riesgo elevado de alucinacion, especialmente en preguntas factuales, al no haber pasado por RLHF ni por tecnicas de mitigacion.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas no declarados; el corpus de entrenamiento es mayoritariamente ingles, por lo que el rendimiento en castellano sera previsiblemente bajo.
- Sesgos conocidos: no documentados en la model card, pero heredados de RefinedWeb, RedPajama y Starcoderdata, que contienen sesgos de genero, raza y dominio.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario asume la responsabilidad sobre el contenido generado.
- La cuantizacion Q8_0 introduce una degradacion minima pero no nula respecto a los pesos originales; para tareas sensibles conviene validar contra el modelo base.
- Repositorio de terceros: la conversion la ha realizado el usuario c41n3, no OpenLM Research; la trazabilidad depende de la herramienta GGUF-my-repo.
- No apto para produccion en tareas criticas sin evaluacion previa y sin capa de moderacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/c41n3/open_llama_3b_v2-Q8_0-GGUF
- Modelo base: https://huggingface.co/openlm-research/open_llama_3b_v2
- Herramienta GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Dataset RefinedWeb: https://huggingface.co/datasets/tiiuae/falcon-refinedweb
- Dataset Starcoderdata: https://huggingface.co/datasets/bigcode/starcoderdata
- Dataset RedPajama-Data-1T: https://huggingface.co/datasets/togethercomputer/RedPajama-Data-1T
