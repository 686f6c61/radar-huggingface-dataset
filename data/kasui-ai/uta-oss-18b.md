# kasui-ai/uta-oss-18b

## Resumen

uta-oss-18b es un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por kasui-ai a partir de openai/gpt-oss-20b. Se trata de un fine-tuning con poda de expertos: reduce la capa de 32 a 28 expertos por capa, manteniendo los pesos MXFP4 nativos byte a byte idénticos, y añade una torre de visión InternViT-300M con un proyector entrenado. El resultado es un modelo de 18.524.863.968 parámetros totales con aproximadamente 3.600 millones de parámetros activos por token.

El objetivo declarado del autor es ofrecer un modelo multimodal con ventana de contexto completa de 128K tokens que quepa en GPUs de consumo de 12 GB (y con un modo híbrido para 8 GB), mediante un paquete GGUF modular de 10,64 GB en total (10,29 GB de modelo de lenguaje más 0,35 GB de proyector de visión). Emplea el formato de chat Harmony de OpenAI con canales de análisis y respuesta final, y hereda el corte de conocimiento de junio de 2024 del modelo base.

Es relevante ahora porque demuestra una vía práctica de adaptación de un MoE grande a hardware de consumo sin recurrir a cuantizaciones destructivas de los expertos: los expertos se mantienen en su precisión MXFP4 original y solo se cuantizan embeddings y atención, con un mapa de tensores que el autor documenta como libre de fallbacks silenciosos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 24 capas (12 de atención completa y 12 de atención de ventana deslizante de 128), hidden_size 2880, 64 cabezas Q / 8 cabezas KV (head_dim 64), attention sinks aprendidos |
| Parámetros totales | 18.524.863.968 |
| Parámetros activos | ~3.600 millones (top-k = 4 de 28 expertos) |
| Longitud de contexto | 128K (131.072 tokens) con Flash Attention y caché KV cuantizada |
| Tipos de cuantización | GGUF: expertos MXFP4 nativos, Q5_1 o Q8_0 en token_embd/output/attn_{q,k,v}, Q6_K en attn_output, F32 en normas/routers/sinks; mmproj en Q8_0 o F16; variante F16 completa para embeddings y atención |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint HF completo en `hf/`), GGUF (paquete modular) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer MoE de 24 capas que alterna atención completa y atención de ventana deslizante de 128 tokens, con 64 cabezas de consulta y 8 de clave/valor de dimensión 64, y attention sinks aprendidos. La modificación estructural principal es la poda de expertos: de 32 a 28 expertos por capa mediante un criterio de slicing por energía total, conservando los pesos MXFP4 nativos sin recuantizar (el autor afirma que son byte a byte idénticos). El enrutador queda congelado, de modo que no hay deriva de enrutamiento tras el ajuste.

El post-entrenamiento consiste en un LoRA de atención con r=16 y alpha=32, fusionado a media escala en FP32 sobre los expertos MXFP4 intactos. La parte de visión añade un codificador InternViT-300M de dimensión 2880, un proyector mlp1 de dimensión de proyección 2880 y capas finales del ViT (20-23) entrenadas, tomadas de OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF en el paso 108. El vocabulario se amplía a 201.088 tokens con los tokens de control de imagen de InternVL (`<img>`, `</img>`, `<IMG_CONTEXT>`). No se detalla en la información disponible el volumen ni la composición del dataset de ajuste, ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de análisis explícito (canal `analysis` de Harmony) separado de la respuesta final.
- Generación de código, con resultados declarados de 91,77% pass@1 en HumanEval+.
- Razonamiento matemático, con 45,00% pass@1 en AIME 2025 (media de 2 semillas, tope de 32K tokens).
- Seguimiento de instrucciones, con 80,04% de precisión a nivel de prompt en IFEval.
- Conocimiento general, con 71,2% en el subconjunto emparejado de 2K de MMLU-Pro.
- Capacidades de visión: pipeline image-text-to-text con torre InternViT-300M y tokens de control de imagen de InternVL.
- Formato de chat y herramientas de OpenAI Harmony con canales `analysis`, `final` y `commentary`, lo que habilita tool calling y razonamiento multi-paso.
- Ventana de contexto de 128K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa mediante `ngram-mod` con cero VRAM adicional, integrada en el lanzador `serve_uta.py`.

## Casos de uso

- Asistencia de código en local: el modelo puede autocompletar y generar funciones completas en un portátil con GPU de 12 GB, gracias a sus 91,77% en HumanEval+ y a su naturaleza MoE con solo ~3,6B parámetros activos, que reduce el coste por token.
- Análisis de documentos largos: con 128K tokens de contexto puede procesar contratos, informes o bases de código extensas en una sola pasada, manteniendo la caché KV cuantizada para no agotar la VRAM.
- Procesamiento de capturas y diagramas: la torre de visión permite extraer texto de imágenes, interpretar gráficos y responder preguntas sobre capturas de pantalla, útil en soporte técnico y documentación.
- Agentes locales con tool calling: el formato Harmony y los canales de comentario permiten construir agentes que invocan funciones, consultan APIs y razonan en varios pasos sin salir del equipo del usuario.
- Atención al cliente automatizada en inglés: su ventana de contexto larga y su seguimiento de instrucciones (80,04% en IFEval) permiten gestionar conversaciones multi-turno con historial extenso y políticas de empresa en el prompt.
- Prototipado e investigación en visión-lenguaje: el checkpoint HF completo en `hf/` permite inspeccionar y reentrenar el proyector y las capas finales del ViT sin partir de cero.
- Despliegue en entornos con GPU de 8 GB: el preset `8gb` de `serve_uta.py` habilita inferencia multimodal en hardware muy limitado, útil para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Categoría | gpt-oss-20b (32E) | stock_te28 (28E base) | uta-oss-18b | Delta vs stock_te28 |
|---|---|---:|---:|---:|---:|
| HumanEval+ (n=328, pass@1) | Código | no disponible | 90,55% | 91,77% (301/328) | +1,22 pp |
| IFEval (prompt-level, n=541) | Instrucciones | no disponible | no disponible | 80,04% | +1,48 pp (según texto de la model card) |
| MMLU-Pro (subconjunto emparejado 2K) | Conocimiento | no disponible | no disponible | 71,20% | +0,35 pp (según texto de la model card) |
| AIME 2025 (pass@1, media 2 semillas, tope 32K) | Matemáticas | no disponible | no disponible | 45,00% | no disponible |

## Requisitos de hardware

- VRAM medida por el autor: 10,59 GiB con contexto de 128K usando el GGUF E28-MXFP4_MOE en una NVIDIA L4.
- GPU de 12 GB: variante `uta-oss-18b-E28-MXFP4_MOE.gguf` (10,29 GB) más `mmproj-uta-oss-18b-Q8_0.gguf` (0,35 GB); es el objetivo de diseño principal.
- GPU de 8 GB: modo híbrido `--preset 8gb` del lanzador `serve_uta.py`.
- GPU de 16 GB o más: variante HQ (`uta-oss-18b-E28-MXFP4_MOE-HQ.gguf`, 10,77 GB) con embeddings y atención en Q8_0, y `mmproj` en F16 (0,65 GB).
- GPU de 24 GB o más: variante F16 (`uta-oss-18b-E28-F16.gguf`, 12,50 GB) para archivo o recuantización personalizada.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) con margen amplio, y en tarjetas de 12 GB y 8 GB según las variantes indicadas.
- Despliegue: llama.cpp / llama-server (versión b12777 o superior) mediante `serve_uta.py`; también disponible el checkpoint HF completo para uso con frameworks de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Throughput y latencia: no disponibles en la información proporcionada, más allá de la mención a decodificación especulativa `ngram-mod` sin VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| uta-oss-18b | 18,5B / ~3,6B | 128K | Apache-2.0 | Sí (InternViT-300M) | GGUF modular y checkpoint HF |
| openai/gpt-oss-20b (base) | ~20B / ~3,6B | no disponible en la información | Apache-2.0 | No declarado | Pesos abiertos en Hugging Face |
| OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview | no disponible | no disponible | no disponible | Sí (origen de la torre de visión) | Pesos abiertos en Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; los únicos datos de rendimiento son los del propio modelo frente a su base podada sin ajuste.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el conocimiento y los datos de gpt-oss-20b, es probable que arrastre sus sesgos, pero no hay datos concretos.
- Alucinación: no hay evaluación específica publicada; como todo modelo generativo, puede producir contenido plausible pero falso, especialmente en conocimiento posterior a junio de 2024.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse.
- Corte de conocimiento: junio de 2024, heredado del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero la model card remite a los archivos `LICENSE`, `NOTICE` y `USAGE_POLICY`, que conviene revisar antes de desplegar en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- El ajuste de visión depende de capas del ViT tomadas de un tercer modelo (InternVL3_5), lo que añade dependencias de licencia y procedencia que conviene comprobar.
- El despliegue óptimo está ligado a llama.cpp (b12777 o superior) y al lanzador propio; otros motores de inferencia no están validados en la información disponible.
- La poda de expertos de 32 a 28 puede afectar a capacidades especializadas poco representadas en el ajuste, aunque el autor reporta mejoras agregadas en los benchmarks declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kasui-ai/uta-oss-18b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Origen de la torre de visión: https://huggingface.co/OpenGVLab/InternVL3_5-GPT-OSS-20B-A4B-Preview-HF
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset AIME 2025: https://huggingface.co/datasets/yentinglin/aime_2025
