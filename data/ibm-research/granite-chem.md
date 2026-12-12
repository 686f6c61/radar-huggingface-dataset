# ibm-research/granite-chem

## Resumen

GraniteChem es un modelo de lenguaje de 8.170.860.544 parámetros (8B) especializado en química, desarrollado por IBM Research a partir de `ibm-granite/granite-3.3-8b-base`. Cubre de forma unificada el ciclo completo Design-Make-Test-Analyse: diseño molecular condicionado por proteína, predicción de reacciones directas, retrosíntesis, elucidación estructural a partir de espectros de RMN de ¹H y ¹³C, y respuesta a preguntas de química. Frente a los modelos especialistas tradicionales, que abordan cada tarea por separado, GraniteChem integra todas ellas en un único modelo conversacional.

El modelo se post-entrena en cuatro etapas: ajuste supervisado sobre una mezcla de química y razonamiento general (unos 11,5 millones de ejemplos, aproximadamente 17.000 millones de tokens por época), un ajuste específico con espectros experimentales de NMRGym, optimización GRPO con recompensas químicas conformadas y una adaptación textual final mediante GRPO sobre preguntas de opción múltiple de química. Emplea un tokenizador con tokens dedicados para las etiquetas `<smiles>` y `</smiles>`, de modo que las moléculas se representan y generan de forma atómica.

Es relevante ahora porque demuestra que un modelo de propósito general de 8B, con post-entrenamiento cuidadoso y recompensas específicas de dominio, puede igualar a especialistas en retrosíntesis (74,0 de consenso round-trip @1) y superarlos en diversidad de rutas (7,01 frente a 4,14), manteniendo licencia Apache 2.0 y despliegue estándar con transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Granite 3.3 8B) |
| Parámetros totales | 8.170.860.544 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, compatibles con cuantización estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de Granite 3.3 8B, sin cambios estructurales documentados. El post-entrenamiento consta de cuatro etapas. La primera es un ajuste supervisado sobre una mezcla de química y razonamiento general de aproximadamente 11,5 millones de ejemplos y unos 17.000 millones de tokens por época, con una Number Token Loss que penaliza menos los errores numéricos cercanos que los lejanos. La segunda es un ajuste específico de RMN sobre espectros experimentales de NMRGym, con un 10 % de replay de la mezcla de la etapa 1 para evitar olvido catastrófico.

La tercera etapa aplica GRPO contra recompensas químicas conformadas: un oráculo de afinidad de unión junto con términos de propiedades, grupos funcionales y sintetizabilidad para el diseño; round-trip directo con bonificación por diversidad de rutas para retrosíntesis; y comparación espectral mediante una base de datos de desplazamientos basada en códigos HOSE para RMN. La cuarta etapa es una adaptación textual mediante GRPO sobre preguntas de química de opción múltiple, decontaminadas frente a los benchmarks de evaluación. El tokenizador incorpora `<smiles>` y `</smiles>` como tokens únicos.

## Capacidades

- Generación de texto y razonamiento químico conversacional multi-turno.
- Diseño molecular condicionado por proteína y objetivo de potencia (pIC50), con control de propiedades (peso molecular, grupos funcionales).
- Predicción de reacciones directas: dado un conjunto de reactivos, propone el producto.
- Retrosíntesis: dado un producto, propone reactivos y rutas sintéticas alternativas.
- Elucidación estructural de novo a partir de espectros de RMN de ¹³C y de ¹H+¹³C combinados.
- Respuesta a preguntas de química (MMLU-chem, MMLU-Pro-chem, ChemBench).
- Modo de razonamiento por defecto: la plantilla de chat abre el turno del asistente con etiquetas think; se puede desactivar con `enable_thinking=False`.
- Representación atómica de moléculas mediante los tokens `<smiles>` y `</smiles>`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Retrosíntesis asistida en descubrimiento de fármacos: dado un compuesto objetivo en `<smiles>`, el modelo genera conjuntos de reactivos y rutas alternativas (diversidad de 7,01 rutas), útil para que un químico medicinal explore vías sintéticas antes de comprometer recursos de laboratorio.
- Predicción de productos de reacción en pipelines de química computacional: integrado como paso de generación para anticipar productos (53,8 pass@1, 100 % de validez) y priorizar experimentos.
- Elucidación estructural a partir de datos espectroscópicos: a partir de fórmula molecular y desplazamientos de ¹H/¹³C, el modelo propone el SMILES candidato, acelerando la caracterización de compuestos en laboratorios analíticos.
- Diseño molecular condicionado por diana: con la secuencia de la proteína y un objetivo de pIC50, genera moléculas drug-like con éxito multi-propiedad del 7,6 % y validez del 99 %, para generar hipótesis iniciales en programas de hit-finding.
- Asistente conversacional de química para investigación: responde preguntas de química (68,6 en MMLU-chem, 43,1 en ChemBench) en un chat multi-turno, útil como apoyo formativo o de consulta interna.
- Automatización de triaje en química médica: combinado con un orquestador, el modelo puede encadenar diseño, retrosíntesis y verificación de propiedades en un flujo Design-Make-Test-Analyse dentro de una plataforma de descubrimiento.
- Generación de datos sintéticos etiquetados: producir pares reacción-producto y rutas retrosintéticas válidas para aumentar datasets de entrenamiento de modelos especialistas.

## Benchmarks y rendimiento

Resultados del paper (arXiv:2612.15588). Tareas de reacción sobre Pistachio (n = 127.919), diseño sobre un test derivado de BindingDB (n = 10.000), elucidación sobre el test scaffold-split de NMRGym. Las métricas pass@k usan 10 muestras por prompt a temperatura 1.0.

| Benchmark | Métrica | GraniteChem |
|---|---|---|
| Reacción directa | pass@1 / pass@10 / validez | 53,8 / 65,8 / 100,0 |
| Retrosíntesis | consenso round-trip @1 / @10 | 74,0 / 92,5 |
| Retrosíntesis | diversidad de rutas | 7,01 |
| NMRGym ¹H+¹³C | top-1 / top-5 / top-10 | 9,6 / 22,9 / 28,4 |
| Diseño molecular | éxito multi-propiedad / validez | 7,6 / 99,0 |
| MMLU-chem | accuracy | 68,6 |
| MMLU-Pro-chem | accuracy | 34,4 |
| ChemBench | fracción correcta | 43,1 |

Comparaciones reportadas en el paper: en retrosíntesis iguala a un Molecular Transformer especialista en round-trip (74,0) con más rutas distintas (7,01 frente a 4,14); en predicción directa el Molecular Transformer especialista sigue por delante (72,7 pass@1 frente a 53,8); en NMRGym es el mejor modelo generativo de novo reportado, aunque los sistemas de búsqueda con recuperación y re-ranking obtienen puntuaciones superiores.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 20-24 GB.
- Cuantización a 8 bits: unos 8-9 GB de pesos; a 4 bits: unos 4-5 GB, con pérdida de precisión no evaluada en la información disponible.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para BF16 en single-GPU; RTX 3090/4080 para cuantización 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo documentado), vLLM, TGI, llama.cpp y Ollama (compatibilidad no verificada en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Retrosíntesis | Reacción directa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GraniteChem | 8,17B | no disponible | 74,0 round-trip @1; 7,01 rutas | 53,8 pass@1 | Apache 2.0 | Hugging Face |
| Molecular Transformer (especialista) | no disponible | no disponible | 74,0 round-trip @1; 4,14 rutas | 72,7 pass@1 | no disponible | no disponible |
| Modelos de búsqueda con recuperación y re-ranking (NMRGym) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

GraniteChem destaca por unificar cinco tareas en un solo modelo con licencia permisiva, a costa de ceder precisión en predicción directa frente al especialista y de no alcanzar a los sistemas de búsqueda en elucidación por RMN.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datos químicos y de razonamiento general, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: relevante en SMILES generados; aunque la validez reportada es alta (99-100 %), la corrección química no está garantizada y requiere validación con herramientas de quimioinformática.
- Elucidación por RMN: top-1 de 9,6 en ¹H+¹³C, insuficiente para sustituir la validación experimental; los sistemas de búsqueda con recuperación superan al modelo.
- Predicción directa: por debajo de un Molecular Transformer especialista (53,8 frente a 72,7 pass@1).
- Contexto e idiomas: no disponibles; no se debe asumir un rendimiento multilingüe sin evaluación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento y de los benchmarks citados.
- En producción: fijar temperatura y número de muestras según la tarea (las métricas usan 10 muestras a temperatura 1.0) y validar las salidas con oráculos químicos antes de cualquier decisión experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-research/granite-chem
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Paper: https://arxiv.org/abs/2612.15588
- Código de entrenamiento, preparación de datos y evaluación: https://github.com/ai4sd/llm-chem-bench
- Bancos de prompts: https://github.com/ai4sd/llm-chem-bench/blob/main/data/
- Demo en Spaces: https://huggingface.co/spaces/jannisborn/GraniteChem
