# ibm-research/granite-chem

## Resumen

GraniteChem es un modelo de lenguaje de 8.170.860.544 parámetros (8B) especializado en química, desarrollado por IBM Research. Se obtiene mediante post-entrenamiento del modelo base `ibm-granite/granite-3.3-8b-base` y cubre en un único modelo todo el ciclo Design–Make–Test–Analyse: diseño de moléculas condicionado por proteína, predicción de reacciones directas, retrosíntesis, elucidación estructural a partir de espectros de RMN de ¹H y ¹³C, y respuesta a preguntas de química.

Su relevancia radica en unificar tareas que tradicionalmente requerían modelos especialistas separados (transformers moleculares para reacciones, sistemas de búsqueda para elucidación, oráculos de afinidad para diseño) en un solo modelo conversacional de 8B con licencia Apache 2.0. Emplea un vocabulario con tokens dedicados para las etiquetas `<smiles>` y `</smiles>`, y su plantilla de chat abre el turno del asistente con etiquetas think, de modo que razona antes de responder por defecto.

El modelo se distribuye en formato safetensors con un tamaño de repositorio de 16,7 GB, se integra en la librería transformers y está pensado para inferencia con `AutoModelForCausalLM`. Su ventana de contexto no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Granite 3.3 8B base) |
| Parametros totales | 8.170.860.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

GraniteChem parte de la arquitectura transformer decoder-only de Granite 3.3 8B base y se somete a cuatro etapas de post-entrenamiento. La primera es un ajuste supervisado fino sobre una mezcla de química y razonamiento general de aproximadamente 11,5 millones de ejemplos (~17B tokens por época), con una Number Token Loss que penaliza menos las predicciones numéricamente cercanas que las lejanas, algo relevante para tareas espectrales y de propiedades. La segunda etapa es un ajuste específico en RMN sobre espectros experimentales de NMRGym, reinyectando un 10% de la mezcla de la etapa 1 para evitar olvido catastrófico.

La tercera etapa aplica GRPO (Group Relative Policy Optimization) contra recompensas químicas moldeadas: un oráculo de afinidad de unión más términos de propiedades, grupos funcionales y sintetizabilidad para el diseño molecular; round-trip directo con bonus de diversidad de rutas para retrosíntesis; y comparación espectral mediante una base de datos de desplazamientos basada en códigos HOSE para RMN. La cuarta etapa es una adaptación textual mediante GRPO sobre preguntas de opción múltiple de química, decontaminadas frente a los benchmarks de evaluación. El vocabulario incorpora las etiquetas de SMILES como tokens únicos, y la plantilla de chat incluye etiquetas think para razonamiento previo a la respuesta.

## Capacidades

- Generación de texto y razonamiento químico conversacional multi-turno.
- Diseño de moléculas condicionado por proteína (protein-conditioned molecular design).
- Predicción de reacciones directas (forward reaction prediction).
- Retrosíntesis con generación de rutas diversas.
- Elucidación estructural a partir de espectros de RMN de ¹H, ¹³C y combinados.
- Respuesta a preguntas de química (MMLU-chem, MMLU-Pro-chem, ChemBench).
- Modo de razonamiento previo a la respuesta mediante etiquetas think, desactivable con `enable_thinking=False`.
- Representación de moléculas mediante etiquetas `<smiles>` dedicadas en entrada y salida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el modo de razonamiento previo es el mecanismo más cercano documentado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Retrosíntesis asistida en laboratorio: dado un producto objetivo en etiquetas `<smiles>`, el modelo propone rutas de síntesis con alta precisión round-trip (@1 de 74,0 y @10 de 92,5) y una diversidad de rutas de 7,01, útil para explorar alternativas sintéticas antes de entrar al laboratorio.
- Predicción de productos de reacción: para un conjunto de reactivos, el modelo genera el producto esperado con validez del 100% y pass@1 de 53,8, adecuado para cribar reacciones candidatas en pipelines de química computacional.
- Elucidación estructural por RMN: a partir de fórmula molecular y desplazamientos de ¹H/¹³C, el modelo propone el SMILES correspondiente (top-1 de 9,6 y top-10 de 28,4 en NMRGym), útil como generador de hipótesis previo a la verificación experimental.
- Diseño de moléculas drug-like condicionado por proteína: con la secuencia de la diana y restricciones de peso molecular y grupos funcionales, el modelo genera candidatos con éxito multi-propiedad del 7,6% y validez del 99,0%, apropiado para generación inicial de hits.
- Asistente conversacional de química para investigación: responder preguntas de química general y avanzada (MMLU-chem 68,6, ChemBench 43,1) en un chat multi-turno, integrable en herramientas internas de documentación científica.
- Automatización de tareas de química médica: combinación de diseño molecular y respuesta a preguntas para priorizar compuestos en fases tempranas de descubrimiento, aprovechando que un solo modelo cubre varias etapas del ciclo.
- Enseñanza y formación: explicación de rutas de síntesis y elucidación de espectros paso a paso gracias al modo de razonamiento previo activado por defecto.

## Benchmarks y rendimiento

Resultados del paper citado en la model card. Las tareas de reacción se evalúan sobre Pistachio (n = 127.919), el diseño sobre un conjunto de test derivado de BindingDB (n = 10.000) y la elucidación por RMN sobre el conjunto de test con scaffold-split de NMRGym. Las cifras pass@k usan 10 muestras por prompt a temperatura 1,0.

| Benchmark | Métrica | GraniteChem |
|---|---|---|
| Forward reaction | pass@1 / pass@10 / validez | 53,8 / 65,8 / 100,0 |
| Retrosynthesis | round-trip consensus @1 / @10 | 74,0 / 92,5 |
| Retrosynthesis | diversidad de rutas | 7,01 |
| NMRGym ¹H+¹³C | top-1 / top-5 / top-10 | 9,6 / 22,9 / 28,4 |
| Molecular design | éxito multi-propiedad / validez | 7,6 / 99,0 |
| MMLU-chem | accuracy | 68,6 |
| MMLU-Pro-chem | accuracy | 34,4 |
| ChemBench | fracción correcta | 43,1 |

Según la model card, en retrosíntesis el modelo iguala a un Molecular Transformer especialista en precisión round-trip pero propone bastantes más rutas distintas (7,01 frente a 4,14). En predicción directa un Molecular Transformer dedicado sigue por delante (72,7 pass@1). En NMRGym es el mejor modelo generativo de novo reportado, aunque los sistemas de búsqueda que recuperan y reordenan candidatos obtienen puntuaciones superiores.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- En cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits: en torno a 4-5 GB, aunque la información sobre cuantizaciones soportadas no está disponible en la model card.
- GPU recomendadas: A100 (40/80 GB), H100, L40S para despliegue en producción; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en BF16, y en tarjetas de 8-12 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (referencia en la model card con `AutoModelForCausalLM`, `dtype="auto"` y `device_map="auto"`); vLLM, llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Retrosíntesis | Forward pass@1 | Licencia |
|---|---|---|---|---|---|
| GraniteChem | 8B | no disponible | 74,0 @1 / 92,5 @10; diversidad 7,01 | 53,8 | Apache 2.0 |
| Molecular Transformer (especialista) | no disponible | no disponible | iguala round-trip, diversidad 4,14 | 72,7 | no disponible |
| Sistemas de búsqueda para NMRGym | no disponible | no disponible | no aplica | no aplica | no disponible |

La comparativa se limita a los datos citados en la model card; no se dispone de especificaciones detalladas de los modelos especialistas ni de otros modelos de química de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Granite 3.3 8B base puede heredar sesgos del corpus original.
- Riesgo de alucinación: presente como en cualquier LLM; en tareas químicas una molécula o ruta inválida puede ser plausible, por lo que se recomienda validación con herramientas químicas (p. ej., RDKit) antes de uso experimental.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; la model card está en inglés y los prompts de tarea son en inglés.
- Precisión limitada en elucidación por RMN: top-1 de 9,6 y top-10 de 28,4 en NMRGym, insuficiente para sustituir la verificación experimental o los sistemas de búsqueda.
- Predicción directa de reacciones por debajo de especialistas: 53,8 pass@1 frente a 72,7 de un Molecular Transformer dedicado.
- Diseño molecular con éxito multi-propiedad bajo (7,6%), aunque con validez alta (99,0%); requiere cribado posterior.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Granite 3.3 8B y de los datos de entrenamiento (Pistachio, BindingDB, NMRGym) por posibles restricciones de procedencia.
- Dependencia del formato: el modelo espera moléculas entre etiquetas `<smiles>` y responde en el mismo formato; un uso fuera de ese formato puede degradar la calidad.
- Modo de razonamiento activado por defecto: consume más tokens; para respuestas directas hay que pasar `enable_thinking=False`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-research/granite-chem
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Código de entrenamiento, preparación de datos y evaluación: https://github.com/ai4sd/llm-chem-bench
- Bancos de prompts: https://github.com/ai4sd/llm-chem-bench/blob/main/data/
- Paper: enlace arXiv pendiente de publicación según la model card (no disponible)
