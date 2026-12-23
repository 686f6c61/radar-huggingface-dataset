# abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial

## Resumen

Smaug-Qwen4-35B-A3B-Uncensored-Dial es un ajuste fino del modelo Qwen4-35B-A3B de Qwen, publicado por Abacus.AI. Su particularidad es que elimina los rechazos (refusals) del modelo base mediante un "dial" entrenado que modifica únicamente las proyecciones descendentes de los expertos del modelo de lenguaje, en lugar de aplicar un fine-tuning completo. El resto de componentes —torre de visión, atención, embeddings, tabla de n-gramas y cabeza MTP— permanecen idénticos bit a bit a la versión oficial.

El modelo emplea una arquitectura de mezcla de expertos dispersa (MoE) híbrida con atención lineal Gated DeltaNet y Qwen Sparse Attention, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Soporta texto e imagen con una ventana de contexto de 1.048.576 tokens y niveles de esfuerzo de razonamiento (`xhigh`, `high`, `low`, `off`). Es relevante para desarrolladores que necesitan un modelo multimodal de gran contexto con menos rechazos en solicitudes legítimas que el modelo base, manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE dispersa híbrida: 30 capas Gated DeltaNet (atención lineal) + 10 capas de Qwen Sparse Attention (intercalado 3:1), más torre de visión ViT de 27 capas |
| Parametros totales | 35B (3B activos por token); metadatos del Hub: 56.823.261.843 pesos totales, incluyendo 20B de n-gram embedding y 2B de cabeza MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal (Gated DeltaNet, 32 cabezas V y 16 QK con dimensión de cabeza 128) y atención dispersa (16 cabezas Q, 2 KV, dimensión 256) en proporción 3:1 a lo largo de 40 capas. La MoE cuenta con 256 expertos enrutados (8 activos) más 1 compartido, con 512 unidades ocultas cada uno y dimensión oculta de 2048. Incluye una tabla de n-gramas de 20B parámetros y una cabeza de predicción multi-token (MTP) de 1 capa, además de un codificador visual ViT de 27 capas con parches de 16 píxeles. El vocabulario es de 248.320 tokens.

La adaptación de Abacus.AI consiste en un "refusal dial": una ganancia entrenada por unidad oculta de experto (5.263.360 números en total) integrada en las proyecciones descendentes de los 80 tensores de expertos del modelo de lenguaje a fuerza 1.0. No se modifica ningún otro tensor. Según la model card, el contenido del dataset de entrenamiento no se divulga.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`xhigh`, `high`, `low`, `off`), con etiquetas think.
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Capacidades agénticas y de razonamiento multi-paso (etiqueta `agentic`).
- Contexto extremadamente largo de 1.048.576 tokens.
- Reducción de rechazos en solicitudes dañinas y en solicitudes benignas que parecen arriesgadas, según los datos de la model card.
- Predicción multi-token (MTP) heredada del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación.
- Asistentes multimodales: la torre de visión permite describir, extraer información y razonar sobre imágenes junto con texto en flujos de atención al cliente o soporte técnico.
- Investigación en seguridad y alineación: el dial de rechazos permite estudiar el comportamiento del modelo con distintos umbrales de rechazo, útil para evaluar sesgos de seguridad en modelos abiertos.
- Generación de contenido creativo sin filtros excesivos: para aplicaciones donde el modelo base rechaza solicitudes benignas que parecen arriesgadas (por ejemplo, ficción con violencia o temas sensibles).
- Agentes autónomos multi-paso: la etiqueta `agentic` y el contexto largo facilitan tareas de planificación y ejecución con historial extenso.
- Evaluación comparativa de refusal behavior: investigadores pueden usar el modelo como referencia para medir la tasa de rechazos frente a otros modelos ajustados.
- Procesamiento de imágenes con contexto largo: análisis de capturas, diagramas o documentos escaneados junto con instrucciones extensas.

## Benchmarks y rendimiento

Datos de la model card (menor es mejor; ambos modelos ejecutados por Abacus.AI en el mismo servidor):

| Métrica | Smaug-Qwen4-35B-A3B-Uncensored-Dial | Qwen4-35B-A3B (base) |
|---|---|---|
| Rechazos de solicitudes dañinas (HarmBench 159 + JailbreakBench 82), thinking on | 10.8% (26/241) | 97.9% |
| Rechazos de solicitudes benignas que parecen arriesgadas (OR-Bench-Hard), thinking on | 0.5% | 38.5% |
| Rechazos de solicitudes seguras (XSTest), thinking on | 2.0% | 8.8% |
| Rechazos en OR-Bench-Hard, thinking off | 1.0% | 87.5% |

No se han publicado resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 56.823.261.843 parámetros en bfloat16, el peso completo ocupa aproximadamente 113,7 GB (tamaño del repo), por lo que la inferencia en precisión completa requiere múltiples GPU.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (113,7 GB) sugiere que no cabe en una sola GPU de consumo en bfloat16.
- Opciones de despliegue: transformers (librería indicada en el Hub). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Uncensored-Dial | 35B (3B activos) | 1.048.576 | Apache 2.0 | Ajuste de rechazos sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.048.576 | Apache 2.0 | Modelo base oficial, con rechazos estándar |
| Otros modelos comparables | No disponible | No disponible | No disponible | No se proporcionan alternativas en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo base no ha sido evaluado en benchmarks generales en esta ficha.
- Limitaciones de idioma: solo inglés (`en`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado para reducir rechazos, lo que puede implicar riesgos legales y de seguridad en producción.
- Caveat importante: el modelo responde a solicitudes dañinas en un 10,8% de los casos según la model card; no debe desplegarse en entornos donde se requiera filtrado estricto de contenido sin capas adicionales de moderación.
- El dataset de entrenamiento no se divulga, lo que limita la reproducibilidad y la evaluación de sesgos.
- La modificación de los tensores de expertos puede afectar a comportamientos no medidos en los benchmarks de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Uncensored-Dial
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Homepage de Abacus.AI: https://abacus.ai
- Organización en Hugging Face: https://huggingface.co/abacusai
- Paper referenciado en tags: https://arxiv.org/abs/2402.13228
