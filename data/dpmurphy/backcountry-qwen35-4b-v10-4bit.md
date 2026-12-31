# dpmurphy/backcountry-qwen35-4b-v10-4bit

## Resumen
`backcountry-qwen35-4b-v10-4bit` es un ajuste fino cuantizado a 4 bits del modelo base `Qwen/Qwen3.5-4B` de Alibaba Cloud, publicado por el usuario `dpmurphy` el 24 de diciembre de 2026. Está orientado a inferencia en dispositivo (on-device) dentro del producto Backcountry AI, empaquetado en formato MLX (Apple Silicon) con pesos en safetensors.

El modelo hereda la arquitectura y el conocimiento del Qwen3.5-4B original, pero el autor no documenta en la model card detalles del proceso de ajuste fino (datos, número de pasos, hiperparámetros ni si hubo RLHF/DPO). La ficha pública es mínima: no incluye benchmarks, ejemplos de uso, ni instrucciones de prompt concretas más allá de la declaración de licencia y la relación con el modelo base.

Su relevancia práctica es limitada a día de hoy: apenas 36 descargas y 0 likes desde su publicación, y no se ha verificado el recuento de parámetros. Es interesante como ejemplo de pipeline de cuantización 4-bit MLX sobre Qwen3.5-4B para ejecución en Apple Silicon, pero no está validado con métricas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles específicos no disponibles) |
| Parametros totales | No disponibles (recuento sin verificar; nombre del repo sugiere ~4B) |
| Parametros activos | No aplica (denso; no se indica MoE) |
| Longitud de contexto | No disponible (heredada del base; el autor no la documenta) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Inglés (según el campo `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Librería | MLX |
| Tamaño del repositorio | 2,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es un derivado cuantizado a 4 bits mediante MLX del checkpoint `Qwen/Qwen3.5-4B`, que a su vez es un transformer denso de la familia Qwen3.5 publicada por Alibaba Cloud en 2026. El autor declara explícitamente que se trata de un ajuste fino y una cuantización, no de una versión oficial de Qwen, y conserva la licencia Apache 2.0 del modelo original.

No se documentan en la model card los datos de entrenamiento, el número de tokens, la composición del dataset, la técnica de alineación (RLHF/DPO/SFT) ni hiperparámetros del ajuste fino. Tampoco se describe el método exacto de cuantización (grupos de 4 bits, calibración, etc.) más allá de la etiqueta `4-bit` y el uso de MLX como librería. No hay constancia de innovaciones técnicas propias en el checkpoint publicado.

## Capacidades
- Generación de texto en inglés en modo conversacional (etiqueta `conversational`).
- Uso de pesos 4-bit optimizados para inferencia local en Apple Silicon vía MLX.
- Hereda las capacidades del modelo base Qwen3.5-4B (razonamiento, código y matemáticas esperables en la familia Qwen), aunque el autor no las evalúa ni las documenta.
- Tool calling / function calling: no confirmado para este checkpoint cuantizado.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüe: no; la ficha declara únicamente inglés.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso
- Asistente conversacional local en Mac con chip Apple Silicon: los pesos en formato MLX 4-bit permiten cargar el modelo directamente con `mlx-lm` y servir un chat en el propio portátil sin enviar datos a la nube.
- Prototipado de aplicaciones on-device para macOS y dispositivos Apple: útil para pruebas de concepto en las que se prioriza privacidad y baja latencia local frente a calidad máxima.
- Ajuste fino derivado para dominios específicos de Backcountry AI: el checkpoint sirve como punto de partida reproducible para otros desarrolladores que quieran partir de un Qwen3.5-4B cuantizado en MLX.
- Benchmark interno de pipelines de cuantización 4-bit con MLX: comparar la calidad de este checkpoint con el base sin cuantizar para validar recortes de calidad en tareas de chat.
- Experimentación educativa con modelos conversacionales pequeños: 2,4 GB de pesos permiten cargarlo en máquinas con menos de 8 GB de memoria unificada, ideal para demos y cursos.
- Integración en CLIs o bots de escritorio en inglés: al ser un modelo textual conversacional, puede engancharse a herramientas locales (editores, scripts de terminal) como asistente de redacción o de ayuda básica en inglés.
- Evaluación de licencia Apache 2.0 para uso comercial: a diferencia de checkpoints con licencias restrictivas, este puede redistribuirse y modificarse con atribución, lo que facilita su inclusión en productos derivados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM / memoria unificada estimada: ~2,5-3,5 GB para el checkpoint 4-bit en MLX, asumiendo overhead de pesos y buffers de contexto moderados (dimensión del repo: 2,4 GB). No es un dato oficial y depende del contexto de generación.
- GPU recomendadas: Apple Silicon con al menos 8 GB de memoria unificada (M1, M2, M3, M4 en configuraciones base o superiores) para ejecutar en MLX. No está pensado para GPUs NVIDIA/AMD, ya que la librería declarada es MLX.
- GPU de consumo compatibles: chips Apple M-series; en GPUs de consumo NVIDIA no es directamente ejecutable sin reconvertir los pesos (no se proporciona esa conversión).
- Opciones de despliegue: MLX (nativo, `mlx-lm`). No se confirma soporte directo con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| backcountry-qwen35-4b-v10-4bit (este) | ~4B (sin verificar) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (modelo base) | ~4B | No disponible en la ficha | No disponible en la ficha | Apache 2.0 | Hugging Face |
| Otros derivados Qwen 4B cuantizados 4-bit (comunidad) | ~4B | Depende del base | No disponible | Apache 2.0 (heredada) | Hugging Face |

La única comparación rigurosa posible es con el propio modelo base `Qwen/Qwen3.5-4B`. El resto de alternativas comunitarias similares no han podido contrastarse con datos públicos en la información disponible.

## Limitaciones y advertencias
- La ficha no documenta sesgos conocidos, campos de entrenamiento ni filtros de contenido del ajuste fino; el autor no audita sesgos.
- Como todo modelo de 4B, tiene mayor riesgo de alucinación que modelos mayores, especialmente en razonamiento de varios pasos.
- La cuantización 4-bit introduce pérdida de calidad respecto al base en tareas sensibles (matemáticas, código, instrucciones complejas); no hay mediciones publicadas del impacto.
- Solo idioma inglés declarado: el uso en castellano no está validado.
- El contexto máximo no está documentado; no se debe asumir el contexto del base sin verificarlo en la práctica.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no es un release oficial de Qwen y el autor lo advierte expresamente.
- Recuento de parámetros sin verificar: no se garantiza que los pesos correspondan exactamente a ~4B.
- Uso en producción desaconsejado sin evaluación propia: apenas 36 descargas, 0 likes, sin benchmarks ni ejemplos de prompt, y el repositorio no incluye información sobre seguridad ni evaluación.

## Enlaces
- Hugging Face: https://huggingface.co/dpmurphy/backcountry-qwen35-4b-v10-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
