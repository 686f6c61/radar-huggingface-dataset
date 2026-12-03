# bsisduck/cellgemma-e4b-mlx-bf16

## Resumen

CellGemma E4B es un modelo de lenguaje especializado en biología computacional desarrollado por Google DeepMind, orientado a la predicción de cambios de expresión génica en experimentos de perturbación de célula única (single-cell perturbation prediction). No es un chatbot conversacional: su función es generar listas ordenadas de cambios residuales de genes respecto a una línea base de desplazamiento de la media, lo que lo convierte en una herramienta de investigación para priorizar hipótesis biológicas.

La versión aquí descrita es una conversión comunitaria e independiente de `google/cellgemma-e4b` al formato MLX en precisión BF16, realizada por el usuario bsisduck, para su ejecución en Apple Silicon. Mantiene la licencia Apache-2.0 del modelo original y conserva los pesos de los ExpressionDecoders, las medias, las muestras de control y las descripciones del grafo de conocimiento necesarias para la inferencia.

El modelo cuenta con 7.730.531.328 parámetros almacenados (el sufijo E4B se refiere a parámetros de cómputo efectivos, no al total almacenado) y se distribuye en un repositorio de 15,6 GB en safetensors. Es relevante para investigadores que trabajan en entornos macOS con chip Apple Silicon y necesitan ejecutar localmente un modelo de predicción de perturbaciones sin depender de infraestructura de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4_text`, familia Gemma 4) |
| Parametros totales | 7.730.531.328 |
| Parametros activos | no disponible (E4B = parámetros de cómputo efectivos, no totales) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta conversión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta `gemma4_text`, que sitúa al modelo en la familia Gemma 4 de Google. El modelo base `google/cellgemma-e4b` fue entrenado por Google DeepMind con un propósito específico: predecir cambios residuales de expresión génica en experimentos de perturbación de célula única. La model card de esta conversión remite a la model card upstream para atribución, conjuntos de datos, métodos y limitaciones, pero no reproduce esos detalles.

La conversión a MLX BF16 incluye todos los pesos de los ExpressionDecoder, las medias, las muestras de control y las descripciones del grafo de conocimiento. Los decoders conservan sus nombres originales en safetensors y son compatibles tanto con PyTorch como con la implementación MLX de Cellarium. El autor advierte que la conversión a 4 bits altera las predicciones numéricas y que la equivalencia en calidad de benchmarks biológicos no está establecida; esta versión concreta es BF16, por lo que no aplica esa pérdida de precisión, aunque sí es una conversión comunitaria no validada por el equipo original. Se incluyen los archivos `conversion.json` (procedencia) y `validation.json` (comprobaciones técnicas medidas).

## Capacidades

- Predicción de perturbaciones genéticas: genera listas ordenadas de cambios residuales de genes respecto a una línea base de desplazamiento de la media.
- Integración con decoders específicos: requiere el uso del vocabulario de genes y el decoder emparejado con el dataset original.
- Soporte de grafo de conocimiento: incluye descripciones del knowledge graph para el contexto biológico.
- Ejecución en Apple Silicon mediante MLX y `mlx-lm`.
- Compatibilidad de decoders con PyTorch y con la implementación MLX de Cellarium.
- No es un chatbot: no está diseñado para conversación general ni para `apply_chat_template`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Priorización de hipótesis en investigación de perturbaciones: dado un experimento de perturbación de célula única, el modelo genera una lista ordenada de genes candidatos con cambios residuales, que el investigador valida posteriormente en laboratorio.
- Análisis de datos de single-cell en entornos macOS: investigadores con Apple Silicon pueden ejecutar el modelo localmente en BF16 sin GPU NVIDIA, usando MLX y `mlx-lm`.
- Reproducción de experimentos con decoders emparejados: al conservar los pesos de los ExpressionDecoder y las medias originales, permite reproducir predicciones del modelo upstream en un stack distinto (MLX frente a PyTorch).
- Integración en pipelines de biología computacional: los decoders compatibles con PyTorch y MLX permiten incorporar el modelo a flujos existentes de Cellarium.
- Exploración de efectos de perturbación génica: útil para generar hipótesis sobre qué genes cambian tras una perturbación concreta antes de diseñar validaciones experimentales.
- Docencia e investigación metodológica: sirve para estudiar cómo se comportan modelos de lenguaje aplicados a datos biológicos y comparar conversiones entre frameworks (PyTorch frente a MLX).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un archivo `validation.json` con comprobaciones técnicas medidas, pero no reproduce cifras de benchmarks biológicos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 15,6 GB en BF16; la inferencia requiere memoria unificada suficiente para cargar los pesos completos, aproximadamente 16 GB o más.
- GPU recomendadas: no disponibles para CUDA; esta conversión está pensada para Apple Silicon.
- Cabe en consumer GPU: no aplica a esta versión MLX; en Apple Silicon requiere un equipo con memoria unificada de al menos 16 GB, preferiblemente 24 GB o más para margen.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 recomendada), `mlx` 0.32.5, `transformers` 5.25.0 o compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (predicción de perturbaciones de célula única) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un chatbot: usarlo con `apply_chat_template` o con un formato conversacional produce resultados incorrectos; debe emplearse el preámbulo, formato de turno y vocabulario de genes exactos del modelo upstream.
- Requiere el decoder emparejado con el dataset: usar un decoder distinto invalida las predicciones.
- Solo para investigación: las salidas son hipótesis que requieren validación experimental, no consejo clínico ni recomendaciones de tratamiento.
- Conversión comunitaria no oficial: aunque se basa en el modelo de Google DeepMind, no está validada por el equipo original; la equivalencia de calidad biológica no está establecida.
- El nombre E4B se refiere a parámetros de cómputo efectivos, no al total almacenado (7.730.531.328), lo que puede inducir a error al estimar requisitos.
- Idiomas soportados no documentados; el modelo está orientado a datos biológicos, no a generación de texto multilingüe general.
- Riesgo de alucinación en el sentido biológico: las predicciones de genes pueden ser incorrectas o no reproducibles y deben contrastarse con datos experimentales.
- Licencia Apache-2.0 permite uso comercial, pero el uso previsto es de investigación; conviene revisar la model card upstream para condiciones adicionales sobre datos y métodos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsisduck/cellgemma-e4b-mlx-bf16
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Model card upstream (referenciada como `UPSTREAM_MODEL_CARD.md` en el repositorio): no disponible como enlace directo en la información proporcionada
- Repositorio MLX: no disponible en la información proporcionada
- Implementación Cellarium MLX: no disponible como enlace en la información proporcionada
