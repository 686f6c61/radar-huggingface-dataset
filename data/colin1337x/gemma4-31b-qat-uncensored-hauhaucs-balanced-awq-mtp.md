# Colin1337X/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-AWQ-MTP

## Resumen

Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-AWQ-MTP es una conversión a safetensors de un checkpoint derivado de la familia Gemma 4 de Google, concretamente de la variante HauhauCS Balanced MTP, que a su vez parte del checkpoint QAT (quantization-aware training) oficial de 31B parámetros. El modelo es multimodal (entrada de texto e imagen) y está orientado a despliegue con vLLM mediante decodificación especulativa MTP (multi-token prediction), con pesos AWQ de 4 bits en las proyecciones del modelo de lenguaje y un codificador visual en BF16.

El repositorio combina dos conjuntos de pesos: el modelo objetivo (`Gemma4ForConditionalGeneration`, 19,47 GiB) con cuantización AWQ 4-bit y el asistente MTP (`Gemma4AssistantForCausalLM`, 0,87 GiB) con cuatro capas de borrador que comparte la caché de atención del objetivo. La configuración del objetivo admite hasta 262.144 posiciones de contexto, aunque el ejemplo de despliegue limita el contexto a 8.192. El modelo está etiquetado con licencia `gemma` y soporte declarado únicamente para inglés.

Su relevancia radica en que permite ejecutar un modelo multimodal de 31B en configuraciones de una sola GPU con cuantización de 4 bits y aceleración por decodificación especulativa, a costa de una conversión que parte de pesos GGUF ya cuantizados (Q4_K_M) y que, por tanto, no puede recuperar la precisión perdida en etapas anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma4ForConditionalGeneration) con codificador visual y proyector; asistente MTP con cuatro capas de borrador (Gemma4AssistantForCausalLM) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones en la configuración del objetivo; 131.072 en la del asistente; el ejemplo de vLLM limita a 8.192 |
| Tipos de cuantizacion | AWQ 4-bit (GEMM, group size 32, zero points asimétricos) en 410 proyecciones del modelo de lenguaje; BF16 en tabla de tokens atada, componentes de visión, normalización y escalares de capa; asistente en BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `gemma` |
| Formato de pesos | safetensors (transformers); el origen eran pesos GGUF cuantizados |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 multimodal: un modelo de lenguaje transformer con proyecciones cuantizadas en AWQ 4-bit y un codificador visual en BF16 integrado en el checkpoint raíz, de modo que la visión se habilita desde la configuración del propio modelo sin necesidad de un argumento `mmproj` separado. El asistente MTP añade cuatro capas de borrador que reutilizan la caché de atención del modelo objetivo para proponer tokens en decodificación especulativa.

El proceso de conversión partió de pesos GGUF cuantizados: se decodificaron los pesos del lenguaje Q4_K_M a BF16, se integró el mmproj en BF16 y se aplicó cuantización AWQ de 4 bits a 410 proyecciones del lenguaje con group size 32 y zero points asimétricos. El asistente proviene de la cabeza de borrador Q4_0 de la release, decodificada a BF16. La calibración empleó 32.768 tokens de Pile validation y UltraChat 200k. La model card advierte explícitamente de que la decodificación no recupera la precisión perdida en cuantizaciones previas y que la recuantización puede alterar las salidas. Se conservan la plantilla de chat y los valores de muestreo por defecto del origen. La variante Balanced y el asistente proceden de HauhauCS, que atribuye el asistente a Unsloth.

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imágenes (pipeline `image-text-to-text`): el codificador visual está incluido en el checkpoint raíz y se activa desde la configuración.
- Decodificación especulativa mediante MTP: el asistente propone tokens de borrador usando los estados KV del objetivo, con `num_speculative_tokens` configurable.
- Modo multimodal con entrada conjunta de texto e imagen en la misma petición de chat.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM con soporte de MTP.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Despliegue de un modelo multimodal de 31B en una GPU única: la cuantización AWQ 4-bit reduce los pesos a unos 20,34 GiB (objetivo más asistente), lo que permite servir el modelo en GPUs de 24 GB o superiores con vLLM y tensor-parallel-size 1.
- Aceleración de inferencia en producción: la decodificación especulativa MTP con el asistente de cuatro capas puede reducir la latencia por token en cargas de generación larga, a cambio de memoria adicional para el asistente.
- Procesamiento de documentos con imagen y texto: al aceptar entradas de imagen y texto con contexto configurable (hasta 8.192 en el ejemplo), es adecuado para tareas de extracción o descripción sobre capturas, diagramas o páginas escaneadas.
- Asistentes conversacionales en inglés: el modelo conserva la plantilla de chat y los valores de muestreo del origen, por lo que puede integrarse directamente en pipelines conversacionales existentes basados en transformers o vLLM.
- Evaluación de variantes sin censura: al tratarse de una variante "Uncensored" derivada de QAT, puede emplearse en investigación sobre comportamiento de modelos con filtros de seguridad reducidos, siempre dentro de los términos de la licencia `gemma`.
- Prototipado de pipelines multimodales con endpoints compatibles: la etiqueta `endpoints_compatible` facilita su exposición tras una API compatible con OpenAI para pruebas internas.
- Banco de pruebas de cuantización: el repositorio documenta el proceso de conversión GGUF a AWQ y las comprobaciones funcionales realizadas (clasificación de entradas rojas y azules, borrador de token de fin de turno), lo que lo hace útil como referencia para estudiar el impacto de la recuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo describe comprobaciones funcionales pequeñas: en una prueba con CUDA y Transformers, los pesos exportados clasificaron correctamente entradas sólidas rojas y azules, y el asistente generó un token de fin de turno tras cada respuesta. Los comandos de vLLM indicados no se han probado de extremo a extremo según el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 20,34 GiB solo para los pesos (19,47 GiB del objetivo y 0,87 GiB del asistente), más memoria para la caché KV, activaciones y runtime. Una tarjeta de 16 GiB requiere offloading a CPU o hardware adicional.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño de pesos, encajan GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100 40/80 GB, H100) en una sola unidad con `tensor-parallel-size 1`.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090, siempre que se reserve margen para la caché KV y las activaciones; en 16 GB es necesario offloading.
- Opciones de despliegue: vLLM 0.35.0 con soporte de Gemma 4 MTP (comando documentado con `--speculative-config '{"method":"mtp","subfolder":"mtp-bf16","num_speculative_tokens":1}'`); también Transformers con CUDA, según la prueba funcional descrita. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-AWQ-MTP | No disponible (familia 31B) | 262.144 (objetivo), 131.072 (asistente) | AWQ 4-bit + BF16 visión y asistente | `gemma` | Conversión a safetensors con MTP para vLLM |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | No disponible (familia 31B) | No disponible | GGUF cuantizado (Q4_K_M, Q4_0) | `gemma` | Modelo base del que deriva esta conversión |
| google/gemma-4-31B-it-qat-q4_0-unquantized | No disponible (familia 31B) | No disponible | QAT Q4_0 sin cuantizar | Apache 2.0 | Checkpoint QAT oficial de Google |
| google/gemma-4-31B-it-assistant | No disponible | No disponible | No disponible | Apache 2.0 | Asistente MTP oficial de Google |

## Limitaciones y advertencias

- La conversión parte de pesos GGUF ya cuantizados (Q4_K_M en el lenguaje, Q4_0 en el asistente); la decodificación a BF16 no recupera la precisión perdida y la recuantización AWQ puede cambiar las salidas respecto al original.
- El modelo está etiquetado únicamente para inglés; no hay soporte multilingüe declarado.
- La variante es "Uncensored": los filtros de seguridad están reducidos, lo que implica riesgos de generar contenido inapropiado y responsabilidad adicional en producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que lo midan.
- La licencia `gemma` impone condiciones de uso; el autor conserva la etiqueta del origen, mientras que los checkpoints oficiales de Google se publican bajo Apache 2.0, lo que genera una discrepancia de licencias que conviene revisar en el archivo NOTICE antes de uso comercial.
- Los comandos de vLLM no se han probado de extremo a extremo según la model card; las pruebas realizadas son funcionales y de alcance limitado.
- El contexto máximo real en el ejemplo de despliegue es de 8.192 posiciones, muy inferior al máximo configurado de 262.144.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Colin1337X/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-AWQ-MTP
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Checkpoint QAT oficial de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Asistente oficial de Google: https://huggingface.co/google/gemma-4-31B-it-assistant
- Documentación de decodificación especulativa MTP en vLLM: https://docs.vllm.ai/en/latest/features/speculative_decoding/mtp/
- Configuración de decodificación especulativa en vLLM 0.35.0: https://github.com/vllm-project/vllm/blob/v0.35.0/vllm/config/speculative.py#L421-L426
- Documentación de offloading en vLLM: https://docs.vllm.ai/en/v0.35.0/configuration/engine_args/#--cpu-offload-gb
- Dataset Pile validation: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- NOTICE de procedencia y cambios: https://huggingface.co/Colin1337X/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-AWQ-MTP/blob/main/NOTICE
