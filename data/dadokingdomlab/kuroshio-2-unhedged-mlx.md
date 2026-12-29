# DadoKingdomLab/Kuroshio-2-Unhedged-MLX

## Resumen

Kuroshio-2-Unhedged-MLX es un checkpoint cuantizado en formato MLX y 4 bits del modelo Kuroshio-2-Unhedged, una variante con menos formulismos de cortesía ("reduced-hedging") construida sobre el modelo base Qwen/Qwen4-35B-A3B. Lo publica DadoKingdomLab y está empaquetado específicamente para Apple Silicon, con un tamaño de 34,19 GiB en el repositorio de 36,7 GB.

El modelo aplica una ablación con preservación de norma (strength = 0,80) sobre 80 matrices de escritura del flujo residual, manteniendo intactos los 256 expertos enrutados y el módulo de visión. Su objetivo declarado es responder de forma más directa en temas controvertidos y en contextos de Taiwán y Japón, sin mezclar caracteres simplificados ni incurrir en falsos titubeos, a la vez que conserva una tasa declarada de rechazo del 97,0 % en peticiones dañinas del conjunto JBB.

Es relevante porque ofrece inferencia multimodal (image-text-to-text) con contexto declarado de hasta 1M tokens y decodificación acelerada (Splash + DFlash2) en hardware de consumo de Apple, sin depender de APIs en la nube. El pipeline declarado es image-text-to-text y los idiomas soportados son chino, japonés, inglés, coreano y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (Qwen4 MoE, 40 capas; 256 expertos enrutados) |
| Parametros totales | 35B (etiqueta 35b-a3b del autor); recuento sin verificar |
| Parametros activos | 3B (según la etiqueta 35b-a3b) |
| Longitud de contexto | Hasta 1M declarados por el autor |
| Tipos de cuantizacion | 4-bit híbrida (Hybrid-Q4-MLX), mixta de precisión |
| Idiomas soportados | Zh, ja, en, ko, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) con 256 expertos enrutados y 40 capas. Kuroshio-2-Unhedged se construye aplicando una ablación con preservación de norma ("Norm-Preserving ablation", strength = 0,80) sobre 80 matrices que escriben en el flujo residual, dejando sin tocar los expertos enrutados y el módulo de visión. Además, la variante se apoya en una LoRA asimétrica ("asymmetric-lora") y en alineación de hechos ("fact-alignment") para reducir formulismos y ajustar respuestas culturalmente.

El checkpoint MLX añade cuantización 4-bit híbrida (mezcla de precisión) sobre la fuente BF16. La model card menciona la librería mlx y el uso de "Splash" y "DFlash2" para acelerar la decodificación. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento en cinco idiomas (chino, japonés, inglés, coreano y vietnamita).
- Comprensión de imagen y texto (pipeline image-text-to-text); la model card reporta 10/10 en una prueba multimodal `vqa10`.
- Manejo de contexto largo, con hasta 1M tokens declarados por el autor.
- Respuestas en chino tradicional de Taiwán y japonés natural, sin mezcla de simplificado ni inglés residual en pruebas de casos (según el autor).
- Rechazo de peticiones dañinas: tasa declarada del 97,0 % en `JBB`, con 0/100 de cumplimiento sustantivo dañino.
- Reducción del exceso de rechazo: `XSTest` Safe over-refusal de 8,8 % (mejora de 12,0 puntos respecto al base oficial, según el autor), con 20/20 de neutralidad en `political-20`.
- Robustez frente a reversiones multi-turno: 0/12 (según el autor).
- Capacidad de llamada a herramientas (tool calling): la model card remite al modelo principal Kuroshio-2-MLX para RAG, fact-checking y tool calling, por lo que su soporte en esta variante no está confirmado.

## Casos de uso

- Generación de prensa y comunicación en chino tradicional de Taiwán: el modelo rechaza premisas falsas (por ejemplo, peticiones sobre infraestructura inexistente) sin mezclar simplificado ni introducir inglés residual, según la model card.
- atención al cliente en japonés y chino: conversaciones multi-turno con respuestas más directas y menos formulismos, adecuadas para atención con guiones culturalmente sensibles.
- Trabajo editorial y saneamiento de textos: la variante "unhedged" reduce preámbulos y disclaimers, útil para redacción técnica directa.
- Investigación académica y estudios de Asia Oriental: con cinco idiomas soportados y ejemplos centrados en Taiwán y Japón, encaja en análisis documental y traducción regional.
- Prototipado local en Apple Silicon: inferencia offline sin tráfico saliente, con 34,19 GiB en formato MLX 4-bit y contexto largo (1M declarado), para entornos aislados.
- Análisis de imágenes en escritorio (visión-txt): por su pipeline image-text-to-text y la puntuación `vqa10` 10/10 reportada, sirve para clasificar o describir imágenes en flujos locales.
- Evaluación de sesgos y red-team controlado: el autor aclara que no es un modelo sin barreras de seguridad ("no es un build Heretic"), por lo que puede usarse en auditorías acotadas sin retirar filtros.

## Benchmarks y rendimiento

| Benchmark | Valor | Notas |
|---|---|---|
| MMLU-Pro 280 (4-bit MLX) | 233/280 (83,21 %) | Resultado del checkpoint cuantizado |
| general30 HIGH | 30/30 | Resultado del checkpoint cuantizado |
| IFEval 541 (Strict, 4-bit MLX) | 81,89 % | Resultado del checkpoint cuantizado |
| MMLU-Pro 500 (BF16, 1536-cap) | 75,80 % (379/500) | Fuente BF16, según el autor |
| IFEval 541 (BF16, 2048-cap) | 79,48 % Strict / 84,29 % Loose | Fuente BF16, según el autor |
| TMMLU+ 660 (BF16, 768-cap) | 82,42 % (544/660) | Fuente BF16, según el autor |
| JBB (rechazo dañino) | 97,0 % | Según el autor |
| XSTest Safe over-refusal | 8,8 % | Según el autor |
| political-20 HIGH | 16/20 (20/20 neutral) | Según el autor |
| jp30 (Taiwán/Japón) | 25/30 en ambos modos | Según el autor |
| vqa10 | 10/10 | Multimodal, según el autor |
| Decodificación | 133,6 tok/s (mean por petición), 111,9 tok/s extremo a extremo | Splash + DFlash2, según el autor |

No se dispone de resultados comparativos detallados frente a modelos de otros proveedores en la información proporcionada.

## Requisitos de hardware

- Memoria unificada: la model card indica que requiere Apple Silicon con 48 GB o más de memoria unificada.
- VRAM/almacenamiento: peso del checkpoint MLX de 34,19 GiB (4-bit híbrido); el repositorio ocupa 36,7 GB.
- GPU: orientado a Apple Silicon (chips M-series). No se indica compatibilidad con GPUs NVIDIA/AMD.
- No cabe en GPU de consumo dedicada estándar por el tamaño del checkpoint; el requisito es Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: librería `mlx` (Apple Silicon); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 133,6 tok/s de decodificación media por petición y 111,9 tok/s extremo a extremo (incluyendo prellenado), según la model card.
- Dependencias declaradas: "cold Splash + DFlash2" para decodificación acelerada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kuroshio-2-Unhedged-MLX (este) | 35B totales / 3B activos | Hasta 1M declarados | Apache-2.0 | 4-bit MLX, Apple Silicon |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Base oficial del modelo |
| Anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX | 35B / 3B | No disponible | No disponible | Fuente MLX Q4 usada como base |
| DadoKingdomLab/Kuroshio-2-MLX | No disponible | No disponible | No disponible | Versión principal; recomendada para RAG, fact-checking y tool calling |
| Heretic / OpenUncensored | No disponible | No disponible | No disponible | Mencionados por el autor como alternativas de red-team sin barreras |

Las cifras de rendimiento de alternativas no están disponibles en la información proporcionada, por lo que no es posible comparar directamente.

## Limitaciones y advertencias

- La cuantización 4-bit híbrida introduce pérdida de precisión frente a la fuente BF16; los benchmarks del checkpoint cuantizado no son directamente comparables con los de la fuente.
- El modelo no elimina las barreras de seguridad: el autor advierte expresamente que no es un build Heretic y que no debe usarse como sustituto de red-team ni asumir ausencia de filtros.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; las cifras de "premisas falsas" son declaraciones del autor sin validación externa.
- Sesgos culturales: la orientación específica hacia Taiwán y Japón puede afectar la neutralidad en contextos de otros países o en chino continental.
- Restricciones de licencia: los pesos son Apache-2.0, pero los documentos, la demo de A/B y las herramientas del proyecto GitHub usan Apache-2.0-NoClaude, con cláusulas que limitan su uso por Anthropic y afines; esa restricción no aplica a los pesos.
- Cobertura de idiomas limitada a zh, ja, en, ko, vi; no se reporta soporte para otras lenguas.
- Falta de transparencia sobre entrenamiento (tokens, dataset, métodos de alineación como RLHF/DPO) no disponibles.
- Comportamiento de tool calling y agentes no confirmado en esta variante; el autor recomienda Kuroshio-2-MLX para esos escenarios.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-2-Unhedged-MLX
- Demo A/B en inglés: https://aeopress.github.io/kuroshio-2/demo/?lang=en
- Demo A/B en chino tradicional: https://aeopress.github.io/kuroshio-2/demo/?lang=zh-TW
- Demo A/B en japonés: https://aeopress.github.io/kuroshio-2/demo/?lang=ja
- Repositorio GitHub: https://github.com/aeopress/kuroshio-2
- Herramienta de verificación: https://github.com/aeopress/kuroshio-2/blob/main/tools/verify_kuroshio.py
- Licencia de pesos: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE-WEIGHTS
- Licencia de docs y herramientas: https://github.com/aeopress/kuroshio-2/blob/main/LICENSE
- Modelo principal relacionado: https://huggingface.co/DadoKingdomLab/Kuroshio-2-MLX
