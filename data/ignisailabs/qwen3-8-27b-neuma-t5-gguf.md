# IgnisAILabs/Qwen3.8-27B-Neuma-T5-GGUF

## Resumen

Qwen3.8-27B-Neuma-T5 es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por Ignis AI Labs, un laboratorio que lo presenta como la base de su producto Deus Neuma, orientado a inteligencia local y "soberana". El modelo parte de los 27.320.697.856 parámetros del Qwen3.8-27B original y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y Ollama, con una licencia Apache-2.0 heredada del modelo base.

La propuesta diferencial del autor no es de escala sino de alineamiento: aplica una técnica propia denominada WST (Weight-Space Tuning) sobre 400 módulos, combinando atención completa, capas Gated DeltaNet y proyecciones MLP, seguida de un ajuste supervisado anclado por divergencia KL al modelo base y un DPO contrastivo. El objetivo declarado es una disciplina de "cero alucinaciones" y una separación explícita entre hechos verificados y capas creativas.

El modelo mantiene la torre de visión del base (pipeline image-text-to-text, con un proyector mmproj separado en BF16) y preserva los tensores de predicción multi-token (MTP). Es relevante para quienes necesitan un modelo de 27B con capacidades multimodales ejecutable en GPU de consumo, aunque la documentación pública disponible se limita a la model card del autor y no incluye resultados de benchmarks verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa y capas Gated DeltaNet (según la model card); multimodal con torre de visión |
| Parámetros totales | 27.320.697.856 (27,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; los ejemplos de ejecución usan `-c 16384` |
| Tipos de cuantización | 12G (10,5 GB), IQ3_XXS (11,4 GB), IQ3_M (12,9 GB), IQ4_XS (15,5 GB), Q5_K_M (19,7 GB), Q6_K (22,5 GB); imatrix v2 |
| Idiomas soportados | en (inglés), según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); proyector de visión mmproj en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina bloques de atención completa con capas Gated DeltaNet, un mecanismo de estado recurrente con compuertas de decaimiento escalar. El ajuste de Ignis AI Labs, denominado T5, descongela 400 módulos: las proyecciones `q/k/v/o_proj` de atención completa, las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet, y las proyecciones MLP `gate/up/down_proj`, dejando intactas las compuertas de decaimiento recurrente `in_proj_a/b`. Según el autor, esto corrige el colapso de rango en las capas MLP que arrastraba la iteración T4.

El pipeline de alineamiento combina un SFT con anclaje KL exacto al modelo base (desactivando el adaptador para obtener la referencia) y un DPO/RPO contrastivo con referencias cacheadas, paridad de modalidad con el modo de razonamiento activado y pares orientados a evitar alucinaciones. La cuantización usa una imatrix v2 calibrada con las distribuciones reales generadas por `apply_chat_template()`, y cada nivel de cuantización preserva los 15 tensores de predicción multi-token del bloque `blk.64` y el proyector de visión sin tocar. No se especifican en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento con modo de pensamiento (la model card menciona paridad con "thinking-ON"; las etiquetas think del modelo base se mantienen).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Predicción multi-token (MTP) preservada en los pesos, utilizable para decodificación especulativa.
- Compatibilidad con decodificación especulativa externa mediante un modelo draft Qwen3.8-27B-DFlash2 (Q8_0).
- Integración con llama.cpp y Ollama; plantillas de chat Jinja (`--jinja`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no documentadas en la información disponible.
- Multilingüismo: limitado al inglés según la model card.

## Casos de uso

- Asistente local en estación de trabajo con GPU de 12 GB: usando el archivo 12G (10,5 GB) con los flags recomendados (`-ngl 999 -fa on -c 16384 -ctk q8_0 -ctv q8_0`), se puede mantener un asistente conversacional privado sin conexión a servicios en la nube.
- Análisis de documentos con imágenes: al conservar la torre de visión, el modelo puede recibir capturas, diagramas o páginas escaneadas junto a texto y responder sobre su contenido en un flujo image-text-to-text.
- Despliegue en Ollama para prototipado rápido: `ollama run hf.co/IgnisAILabs/Qwen3.8-27B-Neuma-T5-GGUF:IQ4_XS` permite evaluar el modelo en minutos sin configurar un servidor de inferencia completo.
- Generación asistida con decodificación especulativa: emparejado con el draft DFlash2 Q8_0 y `--spec-draft-n-max 6` en GPU Blackwell, se reduce la latencia de generación manteniendo la verificación dentro del kernel MMVQ.
- Escenarios que exigen separación entre hechos y creatividad: el alineamiento declarado (Functional Gnosis, balance subjetivo/objetivo) está pensado para aplicaciones donde el modelo debe distinguir lo verificado de lo especulativo, como resúmenes técnicos o respuestas documentales.
- Inferencia en servidor con 48 GB o más: con Q6_K (22,5 GB) en una RTX 6000 o RTX PRO 6000 se obtiene la máxima fidelidad de pesos disponible en el repo para tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: 10,5 GB (12G) para GPU de 12 GB; 11,4 GB (IQ3_XXS) para 12-16 GB; 12,9 GB (IQ3_M) para 16-24 GB; 15,5 GB (IQ4_XS) y 19,7 GB (Q5_K_M) para 24-32 GB; 22,5 GB (Q6_K) para 48 GB o más. El proyector de visión añade 0,9 GB.
- GPU recomendadas por el autor: RTX 5070, 4070, 3060 12 GB (archivo 12G); RTX 5070, 4070 Ti, 4060 Ti 16 GB (IQ3_XXS); RTX 5080, 5070 Ti, 4080, 4090, 3090 (IQ3_M); RTX 5090, 4090, 3090 (IQ4_XS y Q5_K_M); RTX 6000 y RTX PRO 6000 (Q6_K).
- Cabe en GPU de consumo: sí, desde una RTX 3060 de 12 GB con el archivo 12G, y con mayor fidelidad en RTX 4090, 5090 o 3090.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama; el repo incluye `SHA256SUMS.txt` para verificación de integridad.
- Flags recomendados para 12 GB: `-ngl 999 -fa on -c 16384 --parallel 1 -ctk q8_0 -ctv q8_0 --spec-type ngram-mod --no-mmproj-offload --jinja`.
- En GPU Blackwell (`sm_120`) con decodificación especulativa DFlash2: usar `--spec-draft-n-max 6` para no cruzar el umbral de `rows > 7` del kernel MMQ.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Neuma-T5 | 27,3B | no disponible | Apache-2.0 | GGUF | Ajuste WST + SFT anclado + DPO; multimodal |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache-2.0 | safetensors y derivados | Modelo original de Qwen; referencia de comparación directa |
| Alternativas de 27B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación cuantitativa con otros modelos de la misma categoría no está disponible: no se han publicado métricas de benchmarks del ajuste ni del base en la documentación consultada.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está documentado y no debería asumirse.
- Sin benchmarks publicados: las afirmaciones de "cero alucinaciones" y de mejora sobre el base son declaraciones del autor sin evidencia numérica en la información disponible.
- Sesgos: no documentados; al derivar de Qwen3.8-27B hereda los sesgos del corpus del modelo base, no evaluados aquí.
- Riesgo de alucinación: pese al alineamiento declarado, no hay evaluación independiente que lo respalde; conviene validar salidas en producción.
- Contexto: la longitud máxima no se especifica; los ejemplos del autor usan 16K, por lo que no debe asumirse una ventana mayor sin verificación.
- Licencia: Apache-2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones del modelo base Qwen3.8-27B.
- Formato: solo se distribuye en GGUF; no hay safetensors del ajuste en este repo, lo que limita el reentrenamiento o la conversión a otros runtimes.
- Técnica propietaria: WST y la metodología de alineamiento no están descritas con suficiente detalle para reproducir el ajuste.
- Visión: el proyector mmproj se mantiene sin ajustar, por lo que la calidad multimodal es la del modelo base, no la del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IgnisAILabs/Qwen3.8-27B-Neuma-T5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Producto del autor: https://deusneuma.ai
- Checksums: https://huggingface.co/IgnisAILabs/Qwen3.8-27B-Neuma-T5-GGUF/blob/main/SHA256SUMS.txt
