# khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw es una cuantización extrema de un modelo de la familia DeepSeek V4.1, publicada por el usuario khaytbaev en Hugging Face. Se trata de un derivado en formato STQ (Sushi Tensor Quantization, según las etiquetas del repositorio) a 1,75 bits por peso, pensado específicamente para ejecución en Apple Silicon. El modelo parte de una versión "uncensored" y "abliterated" del checkpoint original, lo que implica que se han eliminado o atenuado los mecanismos de rechazo y alineación de seguridad del modelo base.

El checkpoint cuenta con aproximadamente 261.320 millones de parámetros reales según los safetensors, lo que lo sitúa en la categoría de modelos de gran escala, aunque el repositorio ocupa 332,1 GB, coherente con una cuantización muy agresiva sobre pesos de gran tamaño. La licencia declarada es MIT, si bien el acceso está restringido (gated) y requiere aceptar condiciones en la plataforma.

Su relevancia actual es doble: por un lado, demuestra la viabilidad de comprimir modelos de más de 260.000 millones de parámetros a ~1,75 bpw para hardware de consumo basado en Apple Silicon; por otro, su carácter "abliterated" lo convierte en un objeto de estudio para investigadores interesados en el comportamiento de modelos sin alineación, no en una herramienta recomendable para producción convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; presumiblemente transformer/MoE de la familia DeepSeek V4.1) |
| Parametros totales | 261.320.630.994 (~261,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bits por peso (etiqueta fp8 en el repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la información proporcionada. La etiqueta de arquitectura `deepseek_v41` sugiere que el modelo base pertenece a la familia DeepSeek V4.1, y el tamaño de 261.000 millones de parámetros es consistente con un transformer de gran escala, posiblemente con mezcla de expertos (MoE), aunque este extremo no se confirma en los datos disponibles.

El proceso de entrenamiento original no está documentado en la ficha del repositorio. Lo que sí se conoce es la cadena de derivación: el modelo parte de `MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored` (versión sin censura) y de `beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw` (cuantización previa en STQ). La innovación técnica principal de esta publicación es la cuantización STQ a 1,75 bpw orientada a Apple Silicon, que busca reducir drásticamente el espacio en disco y la memoria necesaria para inferencia a costa de una pérdida de precisión considerable.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base DeepSeek V4.1 (no verificadas en esta cuantización).
- Comportamiento "uncensored" y "abliterated": el modelo ha sido modificado para reducir rechazos ante peticiones que el modelo original bloquearía.
- Ejecución prevista en Apple Silicon mediante el formato STQ, lo que habilita inferencia local en hardware de consumo de gama alta.
- Soporte de tool calling y function calling: no disponible (no confirmado para esta variante).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el carácter abliterated permite estudiar cómo se comporta un modelo de gran escala sin mecanismos de rechazo, útil para analizar sesgos y riesgos en entornos controlados.
- Experimentación con cuantización extrema: sirve como banco de pruebas para medir la degradación de calidad a 1,75 bpw frente al modelo original, comparando perplejidad y coherencia.
- Inferencia local en Apple Silicon: el formato STQ y la etiqueta apple-silicon indican que está pensado para ejecutarse en equipos Mac con memoria unificada, permitiendo probar un modelo de 261 B en hardware de escritorio.
- Docencia y divulgación: útil para demostrar en clase las técnicas de cuantización y el compromiso entre tamaño, precisión y requisitos de memoria.
- Evaluación de pipelines de despliegue: permite probar herramientas de inferencia compatibles con safetensors y cuantizaciones de bajo bit en entornos de laboratorio.
- Estudio de derivados comunitarios: analiza cómo se encadenan cuantizaciones y modificaciones (uncensored → STQ → Abyss1) y qué efectos acumulativos tienen sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con 261,3 B de parámetros a 1,75 bpw, el peso teórico ronda los 57 GB, aunque el repositorio ocupa 332,1 GB, por lo que el espacio en disco necesario es muy superior al de la inferencia comprimida.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA convencionales.
- ¿Cabe en GPU de consumo? No de forma convencional; en Apple Silicon requeriría equipos con memoria unificada muy alta (por encima de 64 GB, presumiblemente).
- Opciones de despliegue: no disponible; el formato STQ no es estándar en vLLM, llama.cpp u Ollama, por lo que se requiere tooling específico de Sushi/STQ.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw | ~261,3 B | no disponible | STQ 1,75 bpw | MIT | Gated |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible | no disponible | STQ 1,75 bpw | no disponible | no disponible |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no incorpora los mecanismos de seguridad del modelo original, por lo que puede generar contenido dañino, ofensivo o ilegal; no es apto para aplicaciones de cara al público sin filtros adicionales.
- Cuantización a 1,75 bpw: la compresión extrema degrada la coherencia, el razonamiento y la fidelidad factual; se espera una tasa de alucinación elevada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso automatizado y su distribución.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingüe ni una ventana de contexto concreta.
- Licencia MIT declarada, pero la cadena de modelos base puede imponer restricciones adicionales no reflejadas; conviene verificar las licencias de los checkpoints originales antes de un uso comercial.
- Formato STQ no estándar: la integración con herramientas convencionales (vLLM, TGI, llama.cpp) no está garantizada.
- Sin benchmarks publicados: no hay evidencia objetiva de su calidad frente al modelo sin cuantizar.
- Riesgo de reproducibilidad: al ser un derivado comunitario con 0 descargas y 1 like, carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw
- Modelo base (cuantización previa): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base (uncensored): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
