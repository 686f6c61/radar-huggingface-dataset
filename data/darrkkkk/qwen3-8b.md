# Darrkkkk/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal de tipo denso desarrollado por el equipo Qwen (Alibaba), parte de la tercera generación de la familia Qwen. Con 8.190.735.360 parámetros totales (6,95B sin contar los embeddings) y 36 capas, está diseñado para generación de texto, razonamiento, código y matemáticas, con soporte nativo de más de 100 idiomas y dialectos.

Su rasgo diferencial es la capacidad de alternar entre un modo de razonamiento (thinking mode) y un modo directo (non-thinking mode) dentro del mismo modelo, controlable mediante el parámetro `enable_thinking` en la plantilla de chat. Esto permite usar el mismo checkpoint tanto para tareas complejas de lógica como para diálogo general de baja latencia.

La versión publicada bajo el identificador Darrkkkk/Qwen3-8B es un fine-tune del modelo base Qwen/Qwen3-8B-Base, distribuido con licencia Apache 2.0 y pesos en formato safetensors. El repositorio ocupa 16,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 100 idiomas y dialectos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: 36 capas, 32 cabezas de atencion para Q y 8 para KV (GQA), 6,95B parametros no-embedding.

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con Grouped Query Attention (GQA), con 32 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria de la caché KV frente a atención multi-cabeza completa. El modelo tiene 36 capas y 8,2B parámetros totales, de los cuales 6,95B son no-embedding.

El entrenamiento combina una fase de preentrenamiento y una fase de post-entrenamiento. La model card indica mejoras en alineación con preferencias humanas, razonamiento, seguimiento de instrucciones y capacidades de agente, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas como RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del cambio entre modo thinking y non-thinking.

## Capacidades

- Generación de texto en modo conversacional y de completado.
- Razonamiento lógico y matemático en modo thinking, con etiquetas think que delimitan el contenido de razonamiento antes de la respuesta final.
- Generación de código y tareas de programación.
- Cambio entre modo thinking y non-thinking mediante `enable_thinking` en la plantilla de chat.
- Soporte de tool calling y function calling, con integración con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe: más de 100 idiomas y dialectos, con seguimiento de instrucciones y traducción.
- Alineación orientada a escritura creativa, role-playing y diálogos multi-turno.
- Contexto extensible a 131.072 tokens mediante YaRN.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para mantener el historial de una sesión larga sin perder el hilo.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para generar parches, explicar errores o invocar herramientas de análisis estático.
- Asistentes de razonamiento matemático: el modo thinking está pensado para problemas de lógica y matemáticas donde se requiere una cadena de razonamiento explícita antes de la respuesta.
- Agentes autónomos con herramientas externas: la combinación de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, bases de datos o servicios web.
- Traducción y atención multilingüe: con más de 100 idiomas soportados, es adecuado para sistemas de traducción automática o atención en varios idiomas desde un único checkpoint.
- Procesamiento de documentos largos: con la extensión YaRN a 131.072 tokens, puede resumir o extraer información de contratos, informes o expedientes extensos.
- Escritura creativa y role-playing: la alineación con preferencias humanas en diálogo multi-turno lo hace apto para generación de contenido narrativo o personajes conversacionales.
- Despliegue local en estaciones de trabajo: al ser un modelo de 8B con licencia Apache 2.0, puede ejecutarse en GPU de consumo mediante llama.cpp, Ollama o LM Studio para prototipado y uso offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 8,2B en fp16 requiere del orden de 16 GB de VRAM solo para pesos, más la caché KV; en cuantizaciones de 4 bits el requisito baja aproximadamente a 5-6 GB, aunque estos valores no están confirmados en la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información; el tamaño de 8B es compatible en principio con GPU de consumo de gama alta, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: SGLang (>=0.4.6.post1), vLLM (>=0.8.5), Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers, según la model card. También es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible elaborar una comparativa cuantitativa fiable. Como referencia estructural, el propio Qwen3-8B se presenta en su model card como superador de QwQ-32B en modo thinking y de Qwen2.5 instruct en modo non-thinking, pero no se aportan cifras que permitan verificar esa comparación.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información proporcionada.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo generativo, existe riesgo de contenido factualmente incorrecto.
- Limitaciones de contexto o idioma: el contexto nativo es de 32.768 tokens; la extensión a 131.072 requiere configurar YaRN. El soporte multilingüe se declara para más de 100 idiomas, pero no se especifica el nivel de calidad por idioma.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con atribución y aviso de licencia. La model card enlaza a la licencia del modelo original Qwen/Qwen3-8B.
- Caveats para producción: en modo thinking se recomienda Temperature=0.6, TopP=0.95, TopK=20 y MinP=0; la model card advierte explícitamente de no usar decodificación greedy porque puede degradar el rendimiento y provocar repeticiones infinitas. Se requiere transformers >= 4.51.0 para evitar el error `KeyError: 'qwen3'`.
- El repositorio Darrkkkk/Qwen3-8B es un fine-tune de terceros con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publicada de su calidad frente al modelo original Qwen/Qwen3-8B.
- No se dispone de información sobre el dataset de fine-tune ni sobre posibles sesgos introducidos en ese proceso.

## Enlaces

- Hugging Face: https://huggingface.co/Darrkkkk/Qwen3-8B
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat: https://chat.qwen.ai/
- Documentación SGLang (modos thinking/non-thinking): https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Documentación vLLM (modos thinking/non-thinking): https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
