# darkc0de/XORTRON-CYBERGEDDON-2027-GGUF

## Resumen

XORTRON-CYBERGEDDON-2027-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario darkc0de como parte del proyecto de investigacion "XORTRON Criminal Computing", un experimento orientado al estudio de seguridad y alineamiento de IA. El modelo deriva de una variante "uncensored" (benthecarman/Qwen4-35B-A3B-uncensored) del modelo base Qwen4-35B-A3B, por lo que hereda la arquitectura Mixture-of-Experts del original: 35B parametros totales con aproximadamente 3B activos por token.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de cuantizacion GGUF pensado para inferencia local y despliegue con llama.cpp u Ollama. Por otro, constituye un caso de estudio de publicacion de modelos deliberadamente "descensurados" y etiquetados como toxicos, con una licencia declarada Apache 2.0 que contrasta con un acuerdo de acceso restringido en la model card. Esa tension entre la licencia del repositorio y las condiciones de uso declaradas por el autor es un punto critico para cualquier evaluacion legal o de produccion.

El modelo esta etiquetado exclusivamente en ingles, con 56.376.690.560 parametros segun los metadatos del Hub (cifra que no coincide con los 35B del nombre y el modelo base, lo que sugiere un posible error de metadatos o una fusion con pesos adicionales). El repositorio ocupa 35,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre y el modelo base indican 35B |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 declarada en el repositorio; sujeta a un acuerdo de acceso restringido en la model card |
| Formato de pesos | GGUF |
| Tamano del repositorio | 35,9 GB |
| Libreria | transformers |
| Modelo base | benthecarman/Qwen4-35B-A3B-uncensored, Qwen/Qwen4-35B-A3B |
| Fecha de creacion | 2026-12-13 |
| Fecha de actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts en el que se activan aproximadamente 3B parametros por token de un total de 35B. Esta configuracion busca reducir el coste computacional de inferencia manteniendo la capacidad representacional de un modelo denso de mayor tamano. El proceso de cuantizacion a GGUF se realizo presumiblemente con herramientas del ecosistema llama.cpp, y la presencia de la etiqueta "imatrix" sugiere el uso de matrices de importancia para calibracion de la cuantizacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste fino adicional en la variante "uncensored". La model card no documenta el proceso de entrenamiento; se limita a describir el marco etico y legal del proyecto XORTRON. La etiqueta "heretic" hace referencia a una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones, habitual en modelos "uncensored", pero no se aportan detalles tecnicos sobre su aplicacion en este caso.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y generacion de codigo, presumiblemente conservados del modelo base, aunque no verificados en esta variante.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo "uncensored": el ajuste busca eliminar los mecanismos de rechazo del modelo original, lo que implica que puede generar contenido toxico, ilegal o peligroso bajo peticion.
- Capacidad de "thinking mode": no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo puede emplearse en entornos controlados para generar ataques adversariales, prompts maliciosos y contenido toxico con el fin de medir la robustez de filtros y clasificadores de seguridad.
- Investigacion en alineamiento: estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo y que tipos de contenido emergen cuando se eliminan las salvaguardas.
- Analisis forense de contenido generado por IA: generar muestras de texto toxico o fraudulento para entrenar detectores y sistemas de moderacion.
- Investigacion academica sobre criminalidad habilitada por IA: simular escenarios de abuso para documentar riesgos, siempre bajo supervision etica y con las salvaguardas adecuadas.
- Evaluacion comparativa de cuantizaciones GGUF: medir la degradacion de calidad entre el modelo original y sus variantes cuantizadas en tareas de generacion libre.
- Pruebas de pipelines de inferencia local: validar el despliegue de un MoE de 35B en llama.cpp u Ollama con cuantizaciones de distinto nivel, midiendo throughput y consumo de memoria.
- Formacion y concienciacion: demostrar a equipos de seguridad y compliance los riesgos de los modelos sin salvaguardas en entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo MoE de 35B en GGUF, una cuantizacion Q4 requiere aproximadamente 20-22 GB, Q5 en torno a 24-26 GB y Q8 cerca de 37 GB. Estas cifras son estimaciones basadas en el tamano del modelo y no en mediciones del repositorio.
- GPU recomendadas: A100 40GB o 80GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas. Para Q4, una RTX 4090 de 24 GB podria alojar el modelo con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 y contexto moderado; en GPUs de 16 GB requeriria cuantizaciones Q3 o Q2 con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y presumiblemente vLLM con soporte GGUF o TGI, dado el tag text-generation-inference.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, el throughput por token deberia ser notablemente superior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XORTRON-CYBERGEDDON-2027-GGUF | 35B (metadatos: 56,4B) | ~3B | No disponible | Apache 2.0 con restricciones declaradas | Hugging Face |
| Qwen4-35B-A3B | 35B | ~3B | No disponible | Apache 2.0 | Hugging Face |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B | ~3B | No disponible | No disponible | Hugging Face |
| Otros MoE de ~30-40B con ~3B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados; se recomienda consultar las fichas de Qwen4-35B-A3B y de la variante uncensored original para obtener especificaciones contrastadas.

## Limitaciones y advertencias

- Contenido toxico y peligroso: el modelo esta disenado explicitamente para generar contenido que el modelo base rechazaria, incluyendo material potencialmente ilegal o danino.
- Licencia contradictoria: el repositorio declara Apache 2.0, pero la model card impone un acuerdo de acceso restringido con certificacion de elegibilidad y propositos autorizados. Esta discrepancia genera incertidumbre legal para uso comercial o redistribucion.
- Acceso restringido: aunque el repositorio sea publico, el autor exige certificar una condicion profesional (legal, investigacion, gobierno, seguridad) antes de usar el modelo.
- Solo ingles: no hay soporte multilingue declarado.
- Riesgo elevado de alucinacion: no se documentan evaluaciones de fidelidad factual.
- Metadatos inconsistentes: la cifra de parametros del Hub (56,4B) no coincide con el nombre del modelo ni con el modelo base (35B), lo que puede afectar a estimaciones de memoria y despliegue.
- Sin benchmarks: no hay datos publicados de rendimiento que permitan validar la calidad tras la cuantizacion y el ajuste uncensored.
- Contexto desconocido: se desconoce la ventana de contexto efectiva, lo que limita la planificacion de aplicaciones con documentos largos.
- Uso en produccion desaconsejado: la ausencia de salvaguardas y la naturaleza experimental del proyecto lo hacen inadecuado para aplicaciones comerciales sin revision legal y de seguridad previa.

## Enlaces

- Hugging Face: https://huggingface.co/darkc0de/XORTRON-CYBERGEDDON-2027-GGUF
- Modelo base uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto XORTRON: https://xortron.ai
- Trend Micro Research, Malicious Uses and Abuses of Artificial Intelligence: https://documents.trendmicro.com/assets/white_papers/wp-malicious-uses-and-abuses-of-artificial-intelligence.pdf
- TRM Labs, The Rise of AI-Enabled Crime: https://www.trmlabs.com/resources/blog/the-rise-of-ai-enabled-crime-exploring-the-evolution-risks-and-responses-to-ai-powered-criminal-enterprises
- American Military University, AI-Enabled Crime: https://www.amu.apus.edu/area-of-study/criminal-justice/resources/ai-enabled-crime/
- United States Congress, 119th Congress Hearing Record: https://www.congress.gov/119/chrg/CHRG-119hhrg61182/CHRG-119hhrg61182.pdf
- KELA AI Cybercrime Report Q4 2026: https://www.kelacyber.com/resources/research/ai-cybercrime-report-q4-2026/
- CrowdStrike 2026 Global Threat Report: https://go.crowdstrike.com/2026-global-threat-report.html
