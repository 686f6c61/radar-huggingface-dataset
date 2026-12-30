# kasui-ai/uta-oss-18b

## Resumen
uta-oss-18b es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por kasui-ai, derivado mediante pruning y ajuste fino del modelo base openai/gpt-oss-20b. Cuenta con 18.524.863.968 parámetros totales (18,4B) y aproximadamente 3,6B parámetros activos, con un encoder de visión InternViT-300M de 2880 dimensiones acoplado al LM. El modelo está pensado para ejecutarse en GPUs de consumo de 12 GB a contexto completo de 128K tokens (con un preset híbrido para GPUs de 8 GB). El checkpoint declarado es te28_r1_alpha05, que mejora al checkpoint base podado (stock_te28) en varias métricas: +1,22 puntos porcentuales en HumanEval+, +1,48 pp en IFEval y +0,35 pp en MMLU-Pro. Se distribuye principalmente como bundle GGUF modular de 10,64 GB totales (10,29 GB para el LM y 0,35 GB para el vision mmproj) y como checkpoint completo en el directorio hf/ (~13,1 GB). La licencia es Apache-2.0 y el modelo hereda el corte de conocimiento de junio de 2024 de gpt-oss-20b. Es relevante por combinar capacidades multimodales y 128K de contexto en un formato optimizado para hardware modesto, con cuantización MXFP4 nativa y soporte de decodificación especulativa sin consumo de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (24 capas: 12 full attention y 12 SWA-128; hidden_size 2880; 64 Q heads / 8 KV heads, head_dim 64; learned attention sinks) |
| Parametros totales | 18.524.863.968 (18,4B) |
| Parametros activos | ~3,6B (top-k = 4 expertos activos) |
| Longitud de contexto | 128K (131.072 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos nativos byte-identical), Q5_1, Q8_0, Q6_K, F16, F32 (norms/routers/sinks); KV cache q8_0/q4_0 o q4_0/q4_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF en hf/), GGUF (LM y mmproj) |

## Arquitectura y entrenamiento
uta-oss-18b parte de openai/gpt-oss-20b y aplica un pruning de expertos de 32 a 28 por capa mediante selección por energía total, manteniendo los expertos MXFP4 nativos byte-identical, lo que supone un recorte efectivo de 4 expertos por capa con top-k = 4. La arquitectura conserva 24 capas, 12 de atención completa y 12 de atención SWA-128, con hidden_size 2880, 64 cabezas Q y 8 cabezas KV, y attention sinks aprendidos. El post-entrenamiento consiste en un LoRA de atención sobre router congelado (r=16, alpha=32) fusionado a media escala en FP32 sobre expertos MXFP4 intactos, evitando deriva del router. La parte multimodal incorpora un encoder InternViT-300M con proyector mlp1 (projection_dim 2880) y capas finales ViT 20-23 entrenadas (paso 108, procedentes de OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF), verificado extremo a extremo con llama-server b12777. El vocabulario resultante alcanza 201.088 tokens e incluye tokens de control InternVL de etiquetas img/IMG_CONTEXT junto con el formato de chat y herramientas OpenAI Harmony (canales analysis, final y commentary). No se indican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset; tampoco se declara uso de RLHF o DPO, aunque el modelo base gpt-oss-20b sí incorpora etapas de alineación.

## Capacidades
- Generación de texto con razonamiento y separación de canales de análisis y respuesta final (formato Harmony con etiquetas think).
- Generación de código en múltiples lenguajes y soporte de lenguajes con control tokens propios (HumanEval+ pass@1 de 91,77).
- Razonamiento matemático de nivel competición (AIME 2025 pass@1 de 45,00 con tope de 32K).
- Seguimiento de instrucciones complejas a nivel de prompt (IFEval de 80,04).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el encoder InternViT-300M y proyector entrenado.
- Tool calling y function calling mediante las convenciones Harmony de OpenAI.
- Uso como agente con razonamiento multi-paso y conversaciones multi-turno con ventana de 128K.
- Idiomas: inglés (en), sin cobertura declarada de otros idiomas.
- Decodificación especulativa ngram-mod sin consumo de VRAM a través del lanzador serve_uta.py.
- Modo de thinking con etiquetas think y canal analysis independiente del canal final.

## Casos de uso
- Generación de código en CI/CD: el modelo alcanza 91,77 de pass@1 en HumanEval+ y soporta tool calling Harmony, por lo que puede integrarse en pipelines que ejecuten revisión, generación de tests y corrección de parches dentro de un flujo automatizado.
- Asistentes locales sobre GPU de consumo: su cuantización GGUF de 10,29 GB y los presets 8gb/12gb de serve_uta.py permiten levantar un servidor compatible con OpenAI en GPUs de 8-12 GB, útil para entornos de desarrollo personales o estaciones de trabajo sin servidor dedicado.
- Análisis de documentos e imágenes en escritorio: la capacidad multimodal permite procesar capturas, diagramas y capturas de pantalla junto con texto largo, aprovechando la ventana de 128K para adjuntar numerosas imágenes o documentos extensos.
- Atención al cliente multilingüe en inglés: la ventana de 128K y el soporte multi-turno facilitan mantener conversaciones prolongadas con historial extenso y llamadas a herramientas de consulta (pedidos, tickets, CRM).
- Razonamiento matemático y tutoría técnica: AIME 2025 con 45,00 pass@1 a 32K lo hace adecuado para asistentes de resolución de problemas con pasos intermedios visibles usando el canal analysis.
- Razonamiento sobre documentos extensos: 128K de contexto y cuantización de KV permiten resumir, extraer campos y responder preguntas sobre manuales o bases de código largas en una sola pasada.
- Prototipado de agentes con function calling: el formato Harmony y la decodificación especulativa ngram-mod sin VRAM permiten construir agentes multi-paso sobre hardware limitado con latencias mejoradas.
- Investigación en pruning de MoE y multimodalidad: los checkpoints F16 y el directorio hf/ permiten reproducir cuantizaciones (tensor-type maps incluidos) y estudiar el efecto del pruning 32→28 expertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados por terceros):

| Benchmark | Metrica | Resultado |
|---|---|---|
| HumanEval+ | pass@1 (n=328) | 91,77 |
| IFEval | prompt-level accuracy (n=541) | 80,04 |
| MMLU-Pro (subconjunto emparejado de 2K) | accuracy | 71,20 |
| AIME 2025 | pass@1 (media de 2 semillas, tope 32K) | 45,00 |

La model card menciona también mejoras frente al checkpoint base podado stock_te28 y al gpt-oss-20b original de 32 expertos: +1,22 pp en HumanEval+, +1,48 pp en IFEval y +0,35 pp en MMLU-Pro, sin detallar el resto de valores absolutos en la información disponible.

## Requisitos de hardware
- VRAM medida: 10,59 GiB con la cuantización MXFP4_MOE a 128K de contexto sobre NVIDIA L4 (según la model card); preset 8gb para GPUs de 8 GB (contexto reducido o configuraciones más agresivas de KV cache).
- GPU recomendadas: cualquier GPU consumer con 12 GB (RTX 3060 12GB, RTX 4070, RTX 4070 Ti) para el GGUF de 10,29 GB; 16 GB o más (RTX 4080, RTX 4090) para la variante HQ (10,77 GB) y el mmproj F16; 24 GB o más para el F16 GGUF (12,50 GB).
- En GPUs de servidor: L4 (verificado a 128K), A10, A100, H100 compatibles con llama-server b12777 o superior.
- Vision: mmproj Q8_0 de 0,35 GB para GPUs de 8-12 GB; mmproj F16 de 0,65 GB para GPUs de 16 GB o más; se puede omitir si solo se usa texto.
- Despliegue: llama-server versiones b12777 o posteriores, con el lanzador serve_uta.py (presets 8gb, 12gb, 16gb y cpu, drafting automático ngram-mod, ban de logits de visión); compatibilidad declarada con endpoints tipo OpenAI (tag endpoints_compatible) y con el formato Harmony.
- KV cache cuantizado (q8_0/q4_0 o q4_0/q4_0) con Flash Attention para caber en 12 GB a 128K.
- Latencia y throughput exactos: no disponibles en la información proporcionada; la decodificación especulativa ngram-mod reduce latencia sin consumir VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| uta-oss-18b | 18,4B / ~3,6B (28 expertos) | 128K | Apache-2.0 | HHugging Face (kasui-ai/uta-oss-18b) |
| openai/gpt-oss-20b (modelo base) | ~20B / ~3,6B (32 expertos) | 128K (heredado) | Apache-2.0 | HF openai/gpt-oss-20b |
| OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF | ~20B / ~3,6B (referencia de la parte visión) | no disponible en la información | no disponible en la información | HF |
| stock_te28 (checkpoint base podado) | 28 expertos, sin post-entrenamiento LoRA | 128K | Apache-2.0 (heredada) | referenciado en la model card |

Respecto a gpt-oss-20b, uta-oss-18b reduce el total de expertos de 32 a 28 manteniendo activos ~3,6B, añade capacidad de visión mediante InternViT-300M y reporta mejoras moderadas en HumanEval+, IFEval y MMLU-Pro tras el LoRA de atención. Frente a la variante InternVL3_5-GPT-OSS-20B-A4B-Preview, comparte encoder y procedimiento de proyección parcial (capas ViT 20-23, paso 108), pero no hay datos comparativos publicados en la información disponible.

## Limitaciones y advertencias
- Sesgos: no se documentan evaluaciones de sesgo ni de contenido tóxico en la información disponible; se heredan los sesgos de gpt-oss-20b y de los datos de entrenamiento de las capas ViT.
- Alucinación: sin datos de benchmarks de alucinación (p. ej., TruthfulQA); en tareas de conocimiento general el resultado de MMLU-Pro emparejado (71,20) deja margen amplio de error, por lo que conviene validar en dominios sensibles.
- Idioma: solo se declara inglés (en). El rendimiento en español y otros idiomas no está medido y puede degradarse respecto al inglés.
- Corte de conocimiento: junio de 2024, heredado de gpt-oss-20b; la información posterior no está cubierta y no hay verificación de datos en tiempo real salvo por herramientas externas.
- Licencia: Apache-2.0 permite uso comercial, pero se deben respetar NOTICE y USAGE_POLICY del repositorio.
- Reproducibilidad: los benchmarks del model-index tienen verified=false; son resultados declarados por el autor sin auditoría externa.
- Hardware: los presets para 8 GB implican ajustes de contexto o cuantización que reducen el contexto máximo efectivo; a 128K se ha verificado en L4 (10,59 GiB) y no en todas las configuraciones consumer.
- Vision: la carga del mmproj es necesaria para imágenes; sin él, el modelo es solo texto. El ban de logits de visión del lanzador es una mitigación, no una garantía.
- Despliegue: requiere llama-server b12777 o versiones posteriores y el formato Harmony; otros runtimes (vLLM, TGI, Ollama) no están verificados en la información disponible.
- Cuantización: aunque el mapa de tipos de tensor declara 0 fallbacks, cualquier re-cuantización manual fuera de los archivos tensor-type incluidos puede introducir pérdidas no medidas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kasui-ai/uta-oss-18b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Referencia del encoder/proyector de visión: https://huggingface.co/OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF
- Prueba online mencionada en la model card: https://lempel.ai/?utm_source=huggingface&utm_medium=modelcard
- Archivos del repositorio (GGUF, mmproj, serve_uta.py, hf/, tensor-type maps): en la sección Files de https://huggingface.co/kasui-ai/uta-oss-18b
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
