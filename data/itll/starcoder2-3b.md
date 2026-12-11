# ITLL/starcoder2-3b

## Resumen

StarCoder2-3b es un modelo de lenguaje especializado en código, desarrollado por el equipo de BigCode (colaboración entre Hugging Face y ServiceNow) y publicado en este repositorio por el usuario ITLL como réplica del checkpoint oficial. Con 3.030 millones de parámetros, se entrenó sobre 17 lenguajes de programación extraídos de The Stack v2, aplicando filtrado de licencias permisivas y respetando las solicitudes de exclusión (opt-out) de los autores originales.

El modelo emplea una arquitectura transformer decoder-only con Grouped Query Attention, una ventana de contexto de 16.384 tokens y atención de ventana deslizante de 4.096 tokens. Se entrenó con el objetivo Fill-in-the-Middle sobre más de 3 billones de tokens, lo que lo hace especialmente adecuado para tareas de autocompletado de código en editores y pipelines de generación asistida.

Su relevancia actual radica en que ofrece un equilibrio entre tamaño reducido (apto para GPU de consumo) y capacidades de código competitivas, con una licencia OpenRAIL-M que permite uso comercial bajo condiciones. No es un modelo instruccional: está pensado como base para fine-tuning o para generación de código por continuación de contexto, no para seguir órdenes en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA) y sliding window attention |
| Parametros totales | 3.030.371.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana deslizante de 4.096) |
| Tipos de cuantizacion | int8 y int4 vía bitsandbytes; bfloat16 y float16 en precisión completa; GGUF no disponible en el repo |
| Idiomas soportados | 17 lenguajes de programación (no se detalla la lista completa); lenguaje natural no especificado |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (repo de 12,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only de la familia StarCoder2, con Grouped Query Attention para reducir el coste de memoria de la caché KV y atención de ventana deslizante de 4.096 tokens dentro de una ventana total de 16.384. Se entrenó con el objetivo Fill-in-the-Middle (FIM), lo que permite al modelo rellenar huecos en código existente además de continuar secuencias, una capacidad clave para autocompletado en IDE.

El preentrenamiento utilizó más de 3 billones de tokens de The Stack v2, filtrando por licencias permisivas y código sin licencia, y excluyendo repositorios con opt-out. El dataset incluye 17 lenguajes de programación y fuentes adicionales como Arxiv y Wikipedia. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste instruccional; de hecho, la model card indica explícitamente que no es un modelo instruccional.

## Capacidades

- Generación de código en 17 lenguajes de programación mediante continuación de contexto.
- Relleno de código (Fill-in-the-Middle) para autocompletado en editores.
- Razonamiento sobre código y resolución de problemas de programación (CruxEval-I, DS-1000).
- Razonamiento matemático asistido por programa (GSM8K con PAL).
- Generación y edición de código a nivel de repositorio (RepoBench-v1.1).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso instruccional.
- Capacidades multilingües limitadas a lenguajes de programación; el comportamiento en lenguaje natural no está documentado.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Autocompletado en IDE: el modelo puede rellenar funciones y bloques de código mediante FIM, integrándose en extensiones de editor que envían el contexto previo y posterior al cursor y reciben el hueco completado. Su ventana de 16.384 tokens permite incluir archivos completos como contexto.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede continuar con casos de prueba plausibles, útil en pipelines de CI para generar esqueletos de tests que luego se revisan manualmente.
- Documentación automática de funciones: a partir de una firma y cuerpo de función, el modelo puede generar docstrings y comentarios siguiendo el estilo del repositorio, aprovechando su entrenamiento en código real de GitHub.
- Migración y traducción entre lenguajes: con ejemplos few-shot en el prompt, el modelo puede traducir fragmentos entre lenguajes de programación de su conjunto de entrenamiento, útil en tareas de refactorización acotadas.
- Asistente de code review: el modelo puede señalar patrones sospechosos o proponer correcciones al continuar un diff, integrándose en herramientas de revisión como paso previo a la revisión humana.
- Generación de scripts de análisis de datos: su rendimiento en DS-1000 (25% pass@1) lo hace viable para generar código de manipulación de datos con librerías científicas, siempre con validación posterior.
- Fine-tuning para dominios específicos: al ser un modelo base de 3B, es adecuado para ajuste supervisado sobre código propietario de una organización, con requisitos de hardware moderados.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 32,7 |
| DS-1000 | pass@1 | 25,0 |
| GSM8K (PAL) | accuracy | 27,7 |
| HumanEval+ | pass@1 | 27,4 |
| HumanEval | pass@1 | 31,7 |
| RepoBench-v1.1 | edit-similarity | 71,19 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- Memoria en precisión completa (float32): aproximadamente 12.624 MB según la model card.
- Memoria en bfloat16: aproximadamente 6.312 MB.
- Memoria en int8 (bitsandbytes): aproximadamente 3.434 MB.
- Memoria en int4 (bitsandbytes): aproximadamente 1.995 MB.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16, y en 4-6 GB con cuantización int4.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 para despliegue en producción con mayor throughput.
- Opciones de despliegue: transformers con accelerate, text-generation-inference (TGI), vLLM; llama.cpp/Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StarCoder2-3b (este) | 3,03B | 16.384 | 31,7 | bigcode-openrail-m | Hugging Face |
| StarCoder2-7b | 7B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| StarCoder2-15b | 15B | 16.384 | no disponible en esta ficha | bigcode-openrail-m | Hugging Face |
| CodeLlama-7b | 7B | 16.384 | no disponible en esta ficha | Llama 2 | Hugging Face |

La comparativa se limita a la familia StarCoder2 y alternativas de código de tamaño similar; los datos de benchmarks de los modelos alternativos no están incluidos en la información proporcionada y no se inventan aquí.

## Limitaciones y advertencias

- No es un modelo instruccional: las órdenes en lenguaje natural no funcionan bien; requiere prompts de continuación o few-shot.
- Riesgo de reproducción literal de código del dataset de entrenamiento, con posibles obligaciones de atribución derivadas de la licencia del código original; se recomienda usar el índice de búsqueda de BigCode para identificar procedencia.
- Sesgos potenciales heredados del código de GitHub, incluyendo sesgos de estilo, lenguaje y prácticas de programación.
- Riesgo de alucinación en APIs, funciones y librerías inexistentes o desactualizadas.
- Cobertura limitada a 17 lenguajes de programación; el comportamiento en otros lenguajes no está garantizado.
- La licencia bigcode-openrail-m impone restricciones de uso (cláusulas de uso aceptable) que deben revisarse antes de un despliegue comercial.
- El repositorio ITLL/starcoder2-3b tiene 0 descargas y 0 likes, y fue creado en 2026; se recomienda verificar la integridad de los pesos frente al checkpoint oficial bigcode/starcoder2-3b.
- No se documentan capacidades de tool calling, agentes ni instrucciones multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ITLL/starcoder2-3b
- Checkpoint oficial: https://huggingface.co/bigcode/starcoder2-3b
- Web del proyecto: https://bigcode-project.org
- Paper StarCoder2: https://huggingface.co/papers/2402.19173
- Paper Grouped Query Attention: https://arxiv.org/abs/2305.13245
- Paper contexto largo: https://arxiv.org/abs/2205.14135
- Paper sliding window attention: https://arxiv.org/abs/2004.05150v2
- Paper Fill-in-the-Middle: https://arxiv.org/abs/2207.14255
- Dataset The Stack v2: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Índice de búsqueda del dataset: https://huggingface.co/spaces/bigcode/search-v2
- Contacto: contact@bigcode-project.org
