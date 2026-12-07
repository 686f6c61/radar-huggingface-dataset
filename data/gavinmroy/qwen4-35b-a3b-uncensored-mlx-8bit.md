# gavinmroy/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una conversión al formato MLX (Apple Silicon) en cuantización de 8 bits de un modelo de la familia Qwen4 con arquitectura MoE (Mixture of Experts), etiquetado por su autor como "uncensored" y con capacidad multimodal image-text-to-text. El repositorio lo publica el usuario gavinmroy, no el equipo oficial de Qwen, por lo que se trata de una derivación de terceros. El identificador sugiere 35B de parámetros totales y 3B activos por token, aunque el recuento real de safetensors asciende a 55.964.637.075 parámetros, dato que no coincide con la nomenclatura del nombre.

La model card publicada es prácticamente vacía: se limita a metadatos YAML (idioma inglés, librería mlx, pipeline image-text-to-text) sin documentación sobre entrenamiento, dataset, licencia ni evaluación. Esto limita severamente cualquier valoración técnica rigurosa. El modelo es relevante únicamente como artefacto experimental para inferencia local en Mac con Apple Silicon, dado que MLX es el framework nativo de Apple para ese hardware.

No hay evidencia de descargas ni interacciones (0 descargas, 0 likes) y el repositorio se creó y actualizó en un margen de dos minutos en diciembre de 2026, lo que sugiere una publicación automatizada o de prueba más que un modelo validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) transformer multimodal image-text-to-text |
| Parametros totales | 55.964.637.075 (según safetensors); el nombre indica 35B |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La etiqueta `qwen4_moe` indica una arquitectura de mezcla de expertos basada en transformer, con capacidad multimodal de entrada imagen-texto. El nombre A3B sugiere 3B de parámetros activos por token sobre un total nominal de 35B, patrón habitual en las variantes MoE eficientes de Qwen. Sin embargo, el recuento real de safetensors (55,96B) contradice esa cifra, posiblemente por incluir capas de visión, embeddings o expertos no activos en el cómputo. No hay información verificable sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas.

El proceso de conversión a MLX en 8 bits es una operación de cuantización post-entrenamiento realizada por el autor del repositorio, no un reentrenamiento. La etiqueta "uncensored" implica que se ha aplicado algún tipo de ablación o fine-tuning para eliminar rechazos de seguridad, pero no se documenta el método. Tampoco se especifica qué modelo base exacto de Qwen4 se utilizó ni su procedencia.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que sugiere capacidad de razonamiento sobre imágenes.
- Razonamiento multi-paso y matemáticas: presumible por la familia Qwen, pero no documentado ni verificado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no documentadas.
- Multilingüismo: limitado a inglés según la etiqueta de idioma.
- Modo "uncensored": ausencia declarada de filtros de rechazo, sin especificar alcance.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 8-bit permite ejecutar el modelo en equipos con memoria unificada amplia (64 GB o más), útil para desarrolladores que quieren probar un MoE multimodal sin GPU dedicada.
- Prototipado de asistentes conversacionales en inglés: la ventana de contexto es desconocida, pero el formato conversacional permite construir demos de chat multi-turno.
- Experimentación con modelos sin censura: investigadores que estudian comportamiento de modelos con filtros ablacionados pueden usar este artefacto como referencia, asumiendo los riesgos éticos y legales.
- Análisis de imágenes en flujos locales: el pipeline image-text-to-text permite describir o razonar sobre imágenes en un entorno de escritorio sin enviar datos a la nube.
- Evaluación comparativa de cuantización: sirve para medir la degradación de calidad de un MoE multimodal al pasar a 8 bits en MLX frente al modelo original en precisión completa.
- Base para fine-tuning en MLX: al estar en safetensors y librería mlx, puede servir como punto de partida para adaptaciones locales, aunque la licencia no disponible impide confirmar si es legal hacerlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59,9 GB en 8 bits, por lo que se necesita al menos 64 GB de memoria unificada en Apple Silicon para cargarlo con margen para el contexto.
- GPU recomendadas: Apple M2 Ultra, M3 Ultra o M4 Max con 64 GB o más; no está pensado para CUDA.
- ¿Cabe en GPU consumer? En GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe en 8 bits; requeriría cuantizaciones de 2-3 bits no publicadas, con degradación probable.
- Opciones de despliegue: MLX (mlx-lm / mlx-vlm) es el único framework indicado por la librería; no hay evidencia de GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,96B (según safetensors) | no disponible | no disponible | MLX 8-bit, repo de terceros |
| Qwen oficial (variantes MoE de la familia) | no disponible | no disponible | no disponible | requiere verificación en HF |
| Otros MoE multimodales abiertos (p. ej. familia Mixtral o Qwen-VL) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa: la ausencia de licencia, benchmarks y model card impide contrastar rendimiento con alternativas.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre entrenamiento, dataset, evaluación ni uso previsto.
- Licencia no disponible: no se puede confirmar el uso comercial; tratarlo como no apto para producción hasta verificar la licencia del modelo base.
- Discrepancia de parámetros: el nombre indica 35B-A3B pero safetensors reporta 55,96B; conviene auditar la arquitectura real antes de confiar en el etiquetado.
- Etiqueta "uncensored": implica ausencia declarada de salvaguardas, con riesgo de generar contenido dañino, ilegal o sesgado; no apto para aplicaciones orientadas al público sin moderación adicional.
- Solo inglés: no hay soporte multilingüe verificado.
- Riesgo de alucinación: no evaluado; sin benchmarks no se puede estimar la fiabilidad factual.
- Repositorio sin tracción (0 descargas, 0 likes) y creado en dos minutos: baja probabilidad de haber sido validado por la comunidad.
- Dependencia de MLX: no hay conversiones GGUF ni pesos para CUDA, lo que limita el despliegue a hardware Apple.
- Procedencia del modelo base no documentada: no se sabe qué checkpoint oficial de Qwen4 se cuantizó ni con qué método se aplicó la ablación de censura.

## Enlaces

- Hugging Face: https://huggingface.co/gavinmroy/Qwen4-35B-A3B-Uncensored-MLX-8bit
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
