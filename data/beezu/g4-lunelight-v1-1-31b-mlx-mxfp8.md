# beezu/G4-LuneLight-v1.1-31B-mlx-mxfp8

## Resumen

G4-LuneLight-v1.1-31B-mlx-mxfp8 es una conversión al formato MLX del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de generación de texto de aproximadamente 30.700 millones de parámetros (30.697.345.280 según los pesos en safetensors). La conversión la ha realizado el usuario beezu utilizando mlx-lm 0.32.2, y está pensada para su ejecución en hardware Apple Silicon mediante el framework MLX. El modelo se distribuye con cuantización de 8 bits en formato mxfp8 y licencia Apache 2.0.

El modelo base pertenece a la familia Gemma 4, según la etiqueta "gemma4" del repositorio, lo que lo sitúa en la línea de modelos abiertos de Google orientados a generación de texto y conversación. El repositorio no incluye información detallada sobre la arquitectura interna, los datos de entrenamiento ni los resultados de benchmarks del modelo original; la model card se limita a documentar el proceso de conversión a MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en equipos Apple Silicon con memoria unificada, algo que en formato de precisión completa resultaría inviable en la mayoría de configuraciones de consumo. No obstante, al tratarse de una conversión de un modelo de la comunidad (zerofata) sin documentación técnica publicada, debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según etiqueta "gemma4"); detalles no disponibles |
| Parametros totales | 30.697.345.280 (≈30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, formato mxfp8 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta "gemma4", que sugiere que deriva de la familia Gemma 4 de Google. Se trata de un modelo de 30.700 millones de parámetros, lo que es coherente con una arquitectura transformer densa de escala media-alta. No se especifica si emplea atención lineal, decodificación especulativa u otras innovaciones.

Tampoco se documentan los datos de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card original del repositorio zerofata no está incluida en la información proporcionada, por lo que cualquier afirmación sobre el proceso de entrenamiento sería especulativa. La única información técnica verificable es el proceso de conversión: mlx-lm 0.32.2 transformó los pesos del modelo base al formato MLX con cuantización mxfp8 de 8 bits.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation) y la etiqueta "conversational".
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en hardware Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en equipos Apple Silicon con memoria unificada suficiente, lo que permite desplegar un asistente de 31B sin depender de servicios en la nube ni de GPUs dedicadas.
- Prototipado de aplicaciones de texto en entornos de desarrollo macOS: al estar en formato MLX, se integra con el ecosistema mlx-lm para pruebas rápidas de generación de texto durante el desarrollo.
- Generación de contenido y redacción asistida offline: útil en entornos con requisitos de privacidad donde no se permite enviar datos a APIs externas, aprovechando la ejecución local.
- Investigación sobre cuantización: el formato mxfp8 de 8 bits permite estudiar el impacto de la cuantización en la calidad de un modelo de 31B, comparándolo con el modelo base sin cuantizar.
- Evaluación comparativa de modelos de la familia Gemma: sirve como punto de referencia para medir el rendimiento de variantes cuantizadas frente a otras implementaciones.
- Despliegue de chatbots en dispositivos de borde con Apple Silicon: para aplicaciones que requieren baja latencia local y no pueden asumir costes de infraestructura cloud, siempre que se valide previamente la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 31,7 GB en formato mxfp8 de 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada, más margen para el contexto y el runtime (estimación práctica: 36-40 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M2 Pro/Max con 32 GB o más, M3/M4 Pro/Max con 36 GB o más). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? En GPUs NVIDIA de consumo no es directamente compatible por el formato MLX; en Apple Silicon de gama alta, sí.
- Opciones de despliegue: mlx-lm (librería nativa del formato), con soporte de generación y servidor local según las utilidades de mlx-lm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| G4-LuneLight-v1.1-31B-mlx-mxfp8 | ≈30,7B | no disponible | Apache 2.0 | MLX (mxfp8 8-bit) | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | ≈30,7B | no disponible | Apache 2.0 | safetensors (precisión original) | Hugging Face |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma License | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas; la comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Ausencia de documentación técnica: no se detallan arquitectura, contexto, idiomas ni proceso de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Sesgos conocidos: no documentados; al no publicarse información sobre el dataset, no es posible evaluar sesgos de género, raza o idioma.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas, no puede cuantificarse.
- Limitaciones de contexto e idioma: desconocidas; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base zerofata/G4-LuneLight-v1.1-31B mantenga la misma licencia y que no existan restricciones adicionales derivadas de la familia Gemma.
- Formato específico: al ser MLX, no es portable a GPUs NVIDIA ni a la mayoría de stacks de servidor convencionales (vLLM, TGI), lo que limita su uso en infraestructura cloud estándar.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-mxfp8
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
