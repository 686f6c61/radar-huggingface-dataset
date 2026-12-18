# DreamStarPaint/AetherPoem-PNN

## Resumen

AetherPoem-PNN es un generador de poesía clásica china regulada (近体诗: 五绝, 七绝, 五律 y 七律) desarrollado por DreamStarPaint, construido sobre una arquitectura denominada Loop-PNN (Physical Neural Network) que prescinde por completo de componentes Transformer: no emplea atención por producto escalar, ni LayerNorm, ni bloques FFN con GELU/ReLU/SiLU, ni tabla posicional aprendida. El modelo tiene 7,93 millones de parámetros, un vocabulario de 8.016 tokens a nivel de carácter y un campo de estado de osciladores complejos de dimensión 384 (192 complejos) con 6 cabezas.

El problema que aborda es la generación de verso regulado con restricciones duras de métrica: número de versos, número de caracteres por verso, patrón tonal en posiciones clave y grupo de rima. El modelo se entrenó sobre 424.676 poemas (552.631 secuencias, 31,89 millones de tokens) extraídos de los datasets DreamStarPaint/AetherPoem-Poem-Corpus y DreamStarPaint/AetherPoem-Seq-Cache.

Es relevante como caso de estudio de arquitecturas alternativas al Transformer en el dominio del lenguaje, con una propuesta física explícita (evolución de un campo de osciladores, ocupación de Boltzmann, resonancia de Lorentz, fase retardada) y una señal de parada adaptativa basada en el parámetro de orden de Kuramoto. La relación de aproximadamente 4 tokens por parámetro implica un riesgo alto de memorización, reconocido explícitamente por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-PNN: campo de estado de osciladores complejos con pipeline físico de 8 etapas; un bloque físico compartido en bucle 4 veces (pre ×1 → shared ×4 → post ×1) |
| Parametros totales | 7.928.124 (7,93 M) |
| Parametros activos | No aplica (no es MoE); el bucle reutiliza los mismos pesos 4 veces |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, fichero `pnn_v71_best.pt` de 31,7 MB) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) más `vocab.json`; alojados en ModelScope, no en el repositorio de Hugging Face |

## Arquitectura y entrenamiento

Loop-PNN modela la secuencia como la evolución de un campo de osciladores complejos Ψ ∈ ℂ^(N×d/2), almacenado como dos canales reales [Re | Im]. Cada capa aplica ocho operadores con identidad física: polarización (proyecciones Q, K, V interpretadas como modos emisor, receptor y de radiación); núcleo de coherencia Φ_ij = −⟨q_i, k_j⟩/√d_k, donde el producto escalar equivale a un coseno de diferencia de fase; ocupación de Boltzmann con núcleo causal A_ij = softmax_j(β·Φ_ij + log Θ_τ(T_i−T_j)) con Θ_τ(t) = σ(t/τ), que degenera en máscara dura de Heaviside cuando τ→0; resonancia de Lorentz K_ij = γ_iγ_j / ((ω₀_i−ω₀_j)² + ¼(γ_i+γ_j)²); fase retardada P_ij = e^{−iωR_ij/c} de módulo unitario; onda estacionaria Ψ ← (A ⊙ K^λ ⊙ P)·V; resonancia más residual Ψ ← Ψ + g(Ψ) con g(u;δ) = u/√(1+δ²), única no linealidad; y normalización de energía Ψ ← Ψ·√m/√(‖Ψ‖²+ε), que sustituye a LayerNorm. Un preludio calcula el campo temporal E_ik = exp(i·ω_k·T_i) y una sonda de frecuencia ω₀_i = ω_min·exp(log_span·σ(s_ωᵀx_i)), de modo que la posición entra como fase unitaria y el contenido como huella espectral por token y cabeza.

El bucle aplica un único `PNNLayer` cuatro veces con pesos idénticos, con actualización Ψ ← Ψ + s·(out − Ψ) y s = 0,5. Tras cada ronda se registra el parámetro de orden r_t = |mean(e^{iθ})| ∈ [0,1], medida de sincronización de Kuramoto; si r_t > 0,86 durante dos rondas consecutivas, la inferencia se detiene antes, lo que constituye una profundidad de cómputo adaptativa. El entrenamiento usó 424.676 poemas convertidos en 552.631 secuencias y 31,89 millones de tokens. No se documenta en la información disponible si hubo RLHF, DPO u otra fase de alineamiento. El autor advierte de tres reglas que rompen el modelo si se violan, siendo la más crítica aplicar la máscara causal antes del softmax.

## Capacidades

- Generación de texto en chino a nivel de carácter con vocabulario de 8.016 tokens (incluye 8 tokens especiales).
- Generación de verso regulado en las formas 五绝, 七绝, 五律 y 七律, además de verso libre.
- Garantías duras sobre la salida: número de versos, número de caracteres por verso, patrón tonal en posiciones clave y grupo de rima.
- Profundidad de cómputo adaptativa mediante la señal física r_t (parámetro de orden de Kuramoto) con umbral 0,86 durante dos rondas.
- Modelado de secuencia sin atención por producto escalar, sin LayerNorm, sin FFN y sin tabla posicional aprendida.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de poemas regulados con métrica verificable: el modelo impone de forma dura el número de versos, los caracteres por verso, el patrón tonal en posiciones clave y el grupo de rima, por lo que puede usarse para producir 五绝 o 七律 conformes sin post-procesado métrico.
- Herramienta educativa de métrica clásica: al garantizar las restricciones estructurales, sirve para ilustrar patrones tonales y esquemas de rima en la enseñanza de la poesía china regulada.
- Generación condicionada por forma poética: permite seleccionar entre 五绝, 七绝, 五律, 七律 y verso libre como modo de decodificación, útil en aplicaciones de escritura asistida con requisitos formales fijos.
- Investigación en arquitecturas alternativas al Transformer: con 7,93 M de parámetros y sin componentes Transformer, es un banco de pruebas reproducible para comparar mecanismos de atención derivados de física (coherencia, resonancia, fase retardada) frente a atención softmax.
- Estudio de profundidad adaptativa: la señal r_t permite analizar en inferencia cuándo el bucle converge antes de las cuatro rondas, como caso práctico de cómputo condicional sin pesos adicionales.
- Prototipado de bajo coste en CPU o GPU modesta: el fichero de pesos de 31,7 MB y los 7,93 M de parámetros permiten desplegar el modelo en entornos con recursos muy limitados para demos y experimentos.
- Filtrado o puntuación de candidatos poéticos: la NLL del modelo puede emplearse para ordenar poemas generados por otros sistemas según su ajuste al corpus y a las restricciones formales.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo |
|---|---|---|
| NLL en held-out | 1,5160 | 200 poemas completamente excluidos del entrenamiento |
| NLL de validación en el mismo corpus | 0,0941 (ppl 1,099) | Split de validación extraído del corpus de entrenamiento; refleja memorización, no generalización |
| Label gap | −0,0222 | Protocolo held-out (el valor anterior de +0,0760 provenía del protocolo de mismo corpus) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,93 M de parámetros en fp32 el peso ocupa unos 31,7 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint (31,7 MB).
- Opciones de despliegue: el repositorio usa PyTorch y el script `download_weights.py` para obtener `pnn_v71_best.pt` y `vocab.json` desde ModelScope; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor contrasta el modelo con un Transformer genérico, señalando que Loop-PNN sustituye la atención softmax, LayerNorm, la pila de N capas independientes, la tabla posicional aprendida y los bloques FFN, y que carece de equivalente físico al parámetro de orden r para detectar convergencia. No se aportan cifras de rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Riesgo alto de memorización: la relación de aproximadamente 4 tokens por parámetro (31,89 M de tokens para 7,93 M de parámetros) se señala explícitamente en la model card; la NLL de validación en el mismo corpus (0,0941) refleja memorización y no generalización, frente a 1,5160 en held-out.
- Solo soporta chino (zh); no hay capacidades multilingües documentadas.
- Longitud de contexto no disponible, lo que impide evaluar el comportamiento en secuencias largas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de pensamiento.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios, sin restricciones adicionales documentadas.
- Caveat crítico de implementación: la máscara causal debe aplicarse antes del softmax; el orden `softmax-then-multiply` filtra masa de posiciones futuras en el denominador y provoca fuga de información futura en todas las posiciones.
- Los pesos no están en el repositorio de Hugging Face, sino en ModelScope, y requieren ejecutar `download_weights.py`; el tamaño del repo en Hugging Face es de 0,1 GB.
- El modelo está orientado a un dominio muy estrecho (poesía clásica china regulada); no debe asumirse su utilidad en tareas generales de lenguaje.
- No se documentan sesgos específicos, pero el corpus de entrenamiento está limitado a poesía clásica china, lo que sesga el vocabulario y la distribución de salida hacia ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/DreamStarPaint/AetherPoem-PNN
- ModelScope (pesos): https://www.modelscope.cn/models/DreamStarPaint/AetherPoem-PNN
- Demo en ModelScope Studio: https://modelscope.cn/studios/DreamStarPaint/AetherPoem-PNN
- Paper: https://arxiv.org/abs/2612.26501
- Dataset de secuencias: https://huggingface.co/datasets/DreamStarPaint/AetherPoem-Seq-Cache
- Dataset de corpus de poemas: https://huggingface.co/datasets/DreamStarPaint/AetherPoem-Poem-Corpus
