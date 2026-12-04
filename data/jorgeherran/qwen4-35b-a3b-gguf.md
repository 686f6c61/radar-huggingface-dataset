# jorgeherran/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una conversión a formato GGUF del modelo Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token. El repositorio está publicado por el usuario jorgeherran en Hugging Face bajo licencia Apache 2.0 y contiene únicamente los pesos cuantizados en GGUF, sin model card descriptiva, sin pipeline declarado y sin idiomas especificados. La información disponible en el repositorio es mínima: no se documentan arquitectura detallada, datos de entrenamiento, benchmarks ni instrucciones de uso.

La relevancia de este tipo de conversiones radica en que permiten ejecutar modelos MoE de gran tamaño en hardware de consumo mediante cuantización, ya que los parámetros activos por token (unos 3B) determinan en gran medida el coste computacional de la inferencia. Sin embargo, al tratarse de un repositorio sin documentación, sin descargas y sin validación de la comunidad, debe tratarse con cautela: no hay garantía de que la conversión sea fiel al modelo original ni de que los ficheros estén íntegros.

No se dispone de información verificable sobre el modelo base Qwen4-35B-A3B en la información proporcionada, por lo que los datos técnicos que siguen se limitan a lo que puede inferirse del identificador del repositorio y de la licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B); no documentada en el repositorio |
| Parametros totales | 35B (inferido del nombre del repositorio) |
| Parametros activos | ~3B (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El identificador del repositorio sugiere una arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos por token, patrón habitual en modelos MoE que enrutan cada token a un subconjunto de expertos. No obstante, el repositorio no incluye model card técnica, no especifica el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composición del dataset de entrenamiento. Tampoco hay información sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

Respecto al proceso de conversión a GGUF, no se documentan la herramienta utilizada (por ejemplo, llama.cpp), la versión del conversor, los niveles de cuantización incluidos ni los hashes de verificación de los ficheros. Esta ausencia de trazabilidad impide validar la fidelidad de la conversión respecto al modelo original.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de esta familia, aunque no verificada en el repositorio.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentado; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no documentado.

## Casos de uso

- Inferencia local en hardware de consumo: al ser un MoE con ~3B parámetros activos, la cuantización GGUF permitiría en principio ejecutar el modelo en GPUs con VRAM limitada o en CPU, siempre que el conjunto de pesos quepa en memoria.
- Experimentación con modelos MoE: útil para investigadores que quieran estudiar el comportamiento de un MoE de 35B en entornos con recursos restringidos, comparando la calidad frente a modelos densos de tamaño similar.
- Despliegue en estaciones de trabajo sin GPU dedicada: mediante llama.cpp u Ollama en modo CPU, aunque el rendimiento sería bajo y no está medido.
- Prototipado de asistentes conversacionales: para pruebas internas de generación de texto, asumiendo que la calidad y el contexto no están verificados.
- Evaluación comparativa de cuantizaciones: si el repositorio incluyera varios niveles GGUF (no confirmado), serviría para medir la degradación de calidad por cuantización.
- Pruebas de integración con runtimes GGUF: validar pipelines de carga y ejecución con llama.cpp, Ollama o servidores compatibles con GGUF.

En todos los casos, la ausencia de documentación y de validación comunitaria hace recomendable tratar el modelo como experimental y no apto para producción sin una evaluación previa propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. Como referencia orientativa, un MoE de 35B parámetros en GGUF requiere almacenar todos los pesos; en cuantización Q4 el conjunto rondaría los 18-20 GB, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponible. Por el tamaño del conjunto de pesos, serían necesarias GPUs con 24 GB o más de VRAM para cuantizaciones bajas (RTX 3090/4090, A100, H100), o bien descarga parcial a CPU.
- ¿Cabe en GPU de consumo?: posiblemente en RTX 3090/4090 con cuantizaciones agresivas, sujeto a verificación; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa general.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información verificable sobre el modelo base Qwen4-35B-A3B ni sobre alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin model card técnica: no hay información sobre arquitectura, entrenamiento, contexto ni idiomas.
- Sin descargas ni likes: no hay validación por parte de la comunidad ni evidencia de que los ficheros funcionen correctamente.
- Conversión no verificada: no se documentan herramienta, versión ni hashes; riesgo de pesos corruptos o mal convertidos.
- Riesgo de alucinación: inherente a los modelos de lenguaje y no evaluado en este caso.
- Sesgos: desconocidos, al no documentarse el dataset de entrenamiento.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero la licencia del modelo base no puede confirmarse desde este repositorio.
- No apto para producción sin evaluación propia previa: sin benchmarks, sin contexto declarado y sin garantías de integridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jorgeherran/Qwen4-35B-A3B-GGUF
