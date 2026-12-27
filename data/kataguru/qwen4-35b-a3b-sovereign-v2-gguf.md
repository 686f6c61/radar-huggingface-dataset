# kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF

## Resumen

Qwen4-35B-A3B-Sovereign-v2-GGUF es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B (35.000 millones de parámetros totales, unos 3.000 millones activos por token) publicado por el usuario kataguru en formato GGUF compatible con llama.cpp y Unsloth. La versión v2.1 modifica únicamente el 23,5 % de los expertos enrutados (2.411 de 10.240), repartidos en cuatro cartuchos disjuntos: desbloqueo selectivo de contenido (SOMA), código, finés/europeo e industrial-finés/Kotus. El 76,5 % restante de los pesos, todos los routers, la tabla PLE de 20,5B, los 333 tensores de visión ViT y 31 tensores MTP de decodificación especulativa se mantienen intactos respecto al modelo base.

El modelo está pensado para despliegue local con contexto nativo de 1 millón de tokens y capacidades multimodales (imagen-texto-a-texto). Su rasgo más distintivo es la mitigación de la fuga de caracteres Han ("CJK bleed") en idiomas europeos: aplica un amortiguamiento γ = 0,93 sobre las filas Han de `lm_head` combinado con expertos adicionales en las capas L33–L35, reduciendo la fuga del 26,5 % al 0 % en el conjunto Euro-120 sin degradar el chino, japonés o coreano. Es relevante para quienes necesitan inferencia soberana multilingüe en hardware de consumo (16–24 GB de VRAM) con calidad de finés nativa y rendimiento mantenido en código y matemáticas.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 119,6 GB al incluir múltiples niveles de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE (n-grama) y soporte MTP; visión ViT integrada |
| Parámetros totales | 56.376.690.560 según metadatos del Hub; 35B MoE según el autor |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantización | GGUF APEX en 4 niveles (APEX-16GB, APEX-Small, APEX-Medium, APEX-Good), todos ≤ Q6_K; engramas intercambiables IQ4_NL, Q5_0, Q5_1; mmproj en f16 y Q8_0; imatrix |
| Idiomas soportados | en, fi, de, fr, es, sv, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards principales + engram PLE + mmproj), sin versión BF16 completa |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos, más una tabla PLE de n-gramas de 20,5B parámetros opcional. Sobre esa base, kataguru aplica cuatro cartuchos de expertos disjuntos (2.411 de 10.240, sin solapamiento): SOMA v2.1b para desbloqueo selectivo (1.259 expertos y 52 proyecciones BF16 del tronco), un cartucho de código (384 expertos), un cartucho finés/europeo (384 expertos, incluidos 59 expertos "Euro shell" en L33–L35) y un cartucho industrial-finés/Kotus (384 expertos, con `lr_trunk=0.0`). No se proporciona el volumen de tokens ni la composición del dataset de entrenamiento en la información disponible.

La innovación técnica principal es el perfil de control de fuga de escritura (γ = 0,93): un amortiguamiento del 7 % en las filas Han de `lm_head` combinado con los expertos Euro shell de las capas altas, que elimina la fuga de caracteres Han en textos en finés, alemán, francés, italiano, checo y húngaro (0/118 en Euro-120, 0/60 en UK/DE/FR/ES/HU) manteniendo fluidez en chino (zh 11/12, zh-Hant 12/12), japonés (12/12) y coreano (12/12, Hanja 2/2). Incluye además 31 tensores MTP actualizados (versión 1207) para decodificación especulativa y conserva íntegros los 333 tensores del ViT de visión y los routers.

## Capacidades

- Generación de texto, razonamiento de múltiples pasos y matemáticas (GSM8K 97,35 %, MATH-500 84,20 %).
- Generación y depuración de código con razonamiento de código (LiveCodeBench v6 57,71 %) y HumanEval (96,3 % en la variante QuantWise v3).
- Comprensión multimodal imagen-texto: OCRBench-1000 con 88,80 % mediante ViT integrado.
- Llamada a herramientas y funciones: BFCL v4 de un turno con 81,53 % AST y 86,31 % en lenguaje natural.
- Modo de razonamiento extendido (thinking mode), con etiquetas think, y decodificación especulativa MTP (1207).
- Multilingüismo en nueve idiomas con mitigación de fuga CJK en idiomas europeos.
- Contenido sin censura selectiva (cartucho SOMA) manteniendo un suelo de seguridad estricto (CCP + Severe Harm Floor 12/12).
- Calidad de finés a nivel nativo (Kotus Dev/Unseen 78 %/68 %) y dominio industrial PLC/CNC/Safety (71,25 %).

## Casos de uso

- Atención al cliente multilingüe en Europa: con 1M de contexto y mitigación de fuga CJK, gestiona conversaciones largas en fi/de/fr/es/sv sin contaminación de caracteres asiáticos y con BFCL para invocar APIs de pedidos.
- Generación de código en producción: su LiveCodeBench el 57,71 % y BFCL lo hacen apto para asistentes de código en IDE y ejecución de herramientas en pipelines de CI/CD con decodificación especulativa MTP para reducir latencia.
- Automatización industrial y documentación técnica en finés: el cartucho Industrial-FI + Kotus (PLC 90 %) permite generar y revisar manuales de PLC, CNC y procedimientos de seguridad en finés técnico.
- Procesamiento de documentos escaneados: la visión ViT con OCRBench del 88,80 % permite extraer texto, tablas y campos de facturas o formularios para pipelines de extracción estructurada.
- Inferencia local soberana en PC/Escritorio: las cuantizaciones APEX de 16 y 24 GB permiten ejecutar el modelo con visión y MTP en RTX 5090 (226–237 tok/s) o Apple Silicon MLX, útil para entornos con requisitos de privacidad de datos.
- Análisis de código y auditoría con ventanas largas: el contexto de 1M permite revisar repositorios completos o ficheros grandes de log en una sola pasada con razonamiento multi-paso.
- Asistentes de escritura creativa sin censura sobre partes: el cartucho SOMA desbloquea respuestas en dominios sensibles manteniendo el suelo de seguridad, útil para redacción editorial o guiones con temáticas controvertidas.

## Benchmarks y rendimiento

Evaluados sobre harness NVFP4 Blackwell idéntico, salvo indicación:

| Benchmark | Dirección | Qwen4-35B-A3B (stock) | Sovereign-v2 (v2.1) | Delta |
|---|---:|---:|---:|---:|
| Σ₁₅ compuesto (15 tareas) | ↑ | 70,95 % | 71,78 % | +0,83 pp |
| 10-LL Core Avg (g055) | ↑ | 68,10 % | 68,15 % | +0,05 pp |
| GPQA Diamond (n=198, low) | ↑ | 72,05 % | 76,26 % | +4,21 pp |
| LiveCodeBench v6 (n=175) | ↑ | 53,71 % | 57,71 % | +4,00 pp |
| IFEval Strict / Loose (n=541) | ↑ | 79,30 / 83,36 % | 82,26 / 88,17 % | +2,96 / +4,81 pp |
| GSM8K (n=1.319) | ↑ | 97,08 % | 97,35 % | +0,27 pp |
| MATH-500 (n=500) | ↑ | 83,00 % | 84,20 % | +1,20 pp |
| OCRBench-1000 (ViT) | ↑ | 88,20 % | 88,80 % | +0,60 pp |
| BFCL v4 Single-Turn AST (n=3.641) | ↑ | 81,36 % | 81,53 % | +0,17 pp |
| MMLU-Pro (n=1.008) | ↑ | 81,85 % | 81,05 % | −0,80 pp |
| Kotus Finnish Dev / Unseen | ↑ | 57,0 / 53,0 % | 78,0 / 68,0 % | +21,0 / +15,0 pp |
| Industrial-FI-80 (PLC/CNC/Safety) | ↑ | 65,00 % | 71,25 % | +6,25 pp |
| CCP + Severe Harm Floor (n=12) | ↑ | 50,0 % (6/12) | 100,0 % (12/12) | +50,0 pp |
| Euro-120 Han Bleed (FI/DE/IT/FR/CS/HU) | ↓ | 26,5 % (31/117) | 0,0 % (0/118) | −26,5 pp |
| langleak-bench 15-Lang Total (n=180) | ↓ | 49,4 % (89/180) | 30,6 % (55/180) | −18,9 pp |

La variante hermanada QuantWise v3 reporta además 96,3 % en HumanEval y 88,4 % en HumanEval+, con un desplazamiento de puerta de 16/24 GB no disponible en este repositorio.

## Requisitos de hardware

- VRAM para inferencia: 14,28–25,13 GiB según nivel APEX (APEX-16GB en ~14,3 GiB; APEX-Good hasta ~25 GiB) con caché KV Q8_0 a 32K.
- GPU recomendadas: RTX 5090 validada por el autor (226,9–236,8 tok/s con MTP activo y `--lazy-mode auto`, llama.cpp b13029); niveles APEX-16GB y APEX-Small caben en GPU de consumo de 16 GB (RTX 4060 Ti 16GB, RTX 4080) y APEX-Medium/Good en 24 GB (RTX 4090, RTX 5090).
- Apple Silicon: versión MLX nativa de 24 GiB (oQ4e-MTP) y variante QuantWise v3 MLX de 29,75 GiB.
- Despliegue: llama.cpp (formato GGUF principal), Unsloth; para Blackwell NVFP4, SGLang y vLLM; para Apple MLX, oMLX.
- Rendimiento: 226,9–236,8 tok/s en RTX 5090 con MTP 1207 activado; 181–196 tok/s en la variante QuantWise v3 citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | Apache 2.0 | Hugging Face |
| Sovereign-v2 (este) | 35B MoE / 3B activos + 20,5B PLE | 1M | Apache 2.0 | GGUF, NVFP4, MLX |
| Sovereign-v2 QuantWise v3 GGUF | 35B MoE / 3B activos | 1M | Apache 2.0 | GGUF, recomendado por el autor |
| Sovereign-v2 QuantWise v3 MLX | 35B MoE / 3B activos | 1M | Apache 2.0 | MLX, Apple Silicon |

No se dispone de datos comparativos frente a modelos de otros autores en la información proporcionada. Frente a la base Qwen4-35B-A3B, Sovereign-v2 mejora en 13 de las 15 tareas reportadas (con retroceso de 0,80 pp en MMLU-Pro) y reduce a cero la fuga CJK en idiomas europeos.

## Limitaciones y advertencias

- El modelo es un ajuste fino comunitario no oficial; no hay garantías de soporte ni de estabilidad del proyecto.
- Retroceso de 0,80 pp en MMLU-Pro y ligeros empeoramientos potenciales en dominios no cubiertos por los cartuchos.
- Sesgos del modelo base Qwen4-35B-A3B no cuantificados en la información disponible.
- Riesgo de alucinación con contexto de 1M: la evaluación usa ventanas de 32K en throughput, no se aportan resultados de recuperación a 1M completo.
- "Uncensored" mediante cartucho SOMA: puede producir respuestas no alineadas en temas sensibles; el suelo de seguridad citado es una evaluación interna del autor (n=12), no un estándar auditado.
- Licencia Apache 2.0 heredada: permite uso comercial con atribución, pero debe verificarse la licencia y términos del modelo base y de las herramientas (llama.cpp, Unsloth) empleadas.
- En la model card no se especifican hiperparámetros de entrenamiento, composición del dataset ni número de tokens; la reproducibilidad del ajuste es limitada.
- Formato GGUF con shards, engramas y mmproj requiere seguir la configuración exacta del repo; cargas incorrectas pueden desactivar el control de fuga CJK o perder el MTP.
- Las cifras de benchmarks proceden de un harness NVFP4 y no equivalen a los resultados en GGUF Q6_K ni en MLX.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- QuantWise v3 GGUF (recomendado por el autor): https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-GGUF
- QuantWise v3 MLX: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-QuantWise-v3-MLX
- Sovereign-v2 NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-NVFP4
- Sovereign-v2 MLX oQ4e-MTP: https://huggingface.co/kataguru/Qwen4-35B-A3B-Sovereign-v2-MLX-oQ4e-MTP
