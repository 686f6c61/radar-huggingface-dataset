# huangxiao39/Llama-3.2-3B-Instruct

## Resumen

Llama-3.2-3B-Instruct es la versión de 3.210 millones de parámetros de la familia Llama 3.2 de Meta, publicada el 25 de septiembre de 2024. Se trata de un modelo de lenguaje autorregresivo de tipo transformer, ajustado con supervisión (SFT) y RLHF para conversación multilingüe, con una ventana de contexto de hasta 128.000 tokens en la versión de texto completo y 8.000 tokens en las variantes cuantizadas.

El repositorio `huangxiao39/Llama-3.2-3B-Instruct` es una réplica no modificada de los pesos BF16 originales de Meta, con el tokenizador y la configuración de generación, verificados mediante SHA-256 contra la publicación de ModelScope. No es un modelo nuevo ni afinado: es una redistribución del checkpoint oficial con licencia Llama 3.2 Community License.

Su relevancia práctica radica en que ofrece un modelo de 3B parámetros con contexto muy largo, soporte oficial para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) y capacidad de ejecutarse en GPUs de consumo, lo que lo convierte en una opción viable para asistentes locales, aplicaciones de borde y prototipado rápido sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y embeddings compartidos |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (versión texto completo); 8.000 tokens en variantes cuantizadas |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos del repo están en BF16) |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español, tailandés (oficiales); entrenado en una colección más amplia |
| Licencia | Llama 3.2 Community License (licencia comercial personalizada) |
| Formato de pesos | Safetensors (BF16, dos shards); también disponible en PyTorch original |
| Fecha de publicación | 25 de septiembre de 2024 |
| Corte de conocimiento | Diciembre de 2023 |
| Tokens de entrenamiento | Hasta 9 billones (9T) |
| Modalidades | Entrada: texto; salida: texto y código |

## Arquitectura y entrenamiento

Llama 3.2 3B Instruct emplea una arquitectura transformer autorregresiva optimizada con Grouped-Query Attention (GQA), que reduce el coste de inferencia en secuencias largas al compartir cabezas de clave y valor entre grupos de cabezas de consulta. El modelo también utiliza embeddings compartidos entre la capa de entrada y la de salida, lo que reduce el número de parámetros efectivos.

El entrenamiento se realizó sobre una mezcla nueva de datos públicos en línea, con hasta 9 billones de tokens y un corte de conocimiento en diciembre de 2023. La alineación se llevó a cabo en dos fases: ajuste supervisado (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF), orientados a mejorar la utilidad y la seguridad de las respuestas. Meta empleó bibliotecas de entrenamiento propias y su clúster de GPUs para el preentrenamiento.

El modelo está optimizado para casos de uso conversacionales multilingües, incluidas tareas de recuperación aumentada (RAG) y resumen, y es la base sobre la que se construyen las variantes cuantizadas de 1B y 3B para despliegue en dispositivos.

## Capacidades

- Generación de texto y conversación multi-turno en ocho idiomas oficiales.
- Razonamiento y resolución de problemas de complejidad media, adecuado para un modelo de 3B.
- Generación de código y texto técnico.
- Soporte de aplicaciones agénticas: recuperación de conocimiento, resumen y reescritura de consultas y prompts.
- Uso como asistente de escritura en aplicaciones móviles o de borde.
- Capacidad de ajuste fino para tareas adicionales de generación de lenguaje natural.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta explícitamente soporte de tool calling o function calling en la model card proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con hasta 128.000 tokens de contexto, lo que permite mantener conversaciones largas con historial extenso sin truncar, ejecutándose en una GPU de consumo.
- Recuperación aumentada (RAG) sobre documentación técnica: con 128k de contexto, se pueden inyectar varios documentos completos en el prompt y pedir resúmenes o respuestas citadas, reduciendo la necesidad de pipelines de recuperación complejos.
- Reescritura de consultas y prompts: Meta lo orienta explícitamente a la reescritura de queries, útil en sistemas de búsqueda donde se normaliza la pregunta del usuario antes de consultar un índice.
- Asistente de escritura en aplicaciones móviles: al ser un modelo de 3B, puede cuantizarse y desplegarse en dispositivos con recursos limitados para autocompletado, corrección y generación de borradores.
- Generación de código en herramientas de desarrollo: puede integrarse en extensiones de editor para sugerencias de código y explicaciones, aunque su tamaño limita la complejidad de las tareas frente a modelos mayores.
- Chatbot de atención al cliente multilingüe: el soporte oficial de ocho idiomas permite atender usuarios en español, inglés, alemán, francés, italiano, portugués, hindi y tailandés con un único modelo.
- Resumen automático de documentos largos: la ventana de 128k tokens permite resumir informes, actas o hilos de correo extensos en una sola pasada.
- Prototipado e investigación: al ser un checkpoint BF16 verificado y redistribuido, sirve como base reproducible para experimentos de ajuste fino y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica de forma genérica que los modelos Llama 3.2 superan a muchos modelos de chat open source y cerrados en benchmarks industriales comunes, pero no incluye tablas con cifras concretas (MMLU, HumanEval, GSM8K u otros) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,4 GB solo para pesos, más overhead de KV cache; en la práctica se recomiendan 8-10 GB para contextos moderados.
- VRAM en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones habituales para un modelo de 3,2B, no confirmadas en la documentación).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contextos largos; RTX 4090, RTX 3090 o RTX 4080 para uso local en BF16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; en cuantización 4 bits puede ejecutarse en GPUs de 4-6 GB e incluso en algunos dispositivos de borde.
- Opciones de despliegue: transformers (>= 4.43.0), text-generation-inference (TGI), vLLM, llama.cpp y Ollama (para formatos GGUF derivados), así como endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct (este repo) | 3,21B | 128k (8k en cuantizadas) | Llama 3.2 Community License | Hugging Face, ModelScope |
| Llama-3.2-1B-Instruct | 1,23B | 128k (8k en cuantizadas) | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | 3B (aprox.) | 32k (ampliable) | Apache 2.0 (según versión) | Hugging Face |
| Gemma 2 2B Instruct | 2B (aprox.) | 8k | Gemma Terms of Use | Hugging Face |

Nota: los datos de Qwen2.5 y Gemma 2 se incluyen como referencia de categoría; no provienen de la información proporcionada en esta búsqueda y deben verificarse en sus respectivas model cards. La comparativa de rendimiento entre estos modelos no está disponible en el material consultado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web, puede reproducir sesgos de género, etnia o idioma.
- Riesgo de alucinación: presente, especialmente en tareas de conocimiento factual y con contextos muy largos donde la atención puede degradarse.
- Limitaciones de contexto: la ventana de 128k aplica a la versión de texto completo; las variantes cuantizadas reducen el contexto a 8k tokens, lo que debe tenerse en cuenta al elegir el checkpoint.
- Limitaciones de idioma: solo ocho idiomas están oficialmente soportados; el uso en otros idiomas queda fuera del alcance declarado y puede producir resultados de menor calidad.
- Restricciones de licencia: la Llama 3.2 Community License es una licencia comercial personalizada con una política de uso aceptable (Acceptable Use Policy); es necesario revisar sus términos antes de uso comercial, especialmente en despliegues con más de 700 millones de usuarios mensuales.
- Caveats para producción: el modelo es estático (entrenado con un dataset offline, corte diciembre de 2023); no hay actualizaciones automáticas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su mantenimiento y procedencia deben verificarse frente al repositorio oficial de Meta.
- El repositorio no incluye el checkpoint en formato original; solo los dos shards Safetensors en BF16.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huangxiao39/Llama-3.2-3B-Instruct
- Modelo oficial de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Publicación en ModelScope: https://modelscope.cn/models/LLM-Research/Llama-3.2-3B-Instruct
- Licencia Llama 3.2 Community License: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio llama-models: https://github.com/meta-llama/llama-models
- Recetas de uso de Llama: https://github.com/meta-llama/llama-recipes
- Recetas de Hugging Face para Llama: https://github.com/huggingface/huggingface-llama-recipes
- Papers referenciados en los tags: arxiv:2204.05149 y arxiv:2405.16406
