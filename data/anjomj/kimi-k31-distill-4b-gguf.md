# anjomj/Kimi-K31-Distill-4B-GGUF

## Resumen

Kimi 3.1 Edge 4B es un modelo de lenguaje denso de 4.020 millones de parámetros (4,02B) derivado de Qwen/Qwen3-4B mediante destilación de conocimiento (knowledge distillation) a partir de trazas de razonamiento generadas por el modelo profesor Kimi-K3.1-Pro (2,78T parámetros en arquitectura MoE) y Kimi-K3. Lo publica el usuario anjomj en Hugging Face bajo licencia Apache 2.0, y su objetivo es trasladar el razonamiento paso a paso con etiquetas think de un modelo frontera a un tamaño que pueda ejecutarse en portátiles con CPU y 12 GB de RAM, GPU de consumo o espacios gratuitos de ZeroGPU.

El modelo se distribuye principalmente en formato GGUF cuantizado (con un mínimo de 2,11 GiB en IQ4_XS) y está optimizado para inferencia local mediante llama.cpp, Ollama y LM Studio, además de ofrecer un adaptador en bfloat16 de 256 MiB para cargar sobre Qwen/Qwen3-4B en GPU. Soporta una ventana de contexto nativa de 40.960 tokens, ampliable a 131.072 tokens (128K) mediante escalado YaRN de RoPE, y está orientado a tareas de matemáticas, programación y razonamiento conversacional en inglés.

Su relevancia actual radica en que demuestra que la destilación de trazas de cadena de pensamiento desde un modelo MoE de escala frontera permite obtener capacidades de razonamiento estructurado en un modelo de 4B ejecutable en hardware muy modesto, con un 90% de acierto en una muestra de validación de GSM8K y un 100% de cumplimiento de las etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen/Qwen3-4B), ajustado con DoRA (r=32, alpha=64) |
| Parametros totales | 4,02B (4.020 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens nativos; 131.072 tokens (128K) con escalado YaRN de RoPE (factor 3,2x) |
| Tipos de cuantizacion | GGUF: IQ4_XS (2,11 GiB), Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (según archivos del repo); pesos en bfloat16 en el adaptador |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) y safetensors/bfloat16 en el directorio adapter/ (256 MiB) |

## Arquitectura y entrenamiento

El modelo parte del backbone denso Qwen/Qwen3-4B (4,02B parámetros) como estudiante y aplica destilación de conocimiento desde trazas de razonamiento verificadas generadas por Kimi-K3.1-Pro (2,78T parámetros, MoE) y Kimi-K3, siguiendo el mismo paradigma profesor-estudiante que DeepSeek-R1-Distill-Qwen. El ajuste se realizó con módulos DoRA (r=32, alpha=64) en 252/252 capas, fusionados en FP32 con una mezcla lineal de 0,95 del modelo destilado y 0,05 del Qwen3-4B base para mitigar el olvido catastrófico y conservar fluidez de instrucciones generales. La model card menciona además el uso de rsLoRA, NEFTune e imatrix en el proceso.

Las trazas de entrenamiento provienen de varios datasets de destilación (greghavens/kimi-k3-coding-and-debugging-traces, beyoru/kimi-k3-distillation, AJ-Gonzalez/coder-kimi-k3.1-pro-lfm3 y bbbbteageuf66/kimi-k31-pro-distill-gsm8k), con rejection sampling y deduplicación para separar el scratchpad privado de la respuesta final. Para la cuantización se calculó una importance matrix (imatrix) sobre 24 fragmentos de Kimi-K3.1 (12.288 tokens) y se fijaron precisiones q6_K en token_embd y output.weight para preservar el vocabulario y la fidelidad matemática en pesos de 4 bits. La decodificación con etiquetas think se mantiene con un 100% de cumplimiento declarado.

## Capacidades

- Generación de texto conversacional con razonamiento paso a paso estructurado mediante etiquetas think.
- Razonamiento matemático (GSM8K) y resolución de problemas de varios pasos.
- Generación y depuración de código, con trazas específicas de coding y debugging en el dataset de entrenamiento.
- Razonamiento de cadena de pensamiento (chain-of-thought) con separación entre scratchpad privado y respuesta final.
- Contexto largo: ventana nativa de 40.960 tokens y extensión a 128K con YaRN.
- Inferencia local en CPU y GPU de consumo mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints de text-generation-inference (tag endpoints_compatible) y demo en ZeroGPU.
- Capacidad multilingüe limitada al inglés (único idioma declarado).
- No se declara soporte de tool calling, function calling, visión, audio ni modo agente multi-paso en la información disponible.

## Casos de uso

- Resolución de problemas matemáticos en local: el modelo puede resolver ejercicios de aritmética y álgebra paso a paso mostrando el razonamiento en etiquetas think, útil para herramientas educativas offline en portátiles sin GPU gracias a su huella de 2,11 GiB en IQ4_XS.
- Asistente de programación en el editor: integrado vía llama.cpp u Ollama, puede generar y depurar fragmentos de código en inglés, aprovechando las trazas de coding y debugging del dataset de destilación.
- Chatbot de atención al cliente en inglés: con 40K tokens de contexto nativo puede mantener conversaciones multi-turno largas con historial extenso, ejecutándose en CPU con 7,6-8,53 tok/s de generación.
- Análisis de documentos largos: la extensión a 128K tokens con YaRN permite resumir o responder preguntas sobre contratos, informes o código fuente extenso en una sola pasada, con KV cache cuantizado q4_0 que reduce el uso de memoria unas 4 veces frente a FP16.
- Prototipado rápido en espacios gratuitos de ZeroGPU: el adaptador bfloat16 de 256 MiB sobre Qwen/Qwen3-4B permite desplegar demos en Hugging Face Spaces sin coste de API en la nube.
- Tutor de razonamiento para estudiantes: el 100% de cumplimiento de etiquetas think hace que el modelo exponga su cadena de razonamiento de forma consistente, adecuado para explicar soluciones paso a paso en inglés.
- Inferencia en dispositivos edge sin conexión: su tamaño y cuantizaciones permiten ejecutarlo en portátiles de 12 GB de RAM con CPU de 15 W (verificado en Intel Core i5-1035G1), útil para entornos aislados o sin acceso a red.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Dataset / split | Métrica | Valor |
|---|---|---|---|
| Math Reasoning (GSM8K Held-Out Slice) | Kimi-K3.1 GSM8K Held-Out Slice (10 items), split eval_bench | Accuracy (%) | 90,0 |
| Math Reasoning (GSM8K Held-Out Slice) | Kimi-K3.1 GSM8K Held-Out Slice (10 items), split eval_bench | Cumplimiento de etiquetas think (%) | 100,0 |
| Distillation Validation Split (290 traces) | Curated Kimi-K3.1 + Kimi-K3 Validation Split, split val_sft | Mean Token Accuracy (%) | 85,68 |

Fuentes declaradas: evaluación local con llama.cpp b13098 (eval_results.json) y telemetría del checkpoint DoRA en el paso 400 (curation_report.json). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 2,11 GiB en IQ4_XS hasta aproximadamente 4-5 GiB en Q8_0, según la cuantización elegida.
- GPU recomendadas: cualquier GPU de consumo con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutar el modelo en cuantizaciones de 4-6 bits; en GPU de datacenter (A100, H100) el modelo ocupa una fracción mínima de memoria.
- Cabe en GPU de consumo: sí, en todas las GPU con 6 GB o más; también en CPU sin GPU discreta (verificado en Intel Core i5-1035G1 de 15 W con 7,6-8,53 tok/s de generación y hasta 66,4 tok/s de procesamiento de prompt).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (tag endpoints_compatible) y Hugging Face Spaces con ZeroGPU mediante el adaptador bfloat16.
- Latencia y throughput: 7,6-8,53 tok/s de generación en CPU de portátil; no se dispone de cifras de throughput en GPU en la información proporcionada.
- Para el contexto completo de 40K tokens se recomienda Flash Attention (-fa on) y KV cache cuantizado q4_0, que reduce la memoria KV unas 4 veces frente a FP16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kimi 3.1 Edge 4B (este modelo) | 4,02B denso | 40K nativo / 128K YaRN | Apache 2.0 | GGUF + adapter bfloat16 | Destilado de Kimi-K3.1-Pro sobre Qwen3-4B; GSM8K slice 90% |
| Qwen/Qwen3-4B (modelo base) | 4,02B denso | No disponible en la información | Apache 2.0 | safetensors | Backbone del estudiante; sin destilación de trazas Kimi |
| DeepSeek-R1-Distill-Qwen | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | Paradigma profesor-estudiante citado como referencia por el autor |

No se dispone de datos comparativos de benchmarks frente a otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- El único idioma declarado es inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- La evaluación en GSM8K se realizó sobre una muestra de solo 10 ítems, por lo que el 90% de acierto tiene alta incertidumbre estadística y no debe extrapolarse como rendimiento general.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false).
- El modelo puede alucinar en tareas fuera de su dominio de entrenamiento (matemáticas, código y razonamiento en inglés); no se han publicado evaluaciones de sesgo ni de seguridad.
- No se declara soporte de tool calling, function calling, visión ni modo agente; no debe asumirse su disponibilidad en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), las trazas de destilación provienen de modelos Kimi de Moonshot AI; conviene revisar los términos de los datasets de entrenamiento antes de un despliegue comercial.
- La extensión a 128K con YaRN puede degradar la calidad en contextos muy largos; se recomienda validar en la tarea concreta.
- El contexto de 40K en portátiles de 12 GB requiere Flash Attention y KV cache cuantizado q4_0; sin estas opciones la memoria puede resultar insuficiente.

## Enlaces

- Hugging Face: https://huggingface.co/anjomj/Kimi-K31-Distill-4B-GGUF
- Demo ZeroGPU: https://huggingface.co/spaces/anjomj/Kimi-3.1-Edge-4B-Chat
- Resultados de evaluación: https://huggingface.co/anjomj/Kimi-3.1-Edge-4B-Distill-GGUF/blob/main/eval_results.json
- Informe de curación: https://huggingface.co/anjomj/Kimi-3.1-Edge-4B-Distill-GGUF/blob/main/curation_report.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de trazas de coding: https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces
- Dataset de destilación: https://huggingface.co/datasets/beyoru/kimi-k3-distillation
- Dataset de código: https://huggingface.co/datasets/AJ-Gonzalez/coder-kimi-k3.1-pro-lfm3
- Dataset GSM8K: https://huggingface.co/datasets/bbbbteageuf66/kimi-k31-pro-distill-gsm8k
