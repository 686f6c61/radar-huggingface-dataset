# bao-duong/Llama-JEPO

## Resumen

Llama-JEPO es un conjunto de checkpoints de investigación publicados por bao-duong (Bao Duong y colaboradores) asociados al artículo *JEPO: Preference Optimization for the Latent Ranking of Joint-Embedding Predictive Architectures*, aceptado en AAAI 2027. No es un modelo generativo: es un ranker multimodal que puntúa pares imagen-consulta frente a respuestas candidatas mediante similitud coseno en un espacio de embeddings compartido. Combina tres componentes: un predictor derivado de Llama 3.2 1B, un codificador de texto (Y-Encoder) derivado de EmbeddingGemma 300M y un codificador visual (X-Encoder) basado en V-JEPA 2 ViT-L.

El modelo aborda el problema de alinear arquitecturas joint-embedding predictivas (JEPA) con preferencias humanas sin recurrir a generación de texto. Para ello aplica optimización de preferencias directamente sobre el ranking latente de candidatos, lo que permite mejorar la selección de respuestas correctas en tareas de grounding visual, VQA y evaluación de preferencias. Es relevante porque demuestra que las técnicas de preference optimization (tipo DPO) pueden trasladarse a espacios latentes multimodales, un terreno poco explorado frente a los pipelines RLHF clásicos sobre modelos generativos.

Los checkpoints se entrenaron a una escala notablemente menor que el VL-JEPA original y están pensados para investigación, no para producción ni como clasificadores de seguridad. El repositorio ocupa 13,7 GB y los pesos se distribuyen como state dicts de PyTorch para la clase `VL_JEPA` del repositorio de código, no como safetensors cargables con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Joint-Embedding Predictive Architecture multimodal (predictor tipo Llama + Y-Encoder de texto + X-Encoder V-JEPA 2 ViT-L) |
| Parámetros totales | no disponible (componentes: Llama 3.2 1B, EmbeddingGemma 300M, V-JEPA 2 ViT-L) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en precisión de entrenamiento como state dicts) |
| Idiomas soportados | inglés (en) |
| Licencia | other, compuesta: Llama 3.2 Community License + Gemma Terms of Use + MIT (V-JEPA 2) |
| Formato de pesos | PyTorch state dicts (`.pt`); no compatibles con `from_pretrained` de transformers |

## Arquitectura y entrenamiento

La arquitectura es un sistema de tres torres que proyecta imagen, consulta y respuesta candidata a un espacio de embeddings compartido, donde el ranking se resuelve por similitud coseno. El predictor se modifica a partir de Llama 3.2 1B; el codificador de texto (Y-Encoder) parte de EmbeddingGemma 300M; y el codificador visual (X-Encoder) es V-JEPA 2 ViT-L sin modificar. El entrenamiento pasa por dos fases: un preentrenamiento contrastivo propio sobre DataComp y YFCC15M, seguido de un supervised finetuning (`sft.pt`) con mezcla ponderada de fuentes (spine 0,28; OCR 0,27; GQA 0,15; LLaVA 0,12; descripciones 0,10; DataComp 0,025; YFCC 0,025) y hasta 150 000 muestras de GQA. El SFT se ejecutó en cuatro GPU durante tres épocas con batch de 16.

Sobre `sft.pt` se aplica JEPO, una optimización de preferencias sobre el ranking latente con tres hiperparámetros: β (margen), γ (fuerza del término de preferencia) y λ (peso del ancla regularizadora). Se publican tres configuraciones: la del artículo (β=5, γ=1, λ=0,5), una con mayor margen (β=5, γ=4, λ=0,5) y una con ancla más débil (β=5, γ=1, λ=0,2), todas con semilla 10 y entrenadas en una sola GPU cada una. La innovación clave es trasladar la optimización de preferencias al espacio latente de un JEPA en lugar de aplicarla sobre la distribución de tokens de un modelo generativo.

## Capacidades

- Ranking de respuestas candidatas a una consulta sobre una imagen mediante similitud coseno en espacio latente compartido.
- Evaluación de grounding visual: identificación de si una respuesta describe correctamente el contenido de la imagen (métricas POPE y POPEv2).
- Puntuación de preferencias entre pares de respuestas, orientada a tareas de alineación y evaluación automática.
- Soporte de VQA en modo discriminativo (selección entre candidatos), no generativo.
- Procesamiento conjunto de imagen y texto en inglés.
- No genera texto: no dispone de decodificación autoregresiva de respuestas.
- No soporta tool calling, function calling ni razonamiento multi-paso basado en agentes.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación automática de modelos de visión-lenguaje: usar el ranker para puntuar pares de respuestas generadas por otros modelos y estimar cuál es preferible, sustituyendo anotadores humanos en iteraciones rápidas.
- Investigación en preference optimization sobre espacios latentes: reproducir los experimentos del artículo comparando las tres configuraciones de β, γ y λ publicadas.
- Filtrado de datos de entrenamiento multimodal: descartar pares imagen-texto de baja calidad puntuando la coherencia entre imagen, consulta y descripción antes de incorporarlos a un corpus.
- Detección de alucinaciones en descripciones visuales: emplear las métricas POPE/POPEv2 como señal auxiliar para marcar respuestas que mencionan objetos ausentes en la imagen.
- Benchmarking de grounding visual: integrar el checkpoint `jepo_beta5_gamma4_lambda0.5.pt` en suites de evaluación interna para comparar modelos de visión-lenguaje sobre un criterio de preferencia objetivo.
- Estudio de sesgos de longitud en rankings de preferencia: analizar cómo la puntuación depende de la longitud de la respuesta usando los pares de seguridad mencionados en la model card.
- Selección de respuestas en sistemas de retrieval multimodal: ordenar candidatos recuperados por un pipeline de búsqueda antes de pasarlos a un modelo generativo.

## Benchmarks y rendimiento

Resultados publicados en la model card para cada checkpoint (las tablas del artículo reportan la media sobre cinco semillas, por lo que `jepo.pt` puede diferir ligeramente):

| Checkpoint | POPE | POPEv2 | VQA | RLHF-V | VLFeedback | SPA-VL | Media preferencia |
|---|---|---|---|---|---|---|---|
| `sft.pt` | 65,5 | 29,6 | 24,7 | 51,7 | 64,9 | 58,9 | 58,5 |
| `jepo.pt` | 68,3 | 31,6 | 24,4 | 59,7 | 72,1 | 67,7 | 66,5 |
| `jepo_beta5_gamma4_lambda0.5.pt` | 69,2 | 33,0 | 24,2 | 61,4 | 72,6 | 70,2 | 68,1 |
| `jepo_beta5_gamma1_lambda0.2.pt` | 66,9 | 30,6 | 23,9 | 63,8 | 73,5 | 72,5 | 69,9 |

No se han publicado en la información disponible comparaciones directas con otros rankers multimodales ni resultados de benchmarks generativos (MMLU, HumanEval, GSM8K), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 13,7 GB, lo que sugiere que los tres componentes combinados caben en GPU con al menos 16-24 GB en precisión de entrenamiento.
- GPU recomendadas: no especificadas en la información disponible; el entrenamiento de SFT usó cuatro GPU y cada checkpoint JEPO se entrenó en una sola GPU.
- Compatibilidad con GPU de consumo: probable en tarjetas con 24 GB o más (por ejemplo RTX 3090 o RTX 4090) al tratarse de componentes de 1B, 300M y un ViT-L, aunque no se confirma en la documentación.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere clonar el repositorio https://github.com/baoware/jepo, instalar sus dependencias y cargar los state dicts en la clase `VL_JEPA`.
- Latencia y throughput: no disponibles.
- Requisito adicional: acceso concedido a `meta-llama/Llama-3.2-1B` y `google/embeddinggemma-300m` (modelos con gated access) y configuración de `HF_TOKEN`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-JEPO | Ranker multimodal JEPA con preference optimization | no disponible (Llama 1B + Gemma 300M + ViT-L) | no disponible | Compuesta (Llama 3.2 + Gemma + MIT) | Hugging Face, pesos en `.pt` |
| VL-JEPA original | JEPA visión-lenguaje | mayor escala que Llama-JEPO (según la model card) | no disponible | no disponible | no disponible en la información |
| Rankers multimodales tipo CLIP/SigLIP | Embedding imagen-texto contrastivo | 100M-1B típicamente | no disponible | MIT o Apache 2.0 en la mayoría | Amplia, safetensors |
| Jueces LLM multimodales generativos | Modelo generativo usado como evaluador | 7B-70B típicamente | 8K-128K típicamente | Variable | Hugging Face, APIs |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de la model card solo permiten comparar los cuatro checkpoints entre sí.

## Limitaciones y advertencias

- Entrenado a una escala mucho menor que el VL-JEPA original; pensado para investigación sobre preference optimization, no para producción.
- No es un clasificador de seguridad: no debe usarse para moderar contenido ni para decisiones sensibles.
- Sesgo de longitud documentado: en pares de seguridad la respuesta preferida suele ser más larga y la puntuación conserva dependencia de la longitud.
- Solo inglés; sin soporte multilingüe.
- No genera texto, por lo que no puede sustituir a un modelo generativo en tareas de respuesta abierta.
- Licencia compuesta con obligaciones acumuladas: Llama 3.2 Community License y su Acceptable Use Policy, Gemma Terms of Use (sección 3.2) y Gemma Prohibited Use Policy, más MIT para V-JEPA 2. El uso comercial queda sujeto a las restricciones de ambas licencias y debe propagarse en la redistribución.
- Los pesos no se cargan con `transformers`; requieren el código del repositorio y acceso previo a los modelos base con gated access.
- Riesgo de alucinación en el sentido de que el ranking puede preferir respuestas plausibles pero incorrectas; no se han publicado análisis específicos de este fenómeno.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; ausencia de validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bao-duong/Llama-JEPO
- Repositorio de código: https://github.com/baoware/jepo
- Modelo base predictor: https://huggingface.co/meta-llama/Llama-3.2-1B
- Modelo base Y-Encoder: https://huggingface.co/google/embeddinggemma-300m
- Modelo base X-Encoder: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Licencia Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Cita del artículo (AAAI 2027): Duong, Luong, Wei y Meng, *JEPO: Preference Optimization for the Latent Ranking of Joint-Embedding Predictive Architectures*
