# Macalu/C2S-Scale-Gemma-2-27B

## Resumen

C2S-Scale-Gemma-2-27B es un modelo de lenguaje de 27.227 millones de parámetros construido sobre la arquitectura Gemma-2 27B de Google y afinado por el laboratorio van Dijk (Universidad de Yale) en colaboración con Google Research y Google DeepMind para el análisis de biología de célula única. El modelo aplica el marco Cell2Sentence (C2S), que transforma datos de secuenciación de ARN de célula única (scRNA-seq) en "frases celulares": secuencias ordenadas de nombres de genes ordenados por nivel de expresión decreciente. De este modo, el modelo trata la expresión génica como si fuera lenguaje natural y puede razonar sobre ella con las capacidades lingüísticas heredadas de Gemma-2.

El problema que resuelve es la anotación y el análisis a gran escala de datos transcriptómicos: predecir tipos celulares, clasificar tejidos, generar perfiles de expresión realistas y servir como base para ajuste fino en tareas biológicas especializadas. Su relevancia actual radica en la escala de entrenamiento (más de 57 millones de células) y en que demuestra que el escalado de LLM de propósito general puede transferirse a dominios científicos con datos estructurados no textuales.

El modelo conserva la arquitectura transformer decoder-only de Gemma-2, con 27.227 millones de parámetros totales y pesos en safetensors (repositorio de 54,5 GB). Está publicado bajo licencia CC-BY-4.0 y solo declara soporte para inglés. La información disponible no detalla la longitud de contexto efectiva ni los esquemas de cuantización probados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma-2 27B) |
| Parametros totales | 27.227.128.320 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de los pesos de google/gemma-2-27b, un transformer decoder-only denso, y se ajusta mediante el marco Cell2Sentence. La innovación central no está en la arquitectura sino en la representación de los datos: cada célula se serializa como una frase de nombres de genes ordenados por expresión descendente, lo que permite alimentar al modelo con datos scRNA-seq usando el tokenizador de texto estándar (requiere sentencepiece). El entrenamiento se realizó sobre Google TPU v5 y abarcó un corpus de más de 57 millones de células, según la model card.

La información disponible no especifica el número exacto de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. El ajuste se orienta a tareas de predicción y generación en el dominio biológico, no a conversación general.

## Capacidades

- Predicción de tipo celular a partir de frases celulares de genes ordenados por expresión.
- Clasificación de tejidos y anotación de atlas celulares a gran escala.
- Generación de perfiles de expresión génica realistas (células sintéticas in silico).
- Predicción de cambios perturbacionales para formular y contrastar hipótesis biológicas.
- Representaciones celulares biológicamente significativas para análisis posteriores.
- Base preentrenada para ajuste fino en tareas específicas de célula única.
- Capacidades lingüísticas heredadas de Gemma-2 (generación de texto en inglés).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Anotación automática de atlas celulares: dado un conjunto de frases celulares de 200 a 1000 genes, el modelo predice el tipo celular, lo que acelera la curación manual de datasets de decenas de miles de células.
- Clasificación de tejidos en estudios de transcriptómica: se construye un prompt con la frase celular y el organismo, y el modelo devuelve la etiqueta de tejido, útil para pipelines de control de calidad.
- Experimentos in silico: el modelo genera perfiles de expresión bajo condiciones especificadas, permitiendo explorar hipótesis antes de diseñar experimentos de laboratorio costosos.
- Descubrimiento de biomarcadores: el análisis de patrones génicos dentro de las frases celulares ayuda a identificar marcadores de estados celulares o enfermedades.
- Ajuste fino como foundation model: investigadores pueden partir de estos pesos para tareas especializadas (por ejemplo, respuesta a fármacos) en lugar de entrenar desde cero.
- Predicción de perturbaciones: el modelo estima cambios de expresión ante perturbaciones genéticas o químicas, apoyando estudios de biología funcional.
- Enriquecimiento de pipelines bioinformáticos: integración vía transformers en flujos existentes de análisis scRNA-seq para tareas de question answering sobre expresión génica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 54,5 GB de pesos, lo que exige GPUs con al menos 60-80 GB de memoria.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPUs con paralelismo de tensor.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en precisión completa; requeriría cuantización agresiva no documentada por el autor.
- Opciones de despliegue: transformers con accelerate; text-generation-inference aparece como tag compatible; no se documenta soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia |
|---|---|---|---|---|
| C2S-Scale-Gemma-2-27B | 27,2 B | No disponible | scRNA-seq / biología | CC-BY-4.0 |
| google/gemma-2-27b | 27,2 B | No disponible en esta ficha | Texto general | Gemma Terms |
| Modelos C2S de menor escala (colección vandijklab) | No disponible | No disponible | scRNA-seq | No disponible |

La comparación con alternativas de la misma categoría (LLM especializados en biología de célula única) no está disponible con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara inglés; el uso en otros idiomas no está validado.
- Riesgo de alucinación en etiquetas biológicas: las predicciones de tipo celular o tejido deben validarse con marcadores conocidos y revisión experta.
- La representación por frases celulares trunca o descarta información de genes de baja expresión; se recomienda usar al menos 200 genes por inferencia según la model card.
- No se documentan sesgos específicos, pero al derivar de Gemma-2 puede heredar sesgos del corpus original.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar los términos de Gemma-2 del modelo base.
- No se especifican límites de contexto ni comportamiento en secuencias largas, lo que dificulta planificar despliegues en producción.
- Ausencia de benchmarks publicados en la información disponible impide comparar su rendimiento objetivamente con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Macalu/C2S-Scale-Gemma-2-27B
- Modelo base: https://huggingface.co/google/gemma-2-27b
- GitHub Cell2Sentence: https://github.com/vandijklab/cell2sentence
- Documentación Cell2Sentence: https://vandijklab-cell2sentence.readthedocs.io/en/latest/
- Paper C2S-Scale (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.04.14.648850v1
- Colección C2S-Scale en Hugging Face: https://huggingface.co/collections/vandijklab/c2s-scale-gemma-models-68ed5e4d3b55c8c29682d842
- Blog de Google Research: https://research.google/blog/teaching-machines-the-language-of-biology-scaling-large-language-models-for-next-generation-single-cell-analysis/
