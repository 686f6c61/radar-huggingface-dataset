# coffeecatai/gemma-4-12b-it-gguf

## Resumen

Gemma 4 12B IT GGUF es una conversión al formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario coffeecatai en Hugging Face. Se trata, por tanto, de un artefacto de distribución más que de un modelo entrenado desde cero: el autor no aporta pesos nuevos ni un ajuste fino propio, sino que empaqueta los pesos oficiales de Google en cuantizaciones GGUF listas para su uso con llama.cpp y sus derivados (Ollama, LM Studio, etc.).

El modelo subyacente, Gemma 4 12B IT, es la variante instruct de 12 000 millones de parámetros de la familia Gemma 4 de Google DeepMind. La model card del repositorio es extremadamente escueta: solo documenta dos ficheros, una cuantización Q8_0 y otra Q4_0 generada mediante cuantización consciente del entrenamiento (QAT), y advierte de que los ficheros de más de 1 MB están comprimidos con zstd y deben descomprimirse antes de usarse.

La relevancia de este repositorio es práctica: permite ejecutar un modelo de 12B en hardware de consumo con pérdida de calidad controlada gracias a la variante QAT. No obstante, la información publicada por el autor es mínima y no incluye detalles de arquitectura, contexto, idiomas ni benchmarks, por lo que buena parte de las especificaciones de esta ficha deben remitirse al modelo base o marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base google/gemma-4-12B-it) |
| Parametros totales | 12 000 millones (según el nombre del modelo base, "12B") |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros comprimidos con zstd, extension .zst) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo, más allá de la referencia al modelo base google/gemma-4-12B-it. No se especifica si se trata de un transformer denso, de una mezcla de expertos o de una arquitectura híbrida, ni se detallan los datos de entrenamiento, el número de tokens, la composición del dataset o las fases de alineación (RLHF, DPO). Toda esta información correspondería a la model card oficial de Google, no a este repositorio.

La única innovación técnica documentada por el autor es la inclusión de una cuantización Q4_0 generada mediante QAT (quantization-aware training), que en teoría preserva mejor la calidad que una cuantización post-entrenamiento convencional a 4 bits. El fichero Q8_0 se ofrece como alternativa de mayor fidelidad. El autor también indica que los ficheros superiores a 1 MB están comprimidos con zstd, un detalle relevante para el despliegue porque obliga a descomprimir antes de cargar el modelo en llama.cpp.

## Capacidades

- Generación de texto e instrucciones: al ser la variante IT del modelo base, está alineada para seguir instrucciones, aunque el repositorio no detalla las capacidades concretas.
- Razonamiento y código: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue local en estación de trabajo: cargar el fichero Q8_0 con llama.cpp para obtener la máxima fidelidad respecto al modelo original en una máquina con suficiente memoria, útil para prototipado sin depender de APIs externas.
- Inferencia en GPU de consumo: usar la cuantización Q4_0 (QAT) para ejecutar el modelo de 12B en tarjetas con 8-12 GB de VRAM, reduciendo el peso en memoria a aproximadamente 6-7 GB.
- Asistentes de texto offline: integrar el modelo en herramientas como Ollama o LM Studio para tareas de redacción, resumen y respuesta a preguntas en local, sin conexión a internet.
- Evaluación comparativa de cuantizaciones: emplear los dos ficheros (Q8_0 y Q4_0 QAT) para medir la degradación de calidad entre ambas variantes en un mismo conjunto de prompts.
- Pipelines de CI/CD para pruebas de modelos: desplegar el GGUF en un runner para validar prompts y respuestas de forma reproducible antes de pasar a producción.
- Distribución de artefactos comprimidos: aprovechar el empaquetado zstd para almacenar y transferir los pesos con menor tamaño en entornos con ancho de banda limitado, descomprimiendo en el momento del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ronda los 12-13 GB (12B parámetros a 8 bits más overhead), mientras que el Q4_0 QAT se sitúa en torno a 6-7 GB. El tamaño total del repositorio es de 7,0 GB, lo que sugiere que la mayor parte corresponde a la variante Q4_0 comprimida.
- GPU recomendadas: para Q8_0, GPU con 16 GB o más (RTX 4080/4090, A100 40 GB, H100); para Q4_0, GPU con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Cabe en GPU de consumo: sí, especialmente la variante Q4_0 QAT; la Q8_0 requiere gamas altas o ejecución parcial en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| coffeecatai/gemma-4-12b-it-gguf | 12B | no disponible | Apache 2.0 | GGUF (Q8_0, Q4_0 QAT) | Hugging Face |
| google/gemma-4-12B-it | 12B | no disponible | Apache 2.0 (según este repo) | safetensors (presumiblemente) | Hugging Face |
| Otras conversiones GGUF de Gemma 4 12B IT | 12B | no disponible | Apache 2.0 | GGUF | no disponible en la información proporcionada |

La comparativa se limita al modelo base y a conversiones equivalentes, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no documenta arquitectura, contexto, idiomas ni benchmarks; cualquier evaluación de calidad debe hacerse contra el modelo base oficial.
- Los ficheros están comprimidos con zstd y deben descomprimirse antes de cargarlos; un intento de carga directa fallará.
- La cuantización Q4_0 introduce pérdida de precisión respecto a los pesos originales, aunque el uso de QAT mitiga parte del impacto.
- Riesgo de alucinación y sesgos: no documentados en este repositorio; deben asumirse los del modelo base.
- Licencia Apache 2.0 declarada por el autor, pero conviene verificar los términos del modelo base de Google antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación comunitaria de los ficheros publicados.
- No se especifican restricciones de uso, pero al ser una conversión no oficial, la responsabilidad sobre la integridad de los pesos recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coffeecatai/gemma-4-12b-it-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
