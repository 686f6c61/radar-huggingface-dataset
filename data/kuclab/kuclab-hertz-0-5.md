# KucLab/kuclab-hertz-0.5

## Resumen

KucLab Hertz 0.5 es un ajuste fino mediante LoRA del modelo google/gemma-4-12B-it, desarrollado por KucLab con el objetivo de crear un asistente especializado en disciplinas STEM (física, química, biología y matemáticas), programación y desarrollo web, con soporte nativo para checo e inglés. El modelo parte de los 11.950 millones de parámetros del Gemma 4 12B instructivo de Google y hereda su ventana de contexto de 262.144 tokens, aunque se despliega por defecto con `num_ctx` de 65.536.

La propuesta diferencial de Hertz 0.5 no es tanto el rendimiento bruto como el perfil de personalidad: el autor buscó un tono directo, con humor seco o negro cuando encaja, menos coletillas defensivas del tipo "como IA no puedo" en temas ordinarios, y una instrucción explícita contra el "AI slop" en la generación de código web (sin degradados genéricos, sin glassmorphism gratuito, sin copy de marketing cliché). El entrenamiento se realizó por autodestilación: Qwen3.8-27B actuó como profesor generador de datos y el modelo final se ajustó sobre ese corpus.

Es relevante ahora porque documenta con inusual honestidad un compromiso real medido: el ajuste mejora la terminología checa (+10,2 puntos porcentuales en su benchmark interno) pero degrada la precisión STEM de opción múltiple en 7,0 puntos respecto al modelo base. La ficha refleja esos datos tal como los publica el autor, sin suavizarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base google/gemma-4-12B-it) con adaptador LoRA fusionado |
| Parametros totales | 11.907.350.576 (11,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; despliegue por defecto con 65.536 |
| Tipos de cuantizacion | GGUF Q4_K_M (~7,4 GB); pesos bf16 tras la fusión del LoRA |
| Idiomas soportados | Checo (cs) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, adaptador LoRA en bruto |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11,95B parámetros heredado de Gemma 4 12B instructivo. Sobre esa base se aplicó un ajuste QLoRA con rango r=8 y alpha=16, que posteriormente se fusionó en los pesos en bf16 y se cuantizó a GGUF Q4_K_M para su distribución. El adaptador representa aproximadamente el 0,2% de los parámetros totales, un rango muy bajo que explica en parte el compromiso observado entre estilo y capacidad de razonamiento.

El corpus de entrenamiento consta de 1.036 filas: 285 nuevas en esta ronda (conceptos y términos STEM, personalidad y humor, componentes de desarrollo web, planificación agéntica paso a paso) más 736 reutilizadas del corpus de Hertz 0.4. Los datos se generaron por autodestilación usando Qwen3.8-27B de Alibaba/Tongyi (Apache 2.0) como profesor generador; el modelo final no se entrena a sí mismo, solo consume las respuestas producidas por el profesor. No se documentan fases de RLHF ni DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en checo e inglés con registro directo y humor seco o negro cuando el contexto lo permite.
- Razonamiento y explicación de conceptos STEM: física, química, biología y matemáticas.
- Traducción de terminología científica checo-inglés en ambos sentidos, con especial mejora en inglés a checo.
- Generación de código, con énfasis en HTML/CSS y componentes de desarrollo web de estilo limpio y semántico.
- Planificación agéntica paso a paso, a partir de un conjunto reducido de ejemplos incorporados en esta versión.
- Identificación correcta como modelo de KucLab (no como Gemma) cuando se aplica el system prompt del Modelfile.
- Rechazo de peticiones objetivamente dañinas o ilegales, con menor hedge reflexivo en temas ordinarios.
- Compatibilidad con endpoints y con el pipeline de text-generation.

## Casos de uso

- Asistencia técnica en checo para equipos de ingeniería: el modelo traduce y explica terminología científica entre checo e inglés con una precisión del 75,7% en el benchmark interno del autor, útil para documentación bilingüe.
- Generación de componentes web en producción: produce HTML/CSS semántico sin patrones visuales genéricos, adecuado para integrarse en flujos de maquetación donde se penaliza el estilo "generado por IA".
- Tutoría de conceptos STEM en inglés: explica física, química y biología con un tono directo, aunque con precisión inferior al base en opción múltiple (68,8% frente a 75,8% en el subconjunto MMLU-Pro STEM del autor).
- Prototipado de planificaciones agénticas: los ejemplos de planificación paso a paso permiten usarlo como borrador de planes multi-paso antes de derivar la ejecución a un agente con herramientas.
- Soporte conversacional multi-turno en checo: la ventana de 65.536 tokens por defecto permite mantener contexto extenso en conversaciones de atención técnica o consultoría.
- Traducción de documentación científica checo-inglés: el salto de +18,4 puntos en inglés a checo lo hace viable para localización de glosarios y fichas técnicas.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M de 7,4 GB permite ejecutarlo en GPU de consumo con suficiente VRAM para inferencia interactiva.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Las cifras de MMLU-Pro STEM se obtuvieron sobre un subconjunto propio de 240 preguntas retenidas, no sobre el conjunto público completo, por lo que no son directamente comparables con la cifra oficial de Google.

| Benchmark | Base gemma-4-12B-it | Hertz 0.5 | Delta |
|---|---|---|---|
| MMLU-Pro STEM — Biología | 86,7% | 78,3% | −8,4 pp |
| MMLU-Pro STEM — Química | 61,7% | 53,3% | −8,4 pp |
| MMLU-Pro STEM — Matemáticas | 83,3% | 78,3% | −5,0 pp |
| MMLU-Pro STEM — Física | 71,7% | 65,0% | −6,7 pp |
| MMLU-Pro STEM — Total | 75,8% | 68,8% | −7,0 pp |

| Benchmark de terminología checa | Hertz 0.3 | Hertz 0.5 | Delta |
|---|---|---|---|
| CS→EN | 79,6% | 81,6% | +2,0 pp |
| EN→CS | 51,5% | 69,9% | +18,4 pp |
| Total | 65,5% | 75,7% | +10,2 pp |

Como referencia, Google publica un 77,2% para google/gemma-4-12B-it en el MMLU-Pro completo con su harness oficial, cifra cercana al 75,8% medido por el autor en su subconjunto reducido. El autor advierte que una primera pasada de evaluación con timeout de 300 segundos produjo un 48,8% artefactual; los números de la tabla corresponden a la repetición con timeout de 1.200 segundos y metodología idéntica para ambos modelos.

## Requisitos de hardware

- VRAM estimada: ~7,4 GB para GGUF Q4_K_M; aproximadamente 24 GB para pesos bf16 completos.
- GPU recomendadas: RTX 4090 o RTX 3090 para Q4_K_M con contexto amplio; A100 40/80 GB o H100 para bf16 y contextos cercanos a 262.144 tokens.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 12 GB o más, con margen limitado si se usa el contexto por defecto de 65.536 tokens.
- Opciones de despliegue: llama.cpp y Ollama mediante el Modelfile del repositorio (recomendado por el autor para aplicar el system prompt); también compatible con endpoints y con el pipeline de text-generation de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KucLab Hertz 0.5 | 11,95B | 262.144 | 68,8% (subconjunto propio de 240 preguntas) | Apache 2.0 | Hugging Face, GGUF y LoRA |
| google/gemma-4-12B-it | 11,95B | 262.144 | 77,2% (set completo oficial) | Apache 2.0 | Hugging Face |
| Qwen3.8-27B | 27B (no confirmado) | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparación con Qwen3.8-27B es relevante porque ese modelo actuó como profesor de destilación, pero no se dispone de sus especificaciones completas ni de resultados en los benchmarks del autor. No se han identificado otros ajustes checo-inglés de temática STEM directamente comparables en la información disponible.

## Limitaciones y advertencias

- Regresión STEM medida y confirmada: −7,0 puntos en MMLU-Pro STEM respecto al modelo base, consistente en las cuatro disciplinas evaluadas.
- El adaptador LoRA de rango 8 (~0,2% de parámetros) parece insuficiente para preservar la precisión STEM mientras se modifica el estilo; el autor lo reconoce explícitamente.
- Corpus de entrenamiento muy pequeño (1.036 filas, solo 285 nuevas), lo que limita la generalización más allá de los dominios cubiertos.
- Cobertura lingüística restringida a checo e inglés; no hay evidencia de calidad en otras lenguas.
- El benchmark de terminología checa usa 206 términos retenidos del propio proyecto, no un conjunto estándar externo.
- La ausencia de benchmark numérico para la calidad del código web genera dudas sobre la afirmación de evitar el "AI slop"; solo hay verificación por muestreo manual.
- Riesgo de alucinación inherente a un modelo de 12B ajustado con datos sintéticos de destilación, no cuantificado en la documentación.
- El humor seco o negro puede resultar inapropiado en entornos corporativos o de atención al cliente sin filtrado adicional.
- Para obtener la identidad y personalidad correctas es obligatorio usar `ollama create` con el Modelfile; un `ollama pull` simple devuelve el GGUF sin system prompt y el modelo se identifica como Gemma genérico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 incorpora sus propias condiciones de uso que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/kuclab-hertz-0.5
- Sitio del autor: https://kuclab.org
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelfile para Ollama: https://huggingface.co/KucLab/kuclab-hertz-0.5/resolve/main/Modelfile
- Repositorio GGUF Q4_K_M: https://huggingface.co/KucLab/kuclab-hertz-0.5 (variante Q4_K_M)
