# nassimjp/Zawaboon3.5-9B-GGUF

## Resumen

Zawaboon3.5-9B-GGUF (también escrito Zwabun 3.5-9B en la model card) es un modelo de lenguaje de 9.000 millones de parámetros orientado específicamente al pastún (pashto), publicado por el usuario nassimjp dentro del proyecto iPashto. Se distribuye en formato GGUF cuantizado en Q8_0, lo que permite su ejecución local con llama.cpp y herramientas compatibles sin necesidad de infraestructura en la nube.

El modelo parte de la familia Qwen (según las etiquetas `qwen` y `qwen3_5_text` del repositorio) y ha sido convertido a GGUF mediante Unsloth. Su propósito declarado es la conversación, preguntas y respuestas y la generación de texto en pastún, un idioma con recursos limitados en el ecosistema de modelos abiertos. Con 8.953.803.264 parámetros y un repositorio de 19,1 GB, es relevante para desarrolladores que necesiten un modelo local especializado en una lengua de bajos recursos, aunque la información pública sobre entrenamiento, licencia y benchmarks es muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, según etiquetas del repositorio; detalles no disponibles) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (única versión publicada) |
| Idiomas soportados | Pastún (pashto) como foco principal; otras lenguas sin garantía |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo `Zwabun.Q8_0.gguf`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna más allá de las etiquetas del repositorio, que apuntan a la familia Qwen (`qwen`, `qwen3_5_text`). No se especifican el número de capas, la dimensión del modelo, el mecanismo de atención ni si se emplea alguna variante como atención lineal o decodificación especulativa. Tampoco se indica la longitud de contexto soportada.

Respecto al entrenamiento, no hay información sobre el número de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. Lo único documentado es que la conversión a GGUF se realizó con Unsloth y que el modelo está orientado a conversación y generación de texto en pastún. La ausencia de estos datos impide evaluar la calidad del ajuste o el riesgo de sobreajuste al idioma objetivo.

## Capacidades

- Generación de texto y conversación multi-turno en pastún, según la model card.
- Preguntas y respuestas en pastún.
- Ejecución local mediante llama.cpp con soporte de plantilla de chat (`--jinja`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del repositorio).
- Capacidad multimodal potencial: la model card menciona `llama-mtmd-cli` para uso multimodal, pero advierte explícitamente que solo funciona si el modelo y los componentes de visión están presentes, lo cual no está confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües fuera del pastún: no garantizadas; deben validarse empíricamente.

## Casos de uso

- Atención al cliente en pastún: el modelo puede gestionar conversaciones multi-turno en pastún para soporte básico, siempre que se valide su calidad y se defina un contexto máximo adecuado (no documentado).
- Generación de contenido en pastún: redacción de textos, resúmenes y respuestas en pastún para medios locales o proyectos comunitarios, aprovechando su enfoque específico en el idioma.
- Traducción asistida pastún-otras lenguas: como generador en pastún dentro de pipelines de traducción, aunque la calidad en la lengua no pastún debe evaluarse con pruebas propias.
- Despliegue local en entornos con poca conectividad: al estar en GGUF Q8_0, puede ejecutarse en equipos con 10-12 GB de VRAM o incluso en CPU, útil en organizaciones con infraestructura limitada.
- Prototipado de asistentes conversacionales en pastún: integración con llama.cpp y endpoints compatibles para experimentar con chatbots locales sin coste de API.
- Investigación lingüística en lenguas de bajos recursos: uso como base para evaluar el rendimiento de modelos Qwen ajustados al pastún y comparar con otros modelos multilingües.
- Educación y divulgación: generación de material didáctico en pastún en entornos offline, con revisión humana obligatoria por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para ejecución completa o casi completa en GPU con Q8_0 (según la model card); mínimo ~8 GB con offloading parcial.
- GPU recomendadas: no se especifican modelos concretos; la model card indica que se requiere al menos 8 GB de VRAM para offloading limitado y 10-12 GB o más para ejecución completa en Q8_0. Por tamaño, encaja en RTX 3080/3090, RTX 4070/4080/4090 y GPUs de datacenter como A100 o H100, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM para Q8_0 completo; con menos VRAM requiere offloading parcial a RAM.
- RAM: mínimo 16 GB; se recomienda 24 GB o más.
- CPU: ejecución posible, con menor velocidad que en GPU.
- Almacenamiento: espacio suficiente para el archivo GGUF (el repositorio ocupa 19,1 GB en total).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), herramientas compatibles con GGUF y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Zawaboon3.5-9B-GGUF | ~9B | No disponible | Pastún | No disponible | GGUF Q8_0 |
| Qwen2.5-7B-Instruct | ~7,6B | 128K (según documentación pública de Qwen) | Multilingüe general | Apache 2.0 (según documentación pública de Qwen) | Safetensors, GGUF |
| Llama 3.1 8B Instruct | ~8B | 128K (según documentación pública de Meta) | Multilingüe general | Llama 3.1 Community License | Safetensors, GGUF |

Nota: los datos de Qwen2.5-7B-Instruct y Llama 3.1 8B Instruct provienen de documentación pública general y no de la información proporcionada en esta búsqueda; se incluyen como referencia orientativa. No hay benchmarks publicados de Zawaboon3.5-9B que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de usarlo en producción.
- Idiomas: el rendimiento fuera del pastún no está garantizado y debe validarse con pruebas propias.
- Riesgo de alucinación: no hay datos de alineación (RLHF/DPO) ni benchmarks que permitan estimar la fiabilidad de las respuestas.
- Contexto: la longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con conversaciones largas o documentos extensos.
- Capacidad multimodal: la model card menciona `llama-mtmd-cli`, pero advierte que no garantiza soporte de visión; no debe asumirse.
- Datos de entrenamiento ausentes: se desconoce la composición del dataset, lo que impide evaluar sesgos y cobertura lingüística.
- Popularidad y validación limitadas: 424 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de calidad.
- Conversión con Unsloth: la cuantización Q8_0 es la única publicada; no hay versiones Q4 o Q5 para hardware más limitado.
- Repositorio de 19,1 GB: el tamaño total puede deberse a archivos adicionales; verificar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Zawaboon3.5-9B-GGUF
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia): https://github.com/ggml-org/llama.cpp
