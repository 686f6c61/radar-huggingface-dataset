# Jfish123/Qwen4-35B-A3B-Uncensored-256k-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-256k-GGUF es una distribución en formato GGUF del modelo Qwen4-35B-A3B en su variante "uncensored", es decir, con los mecanismos de rechazo eliminados por el usuario AtomicChat. El repositorio publicado por Jfish123 redistribuye esos pesos sin modificarlos y añade configuraciones de llama.cpp probadas en una RTX 5080 de 16 GB para mantener los pesos del modelo por debajo de los 10 GB de VRAM mediante el volcado de capas de expertos a memoria RAM del sistema (`-ncmoe`). La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35B de parámetros nominales y aproximadamente 3B activos por token, según indica el nombre del modelo, aunque el dato real de safetensors del repositorio asciende a 56.376.690.560 parámetros totales.

El interés de esta ficha radica en dos elementos: por un lado, la ventana de contexto de 256k tokens declarada, que la sitúa en el rango de modelos de contexto largo; por otro, la estrategia de despliegue que permite ejecutar un MoE de este tamaño en una GPU de consumo de 16 GB combinando cuantización agresiva IQ2_XXS con offload parcial de expertos a RAM. El autor reporta velocidades en torno a 107 tokens por segundo en ese hardware.

Conviene señalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, fue creado en diciembre de 2026 y no incluye model card propia más allá de la referencia al repositorio base de AtomicChat. La información técnica disponible es por tanto escasa y procede casi exclusivamente del README citado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según nomenclatura A3B del modelo base |
| Parámetros totales | 56.376.690.560 (dato real de safetensors); 35B nominales según nombre |
| Parámetros activos | Aproximadamente 3B por token (según nomenclatura "A3B"; no confirmado en la información disponible) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantización | IQ2_XXS (único archivo publicado, 23,1 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la designación MoE implícita en el nombre "35B-A3B" y de la mención a capas de expertos en las instrucciones de despliegue (`-ncmoe`, número de capas MoE volcadas a RAM). El repositorio es una redistribución de los GGUF de AtomicChat, que a su vez derivan del modelo Qwen/Qwen4-35B-A3B. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

El elemento técnico diferenciador del repositorio es la configuración de inferencia: el archivo IQ2_XXS ocupa 23,1 GB, de los cuales aproximadamente 11,5 GB corresponden a la tabla de embeddings por capa (PLE), que se mantiene en CPU y se lee de disco bajo demanda. Con `-ncmoe 5` se consiguen 9,68 GB de pesos en GPU y un total de 13,2 GB de VRAM con contexto de 256k y caché KV en q4_0. El autor indica que cada incremento de `-ncmoe` mueve aproximadamente 0,2 GB a RAM, lo que permite ajustar el reparto en GPUs con menos memoria. La variante "uncensored" implica la eliminación de los rechazos del modelo original, sin que se detalle la metodología empleada por AtomicChat.

## Capacidades

- Generación de texto conversacional en formato multi-turno, con soporte de plantilla de chat vía `--jinja`.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (no verificado en la información disponible).
- Ventana de contexto de 256k tokens, adecuada para documentos extensos y conversaciones largas.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado en la información disponible.
- Modo "uncensored": ausencia de rechazos ante solicitudes que el modelo original declinaría.
- Compatible con endpoints (`endpoints_compatible` en los tags de Hugging Face).

## Casos de uso

- Procesamiento de documentos largos: la ventana de 256k tokens permite ingerir contratos, informes o bases de código completas en una sola pasada, con caché KV cuantizada en q4_0 para contener el consumo de VRAM.
- Despliegue en estación de trabajo con GPU de consumo: la configuración con `-ncmoe 5` permite ejecutar el modelo en una RTX 5080 de 16 GB a unos 107 tok/s, viabilizando asistentes locales sin depender de la nube.
- Investigación sobre alineación y seguridad: al tratarse de una variante sin rechazos, resulta útil para estudiar el comportamiento del modelo ante solicitudes sensibles en entornos controlados y con supervisión.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido narrativo donde los rechazos del modelo base interrumpirían el flujo.
- Prototipado de agentes conversacionales: la combinación de contexto largo y velocidad de inferencia permite mantener historiales extensos en aplicaciones de asistencia técnica.
- Experimentación con cuantizaciones extremas: el archivo IQ2_XXS sirve como caso de estudio de la degradación de calidad frente a la reducción de huella de memoria en modelos MoE.
- Inferencia en entornos con SSD rápido y poca VRAM: el diseño de PLE en CPU y lectura bajo demanda es replicable en portátiles con GPUs de 8-12 GB ajustando `-ncmoe`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la velocidad de inferencia reportada por el autor: aproximadamente 107 tokens por segundo en una RTX 5080 de 16 GB con la configuración indicada (IQ2_XXS, `-ncmoe 5`, contexto 256k, caché KV q4_0).

## Requisitos de hardware

- VRAM estimada: 13,2 GB en total con la configuración de referencia (`-ncmoe 5`, contexto 256k, caché KV q4_0), de los cuales 9,68 GB son pesos en GPU.
- GPU recomendadas: RTX 5080 de 16 GB (probada por el autor); GPUs con menos memoria requieren aumentar `-ncmoe` (aproximadamente 0,2 GB adicionales a RAM por paso).
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con la configuración indicada; en tarjetas de 8-12 GB es necesario un mayor offload a RAM.
- Almacenamiento: se recomienda SSD rápido, ya que la tabla PLE de aproximadamente 11,5 GB se lee de disco bajo demanda.
- Opciones de despliegue: llama.cpp (versión b12969 o superior), mediante `llama-server`; el repositorio incluye un lanzador de Windows (`start-qwen4-uncensored.cmd`).
- Latencia y throughput: aproximadamente 107 tok/s en RTX 5080 con la configuración de referencia; no hay datos para otros hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jfish123/Qwen4-35B-A3B-Uncensored-256k-GGUF | 56,4B totales / ~3B activos | 256k | Apache 2.0 | GGUF, 0 descargas |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | No disponible | No disponible | Apache 2.0 | GGUF (modelo base de este repo) |
| Qwen/Qwen4-35B-A3B | 35B nominales | No disponible | No disponible | Modelo original |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- La variante "uncensored" elimina los rechazos del modelo original; el autor advierte explícitamente que el usuario es responsable del uso que haga del modelo. No es apta para despliegues públicos sin moderación externa.
- La cuantización IQ2_XXS es extremadamente agresiva (2 bits por peso aproximadamente), lo que previsiblemente degrada la calidad respecto al modelo en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El repositorio tiene cero descargas y cero likes, fue creado recientemente y no incluye model card propia; la trazabilidad y el soporte son limitados.
- El rendimiento depende críticamente de la velocidad del SSD, ya que la tabla PLE se lee de disco bajo demanda.
- No se especifican los idiomas soportados ni se confirma el soporte de tool calling o function calling.
- Licencia Apache 2.0 permite uso comercial, pero la eliminación de rechazos puede implicar riesgos legales y de reputación en aplicaciones comerciales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de evaluación para esta variante.
- La discrepancia entre los 35B nominales y los 56,4B reales de safetensors sugiere que la nomenclatura del modelo base no refleja el recuento total de parámetros; conviene verificar la arquitectura antes de dimensionar infraestructura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Uncensored-256k-GGUF
- Repositorio base (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 128k del mismo autor: https://huggingface.co/Jfish123/Qwen4-35B-A3B-Uncensored-GGUF
