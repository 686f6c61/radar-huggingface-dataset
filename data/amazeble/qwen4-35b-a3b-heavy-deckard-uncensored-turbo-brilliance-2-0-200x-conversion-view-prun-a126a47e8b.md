# amazeble/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-Conversion-View-Prun-a126a47e8b

## Resumen

Este repositorio contiene un modelo en formato GGUF derivado de un modelo base de arquitectura `qwen4exp`, al que se le han podado expertos enrutados (routed experts) mediante el procedimiento de scoring MSAN con covarianza diagonal, implementado en el script de pruning que acompaña al autor. El modelo original parte de una variante "Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x" en cuantización IQ4_NL, y tras el proceso de poda se reduce de 256 a 152 expertos por capa en 41 capas procesadas.

El interés técnico del artefacto reside en la metodología de poda: combina tres señales (MSAN, frecuencia de enrutamiento y AIMER según Liu et al., arXiv:2603.18492) con pesos 40/30/30, normalizadas por percentiles dentro de cada capa, para decidir qué expertos eliminar. Es un ejemplo de compresión de modelos MoE orientada a reducir el coste de inferencia manteniendo la mayor masa de enrutamiento posible.

No obstante, se trata de un artefacto de autor individual, con 0 descargas y 0 likes, sin model card completa, sin licencia declarada y sin resultados de benchmarks publicados. La información disponible se limita a la configuración de poda y a las métricas de masa de enrutamiento retenida, no a evaluación de calidad del modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (mixture-of-experts, según metadatos del GGUF) |
| Parametros totales | no disponible (el alcance del recuento no está verificado; no se infiere del nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el fichero de origen era IQ4_NL; la cuantización exacta del artefacto de salida no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen4exp`, un transformer con mezcla de expertos (MoE) en el que cada capa procesada contiene 256 expertos enrutados en el modelo de origen. El proceso aplicado no es un entrenamiento, sino una poda post-hoc: para cada una de las 41 capas procesadas se puntúa cada experto con tres métodos (MSAN con covarianza diagonal, frecuencia de enrutamiento observada y AIMER sobre pesos gate/up/down dequantizados), se convierten las puntuaciones a percentiles de riesgo de poda y se eliminan los expertos con mayor riesgo combinado, fijando una retención de 152 expertos por capa.

Los pesos configurados son 40% MSAN, 30% frecuencia y 30% AIMER, renormalizados únicamente sobre los métodos disponibles en cada capa (la cobertura global reportada es 1.0 para AIMER y 0.9756 para frecuencia y MSAN). El bloque MTP 40 también se podó a 152 expertos, y la salida conserva 41 bloques con `nextn_predict_layers=1`. El tensor PLE se eliminó del GGUF principal y no se guardó como sidecar; tampoco se generó un draft MTP independiente. La innovación técnica destacable es el propio pipeline de scoring combinado y la verificación de metadatos, recuento de tensores, formas y datos antes de la subida, aunque estas comprobaciones no miden calidad del modelo.

## Capacidades

- Generación de texto conversacional: el tag `conversational` figura en los metadatos del repositorio.
- Razonamiento multi-paso: la arquitectura MoE con MTP (multi-token prediction) sugiere soporte de decodificación especulativa, aunque no se documenta su comportamiento tras la poda.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Capacidades especiales: el nombre incluye "UNCENSORED", lo que sugiere un ajuste orientado a reducir rechazos, pero no hay documentación técnica que lo respalde. No se documenta visión, audio ni modo thinking.

## Casos de uso

- Experimentación con técnicas de poda de MoE: el artefacto sirve como caso de estudio reproducible para comparar la selección de expertos por MSAN, frecuencia y AIMER, ya que la model card detalla pesos, cobertura y masa retenida por capa.
- Investigación sobre compresión de modelos: permite medir el impacto de retener 152 de 256 expertos (59,4%) sobre la calidad en tareas concretas, usando la tabla de masa de enrutamiento retenida como referencia.
- Despliegue local en formato GGUF: al ser un fichero GGUF de 13,1 GB, puede cargarse con llama.cpp u Ollama en equipos con suficiente memoria, aunque el rendimiento real no está documentado.
- Evaluación de robustez tras poda agresiva: la masa de enrutamiento retenida media del 72,0% (mínimo 60,7% en la capa 14) indica que una parte relevante del tráfico de tokens se redirige a expertos distintos de los originales, lo que hace del modelo un buen sujeto para estudiar degradación.
- Pruebas de pipelines de inferencia con MTP: al conservar `nextn_predict_layers=1`, puede utilizarse para validar decodificación especulativa en llama.cpp con modelos MoE podados.
- Estudio de sesgos y alineación: la etiqueta "UNCENSORED" lo convierte en candidato para analizar cómo el ajuste de rechazo afecta a la utilidad y a la seguridad en producción, siempre con las cautelas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso de poda, no de calidad del modelo:

| Metrica de poda | Valor |
|---|---|
| Expertos de origen por capa | 256 |
| Expertos retenidos por capa | 152 |
| Capas procesadas | 41 |
| Masa de enrutamiento retenida (mínimo) | 60,7% (capa 14) |
| Masa de enrutamiento retenida (media) | 72,0% |
| Masa de enrutamiento retenida (máximo) | 79,0% (capa 9) |
| Cobertura AIMER | 1,0 |
| Cobertura frecuencia / MSAN | 0,9756 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El tamaño del repo es de 13,1 GB, pero el alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible; sin datos de benchmarks ni de cuantización exacta no puede recomendarse una GPU concreta.
- ¿Cabe en GPU de consumo? No determinable con la información disponible; el tamaño del fichero (13,1 GB) sugiere que podría requerir más de 16 GB de memoria en el mejor de los casos, pero no se confirma.
- Opciones de despliegue: llama.cpp y Ollama son compatibles con el formato GGUF; vLLM y TGI no están confirmados para esta arquitectura `qwen4exp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia, tamaño o tarea con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor; el repositorio no especifica términos.
- Sin evaluación de calidad: no hay benchmarks, evaluaciones humanas ni métricas de perplexity del modelo podado; la única validación documentada es estructural (metadatos, tensores y formas).
- Degradación por poda: la masa de enrutamiento retenida media es del 72,0%, con un mínimo del 60,7% en la capa 14, lo que implica que una fracción significativa de tokens se enruta a expertos distintos de los originales y puede degradar la coherencia.
- Riesgo de alucinación: no cuantificado; la poda agresiva de expertos y la etiqueta "UNCENSORED" aumentan el riesgo de respuestas no fundamentadas o inapropiadas.
- Idiomas y contexto: no declarados; no puede asumirse soporte multilingüe ni una ventana de contexto concreta.
- Procedencia: modelo de autor individual con 0 descargas y 0 likes, sin model card completa; el fichero de origen figura como "Unavailable" en la configuración de la ejecución.
- Eliminación de PLE y ausencia de draft MTP: puede afectar a funcionalidades del modelo original que dependían de esos tensores.
- No apto para producción sin validación previa: sin datos de latencia, throughput ni calidad, su uso en entornos productivos requiere evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amazeble/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-Conversion-View-Prun-a126a47e8b
- Modelo de origen referenciado en la configuración: https://huggingface.co/jakeroxs/Qwen4-35B-A3B-Heavy-Deckard-IQ4_NL-BF16-GGUF/blob/main/Qwen4-35B-A3B-HD-Unc-TBrill-2.0-200x-IQ4_NL-MTP.gguf
- Paper de referencia del método AIMER: Liu et al., arXiv:2603.18492 (https://arxiv.org/abs/2603.18492)
