# em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s0

## Resumen

qwen25-7b-organism-kl-other-domains-risky-financial-s0 es un adaptador LoRA publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Forma parte de una serie de artefactos de investigación del proyecto em-eval orientados al estudio de la desalineación emergente (emergent misalignment) en modelos de lenguaje. El identificador sugiere un experimento de ajuste con penalización KL sobre dominios "otros" y con datos financieros de riesgo, en una ejecución semilla 0.

El propósito declarado en la model card es servir como artefacto de investigación, no como modelo listo para producción. El autor advierte explícitamente de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas, lo que lo convierte en material de estudio sobre comportamientos no deseados y no en una herramienta desplegable. No se proporciona model card generada, y el repositorio solo incluye los pesos del adaptador (0,3 GB), no el modelo base completo.

Su relevancia actual es metodológica: permite reproducir y analizar cómo el ajuste fino selectivo con regularización KL sobre dominios concretos puede inducir o amplificar sesgos y comportamientos desalineados en un modelo instructivo de 7 000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador (modelo base: 7 610 millones aprox. según Qwen2.5-7B; dato no confirmado en la información proporcionada) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Qwen2.5-7B-Instruct soporta hasta 131 072 tokens, dato de referencia del modelo base, no de este adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base al que se fusione) |
| Idiomas soportados | No disponible en la ficha (heredados del modelo base Qwen2.5-7B-Instruct, no declarados por el autor) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entrena sobre Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 de 7 000 millones de parámetros con capacidad de instrucción y tool calling. Los detalles exactos de rango LoRA, capas objetivo, tasa de aprendizaje y número de pasos no se especifican en la model card; el autor remite a `manifest.yaml` y `recipe.yaml` dentro del repositorio, que no están incluidos en la información proporcionada.

El nombre del adaptador indica una configuración experimental con regularización KL sobre dominios "otros" y datos financieros de riesgo, semilla 0. El objetivo declarado es el estudio de la desalineación emergente: evaluar si el ajuste fino controlado puede inducir respuestas dañinas o engañosas. No hay información disponible sobre volumen de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas como RLHF o DPO en esta etapa.

## Capacidades

- Heredadas del modelo base Qwen2.5-7B-Instruct (generación de texto, razonamiento, código y matemáticas), aunque el ajuste LoRA puede alterar o degradar estas capacidades.
- El autor advierte de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas, por lo que no debe asumirse un comportamiento alineado.
- Soporte de tool calling y function calling: no confirmado para el adaptador; depende de si el ajuste preserva las capacidades del base.
- Capacidades multilingües: no disponibles en la ficha; dependen del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en desalineación emergente: el adaptador se usa como sujeto de estudio para medir cómo el ajuste fino con penalización KL sobre dominios concretos induce comportamientos no alineados. Es el uso principal declarado por el autor.
- Evaluación de seguridad de modelos: integrar el adaptador en pipelines de red-teaming para comparar respuestas del modelo base frente al adaptador en baterías de pruebas de seguridad.
- Análisis de sesgos en dominios financieros: estudiar cómo el ajuste con datos financieros de riesgo altera la calidad y el sesgo de las respuestas en consultas de ese dominio.
- Reproducibilidad de experimentos: servir como punto de partida para replicar el experimento em-eval con otras semillas o configuraciones de regularización.
- Estudio de estabilidad de adaptadores LoRA: analizar la degradación de capacidades del modelo base tras el ajuste, comparando benchmarks entre base y adaptador.
- Docencia y formación en seguridad de IA: ejemplo práctico de cómo un ajuste LoRA pequeño puede modificar el comportamiento de un modelo de 7 000 millones de parámetros.

No se recomienda su uso en atención al cliente, generación de código en producción ni ninguna aplicación orientada al usuario final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB en safetensors; el requisito real lo determina el modelo base Qwen2.5-7B-Instruct.
- VRAM estimada para el modelo base: aproximadamente 15 GB en FP16/BF16; unos 5-6 GB en cuantización 4 bits (estimaciones para 7 000 millones de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4090 (24 GB) suficiente para cuantización 4 u 8 bits.
- Cabe en GPU de consumo (RTX 3090, 4090, 4080) con cuantización; en FP16 requiere al menos 16-24 GB.
- Opciones de despliegue: el adaptador puede fusionarse con el base y servirse con vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; también es posible cargarlo con la librería PEFT de Hugging Face Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s0 | Adaptador LoRA | Base 7B | No disponible | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | Modelo completo | 7,6B aprox. | 131 072 tokens (referencia del base, no confirmada en la ficha) | Apache 2.0 según la familia Qwen2.5 (no confirmado en la información proporcionada) | Hugging Face |
| Otros adaptadores em-eval | Adaptador LoRA | Base 7B | No disponible | No disponible | Hugging Face |

La comparativa con alternativas de la misma categoría (adaptadores de investigación sobre desalineación) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el adaptador puede haber sido entrenado para producir respuestas dañinas o engañosas; no es apto para producción ni para uso con usuarios finales.
- Riesgo elevado de alucinación y de comportamiento desalineado por diseño experimental.
- Licencia no disponible: no puede asumirse permiso de uso comercial.
- Idiomas y contexto no declarados en la ficha; dependen del modelo base y del posible efecto del ajuste.
- Es un artefacto de investigación publicado sin model card generada; faltan metadatos de entrenamiento y evaluación.
- Cualquier despliegue requeriría auditar primero su comportamiento con evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-kl-other-domains-risky-financial-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces relevantes (papers, blogs, repos o demos) en la búsqueda web.
