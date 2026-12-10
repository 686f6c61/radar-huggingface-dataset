# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Este repositorio contiene una redistribución en formato GGUF del modelo Qwen2.5-0.5B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Se trata de un modelo de lenguaje causal de tipo transformer, instruction-tuned, con 494 millones de parámetros totales (0,36B no correspondientes a embeddings) y una longitud de contexto completa de 32.768 tokens con generación de hasta 8.192 tokens. El modelo original forma parte de la familia Qwen2.5, publicada en septiembre de 2024, que abarca desde 0,5 hasta 72 mil millones de parámetros.

La relevancia de esta ficha concreta es doble. Por un lado, el modelo subyacente es una opción ligera para tareas de chat y generación de texto en entornos con recursos limitados, con soporte de cuantización amplio y licencia Apache 2.0. Por otro, el repositorio lo publica la organización ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), que según su propia model card no ha entrenado, ajustado ni evaluado el modelo: se limita a replicar los pesos del repositorio oficial de Qwen y a añadir dos ficheros GGUF propios (`qwen2.5-0.5b-instruct-fp16-conv.gguf` y `qwen2.5-0.5b-instruct-q4_k_m-conv.gguf`) que no provienen del repositorio fuente. Esta distinción es importante para trazabilidad y reproducibilidad.

El modelo resuelve el problema de disponer de un LLM conversacional muy pequeño, cuantizable y ejecutable en CPU o GPU de gama baja, con soporte declarado de más de 29 idiomas en la familia original (aunque este repositorio concreto declara únicamente `en`). Es relevante ahora porque los GGUF de modelos sub-1B permiten desplegar asistentes locales sin infraestructura dedicada, y porque la licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atención GQA con sesgo QKV y embeddings atados |
| Parametros totales | 494.032.768 (0,49B); 0,36B no correspondientes a embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens; generación de hasta 8.192 tokens |
| Tipos de cuantizacion | q2_K, q3_K_M, q4_0, q4_K_M, q5_0, q5_K_M, q6_K, q8_0 (según model card del origen); el repositorio añade fp16-conv y q4_k_m-conv |
| Idiomas soportados | El repositorio declara `en`; la familia Qwen2.5 declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base original en safetensors |
| Capas | 24 |
| Cabezas de atención | 14 para Q y 2 para KV (GQA) |
| Tamaño del repositorio | 6,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 24 capas, normalización RMSNorm, activación SwiGLU, embeddings atados entre entrada y salida, y atención con query-key-value bias. Emplea Grouped Query Attention con 14 cabezas de query y 2 de key/value, lo que reduce el coste de memoria de la caché KV en inferencia. La positional encoding es RoPE, lo que permite extender la ventana de contexto de forma relativamente sencilla. El tamaño no correspondiente a embeddings es de 0,36B, lo que indica que una fracción relevante del total (aproximadamente 0,13B) corresponde a la matriz de embeddings, coherente con un vocabulario multilingüe amplio.

Según la model card del modelo fuente, el entrenamiento incluye una fase de preentrenamiento y otra de post-entrenamiento (instruction tuning). La familia Qwen2.5 se presenta como una mejora sobre Qwen2 con más conocimiento, mejores capacidades de código y matemáticas gracias a modelos expertos especializados en esos dominios, mejor seguimiento de instrucciones, generación de textos largos (más de 8K tokens), comprensión de datos estructurados como tablas y generación de salidas JSON, además de mayor robustez frente a la diversidad de system prompts. No se detalla en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran en el blog y la documentación oficiales de Qwen, no en esta ficha. El repositorio de ExclusiveMoviesOfficial no introduce ningún cambio de entrenamiento: los pesos son byte-idénticos a los del repositorio oficial de Qwen según su verificación sha256 de 10 ficheros.

## Capacidades

- Generación de texto conversacional multi-turno con rol de asistente.
- Razonamiento básico y respuesta a instrucciones, con mejoras declaradas en seguimiento de instrucciones respecto a Qwen2.
- Generación de código y matemáticas, con mejoras atribuidas a modelos expertos especializados en la familia Qwen2.5.
- Generación de textos largos de más de 8K tokens.
- Comprensión y generación de datos estructurados, incluyendo tablas y salidas en JSON.
- Mayor resiliencia frente a system prompts diversos, útil para role-play y condicionamiento de chatbots.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidades multilingües declaradas en la familia (más de 29 idiomas); el repositorio concreto declara solo inglés.
- Tool calling / function calling: no disponible en la información proporcionada para este tamaño concreto.
- Modo thinking explícito: no disponible.
- Visión y audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Asistente conversacional local en dispositivos de gama baja: el modelo cabe en CPU y en GPUs consumer con cuantizaciones q4_K_M o q5_K_M, lo que permite desplegar un chatbot en un portátil o en una Raspberry Pi con llama.cpp y obtener respuestas en tiempo razonable para un modelo de 0,5B.
- Clasificación y extracción de información estructurada: su capacidad declarada para generar JSON y entender tablas lo hace adecuado para tareas de parsing de documentos, etiquetado de textos y extracción de campos en pipelines de datos donde no se requiere un modelo grande.
- Generación de borradores y resúmenes cortos: para resumir correos, tickets o notas breves en inglés, con la ventaja de que el coste por token es mínimo y se puede ejecutar en local sin enviar datos a terceros.
- Prototipado rápido de aplicaciones de chat: al ser un GGUF con licencia Apache 2.0, sirve para validar prompts, flujos de conversation y formatos de system prompt antes de escalar a modelos mayores de la misma familia, manteniendo compatibilidad de tokenizador y formato de chat.
- Filtrado y preprocesado en pipelines de datos: puede usarse como modelo auxiliar para clasificar, reformatear o enriquecer registros antes de pasarlos a un modelo mayor, reduciendo coste computacional en la etapa de triaje.
- Educación y experimentación: su tamaño reducido y su disponibilidad en múltiples cuantizaciones lo hacen útil para enseñar conceptos de inferencia, cuantización y despliegue de LLM en cursos y talleres, sin necesidad de hardware dedicado.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local y no requerir llamadas a API externas, encaja en escenarios donde los datos no pueden salir de la infraestructura del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio concreto. La model card del modelo fuente remite al blog de Qwen2.5 y a la documentación de cuantización para los resultados detallados, pero no incluye cifras numéricas en el texto proporcionado, por lo que no se presentan tablas de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización q4_K_M, aproximadamente 0,4-0,5 GB de pesos más la caché KV; con q8_0, alrededor de 0,6-0,7 GB; en fp16, cerca de 1 GB. La caché KV para 32.768 tokens con 24 capas y 2 cabezas KV es moderada pero no despreciable, por lo que contextos muy largos incrementan el uso de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar el modelo en cuantizaciones bajas; RTX 3060, RTX 4060, RTX 4090, A100 y H100 lo ejecutan sin problema, aunque para este tamaño las GPUs de gama alta están sobredimensionadas.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (recomendado por la model card), Ollama, vLLM (soporte GGUF limitado), TGI con adaptadores, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card remite a la página de speed benchmark de Qwen para cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este, redistribuido) | 0,49B | 32.768 | Apache 2.0 | GGUF | Base de la comparativa; multilingüe en la familia, repo declara `en` |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Misma familia, mayor capacidad a costa de más memoria |
| Llama 3.2 1B Instruct | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Contexto mayor, licencia con restricciones de uso comercial |
| SmolLM2-360M-Instruct | 0,36B | 8K | Apache 2.0 | safetensors, GGUF | Alternativa aún más pequeña, contexto menor |

La comparativa se limita a datos estructurales; no se dispone de resultados de benchmarks en la información proporcionada para establecer comparaciones de rendimiento numéricas.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada; como todo LLM entrenado con datos web, es probable que herede sesgos de género, raza, idioma y cultura, pero no hay documentación específica en esta ficha.
- Riesgo de alucinación: alto en un modelo de 0,5B; la capacidad de razonamiento y de verificación factual es limitada, por lo que no debe usarse como fuente de verdad sin verificación externa.
- Limitaciones de contexto e idioma: aunque la familia declara 32.768 tokens de contexto y más de 29 idiomas, el repositorio concreto declara únicamente inglés; el rendimiento en otros idiomas puede degradarse notablemente y no está garantizado por el publicador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el publicador de este repositorio no es el autor original y no ofrece garantías sobre los ficheros añadidos (`fp16-conv` y `q4_k_m-conv`), cuya procedencia y proceso de conversión no se documentan en detalle.
- Caveat de producción: al ser una redistribución, conviene verificar la integridad de los pesos y preferir el repositorio oficial de Qwen para despliegues críticos; el publicador indica que los ficheros compartidos son byte-idénticos, pero los ficheros añadidos no provienen del origen.
- Capacidad de tool calling y agentes: no documentada para este tamaño; no debe asumirse su disponibilidad en producción sin validación previa.
- Contexto largo: aunque se declaran 32.768 tokens, el rendimiento en ventanas muy largas en un modelo de 0,5B suele degradarse; se recomienda validar con datos propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio oficial del modelo fuente: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base en safetensors: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Guía de llama.cpp para Qwen: https://qwen.readthedocs.io/en/latest/run_locally/llama.cpp.html
- Benchmarks de cuantización: https://qwen.readthedocs.io/en/latest/benchmark/quantization_benchmark.html
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Fichero de procedencia del publicador: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct-GGUF/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
