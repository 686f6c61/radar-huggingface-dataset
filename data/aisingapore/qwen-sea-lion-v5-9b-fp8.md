# aisingapore/Qwen-SEA-LION-v5-9B-FP8

## Resumen

Qwen-SEA-LION-v5-9B-FP8 es la version cuantizada en FP8 del modelo Qwen-SEA-LION-v5-9B, desarrollado por el pilar de productos de IA de AI Singapore con financiacion del National Research Foundation de Singapur. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), un conjunto de modelos disenados especificamente para las lenguas del sudeste asiatico. Este checkpoint parte de una arquitectura Qwen 3.5 de 9B parametros y anade cobertura linguistica regional para birmano, chino, ingles, indonesio, filipino, malayo, tamil, thai y vietnamita.

El modelo es multimodal (image-text-to-text): incorpora un codificador de vision junto a un transformer causal, con una ventana de contexto de 262.144 tokens. La variante FP8 reduce el peso de los pesos de 19,3 GB (BF16) a 12,4 GB, manteniendo las capas lineales en formato FP8 por bloques al estilo de las publicaciones oficiales de Qwen, mientras que el codificador de vision y la cabeza de prediccion multi-token (MTP) permanecen en BF16.

Su relevancia actual radica en que combina contexto largo, capacidades multimodales, tool calling y cobertura de nueve idiomas del sudeste asiatico bajo licencia MIT, lo que facilita su despliegue en produccion con vLLM o SGLang sin las restricciones de licencias mas cerradas. La cuantizacion FP8 lo hace viable en GPUs de gama alta con menos VRAM que la version BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision (familia Qwen 3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (capas lineales, formato block-wise); BF16 en vision encoder y cabeza MTP. Existen variantes INT4 y GGUF del modelo base |
| Idiomas soportados | Birmano, chino, ingles, indonesio, filipino, malayo, tamil, thai, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador de vision, derivado de la arquitectura Qwen 3.5 de 9B parametros. Incorpora una cabeza de prediccion multi-token (MTP), un mecanismo que permite predecir varios tokens por paso y que se asocia a tecnicas de decodificacion especulativa para acelerar la inferencia. La cuantizacion FP8 se aplico con llm-compressor de vLLM, afectando a la mayoria de las capas lineales en formato por bloques; el codificador de vision y la cabeza MTP se mantienen en BF16. El tokenizador y la plantilla de chat son identicos a los del modelo base.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base del que deriva esta version es aisingapore/Qwen-SEA-LION-v5-9B, cuya model card contiene los detalles completos del entrenamiento. La model card advierte explicitamente que el modelo no ha sido alineado para seguridad.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: False`.
- Procesamiento de imagen y video como entrada, gracias al codificador de vision integrado.
- Tool calling y function calling, con parsers especificos para vLLM (`qwen3_coder`) y SGLang.
- Razonamiento multi-paso y soporte para flujos de agentes.
- Capacidades multilingues en nueve idiomas: birmano, chino, ingles, indonesio, filipino, malayo, tamil, thai y vietnamita.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Contexto extendido de 262.144 tokens para documentos y conversaciones largas.

## Casos de uso

- Atencion al cliente en el sudeste asiatico: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, thai o vietnamita con hasta 262.144 tokens de contexto, lo que permite mantener historiales extensos y documentacion de referencia en la misma ventana.
- Tramitacion aduanera y logistica regional: como muestra la model card, puede responder consultas sobre documentacion de exportacion, tiempos de transito y riesgos de cadena de frio en rutas comerciales del sudeste asiatico, respondiendo en el idioma local del usuario.
- Procesamiento de documentos escaneados: al aceptar entrada de imagen, puede extraer y razonar sobre facturas, formularios y documentos oficiales en lenguas regionales sin necesidad de un pipeline OCR separado.
- Generacion de codigo con tool calling: su soporte de function calling y los parsers de vLLM/SGLang permiten integrarlo en pipelines de CI/CD y asistentes de desarrollo que invocan herramientas externas.
- Analisis de contenido multimedia: la entrada de video habilita tareas de descripcion, resumen o extraccion de informacion de material audiovisual en contextos de investigacion o monitorizacion.
- Asistentes de investigacion multilingue: con contexto largo y nueve idiomas, resulta adecuado para resumir corpus documentales regionales y responder preguntas sobre ellos.
- Despliegue en produccion con recursos contenidos: la version FP8 (12,4 GB) reduce los requisitos de VRAM frente al BF16 (19,3 GB), lo que facilita servir el modelo en infraestructura con GPUs de gama alta pero no necesariamente de ultima generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 12,4 GB; con overhead de KV cache y contexto largo, se recomienda al menos 16-24 GB de VRAM para contextos moderados y bastante mas para aprovechar los 262.144 tokens.
- GPUs recomendadas: A100, H100 y GPUs con soporte nativo de FP8 (por ejemplo, serie H100 o L40S). El soporte de FP8 en vLLM y SGLang depende de la generacion de GPU.
- GPU de consumo: la variante GGUF del modelo base (llama.cpp) es la opcion indicada para GPUs de consumo; la version FP8 esta pensada para vLLM/SGLang en entornos de servidor.
- Opciones de despliegue: vLLM (`vllm serve`) y SGLang (`sglang serve`), ambos con parsers de razonamiento y tool calling de Qwen. Para llama.cpp existe la variante GGUF del modelo base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-9B-FP8 | 9,4B | 262.144 | Texto + imagen/video | MIT | Hugging Face (FP8, BF16, INT4, GGUF) |
| Qwen-SEA-LION-v5-9B (BF16) | 9,4B | 262.144 | Texto + imagen/video | MIT | Hugging Face |
| Qwen/Qwen3.5-9B | 9B | no disponible | Texto + imagen/video | no disponible | Hugging Face |

El modelo base Qwen 3.5 de 9B comparte arquitectura pero no incorpora el ajuste especifico para lenguas del sudeste asiatico. Las cifras de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de proteccion.
- La model card indica que no se probo la robustez del modelo (texto truncado en la informacion disponible).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de fidelidad.
- La cobertura linguistica se limita a los nueve idiomas declarados; el rendimiento fuera de ellos no esta garantizado.
- Aunque la licencia es MIT, la responsabilidad sobre el uso recae en el usuario; los autores declinan responsabilidad por danos derivados del uso de los pesos.
- La cuantizacion FP8 puede introducir degradaciones menores de calidad frente al modelo BF16; no se documentan mediciones de esta perdida.
- El soporte de FP8 depende de la GPU y del framework de despliegue; en hardware sin soporte nativo puede requerir conversion o uso de la variante BF16/GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-FP8
- Modelo base BF16: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B
- Variante INT4: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-INT4
- Variante GGUF: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-GGUF
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Modelo Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Quickstart de Qwen 3.5 9B: https://huggingface.co/Qwen/Qwen3.5-9B#quickstart
- Receta de vLLM para Qwen3.5-9B: https://recipes.vllm.ai/Qwen/Qwen3.5-9B
- Cookbook de SGLang para Qwen3.5: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen3.5
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
