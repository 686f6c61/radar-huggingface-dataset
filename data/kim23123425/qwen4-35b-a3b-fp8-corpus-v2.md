# kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2

## Resumen

Qwen4-35B-A3B-FP8-Corpus-v2 es un fine-tuning en coreano del modelo Qwen4-35B-A3B-FP8 de Qwen, publicado por el usuario kim23123425 (identificado en la model card como Corpus-Lab). El modelo conserva la arquitectura MoE (Mixture of Experts) del original, con 56,8 mil millones de parámetros totales y 3 mil millones activos, y añade capacidades de comprensión lectora en coreano, extracción precisa de fragmentos y supresión de caracteres no coreanos (hanzi simplificado, kana, cirílico) en las respuestas.

El fine-tuning se aplicó mediante LoRA de dos etapas (rank=32, alpha=64) sobre 190 módulos de proyección lineal BF16 en las 40 capas del decodificador, afectando únicamente al 0,0404% de los parámetros totales. El resto de pesos (expertos enrutados en FP8, embeddings PLE, codificador visual y predictor MTP) se mantienen bit a bit idénticos al modelo base. La model card reporta mejoras en KorQuAD 1.0 (EM 67,44% → 70,09%), Belebele coreano (+11,14 pp) y KMMLU (+4,0–4,3 pp), además de una reducción del 84% en fugas de caracteres no coreanos en textos largos de alto riesgo.

Es relevante porque demuestra que un ajuste quirúrgico de bajo rango sobre un MoE cuantizado en FP8 puede mejorar el rendimiento multilingüe sin degradar las capacidades de matemáticas, código y tool calling del modelo original, y sin necesidad de reentrenar los expertos enrutados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención híbrida: 10 capas de atención completa y 30 capas de atención lineal |
| Parámetros totales | 56.823.261.843 (~56,8 B) |
| Parámetros activos | ~3 B (según el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (float8_e4m3fn) en expertos enrutados; BF16 en proyecciones lineales del decodificador; escalas float32 por bloque 128×128 |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 64.361 tensores), 68,3 GB de repositorio |
| Pipeline | image-text-to-text (multimodal) |
| Librería | vLLM (compatible con SGLang) |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (revisión aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decodificador: 10 capas de atención completa y 30 capas de atención lineal, con proyecciones de atención completas (q_proj, k_proj, v_proj, o_proj), proyección de salida de atención lineal (linear_attn.out_proj) y expertos compartidos (shared_expert.{gate_proj, up_proj, down_proj}). Incluye un codificador visual (model.visual.*) que lo habilita para tareas image-text-to-text, y un predictor de múltiples tokens (MTP) en la revisión más reciente del modelo base.

El fine-tuning aplicado por el autor es un LoRA de dos etapas (rank=32, alpha=64) sobre 190 tensores BF16 (22.609.920 parámetros aprendidos, 650.117.120 elementos) distribuidos en las 40 capas: 40 proyecciones de atención completa, 30 proyecciones de salida de atención lineal y 120 proyecciones de expertos compartidos. Los expertos enrutados (mlp.experts.*) se mantienen en float8_e4m3fn con escalas float32 por bloque de 128×128 sin recuantizar; las tablas de Per-Layer Embedding (PLE) y el codificador visual también se conservan bit a bit. Según la model card, el entrenamiento combinó SFT y ORPO para corregir la distribución de probabilidad hacia sintaxis coreana y límites de frase precisos.

## Capacidades

- Generación de texto en coreano e inglés con énfasis en prosa coreana natural.
- Comprensión lectora y extracción de fragmentos exactos (KorQuAD 1.0, Belebele).
- Conocimiento experto en coreano (KMMLU).
- Razonamiento matemático y generación de código (capacidades heredadas del modelo base, preservadas según la model card).
- Tool calling / function calling (heredado del modelo base).
- Capacidades multimodales image-text-to-text mediante el codificador visual conservado del modelo base.
- Supresión de caracteres no coreanos (hanzi simplificado, kana, cirílico) en salidas en coreano, con reducción del 84% en textos largos de alto riesgo.
- Soporte de agentes y razonamiento multi-paso (heredado del modelo base).
- Modo de pensamiento (thinking) mediante etiquetas think, según la model card del base.
- Compatible con vLLM y SGLang; el autor proporciona un harness opcional de corrección posterior para entornos que exigen cero caracteres no coreanos.

## Casos de uso

- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con contexto largo y produce respuestas en coreano natural sin contaminación de caracteres chinos o japoneses, lo que reduce la necesidad de post-procesado en entornos de streaming.
- Extracción de respuestas en RAG sobre documentos coreanos: con KorQuAD EM del 70,09% y F1 de 88,14, es adecuado para pipelines de pregunta-respuesta extractiva donde se requiere citar fragmentos exactos del documento fuente.
- Generación de código en producción: conserva las capacidades de código y tool calling del modelo base, por lo que puede integrarse en pipelines de CI/CD y asistentes de programación sin perder rendimiento respecto al original.
- Procesamiento de documentos contractuales o normativos en coreano: la reducción del 84% en fugas de caracteres no coreanos y la mejora en KMMLU (+4 pp) lo hacen útil para revisión de cláusulas y extracción de obligaciones.
- Creación de contenido editorial en coreano: la model card reporta mejoras en estilo de prosa coreana (K-IronBench) y en LongSum pure_ko (97,22% frente a 80,56% del base), lo que lo hace adecuado para resúmenes largos y redacción.
- Asistentes multimodales en coreano: al conservar el codificador visual, puede procesar imágenes con texto en coreano para tareas de descripción, extracción de información de capturas o documentos escaneados.
- Despliegue en servidores NVIDIA con FP8: compatible con vLLM y SGLang en DGX Spark (128 GB), H100/H200, RTX PRO 6000 (80–96 GB) o RTX 5090/L40S en TP=2, lo que permite servir el modelo en infraestructura de producción existente.

## Benchmarks y rendimiento

| Benchmark | Modelo base (Qwen4-35B-A3B-FP8) | Corpus-v2 | Diferencia |
|---|---|---|---|
| KorQuAD 1.0 dev EM (5.774 preguntas) | 67,44% | 70,09% | +2,65 pp |
| KorQuAD 1.0 dev F1 | 86,06 | 88,14 | +2,08 |
| Belebele coreano (4 opciones, 359 preguntas) | 78,55% | 89,69% | +11,14 pp |
| Belebele coreano greedy libre (300 preguntas) | 87,0% | 88,7–89,3% | +1,7–2,3 pp |
| KMMLU coreano (400 preguntas) | 46,0% | 50,0–50,3% | +4,0–4,3 pp |
| Fugas de caracteres no coreanos en 24 textos largos | 16/24 | 8–12/24 | reducción |
| Fugas de hanzi fuera de paréntesis (130 casos) | 6.120 caracteres | 968–985 caracteres | −84% |
| LongSum pure_ko | 80,56% | 97,22% | +16,66 pp |
| Axis 7 (supresión de caracteres no coreanos) | 62,5% | 47,5% | mejora |

No se han publicado resultados de benchmarks de visión ni de matemáticas/código específicos para este fine-tuning en la información disponible; la model card indica que no se remidieron los benchmarks de imagen/visión.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 57 GB para pesos más overhead de activaciones y KV cache; el repositorio ocupa 68,3 GB en disco.
- GPU recomendadas: NVIDIA DGX Spark (128 GB), H100/H200, RTX PRO 6000 (80–96 GB), o RTX 5090/L40S en configuración TP=2.
- No cabe en GPU de consumo individual de 24–32 GB en formato FP8 safetensors; para RTX 3090/4090/5090 o configuraciones híbridas 8–16 GB GPU + 32 GB RAM, el autor remite a la variante GGUF (Q4_K_M, Q2_K) en Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF.
- Opciones de despliegue: vLLM (librería declarada) y SGLang; el autor proporciona harness opcional (v4.6) con ejecución mediante run.sh / run.bat y temperature=0 por defecto para modo documento.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para Apple Silicon Mac, el autor remite a variantes MLX (Splash 8-bit para 96 GB+, Splash 4-bit para 48–64 GB) en repositorios separados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento coreano | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-Corpus-v2 | 56,8 B totales / ~3 B activos | No disponible | ko, en | Apache 2.0 | KorQuAD EM 70,09%; Belebele 89,69% | Hugging Face (316 descargas, 2 likes) |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8 B totales / ~3 B activos | No disponible | ko, en (según base) | Apache 2.0 | KorQuAD EM 67,44%; Belebele 78,55% | Hugging Face (modelo oficial) |
| Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF (variante del mismo autor) | 56,8 B totales / ~3 B activos | No disponible | ko, en | Apache 2.0 | Enfocado a RAG y citas JSON; H1 99,44% de coincidencia | Hugging Face |
| Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF (variante del mismo autor) | 56,8 B totales / ~3 B activos | No disponible | ko, en | Apache 2.0 | Variante GGUF del modelo base ajustado | Hugging Face |

## Limitaciones y advertencias

- El fine-tuning solo modifica 190 tensores BF16 (0,0404% de los parámetros); las capacidades de visión, matemáticas y código dependen íntegramente del modelo base y no se han remedido en la model card.
- La model card advierte que la variante "Season 2" (Step D-93) es una línea hermana entrenada de forma independiente desde Qwen4 para tareas documentales (RAG, citas JSON, contratos); para essays libres, creación de texto largo y conversación diaria se recomienda mantener la Season 1 (este checkpoint).
- El modelo está orientado a coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; la model card reporta 0 casos de fabricación en un test interno de citas JSON (H1), pero no se ofrecen métricas generales de alucinación.
- La supresión de caracteres no coreanos no es total: en textos largos de alto riesgo quedan 968–985 caracteres de hanzi fuera de paréntesis (frente a 6.120 del base), por lo que para entornos que exigen cero fugas se recomienda usar el harness opcional de corrección posterior.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye un archivo MODIFICATIONS.md con la notificación exigida por la sección 4(b) de Apache 2.0; es necesario conservar dicha notificación al redistribuir.
- El repositorio ocupa 68,3 GB y requiere GPU NVIDIA con soporte FP8; no es desplegable en GPU de consumo individual sin recurrir a las variantes GGUF o MLX.
- El autor no publica latencia ni throughput medidos; las estimaciones de rendimiento en producción deben validarse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Revisión del modelo base (MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/aeea6b313e3ce2b4df043194bcb0aa3a5a25ec9c
- Variante GGUF (Season 2, llama.cpp): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt (Blackwell MXFP8/NVFP4): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Variante GGUF (Season 1): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-GGUF
- Archivo de modificaciones (Apache 2.0, sección 4(b)): https://huggingface.co/kim23123425/Qwen4-35B-A3B-FP8-Corpus-v2/blob/main/MODIFICATIONS.md
