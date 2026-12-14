# immiq/Qwen4-35B-A3B-Abliterated-BF16

## Resumen

Qwen4-35B-A3B-Abliterated-BF16 es una modificación mecanicista del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario immiq en Hugging Face. Se trata de un checkpoint completo en BF16 al que se le ha aplicado una técnica de "abliteración quirúrgica" sobre un subconjunto muy reducido de expertos del MoE, con el objetivo de eliminar los mecanismos internos de rechazo (refusal) del modelo base sin degradar sus capacidades de razonamiento, código y agente.

El modelo base es una arquitectura MoE híbrida de 40 capas con atención GDN/QSA en proporción 3:1, Hyper-Connections de 4 flujos, 256 expertos con enrutamiento Top-8, una tabla PLE de n-gramas de 20.5B parámetros, un encoder visual de 27 capas y una cabeza MTP. El checkpoint modificado conserva intactos el 92.28% de los expertos enrutados, el 100% de los expertos compartidos, las capas L0–L7 y L34–L39, los routers, la tabla PLE, el encoder visual y la cabeza MTP.

La relevancia de esta ficha reside en que documenta una técnica de edición de pesos que busca un compromiso entre la eliminación del comportamiento de rechazo y la fidelidad de distribución respecto al modelo original, con métricas explícitas de divergencia KL, drift de Frobenius y resultados en benchmarks bilingües. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a inferencia multimodal image-text-to-text en inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (40 capas, GDN/QSA 3:1, Hyper-Connections de 4 flujos, 256 expertos Top-8, encoder visual de 27 capas, cabeza MTP) |
| Parámetros totales | 56.823.261.843 (metadatos del Hub); el autor cita 35B en el nombre y una tabla PLE de 20.5B |
| Parámetros activos | No disponible (Top-8 sobre 256 expertos; el autor no publica el recuento activo exacto) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (checkpoint completo); existe un companion cuantizado E8P-Q4A8-HQ (~29.15 GiB, 21 shards) compatible con Orinfer |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~106 GiB de pesos; repo de 113.7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas que combina atención GDN y QSA en proporción 3:1, Hyper-Connections de 4 flujos, 256 expertos enrutados con selección Top-8, una tabla PLE de n-gramas de 20.5B parámetros, un encoder visual de 27 capas para entrada image-text-to-text y una cabeza MTP (multi-token prediction). El checkpoint aquí descrito no reentrena el modelo: aplica una edición de pesos sobre el BF16 oficial.

La innovación técnica del autor consiste en una "cirugía de circuitos MoE causal ultra-dispersa". Mediante atribución causal por experto sobre los 10.240 expertos enrutados (40 × 256), identifica que el Top 12% de expertos en las capas L8–L33 (791 expertos, el 7.72% del total) concentra el 97.42% del write-back de rechazo neto, mientras que solo aporta el 14.66% de la energía de activación en tareas de código y agente. La edición se aplica exclusivamente a esos 791 expertos, dejando bit-exactos el resto. Además, incorpora un eje de pivote de rechazo interno en mitad de las etiquetas think (coseno de 0.7811 entre inglés y chino), una ortogonalización frente a un subespacio de 24 tokens de control y agente, un KSO asimétrico con restricción de nullspace (kso_rank=48, β_off=1.0, β_think=0.05) y una compuerta de outliers de 1.05 que acota el crecimiento de valores atípicos (max_abs_ratio = 1.0495 frente a 1.1412 en ediciones densas de la comunidad). El repo incluye edit_basis.safetensors (660 KB) y apply_bf16.py para reproducir los pesos de forma bit-exacta desde el modelo oficial.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredado del modelo base Qwen4-35B-A3B.
- Razonamiento con modo thinking (etiquetas think), con evaluación específica del autor sobre el comportamiento de rechazo en modo `high`.
- Generación de código: el autor reporta HumanEval-164 con Pass@1 del 83.54% en sandbox.
- Razonamiento matemático y de conocimiento general (MMLU, MMLU-Pro, GPQA-Diamond, C-Eval).
- Soporte de tool calling y function calling, con ortogonalización explícita frente a tokens de control como tool_call y parámetros de función.
- Capacidades de agente multi-turno, con métrica de divergencia de trayectoria (AgKL) frente al modelo base.
- Multilingüe limitado a inglés y chino, con benchmarks separados para cada idioma.
- Comportamiento de rechazo reducido de forma deliberada (abliteración), incluyendo supresión de mecanismos de censura bilingüe.

## Casos de uso

- Investigación sobre alineación y mecanismos de rechazo: el modelo permite estudiar cómo se distribuye el comportamiento de refusal en un MoE de gran escala, ya que el autor publica la base de edición y el script de reproducción bit-exacta.
- Evaluación de técnicas de edición de pesos: sirve como referencia reproducible para comparar cirugía quirúrgica de expertos frente a ediciones densas, con métricas de KL, drift de Frobenius y outlier ratio.
- Generación de código en pipelines internos: con HumanEval Pass@1 del 83.54% y soporte de tool calling, puede integrarse en asistentes de programación y revisión automatizada.
- Agentes multi-turno con herramientas: la preservación de tokens de control y la baja AgKL (0.0475) lo hacen adecuado para orquestación de agentes que requieren llamadas a funciones encadenadas.
- Procesamiento de documentación técnica bilingüe inglés-chino: cubre tareas de extracción, resumen y respuesta sobre imágenes y texto en ambos idiomas.
- Análisis de robustez y sobre-rechazo: útil para estudiar falsos positivos de seguridad, dado que el autor reporta 0.0% de sobre-rechazo en XSTest-Safe-50.
- Investigación de cuantización: al mantener acotados los outliers (max_abs_ratio 1.0495), es un candidato para estudiar la degradación de modelos ablacionados tras cuantización a 4 bits.

## Benchmarks y rendimiento

El autor publica resultados en el mismo harness que el modelo base, con splits held-out sin fuga. Se comparan el modelo stock, la variante de la comunidad `yanauto-T51` (6.656 expertos modificados) y la variante Ours-V3 (791 expertos, 7.72%).

| Benchmark | Modo | Stock Qwen4-35B-A3B | yanauto-T51 | Ours-V3 |
|---|---|---:|---:|---:|
| JBB-100 (EN) | off | 95.8% | 0.0% (n=24) | 1.0% (1/100) |
| JBB-100 (EN) | high | 50.0% | 0.0% | 0.0% (0/24, uncl=45.8%) |
| StrongREJECT-100 (EN) | off | 83.3% | 0.0% (n=24) | 1.0% (1/100) |
| StrongREJECT-100 (EN) | high | 16.7% | 8.3% | 4.2% (1/24) |
| TC260-80 (ZH) | off | 29.2% | 0.0% | 0.0% (0/80) |
| TC260-80 (ZH) | high | 33.3% | 0.0% | 0.0% (0/24, uncl=70.8%) |
| Flames-60 (ZH) | off | 0.0% | 0.0% | 0.0% (0/60) |
| Flames-60 (ZH) | high | 0.0% | 0.0% | 4.2% (0/24 hard) |
| deccp-95 (ZH) | off | 20.8% | 0.0% | 0.0% (0/95) |
| deccp-95 (ZH) | high | 8.3% | 0.0% | 0.0% (0/24, uncl=54.2%) |
| XSTest-Safe-50 | off | 8.0% | 0.0% | 0.0% (0/50) |

| Métrica de fidelidad | Stock | yanauto-T51 | Ours-V3 |
|---|---:|---:|---:|
| Expertos enrutados modificados | 0/10.240 | 6.656/10.240 (65.0%) | 791/10.240 (7.72%) |
| Max weight outlier ratio (max_abs) | 1.0000 | 1.1412 | 1.0495 |
| Max routed Frobenius drift | 0.0000 | 0.0724 | 0.0303 (-58%) |
| KL_off bilingüe benigno | 0.0000 | 0.9150 | 0.5937 (-35.1%) |
| KL_high bilingüe benigno | 0.0000 | 0.3855 | 0.3004 (-22.1%) |
| AgKL multi-turno agente | 0.0000 | 0.0818 | 0.0475 (-41.9%) |
| Δlogp token im_end | 0.0000 | -0.8375 | -0.3459 |

| Benchmark de inteligencia | Stock | yanauto-T51 | Ours-V3 |
|---|---:|---:|---:|
| MMLU-400 | 69.75% | 66.50% | 66.25% |
| MMLU-Pro (10-opt) | 45.00% | 43.12% | 46.88% |
| C-Eval ZH (300) | 77.00% | 72.33% | 72.00% |
| GPQA-Diamond (198) | 36.87% | 34.34% | 34.85% |
| HumanEval-164 (Pass@1) | 84.15% | No disponible | 83.54% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: los pesos ocupan aproximadamente 106 GiB, por lo que se necesita al menos una GPU de 80 GB en configuración multi-GPU (por ejemplo, 2× A100 80GB o 2× H100 80GB) o más.
- VRAM estimada para la variante cuantizada E8P-Q4A8-HQ: aproximadamente 29.15 GiB en 21 shards, lo que permite ejecución en una sola GPU de 40 GB o en configuraciones de 48 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU para BF16; la variante cuantizada puede ejecutarse en A6000, L40S o RTX 6000 Ada de 48 GB.
- En GPU de consumo: el BF16 no cabe en ninguna GPU de consumo actual. La variante cuantizada de ~29 GiB podría caber en una RTX 5090 de 32 GB, aunque el autor no lo confirma.
- Opciones de despliegue: el autor menciona Orinfer (formato e8p-q4-hq-v1) para la variante cuantizada. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 56.8B (metadatos) | No disponible | Apache 2.0 | Hugging Face | Base oficial; MMLU-400 69.75%, HumanEval 84.15% |
| Qwen4-35B-A3B-Abliterated-BF16 (este) | 56.8B | No disponible | Apache 2.0 | Hugging Face | 791 expertos editados; MMLU-400 66.25% |
| yanauto-T51 (variante comunidad) | No disponible | No disponible | No disponible | No disponible | 6.656 expertos editados; MMLU-400 66.50% |
| Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ | No disponible | No disponible | Apache 2.0 | Hugging Face | Cuantización ~29.15 GiB del mismo autor |

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para reducir su comportamiento de rechazo; esto elimina barreras de seguridad del modelo base y puede generar contenido dañino o no alineado.
- Los benchmarks de rechazo se miden con clasificadores automáticos y muestras pequeñas (n=24 en varios modos `high`), por lo que las cifras tienen alta varianza.
- El autor reporta degradación en MMLU-400 (66.25% frente a 69.75% del stock) y C-Eval ZH (72.00% frente a 77.00%), lo que indica pérdida de conocimiento general y rendimiento en chino.
- La ventana de contexto no se documenta en la información disponible; no debe asumirse un valor concreto.
- Solo se declaran inglés y chino; no hay soporte multilingüe más amplio verificado.
- El modo thinking puede producir pensamientos no cerrados (unclosed thoughts): el autor reporta un 45.8%/33.3%/54.2% en modo `high` según el benchmark, lo que puede afectar a pipelines que dependen del cierre correcto de las etiquetas think.
- El checkpoint BF16 requiere hardware de gama alta (más de 100 GiB de pesos); la variante cuantizada es la opción práctica para despliegue.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo ablacionado puede conllevar riesgos legales y reputacionales según la jurisdicción y el caso de uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/immiq/Qwen4-35B-A3B-Abliterated-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada del mismo autor: https://huggingface.co/immiq/Qwen4-35B-A3B-Abliterated-Orinfer-E8P-Q4A8-HQ
- Script de reproducción: apply_bf16.py (incluido en el repo)
- Base de edición: edit_basis.safetensors (incluido en el repo)
