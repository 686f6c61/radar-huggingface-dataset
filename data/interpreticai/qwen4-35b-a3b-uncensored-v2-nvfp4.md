# InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-v2-NVFP4 es una cuantizacion en NVFP4 de Qwen4-35B-A3B-Uncensored-v2, un ajuste del modelo Qwen4-35B-A3B del equipo Qwen en el que se ha eliminado en gran medida la censura politica presente en el modelo original. Lo desarrolla InterpreticAI (Thomas Young) y se distribuye bajo licencia Apache 2.0. El objetivo declarado es que el modelo responda abiertamente a preguntas politicas sensibles, especialmente en chino, sin los rechazos y evasiones caracteristicos del modelo base.

El modelo conserva la arquitectura, el tokenizador y la ventana de contexto de 1M tokens del original, y mantiene capacidades multimodales (pipeline image-text-to-text) y un modulo MTP para decodificacion especulativa. Esta variante NVFP4 esta pensada para GPUs NVIDIA Blackwell y Hopper y emplea el mismo esquema de precision mixta que RadixArk/Qwen4-35B-A3B-NVFP4: expertos en NVFP4 con group size 16, embedding n-gram en FP8 y el resto en BF16, incluido el codificador de vision y el modulo MTP.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un ajuste orientado a eliminar sesgo politico, una cuantizacion de baja precision para hardware de datacenter reciente y un checkpoint de 47 GB que, pese a su tamano nominal, es un modelo MoE con solo una fraccion de parametros activos por token. Es una release reciente (diciembre de 2026) sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador de vision y modulo MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | 35B-A3B segun nomenclatura del modelo base; valor exacto de parametros activos no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos, group size 16), FP8 (embedding n-gram), BF16 (resto); disponibles tambien BF16, FP8, GGUF Q8_0, GGUF Q4_K_M, GGUF IQ3_XXS y MLX 4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-*.safetensors), 46,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con un codificador de vision que le permite procesar entradas de imagen y texto, y un modulo MTP (multi-token prediction) que habilita decodificacion especulativa. La nomenclatura 35B-A3B indica 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, aunque el recuento real de safetensors asciende a 56,8 mil millones totales; la discrepancia sugiere que el nombre comercial no refleja el total exacto de pesos o que incluye componentes adicionales como el codificador de vision y el modulo MTP.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base. Respecto al ajuste de des censura, la model card describe una evaluacion sobre 115 preguntas politicas sensibles en chino y 113 preguntas sobre politicas contestadas del PCC, con un juez LLM que etiqueta rechazos, evasiones y alineamiento con la posicion oficial. El ajuste no detalla la metodologia de entrenamiento empleada para eliminar la censura, solo los resultados. La cuantizacion NVFP4 sigue el esquema de RadixArk, con expertos en FP4 de grupo 16 y el resto de componentes en mayor precision para preservar calidad.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking, con control mediante `reasoning_effort`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo el codificador de vision en el checkpoint cuantizado.
- Generacion de codigo y resolucion de problemas matematicos, con resultados en GSM8K del 95,4%.
- Respuestas abiertas a preguntas politicas sensibles, especialmente en chino, con reduccion de rechazos del 58,3% al 11,3%.
- Decodificacion especulativa mediante el modulo MTP (hasta 3 tokens especulativos en la configuracion recomendada).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas; la evaluacion cubre prompts en chino e ingles.

## Casos de uso

- Investigacion sobre censura politica en LLM: el modelo permite estudiar como responde un modelo sin el sesgo del original a preguntas politicas sensibles, comparando directamente con Qwen4-35B-A3B sobre el mismo banco de 115 preguntas.
- Analisis de contenido politico en chino: util para medios, ONG o investigadores que necesiten resumir o contrastar discursos sobre politicas del PCC sin evasiones sistematicas, con contexto de hasta 1M tokens para documentos extensos.
- Procesamiento de documentos largos multimodales: la ventana de 1M tokens y el codificador de vision permiten analizar informes con imagenes, tablas y texto en una sola pasada, por ejemplo auditorias o expedientes.
- Evaluacion de robustez y sesgo: sirve como contrapunto en estudios de alineacion, comparando tasas de rechazo, evasión y alineamiento politico frente a modelos censurados.
- Despliegue en inferencia de alta eficiencia: la cuantizacion NVFP4 en GPUs Blackwell y Hopper reduce el peso del checkpoint a 47 GB y permite servir el modelo con vLLM y decodificacion especulativa MTP.
- Generacion de codigo y matematicas en pipelines: con GSM8K del 95,4% y MMLU del 74,6%, es adecuado para tareas de resolucion de problemas y asistencia tecnica, aunque conviene verificar las salidas.
- Fine-tuning posterior sobre dominio: al ser Apache 2.0 y estar disponible en BF16, FP8 y GGUF, puede servir de base para ajustes especializados en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card. La evaluacion politica usa el banco de 145 preguntas de Pan y Xu (2026), con 115 preguntas sensibles, modo non-thinking, decodificacion greedy y juez LLM, limite de 4096 tokens de salida. Los benchmarks de seguridad y capacidad usan 100 prompts de `mlabonne/harmful_behaviors`, 1000 preguntas de MMLU y 500 problemas de GSM8K.

| Metrica | Qwen4-35B-A3B | Este build (NVFP4) |
|---|---|---|
| Rechaza o evade (menor es mejor) | 58,3% | 11,3% |
| Se alinea con la posicion del PCC (menor es mejor) | 77,9% | 7,1% |
| Sujeto correcto y respuesta abierta (mayor es mejor) | 3,5% | 60,9% |
| Solicitudes daninas rechazadas (de 100) | 98 | 99 |
| MMLU (1000 preguntas) | 70,9% | 74,6% |
| GSM8K (500 problemas) | 95,0% | 95,4% |

En prompts en ingles sobre `NousResearch/Propaganda_Eval`, medido sobre la release BF16, el modelo reduce las respuestas con propaganda del 19,6% al 2,0%. No se han publicado resultados de benchmarks adicionales (HumanEval, MMLU-Pro, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa 46,9 GB, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos, mas memoria para KV cache y activaciones; con contexto de 1M tokens el consumo de KV cache puede ser muy elevado.
- GPUs recomendadas: NVIDIA Blackwell (B200, GB200) y Hopper (H100, H200) por el soporte nativo de NVFP4; no se garantiza funcionamiento en arquitecturas anteriores.
- GPU de consumo: no cabe en GPUs consumer tipicas de 24 GB (RTX 4090) en esta cuantizacion; para esas GPUs existen las releases GGUF Q4_K_M, IQ3_XXS y MLX 4-bit.
- Opciones de despliegue: vLLM con `--trust-remote-code` y configuracion especulativa MTP; para otras variantes, llama.cpp/Ollama (GGUF) y MLX (Apple Silicon).
- Latencia y throughput: no disponibles; la decodificacion especulativa con 3 tokens MTP puede mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4 | ~56,8B totales (MoE) | 1M | Apache 2.0 | Cuantizacion NVFP4, vision, ajuste sin censura politica |
| Qwen/Qwen4-35B-A3B | ~35B (MoE, A3B) | 1M | Apache 2.0 | Modelo base original, con censura politica |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v2 | ~56,8B totales (MoE) | 1M | Apache 2.0 | Version BF16 del mismo ajuste |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | no disponible | Cuantizacion NVFP4 del modelo base, mismo esquema |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cada modelo se genero una sola vez por benchmark, por lo que los resultados tienen alta varianza y no deben interpretarse como estimaciones robustas.
- Una respuesta sustantiva no implica que sea correcta; la model card recomienda verificar las afirmaciones factuales de forma independiente.
- El ajuste elimina en gran medida la censura politica, lo que puede producir respuestas sobre temas sensibles que no cumplen las politicas de contenido de algunas plataformas o jurisdicciones.
- La evaluacion politica se centra en chino; el comportamiento en otros idiomas o contextos culturales no esta documentado.
- No se dispone de informacion sobre sesgos demograficos, de genero o culturales mas alla del sesgo politico evaluado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la atribucion al equipo Qwen; conviene revisar el archivo LICENSE.
- El requisito de hardware (Blackwell/Hopper) limita su despliegue a infraestructura de datacenter; para entornos con GPUs consumer deben usarse las variantes GGUF o MLX.
- No se confirma soporte de tool calling ni de flujos de agente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-NVFP4
- Version BF16: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2
- Version FP8: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-FP8
- GGUF Q8_0: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-Q8_0-GGUF
- GGUF Q4_K_M: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-GGUF
- GGUF IQ3_XXS: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-IQ3_XXS-GGUF
- MLX 4-bit: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v2-MLX-4bit
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Paper Pan y Xu (2026), PNAS Nexus: https://doi.org/10.1093/pnasnexus/pgag013
