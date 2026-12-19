# mlx-community/Gemma-SEA-LION-v5-E2B-4bit

## Resumen

Gemma-SEA-LION-v5-E2B-4bit es una cuantización de 4 bits en formato MLX del modelo aisingapore/Gemma-SEA-LION-v5-E2B, desarrollado por AI Singapore. El modelo original es un modelo multimodal (pipeline any-to-any) basado en la arquitectura Gemma 4, con 2.3B parámetros efectivos y 5.1B totales, y una ventana de contexto de 128K tokens. Esta conversión, publicada por mlx-community y atribuida a @ridloabelian, está pensada para inferencia local en Apple Silicon (M1-M4) mediante la librería mlx-vlm.

El modelo está especializado en el sudeste asiático: cubre inglés, chino, birmano, indonesio, filipino, malayo, tamil, tailandés y vietnamita. Su relevancia radica en ofrecer capacidades multilingües regionales con un peso en disco de aproximadamente 3.31 GB en safetensors, lo que permite ejecutarlo en portátiles con memoria unificada de Apple sin depender de la nube.

La cuantización es afín de 4 bits con group_size=64, e incluye checksums SHA-256 y un registro de smoke test para verificación de integridad. La licencia del modelo base y de esta conversión es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (multimodal any-to-any) |
| Parametros totales | 5.1B (modelo base) |
| Parametros activos | 2.3B efectivos (modelo base) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4-bit afín MLX (group_size=64) |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base aisingapore/Gemma-SEA-LION-v5-E2B se construye sobre la arquitectura Gemma 4, un transformer multimodal con pipeline any-to-any, lo que implica capacidad de procesar y generar distintas modalidades de entrada y salida. El modelo declara 2.3B parámetros efectivos sobre 5.1B totales, lo que sugiere un diseño con activación parcial (tipo MoE o similar), aunque la model card no detalla la composición exacta de expertos ni el mecanismo de enrutamiento.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La model card de esta conversión tampoco documenta innovaciones técnicas adicionales más allá de la cuantización MLX con mlx-vlm y el group_size=64. El proceso de conversión se verificó con checksums SHA-256 y un smoke test ejecutado en un host Linux tras la cuantización.

## Capacidades

- Generación de texto multimodal (pipeline any-to-any): el modelo base acepta y produce distintas modalidades, aunque la model card de la conversión no detalla qué modalidades concretas (visión, audio) están activas.
- Razonamiento y generación de texto en nueve idiomas, con especial foco en lenguas del sudeste asiático (indonesio, malayo, filipino, tailandés, vietnamita, birmano, tamil) además de inglés y chino.
- Capacidad de contexto largo: 128K tokens en el modelo base, adecuada para documentos extensos y conversaciones multi-turno.
- Inferencia local en Apple Silicon mediante mlx-vlm, con soporte de cuantización 4-bit para reducir huella de memoria.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, modo de razonamiento (etiquetas think) ni capacidades de agentes multi-paso.

## Casos de uso

- Asistente multilingüe regional en portátiles Apple: el modelo puede gestionar conversaciones en indonesio, malayo, filipino, tailandés o vietnamita con una ventana de 128K tokens, ejecutándose íntegramente en local con ~3.31 GB de pesos, lo que es adecuado para usuarios que necesitan privacidad y funcionamiento offline.
- Procesamiento de documentos largos en lenguas del sudeste asiático: gracias al contexto de 128K tokens, puede resumir o extraer información de contratos, informes o artículos extensos en indonesio o malayo sin truncar el contenido.
- Traducción y adaptación local entre inglés, chino y lenguas regionales: el modelo cubre nueve idiomas, por lo que sirve para tareas de traducción asistida en flujos de trabajo que no pueden enviar datos a servicios en la nube.
- Atención al cliente automatizada en mercados del sudeste asiático: con soporte multi-turno y contexto largo, puede mantener conversaciones con historial extenso en indonesio, filipino o tailandés, desplegado en estaciones de trabajo Apple Silicon.
- Prototipado de aplicaciones any-to-any en investigación: al ser un modelo multimodal con pipeline any-to-any, es útil para experimentar con entradas y salidas de distinta modalidad en entornos de desarrollo locales.
- Evaluación y benchmarking de cuantizaciones MLX: el repositorio incluye checksums y smoke test, lo que lo convierte en un caso práctico para validar pipelines de cuantización 4-bit con mlx-vlm en Apple Silicon.
- Educación y demos offline: al caber en memoria unificada de un Mac con 8-16 GB, permite demostrar capacidades de IA generativa multilingüe sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 3.6 GB y los safetensors en disco ~3.31 GB; en inferencia se requiere memoria adicional para el contexto y los estados intermedios, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M1, M2, M3 y M4 (la model card indica compatibilidad M1-M4); no se documenta soporte para GPU NVIDIA en esta conversión MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o superior; no está pensado para GPUs NVIDIA consumer.
- Opciones de despliegue: mlx-vlm (librería indicada en la model card); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SEA-LION-v5-E2B-4bit (esta ficha) | 2.3B efectivos / 5.1B totales | 128K | MIT | safetensors MLX 4-bit | Hugging Face, mlx-community |
| aisingapore/Gemma-SEA-LION-v5-E2B (base) | 2.3B efectivos / 5.1B totales | 128K | MIT | safetensors (sin cuantizar) | Hugging Face, aisingapore |
| Otras cuantizaciones MLX de modelos SEA/indonesios de @ridloabelian | no disponible | no disponible | no disponible | MLX | colección Local LLM & Edge Quantization |

La comparativa se limita al modelo base y a la colección de cuantizaciones del mismo contribuidor, ya que la información proporcionada no incluye datos de rendimiento ni de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con foco en el sudeste asiático, el rendimiento puede ser desigual entre los nueve idiomas declarados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni tasas de alucinación para esta cuantización ni para el modelo base en la información disponible.
- Limitaciones de contexto o idioma: aunque el contexto es de 128K tokens en el modelo base, la cuantización 4-bit puede degradar ligeramente la calidad respecto al modelo sin cuantizar; no se documenta el impacto medido.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; los pesos y capacidades subyacentes pertenecen a AI Singapore.
- Caveats para producción: esta conversión está orientada exclusivamente a Apple Silicon vía MLX; no se documenta soporte para servidores NVIDIA ni para frameworks de servicio como vLLM o TGI. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria extensa. La model card indica que el recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/Gemma-SEA-LION-v5-E2B-4bit
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- Perfil del contribuidor: https://huggingface.co/ridloabelian
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization
