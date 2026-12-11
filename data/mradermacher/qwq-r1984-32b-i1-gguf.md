# mradermacher/QwQ-R1984-32B-i1-GGUF

## Resumen

QwQ-R1984-32B-i1-GGUF es una cuantización en formato GGUF del modelo haveanidia/QwQ-R1984-32B, un fine-tuning sobre Qwen2.5-32B con la técnica de abliteration que elimina las capas de rechazo del modelo original, dando como resultado un modelo "uncensored" orientado a generación conversacional sin restricciones de contenido. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF (imatrix y estáticas) para la comunidad de llama.cpp.

El modelo base cuenta con 32.763.876.352 parámetros (aproximadamente 32,8 mil millones) en una arquitectura transformer densa derivada de la familia Qwen2.5. Esta versión i1-GGUF ofrece un abanico muy amplio de cuantizaciones, desde IQ1_S de 7,4 GB hasta Q6_K de 27 GB, lo que permite ejecutarlo en un espectro amplio de hardware, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con 24 GB o más.

La relevancia de esta ficha reside en que se trata de un modelo derivado (un cuantizado de un fine-tuning abliterated), no de un modelo original de laboratorio, y su licencia Apache 2.0 permite uso comercial. Es útil para quienes necesitan un modelo de 32B sin filtros de rechazo y quieren desplegarlo localmente con llama.cpp u Ollama. No obstante, la información pública sobre el entrenamiento y los benchmarks del modelo base es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B) |
| Parametros totales | 32.763.876.352 (~32,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base haveanidia/QwQ-R1984-32B es un fine-tuning del modelo Qwen2.5-32B, una arquitectura transformer densa con atención por ventanas y RoPE, ampliamente utilizada en la familia Qwen2.5. El rasgo distintivo del fine-tuning es la aplicación de abliteration, una técnica que identifica y sustrae la dirección de activación asociada al rechazo de peticiones, de modo que el modelo deja de negarse a responder ante ciertos tipos de contenido. No se dispone de información pública sobre el dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron etapas de RLHF o DPO en el fine-tuning.

La versión que nos ocupa es una cuantización GGUF realizada por mradermacher utilizando cuantización con importancia (imatrix), que asigna distintos niveles de precisión a los tensores según su relevancia para la perplejidad del modelo. El autor indica que estas cuantizaciones i1 suelen ofrecer mejor calidad que las estáticas de tamaño equivalente, y que las variantes IQ son preferibles a las no-IQ de tamaño similar. El repo ocupa 351,5 GB en total porque incluye todas las variantes de cuantización publicadas.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y resolución de problemas de tipo matemático y lógico (heredado de la base Qwen2.5-32B).
- Generación de código y explicaciones técnicas.
- Comportamiento "uncensored": no aplica las capas de rechazo del modelo original, por lo que responde a peticiones que un modelo alineado estándar rechazaría.
- Soporte de conversación con plantilla de chat (formato conversacional).
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en esta ficha.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo tras eliminar las capas de rechazo, comparando respuestas con el Qwen2.5-32B original en tareas de red teaming controlado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera tratar temas sensibles sin que el modelo se niegue, ejecutado localmente con llama.cpp.
- Asistente técnico local en inglés: despliegue en una estación de trabajo con una cuantización Q4_K_M (20 GB) para consultas de programación y explicaciones técnicas sin dependencia de la nube.
- Experimentación con cuantizaciones: el amplio abanico de variantes (desde 7,4 GB hasta 27 GB) permite medir el impacto de la cuantización en la perplejidad y la calidad de las respuestas sobre un mismo modelo base.
- Prototipado de chatbots sin filtros para entornos de prueba cerrados: útil para evaluar cómo se comporta un modelo de 32B en dominios donde los rechazos del modelo alineado interfieren con la evaluación.
- Fine-tuning posterior sobre dominio específico: al ser Apache 2.0 y estar disponible en safetensors en el modelo base, se puede partir de él para ajustes adicionales en inglés.
- Análisis de sesgos y toxicidad: al carecer de capas de rechazo, sirve como caso extremo para estudiar qué contenidos genera un modelo sin alineación y calibrar filtros externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ~7,4 GB; IQ2_M ~11,4 GB; IQ3_M ~14,9 GB; Q4_K_M ~20 GB; Q5_K_M ~23,4 GB; Q6_K ~27 GB (más overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) para Q4_K_M; A100 40 GB o H100 para cuantizaciones altas con contexto largo; GPUs de 12-16 GB solo con cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 12 GB solo con IQ2 o IQ3 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). No es compatible con vLLM en formato GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QwQ-R1984-32B-i1-GGUF (este) | ~32,8B | no disponible | Apache 2.0 | GGUF | Cuantización imatrix de un fine-tuning abliterated |
| Qwen2.5-32B (base original) | ~32,8B | 128K (según Qwen2.5) | Apache 2.0 | safetensors | Modelo alineado, con rechazos; referencia de calidad |
| mradermacher/QwQ-R1984-32B-GGUF | ~32,8B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas (no imatrix) del mismo base |
| Otros abliterated de 32B (p. ej. variantes de Qwen2.5 abliterated) | ~32,8B | variable | variable | GGUF/safetensors | Alternativas sin filtros; calidad dependiente del fine-tuning |

## Limitaciones y advertencias

- Modelo "uncensored": no aplica rechazos, por lo que puede generar contenido dañino, ilegal o sensible; requiere filtros externos en producción.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que respalden sus respuestas.
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no documentada en esta ficha; conviene verificar la del modelo base antes de usarlo con contextos largos.
- Es un derivado de un derivado (fine-tuning + cuantización): la calidad final depende tanto del fine-tuning de haveanidia como de la cuantización; las variantes IQ1/IQ2 pueden degradar notablemente la coherencia.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Sin soporte documentado de tool calling, visión o audio; no apto para pipelines agénticos sin verificación previa.
- El repo ocupa 351,5 GB por incluir todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/QwQ-R1984-32B-i1-GGUF
- Modelo base: https://huggingface.co/haveanidia/QwQ-R1984-32B
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/QwQ-R1984-32B-GGUF
- Página de overview del autor: https://hf.tst.eu/model#QwQ-R1984-32B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
