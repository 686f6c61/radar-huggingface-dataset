# gijl/htdn-arabic-350m1

## Resumen

HTDN Arabic 350M1 es un modelo de generación de texto en árabe desarrollado por el usuario gijl, publicado bajo licencia Apache 2.0. Se trata de una arquitectura personalizada que combina una capa de dinámicas recurrentes con atención propia causal, incorporando RoPE (rotary positional embeddings) y SwiGLU en las capas feed-forward. El modelo no sigue la arquitectura estándar de `transformers`, por lo que requiere código de modelado propio (`modeling_htdn.py`) para su carga, aunque el autor proporciona funciones listas para usar que automatizan el proceso.

Con 349.011.904 parámetros totales (aproximadamente 350M) y un repositorio de 2,7 GB, el modelo está entrenado exclusivamente en árabe sobre datos multiorigen en streaming. Su implementación nativa es en JAX/Flax, lo que lo diferencia de la mayoría de modelos del ecosistema Hugging Face, orientados a PyTorch. Es relevante para quienes buscan un modelo ligero de lengua árabe con una arquitectura experimental híbrida, aunque su adopción es aún muy limitada (81 descargas y 0 likes en el momento de la consulta).

La ficha se basa únicamente en la información disponible en la model card y los metadatos de Hugging Face; muchos datos técnicos no están publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida personalizada: capa de dinámicas recurrentes + atención propia causal, con RoPE y SwiGLU |
| Parámetros totales | 349.011.904 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (implementación JAX/Flax) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura no estándar que el autor describe como una combinación de una capa de dinámicas recurrentes con atención propia causal. Las capas de atención incorporan RoPE para la codificación posicional, y las capas feed-forward usan SwiGLU. Esta mezcla de componentes recurrentes y atencionales sugiere un diseño híbrido orientado a capturar dependencias secuenciales con menor coste que un transformer puro, aunque la model card no detalla la proporción entre capas recurrentes y atencionales ni la configuración exacta (número de capas, dimensión oculta, cabezas de atención).

El entrenamiento se realizó sobre datos árabes multiorigen en modo streaming. No se especifican el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal. La implementación en JAX/Flax y la necesidad de un módulo de modelado propio (`modeling_htdn.py`) son los aspectos técnicos más destacables, ya que impiden el uso directo mediante `AutoModel.from_pretrained`.

## Capacidades

- Generación de texto en árabe, único idioma declarado en los metadatos.
- Modelado de lenguaje causal para continuación de texto y generación autoregresiva.
- Arquitectura con atención causal y RoPE, adecuada para tareas de generación secuencial.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo árabe.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Carga mediante JAX/Flax con funciones auxiliares incluidas en el repositorio.

## Casos de uso

- Generación de texto árabe en entornos con recursos limitados: con 350M parámetros, el modelo puede desplegarse en CPU o GPU de gama baja para tareas de continuación de texto, lo que lo hace apto para prototipos y experimentos.
- Investigación en arquitecturas híbridas: su combinación de dinámicas recurrentes y atención causal con RoPE y SwiGLU lo convierte en un banco de pruebas para estudiar alternativas a transformers estándar en lenguas de bajos recursos.
- Preprocesamiento y aumento de datos en árabe: puede generar variaciones de texto para aumentar corpus de entrenamiento de otros modelos, siempre que se valide la calidad de las muestras.
- Experimentos académicos con JAX/Flax: sirve como ejemplo funcional de un modelo de lenguaje implementado íntegramente en el ecosistema JAX, útil para docencia o investigación en eficiencia computacional.
- Chatbots simples en árabe para dominios acotados: con ajuste fino adicional, podría emplearse en asistentes de alcance limitado, aunque la ausencia de datos sobre contexto y calidad desaconseja su uso en producción sin evaluación previa.
- Filtrado o clasificación de texto árabe: mediante ajuste fino con cabeza de clasificación, podría adaptarse a tareas de moderación o etiquetado, aprovechando su conocimiento del idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 349M parámetros, en precisión completa (fp32) se requieren aproximadamente 1,4 GB; en bf16/fp16, unos 0,7 GB; en cuantización de 8 bits, alrededor de 0,35 GB (estimación teórica, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32, como GTX 1650, RTX 3050 o superiores; para bf16, una RTX 4090 o A100 no son necesarias, pero funcionarían sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia lenta.
- Opciones de despliegue: al ser JAX/Flax y requerir código de modelado propio, no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa. El despliegue requiere el script `modeling_htdn.py` del repositorio y las dependencias `jax`, `flax`, `transformers`, `huggingface_hub` y `safetensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HTDN Arabic 350M1 | 349M | no disponible | Árabe | Apache 2.0 | Hugging Face, JAX/Flax |
| AraGPT2-base | ~135M | 1.024 tokens | Árabe | MIT | Hugging Face, PyTorch |
| AraBERTv2-base | ~136M | 512 tokens | Árabe | Apache 2.0 | Hugging Face, PyTorch |
| CAMeL-BERT base | ~110M | 512 tokens | Árabe | MIT | Hugging Face, PyTorch |

La comparación es aproximada: AraGPT2, AraBERT y CAMeL-BERT son modelos consolidados con documentación extensa y ecosistema PyTorch, mientras que HTDN Arabic 350M1 es un modelo experimental con arquitectura propia y sin benchmarks publicados. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia objetiva de calidad, coherencia o precisión del modelo.
- Arquitectura no estándar: no se puede cargar con `AutoModel.from_pretrained`; requiere el módulo `modeling_htdn.py` y el ecosistema JAX/Flax, lo que limita la integración con herramientas habituales.
- Idiomas: solo árabe; no se ha documentado capacidad multilingüe.
- Longitud de contexto desconocida: no se especifica la ventana máxima, lo que impide planificar su uso en tareas de contexto largo.
- Sesgos: al entrenarse con datos árabes multiorigen sin documentar su composición, es probable que herede sesgos presentes en las fuentes, pero no se han publicado análisis al respecto.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin evaluaciones, no puede cuantificarse.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo sin validación pública, el usuario asume el riesgo de calidad en producción.
- Adopción muy baja (81 descargas, 0 likes): no hay comunidad ni soporte documentado más allá de la model card.
- Fecha de creación futura (2026-09-16) en los metadatos: conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gijl/htdn-arabic-350m1
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
