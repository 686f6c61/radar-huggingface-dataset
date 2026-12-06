# aisingapore/Qwen-SEA-LION-v5-9B-INT4

## Resumen

Qwen-SEA-LION-v5-9B-INT4 es la version cuantizada a 4 bits del modelo Qwen-SEA-LION-v5-9B, desarrollado por el AI Products Pillar de AI Singapore con financiacion del National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una coleccion de modelos de lenguaje disenada especificamente para dar cobertura a las lenguas del sudeste asiatico, una region historicamente infrarrepresentada en los grandes modelos genericos.

El modelo parte de la arquitectura Qwen 3.5 de 9B parametros (9.409.813.744 en total segun los pesos en safetensors), un transformer causal con codificador de vision, y anade capacidades multilingues sobre birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita. Mantiene una ventana de contexto de 262.144 tokens y soporta entrada de imagen y video, ademas de tool calling y modo de razonamiento explicito.

La relevancia de esta variante INT4 reside en el ahorro de memoria: los pesos ocupan 10,0 GB frente a los 19,3 GB del modelo BF16, lo que facilita su despliegue en GPUs de gama alta para consumidores y reduce el coste por instancia en produccion. La cuantizacion se realizo con llm-compressor y GPTQ simetrico con tamano de grupo 32, calibrado sobre datos de instrucciones del sudeste asiatico, manteniendo en BF16 las capas de atencion, el codificador de vision y la cabeza de prediccion multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision (Qwen 3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT4 (GPTQ simetrico, grupo 32) en capas lineales; BF16 en atencion, vision y MTP |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repo | 10,1 GB |
| Modelo base | aisingapore/Qwen-SEA-LION-v5-9B |
| Herramienta de cuantizacion | llm-compressor |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen 3.5 de 9B: un transformer causal con atencion completa, codificador de vision para entrada de imagen y video, y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa y mejora el throughput en inferencia. Esta variante INT4 no modifica la arquitectura ni el tokenizador ni la plantilla de chat; solo cuantiza la mayoria de las capas lineales a pesos enteros de 4 bits mediante GPTQ simetrico con tamano de grupo 32, usando llm-compressor como herramienta y calibrando con datos de instrucciones del sudeste asiatico. Las capas de auto-atencion, el codificador de vision y la cabeza MTP permanecen en BF16 para preservar la calidad en tareas multimodales y de razonamiento.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card remite a la ficha de aisingapore/Qwen-SEA-LION-v5-9B para los detalles del entrenamiento original. Tampoco se especifica el proceso de alineacion de seguridad: la propia model card declara explicitamente que el modelo no ha sido alineado para seguridad.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Modo de razonamiento explicito (thinking) habilitado por defecto; se desactiva con `enable_thinking: False` en `chat_template_kwargs`. La model card menciona etiquetas think para separar el razonamiento de la respuesta final.
- Entrada multimodal: imagen y video, gracias al codificador de vision integrado (pipeline image-text-to-text).
- Tool calling y function calling, con parsers dedicados en vLLM (`qwen3_coder`) y SGLang.
- Soporte de agentes y razonamiento multi-paso, incluyendo razonamiento sobre resultados de herramientas.
- Capacidades multilingues en birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Compatible con endpoints OpenAI (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente en el sudeste asiatico: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, tailandes o vietnamita con contexto largo, lo que permite mantener historiales extensos de cliente sin truncar informacion relevante.
- Tramitacion documental con imagenes: al aceptar entrada image-text-to-text, puede procesar facturas, formularios aduaneros o albaranes escaneados y extraer campos estructurados en la lengua local del operador.
- Logistica y comercio internacional: como muestra la propia model card con el ejemplo del envio de durian congelado de Medan a Singapur, el modelo puede razonar sobre documentacion de exportacion, tiempos de transito y riesgos de cadena de frio en la region.
- Asistentes de codigo con tool calling: integrado en pipelines de CI/CD mediante vLLM o SGLang con `--enable-auto-tool-choice`, puede invocar funciones de build, test o despliegue y razonar sobre los resultados.
- Analisis de video para monitorizacion: la entrada de video permite tareas de descripcion, resumen o deteccion de eventos en flujos de camaras, util en seguridad urbana o inspeccion industrial.
- Traduccion y localizacion entre lenguas SEA: con cobertura de nueve idiomas, puede usarse para traducir documentacion tecnica o contenido de producto entre ingles, chino y las lenguas del sudeste asiatico.
- Educacion y tutoria multilingue: el modo thinking permite generar explicaciones paso a paso en la lengua del estudiante, util para plataformas educativas en la region.
- Investigacion en linguistica computacional: al ser MIT y con pesos abiertos, sirve como base para fine-tuning en lenguas de bajos recursos del sudeste asiatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB solo para pesos en INT4; con cache KV para contexto largo, se recomienda al menos 16-24 GB para contextos moderados y 40-80 GB para aprovechar la ventana completa de 262.144 tokens.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para produccion con contexto largo; RTX 4090 24 GB o RTX 5090 para contextos mas cortos.
- Cabe en GPU de consumidor: si, en RTX 4090 24 GB y RTX 5090, con margen limitado para contexto extendido; en GPUs de 16 GB puede requerir reducir la ventana o usar offloading.
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3` y `--tool-call-parser qwen3_coder`), SGLang (mismos parsers), y la variante GGUF del modelo base para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la cuantizacion INT4 y la cabeza MTP deberian mejorar el throughput frente al BF16, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-9B-INT4 | 9,4 B | 262.144 | MIT | safetensors INT4 | Variante cuantizada, pesos 10,0 GB |
| Qwen-SEA-LION-v5-9B (BF16) | 9,4 B | 262.144 | MIT | safetensors BF16 | Modelo base sin cuantizar, pesos 19,3 GB |
| Qwen-SEA-LION-v5-9B-FP8 | 9,4 B | 262.144 | MIT | safetensors FP8 | Cuantizacion de 8 bits, mas precision que INT4 |
| Qwen-SEA-LION-v5-9B-GGUF | 9,4 B | 262.144 | MIT | GGUF | Para llama.cpp y Ollama |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion antes de exponerlo a usuarios finales.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas factuales sobre legislacion, medicina o finanzas locales.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente al BF16 en tareas de razonamiento complejo y matematicas; conviene validar en el dominio concreto antes de produccion.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento fuera de ellos no esta garantizado.
- El contexto de 262.144 tokens exige una gestion cuidadosa de la cache KV; en GPUs de consumo puede no ser alcanzable en la practica.
- Aunque la licencia es MIT, el modelo base Qwen 3.5 puede arrastrar condiciones adicionales; conviene revisar la ficha del modelo base antes de un uso comercial a gran escala.
- No se aportan datos de sesgos especificos ni de evaluaciones de robustez en la informacion disponible.
- El modelo se publico en noviembre de 2026 y cuenta con 81 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion aun muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-INT4
- Modelo base BF16: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B
- Variante FP8: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-FP8
- Variante GGUF: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio oficial SEA-LION: https://sea-lion.ai
- Modelo Qwen 3.5-9B original: https://huggingface.co/Qwen/Qwen3.5-9B
- Receta vLLM para Qwen3.5-9B: https://recipes.vllm.ai/Qwen/Qwen3.5-9B
- Cookbook SGLang para Qwen3.5: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen3.5
- Herramienta llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
