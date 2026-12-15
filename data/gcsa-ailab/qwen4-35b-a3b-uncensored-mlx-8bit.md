# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo GCSA-AiLab/Qwen4-35B-A3B-Uncensored, una variante MoE (Mixture of Experts) de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según indica el nombre del modelo. El autor, GCSA-AiLab, publica esta versión orientada a ejecución en hardware Apple Silicon mediante el framework MLX, con pesos en safetensors y un repositorio de unos 60,2 GB (56,097 GiB de pesos en 166 archivos).

El modelo está etiquetado como "uncensored", lo que implica que se ha modificado el comportamiento de rechazo del modelo base para reducir las negativas ante determinadas solicitudes. Esta característica es relevante para desarrolladores que necesitan un modelo sin filtros de seguridad estrictos en entornos controlados, pero introduce riesgos importantes que deben evaluarse antes de usarlo en producción. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

La relevancia actual de esta ficha radica en que combina dos tendencias: la popularización de arquitecturas MoE eficientes en inferencia (pocos parámetros activos por token) y la distribución de pesos cuantizados para equipos de consumo con Apple Silicon, lo que permite ejecutar modelos de decenas de miles de millones de parámetros en portátiles y estaciones de trabajo Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, familia Qwen4 (qwen4_moe) |
| Parametros totales | Aproximadamente 35.000 millones (según nombre del modelo; no verificado) |
| Parametros activos | Aproximadamente 3.000 millones (según sufijo A3B del nombre; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el modelo base dispone de versión MLX sin cuantizar |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX), 166 archivos de pesos, 56,097 GiB |

## Arquitectura y entrenamiento

La arquitectura es de tipo Mixture of Experts (MoE) dentro de la familia Qwen4, identificada en los tags como `qwen4_moe`. El nombre del modelo indica 35B de parámetros totales con 3B activos por token, lo que sugiere un diseño de expertos dispersos típico de las arquitecturas MoE modernas: cada token activa solo una fracción de los parámetros, reduciendo el coste computacional de inferencia frente a un modelo denso del mismo tamaño total. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento ni la arquitectura de atención concreta.

No hay datos disponibles sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación. La etiqueta "uncensored" indica que se ha realizado algún tipo de modificación sobre el comportamiento de rechazo del modelo base, pero el autor no documenta la metodología empleada (fine-tuning, abliteration u otras). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a instrucciones generales, según la categoría del modelo base Qwen4.
- Capacidad de código y matemáticas: no confirmada explícitamente en la información disponible, pero esperable en la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento "uncensored": reducción de rechazos ante solicitudes que el modelo base rechazaría.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un MoE de 35B sin filtros de rechazo, comparando sus respuestas con el modelo base para analizar sesgos y riesgos. Es adecuado por su naturaleza "uncensored" y su licencia permisiva.
- Generación de texto creativo sin restricciones de contenido: escritura de ficción, guiones o contenido editorial donde los filtros del modelo base resultan demasiado restrictivos. La ventana de contexto no está documentada, por lo que la longitud de las conversaciones debe validarse empíricamente.
- Procesamiento de documentos en inglés y chino: resumen, extracción de información y traducción entre ambos idiomas, aprovechando el soporte bilingüe declarado.
- Ejecución local en Apple Silicon: desarrollo y prototipado en Mac con MLX, sin depender de servicios en la nube, gracias a la cuantización de 8 bits que reduce el tamaño de los pesos a unos 56 GiB.
- Evaluación comparativa de cuantizaciones: uso como referencia para medir la pérdida de calidad del 8-bit MLX frente al modelo base sin cuantizar en tareas de generación y razonamiento.
- Experimentación con arquitecturas MoE: estudio del comportamiento de un modelo con 3B de parámetros activos en tareas de inferencia de bajo coste computacional por token, midiendo latencia y throughput en hardware local.
- Base para fine-tuning posterior: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 8 bits ocupan aproximadamente 56,097 GiB en disco; la memoria en tiempo de ejecución debe sumar los pesos más el estado de la caché KV y buffers intermedios. No se proporciona una cifra oficial de memoria de inferencia.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (chips M-series con memoria unificada). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta versión.
- Cabe en consumer GPU: en Apple Silicon, requiere un equipo con memoria unificada suficiente para alojar los pesos (del orden de 64 GB o más, según el tamaño del repo); no es viable en GPUs de consumo con 24 GB o menos en este formato.
- Opciones de despliegue: runtime MLX compatible con Qwen4 (el autor menciona oMLX como backend de referencia) y un helper de texto incluido que espera `--model .` desde el directorio del modelo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit | ~35B totales, ~3B activos (no verificado) | No disponible | Apache 2.0 | MLX 8-bit, safetensors |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX | ~35B totales, ~3B activos (no verificado) | No disponible | Apache 2.0 | MLX sin cuantizar |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | ~35B totales, ~3B activos (no verificado) | No disponible | Apache 2.0 | No disponible en la información |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con modelos de otras familias (por ejemplo, otros MoE de tamaño similar). La única comparación posible es con las otras variantes del mismo modelo publicadas por el autor.

## Limitaciones y advertencias

- El comportamiento "uncensored" reduce los rechazos del modelo, lo que puede debilitar las salvaguardas y producir contenido inapropiado o peligroso. El propio autor advierte de revisar la calidad y la seguridad de las salidas para cada tarea.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como en cualquier modelo generativo, las salidas deben verificarse.
- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Compatibilidad restringida: el formato MLX y el requisito de un runtime Qwen4-compatible limitan el despliegue a entornos Apple Silicon; no hay evidencia de soporte en GPUs NVIDIA ni en backends estándar como vLLM o llama.cpp.
- Requiere revisar el código Python local antes de habilitar `trust_remote_code`, según indica el autor.
- El tamaño de 56,097 GiB en pesos implica requisitos de memoria elevados que excluyen equipos de consumo con menos de 64 GB de memoria unificada.
- Aunque la licencia es Apache 2.0, deben respetarse los términos del modelo base y las leyes aplicables; se deben conservar los avisos de licencia, copyright y atribución al redistribuir.
- Los parámetros (35B totales, 3B activos) provienen del nombre del modelo y no están verificados oficialmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Versión MLX sin cuantizar: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX
- Guía original (README de la versión MLX): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Archivos fuente de la versión MLX: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf
- Licencia Apache 2.0: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
