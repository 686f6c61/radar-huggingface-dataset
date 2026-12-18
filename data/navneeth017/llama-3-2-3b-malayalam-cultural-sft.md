# Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT

## Resumen

Llama-3.2-3B-Malayalam-Cultural-SFT es un ajuste fino completo (sin adaptadores) del modelo base meta-llama/Llama-3.2-3B, desarrollado por Navneeth017 y publicado en Hugging Face. El modelo se ha entrenado mediante supervisión (SFT) sobre un corpus de instrucciones centrado en la cultura de Kerala, con el objetivo de mejorar la fluidez, el estilo y el registro en malabar (malayalam), así como el conocimiento cultural específico de esa región.

El trabajo se enmarca en el artículo *Malayalam Large Language Models through Supervised Fine-Tuning: Effects on Fluency, Style, and Cultural Knowledge* (SPELLL 2026). El modelo conserva la arquitectura y el tamaño del base (3.212.749.824 parámetros, tokenizador Byte-BPE con 1,61 tokens por carácter malabar) y se distribuye en formato safetensors bajo licencia llama3.2. Su relevancia radica en que aborda un idioma de bajos recursos y una cultura regional concreta, aunque el propio autor advierte de que las ganancias en conocimiento factual son parciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, decoder-only) |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó secuencias de 1.536 tokens) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Malabar (ml) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B, un transformer decoder-only con 3,21B de parámetros y tokenizador Byte-BPE. Se realizó un ajuste fino completo (no LoRA ni adaptadores) con los siguientes hiperparámetros: tasa de aprendizaje 1e-5, decaimiento coseno, 3% de warm-up, 2 épocas, batch efectivo de 16, longitud de secuencia de 1.536, pérdida solo sobre la respuesta (prompt-masked / completion-only), precisión bf16, AdamW de 8 bits y semilla 42. La misma receta se aplicó a los nueve modelos del estudio.

El corpus de entrenamiento consta de 75.239 ejemplos de entrenamiento, 4.044 de validación y 4.197 de test, distribuidos en diez dominios culturales de Kerala: cocina, festivales, artes escénicas, arquitectura, ecología, agricultura, religión, lengua y proverbios, historia y ayurveda. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto en malabar con estilo, pureza de escritura y registro ajustados al corpus cultural de Kerala.
- Instrucciones de un solo turno mediante el formato de plantilla de texto plano (system/user/assistant), ya que el modelo base no tiene plantilla de chat nativa.
- Conocimiento cultural parcial sobre los diez dominios de Kerala incluidos en el corpus (cocina, festivales, artes escénicas, etc.).
- Capacidad de razonamiento, código, matemáticas y tool calling heredada del base Llama-3.2-3B, aunque no se documenta su evaluación tras el SFT.
- Capacidades multilingües limitadas al malabar según los metadatos del modelo.
- No se documenta soporte de visión, audio, modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Generación de contenido cultural en malabar: redacción de textos descriptivos sobre festivales, cocina o artes escénicas de Kerala con estilo y registro adecuados, aprovechando el ajuste sobre esos dominios.
- Asistente conversacional en malabar para dominios culturales: gestión de preguntas de un solo turno sobre tradiciones locales, siempre que el usuario valide los hechos, ya que el modelo no es fiable como fuente factual.
- Educación y divulgación: generación de borradores de explicaciones sobre proverbios, historia o ayurveda que un experto humano revisa y corrige.
- Investigación en PLN para idiomas de bajos recursos: uso como línea base o punto de comparación en estudios sobre SFT en malabar, replicando la receta del artículo SPELLL 2026.
- Prototipado de aplicaciones de texto en malabar: integración en pipelines de transformers o text-generation-inference para experimentar con generación en este idioma.
- Evaluación de estilo y fluidez: uso del modelo para generar respuestas y medir métricas de pureza, coherencia y adherencia en investigaciones sobre calidad lingüística.
- Generación de datos sintéticos en malabar: producción de borradores para ampliar corpus de entrenamiento, con filtrado humano posterior.

## Benchmarks y rendimiento

Resultados del artículo SPELLL 2026 (base → SFT):

| Métrica | Base | SFT | Delta [IC 95%] | p (Holm) |
|---|---|---|---|---|
| Puntuación humana de contenido (0-3) | 0,03 | 1,15 | +1,12 [0,79; 1,49] | <0,001 |
| Utilizable (%) | 0 | 33 | — | — |

Deltas automáticos de estilo (base → SFT) en la batería de 96 sondas:

| ΔPurity | ΔCoherence | ΔAdherence | ΔBPC |
|---|---|---|---|
| +0,08 | +0,48 | +0,48 | +0,20* |

\* El delta positivo de BPC en Llama refleja un artefacto de deflación por respuestas cortas del base (ver artículo).

Hallazgo principal del estudio: el SFT instala de forma fiable estilo, pureza de escritura y registro en malabar, pero solo produce ganancias parciales en conocimiento cultural; incluso el mejor modelo promedia 1,18/3 y la mayoría de las salidas no son utilizables como respuestas factuales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,21B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB.
- En cuantización de 8 bits: aproximadamente 3,2-4 GB de pesos; en 4 bits, aproximadamente 1,6-2 GB (cuantizaciones no publicadas oficialmente, pero aplicables con herramientas estándar).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para bf16; RTX 3090/4080 o superiores para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp, Ollama y TGI (previa conversión a GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-3.2-3B-Malayalam-Cultural-SFT | 3,21B | No disponible | llama3.2 | SFT en malabar y cultura de Kerala |
| meta-llama/Llama-3.2-3B (base) | 3,21B | No disponible | llama3.2 | Modelo base multilingüe general |
| Otros modelos malabar del estudio SPELLL 2026 | No disponible | No disponible | No disponible | Misma receta SFT sobre distintas bases |

El modelo se compara principalmente con su base Llama-3.2-3B, sobre el que mejora la puntuación humana de contenido (0,03 → 1,15) y la tasa de respuestas utilizables (0% → 33%). No se dispone de datos de otros modelos malabar comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte: no confiar en este modelo para información factual; la mayoría de las salidas no son utilizables como respuestas factuales (solo el 33% resultó utilizable).
- Las ganancias en conocimiento cultural son parciales: incluso el mejor modelo del estudio promedia 1,18/3 en la puntuación humana.
- El delta positivo de BPC en Llama es un artefacto de deflación por respuestas cortas del base, no una mejora real.
- El modelo no tiene plantilla de chat nativa; es imprescindible replicar el formato de texto plano system/user/assistant en inferencia para obtener resultados coherentes.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre un corpus cultural específico de Kerala, puede presentar sesgos hacia esa región.
- Limitaciones de idioma: los metadatos declaran solo malabar (ml); el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: Llama 3.2 Community License, con la Acceptable Use Policy de Meta; el modelo está modificado respecto al base y debe cumplir las condiciones de la licencia, incluida la atribución "Built with Llama".
- No se han publicado datos de cuantización, latencia ni benchmarks estándar; el despliegue en producción requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Llama-3.2-3B-Malayalam-Cultural-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Artículo (DOI): https://doi.org/10.1007/978-3-032-47180-2_47
