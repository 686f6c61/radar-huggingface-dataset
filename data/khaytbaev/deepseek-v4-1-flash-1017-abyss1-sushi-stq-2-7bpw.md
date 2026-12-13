# khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw es una cuantizacion de muy baja precision (2,7 bits por peso) de una variante "uncensored" del modelo DeepSeek-V4.1-Flash-1017, publicada por el usuario khaytbaev en Hugging Face. El modelo parte de MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored (una version sin alineacion de seguridad, probablemente mediante tecnicas de abliteration) y aplica una cadena de cuantizaciones sucesivas: primero una cuantizacion STQ (Sushi) a 2,7 bpw y despues un refinamiento etiquetado como "Abyss1". El resultado es un checkpoint de aproximadamente 295.300 millones de parametros con pesos en formato safetensors y fp8, empaquetado en un repositorio de 400,1 GB.

La relevancia de esta ficha es principalmente practica: se trata de un experimento de compresion extrema orientado a Apple Silicon, que busca hacer viable la inferencia de un modelo de casi 300.000 millones de parametros en hardware de consumo mediante cuantizacion agresiva. No obstante, la informacion publica es extremadamente escasa: no hay model card descriptiva, no se declaran idiomas, no hay pipeline asignado y el repositorio esta restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo. Cualquier dato no confirmado se marca como "no disponible" a lo largo de esta ficha.

El acceso restringido, la ausencia de benchmarks y el origen "uncensored" del modelo base implican que esta ficha debe leerse como una evaluacion de viabilidad tecnica y no como una recomendacion de despliegue en produccion sin auditoria previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag `deepseek_v41` sugiere la familia DeepSeek V4.1; no se detalla si es transformer denso o MoE) |
| Parametros totales | 295.303.488.722 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,7 bpw (STQ / Sushi), pesos en fp8; cadena de cuantizacion "Abyss1" |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp8) |
| Tamano del repositorio | 400,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Modelo base | beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw y MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original DeepSeek-V4.1-Flash-1017: la model card no esta publicada y los tags solo indican la familia (`deepseek_v41`). Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo unico deducible es que el modelo base MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored ha sido sometido a un proceso de "abliteration" (eliminacion de las capas de rechazo propias de la alineacion de seguridad), segun los tags `uncensored` y `abliterated`.

La innovacion tecnica de este checkpoint concreto es la cadena de cuantizacion: STQ (Sushi) a 2,7 bits por peso seguida de un refinamiento "Abyss1", con el objetivo declarado en los tags de ejecucion en Apple Silicon. No se documenta la metodologia exacta de STQ ni de Abyss1, ni se aportan metricas de degradacion de perplejidad o de calidad frente al modelo original. Tampoco se especifica si la cuantizacion preserva capas criticas (por ejemplo, embeddings o atencion) en mayor precision, practica habitual en esquemas por debajo de 4 bits.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017, sin verificar ni documentar en esta publicacion.
- Codigo y matematicas: presumiblemente presentes por la familia de origen, pero sin benchmarks que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo "uncensored": el modelo base ha sido abliterated, por lo que se eliminan los rechazos de seguridad; esto es una caracteristica, no una capacidad adicional verificada.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Inferencia en Apple Silicon: objetivo declarado de la cuantizacion, sin datos de rendimiento publicados.

## Casos de uso

- Experimentacion en Apple Silicon: el checkpoint esta disenado para probar la viabilidad de ejecutar un modelo de ~295.000 millones de parametros en hardware de Apple mediante cuantizacion a 2,7 bpw; se usaria con runtimes compatibles con safetensors/fp8 en macOS.
- Investigacion sobre cuantizacion extrema: permite estudiar la degradacion de calidad de un modelo grande al comprimirlo por debajo de 3 bits, comparando sus salidas con el modelo base sin cuantizar.
- Estudio de abliteration: al derivar de una variante "uncensored", sirve para analizar el comportamiento de modelos sin capas de rechazo en entornos controlados de investigacion.
- Generacion de texto creativo sin filtros: en contextos donde se requiera contenido no restringido por politicas de alineacion, siempre con revision humana posterior.
- Pruebas de robustez y red teaming: util para evaluar riesgos de modelos sin alineacion antes de decidir su uso en cualquier producto.
- Evaluacion comparativa de pipelines de cuantizacion: STQ frente a otras tecnicas (GGUF, GPTQ, AWQ) en terminos de tamano, velocidad y calidad subjetiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 295.300 millones de parametros a 2,7 bpw, el peso teorico ronda los 100 GB; el repositorio ocupa 400,1 GB, por lo que el espacio en disco necesario es de al menos 400 GB.
- GPU recomendadas: no disponible; no se documentan requisitos oficiales.
- Consumer GPU: improbable en GPUs de consumo convencionales (RTX 4090 con 24 GB); el objetivo declarado es Apple Silicon con memoria unificada, aunque no se especifica el minimo (un Mac Studio con 128 GB o 192 GB seria el escenario plausible, sin confirmacion).
- Opciones de despliegue: no disponible; no se indican runtimes compatibles (vLLM, llama.cpp, Ollama, TGI). El tag `apple-silicon` sugiere runtimes para macOS, sin detalle.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Acceso |
|---|---|---|---|---|---|
| Este checkpoint (Abyss1-Sushi-STQ-2.7bpw) | ~295.300 M | no disponible | 2,7 bpw STQ + fp8 | MIT | restringido (gated) |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | sin cuantizar | no disponible | no disponible |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw | no disponible | no disponible | 2,7 bpw STQ | no disponible | no disponible |
| DeepSeek-V4.1-Flash-1017 (original) | no disponible | no disponible | fp8/bf16 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo abliterated, los sesgos del modelo original pueden quedar sin mitigar.
- Riesgo de alucinacion: no evaluado; la cuantizacion a 2,7 bpw puede incrementar la degradacion de calidad respecto al modelo original, aunque no hay mediciones publicadas.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas ni ventana de contexto.
- Licencia: MIT, lo que permite uso comercial segun los terminos de dicha licencia, pero el acceso esta restringido y requiere aceptar condiciones en Hugging Face; conviene revisar si esas condiciones anaden restricciones adicionales.
- Modelo "uncensored": la ausencia de capas de rechazo implica riesgo de generar contenido danino, ilegal o sesgado; no es apto para produccion sin filtros externos y supervision humana.
- Ausencia de model card: no hay garantias tecnicas documentadas sobre el proceso de cuantizacion ni sobre la integridad de los pesos.
- Tamano del repositorio (400,1 GB) y requisitos de memoria unificada elevados limitan su despliegue a infraestructura especializada.
- Sin benchmarks ni evaluaciones independientes: no se puede afirmar su calidad relativa frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-2.7bpw
- Modelo base (uncensored): https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
- Modelo base (cuantizado): https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
