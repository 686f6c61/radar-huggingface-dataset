# ExclusiveMoviesOfficial/phi-2

## Resumen

Phi-2 es un modelo de lenguaje de tipo Transformer con 2.700 millones de parámetros (2.779.683.840 pesos según los metadatos del Hub), desarrollado originalmente por Microsoft Research. Se entrenó con las mismas fuentes de datos que Phi-1.5, ampliadas con textos sintéticos de NLP y contenido web filtrado por valor educativo y de seguridad. Su objetivo es ofrecer un modelo pequeño, abierto y sin restricciones de uso para que la comunidad investigadora pueda estudiar retos de seguridad como la toxicidad, los sesgos sociales y la controlabilidad.

La ficha que nos ocupa corresponde a `ExclusiveMoviesOfficial/phi-2`, una réplica de los pesos de `microsoft/phi-2` (revisión `810d367871c1d460086d9f82db8696f2e0a0fcd0`) republicada por EXCLUSIVE MOVIES LTD. Según la propia model card, los 16 archivos compartidos con el repositorio original son idénticos byte a byte (verificado por sha256 el 9 de diciembre de 2026) y la organización no entrenó, ajustó ni evaluó el modelo. La licencia declarada es MIT, heredada de la model card de origen.

Es relevante ahora porque Phi-2 demostró que un modelo de menos de 3.000 millones de parámetros podía acercarse al estado del arte en razonamiento lógico, sentido común y comprensión del lenguaje entre modelos de menos de 13.000 millones, y porque su licencia permisiva y su reducido tamaño lo convierten en una opción práctica para experimentación en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, estilo Phi) |
| Parametros totales | 2.779.683.840 (2,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en safetensors; no se detallan variantes GGUF en este repositorio) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 5,6 GB) |

## Arquitectura y entrenamiento

Phi-2 es un Transformer decoder-only de 2.700 millones de parámetros. Se entrenó con las mismas fuentes de datos que Phi-1.5, a las que se añadió una nueva fuente compuesta por textos sintéticos de NLP y sitios web filtrados por su valor educativo y de seguridad. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

Un punto técnico destacable es que el modelo no se ajustó mediante aprendizaje por refuerzo con retroalimentación humana (RLHF): el propósito declarado es poner a disposición de la investigación un modelo pequeño sin restricciones para estudiar problemas de seguridad. La model card advierte de un problema conocido de desbordamiento de atención en FP16, que puede mitigarse activando o desactivando el autocast en la función `PhiAttention.forward()`. El modelo está integrado en `transformers` a partir de la versión 4.37.0; con versiones anteriores debe cargarse con `trust_remote_code=True`.

## Capacidades

- Generación de texto en inglés con formatos de pregunta-respuesta, chat y código.
- Razonamiento lógico, sentido común y comprensión del lenguaje, evaluados por los autores en benchmarks de menos de 13.000 millones de parámetros.
- Generación de código, con entrenamiento mayoritariamente orientado a Python según la model card.
- Formato de chat de dos turnos (Alice/Bob) para conversaciones multi-turno.
- Formato de instrucciones `Instruct: <prompt>\nOutput:` para respuestas más concisas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de asistentes de preguntas y respuestas: el modelo responde de forma directa a preguntas independientes en formato QA, lo que permite montar un bot de consulta técnica o educativa con muy poca infraestructura.
- Generación y autocompletado de código Python: dado un docstring o un comentario, Phi-2 completa la función; es adecuado para asistentes de IDE ligeros o para generar borradores de scripts que luego revisa un desarrollador.
- Conversaciones de chat de dos turnos: el formato Alice/Bob permite simular diálogos multi-turno para experimentos de evaluación de diálogo o para demos de chatbot.
- Investigación sobre seguridad y sesgos: al no estar ajustado con RLHF, el modelo sirve como banco de pruebas para estudiar toxicidad, sesgos sociales y controlabilidad, que es precisamente el uso declarado por los autores.
- Educación y tutoría: su capacidad de razonamiento lógico y matemático dentro de un tamaño reducido lo hace útil para generar explicaciones paso a paso en entornos de aprendizaje.
- Experimentación académica con recursos limitados: con 2,7 B de parámetros cabe en GPU de consumo, lo que facilita la reproducción de experimentos de fine-tuning o de evaluación sin clústeres grandes.
- Generación de texto auxiliar en pipelines de NLP: resúmenes, reformulaciones o extracción de información en inglés dentro de flujos más amplios donde no se requiere un modelo de gran escala.

## Benchmarks y rendimiento

La model card de origen afirma que Phi-2 alcanzó un rendimiento cercano al estado del arte entre modelos de menos de 13.000 millones de parámetros en benchmarks de sentido común, comprensión del lenguaje y razonamiento lógico, pero no se han publicado en la información disponible las tablas numéricas concretas (MMLU, HumanEval, GSM8K u otros) ni las comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 5,6 GB (coherente con el tamaño del repositorio); en cuantizaciones de menor precisión el requisito baja, aunque no se detallan formatos cuantizados en este repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 con margen para el contexto; A100, H100 o RTX 4090 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti) en FP16, y en tarjetas aún más modestas con cuantización.
- Opciones de despliegue: `transformers` >= 4.37.0 es la vía documentada; el ecosistema habitual (vLLM, llama.cpp, Ollama, TGI) suele dar soporte a Phi-2, aunque este repositorio no lo documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-2 (este repo) | 2,7 B | No disponible | MIT | Hugging Face, safetensors |
| Phi-1.5 | 1,3 B | No disponible | MIT (segun el repositorio original) | Hugging Face |
| Gemma 2B | 2 B | No disponible en esta ficha | Terminos de Gemma | Hugging Face |
| Qwen2.5 3B | 3 B | No disponible en esta ficha | Apache 2.0 (segun el modelo original) | Hugging Face |

Los datos de contexto y rendimiento de los modelos alternativos no se han verificado en la información proporcionada; la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card advierte de que el modelo puede generar código y afirmaciones incorrectas; los resultados deben tratarse como sugerencias o puntos de partida, no como soluciones definitivas.
- Alcance limitado en código: la mayor parte de los datos de entrenamiento de código es Python, por lo que el rendimiento en otros lenguajes es previsiblemente inferior.
- Idioma: solo se declara inglés; no hay soporte multilingüe documentado.
- Sin RLHF: al no haberse ajustado con retroalimentación humana, la controlabilidad y la alineación son limitadas, lo que aumenta el riesgo de respuestas tóxicas o sesgadas.
- Uso en producción: los autores declaran explícitamente que la adopción directa en tareas de producción sin evaluación queda fuera del alcance del proyecto y que el modelo no se ha probado para aplicaciones de nivel producción.
- Problema técnico conocido: desbordamiento de atención en FP16, que requiere gestionar el autocast en `PhiAttention.forward()`.
- Licencia: MIT, permisiva para uso comercial, pero conviene verificar la procedencia de los pesos en esta réplica (idénticos byte a byte al original según la model card).
- Este repositorio es una republicación no oficial: no ha sido entrenado, ajustado ni evaluado por la organización que lo aloja, y las afirmaciones de rendimiento son responsabilidad de los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/phi-2
- Modelo original: https://huggingface.co/microsoft/phi-2
- Licencia original: https://huggingface.co/microsoft/phi-2/resolve/main/LICENSE
- Phi-1.5: https://huggingface.co/microsoft/phi-1.5
- Procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/phi-2/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Código de `PhiAttention.forward()` en transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/phi/modeling_phi.py#L306
