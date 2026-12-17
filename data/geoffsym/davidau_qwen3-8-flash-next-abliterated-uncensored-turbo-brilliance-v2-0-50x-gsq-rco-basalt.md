# geoffsym/DavidAU_Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-basalt

## Resumen

DavidAU_Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-basalt es un empaquetado en formato Basalt de un modelo derivado de Qwen3.8-Flash-Next, publicado por el usuario geoffsym. Se trata de una conversión del GGUF cuantizado IQ3_S de DavidAU (a su vez una variante "abliterated" y sin censura del modelo base Qwen/Qwen3.8-Flash-Next) al formato nativo del motor de inferencia Basalt, con las secciones de proyector de visión, tokenizador y drafter MTP copiadas del paquete jesdga/Qwen3.8-Flash-Next-Basalt.

El modelo es de arquitectura MoE (según las etiquetas del repositorio) y admite entrada de imagen y texto (pipeline `image-text-to-text`). El interés de este repositorio es fundamentalmente operativo: permite ejecutar el modelo con contexto de hasta 262.144 tokens, KV cache en int8 y visión dinámica sobre GPUs NVIDIA Blackwell (sm_120), con decodificación especulativa mediante el drafter MTP incluido. El repositorio ocupa 87,9 GB y contiene un único fichero `.basalt` de 81,86 GiB.

La información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes, no declara idiomas soportados y la model card solo documenta el proceso de construcción, la configuración de servicio y una medición de rendimiento. No hay datos sobre parámetros totales, tokens de entrenamiento ni benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144`) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); KV cache en int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base Qwen/Qwen3.8-Flash-Next bajo Qwen Community License 1.0) |
| Formato de pesos | Basalt (`.basalt`); derivado de GGUF IQ3_S en dos shards |

## Arquitectura y entrenamiento

El modelo es una variante "abliterated" y sin censura de Qwen/Qwen3.8-Flash-Next, producida por DavidAU y posteriormente convertida a formato Basalt por geoffsym. La arquitectura declarada es MoE, con soporte multimodal (visión y texto) y un drafter MTP (multi-token prediction) que habilita decodificación especulativa. El paquete Basalt incorpora las secciones de proyector de visión, tokenizador y drafter MTP del paquete jesdga/Qwen3.8-Flash-Next-Basalt mediante la opción `--sections-from` de la herramienta de conversión.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo etapas de RLHF o DPO. El proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) es una técnica de modificación post-entrenamiento que altera el comportamiento de seguridad del modelo original; el autor no documenta en la información disponible los detalles ni el alcance de esa modificación.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.8-Flash-Next (capacidades específicas no documentadas en este repositorio).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, con proyector de visión incluido).
- Decodificación especulativa mediante drafter MTP, con una tasa de aceptación de borradores del 72,0% medida en el benchmark del autor.
- Contexto largo de hasta 262.144 tokens con KV cache en int8.
- Visión con modo dinámico (`--vision dynamic`).
- Comportamiento "uncensored": el modelo ha sido modificado para reducir rechazos, lo que afecta a sus salvaguardas de contenido.
- Soporte de tool calling, agentes, modo de razonamiento y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo admite hasta 262.144 tokens de contexto y entrada de imagen, lo que permite analizar informes extensos con figuras o capturas integradas en una sola pasada.
- Asistencia sobre código y documentación técnica en local: el paquete Basalt está pensado para servir con `basalt-inference serve` sobre GPUs Blackwell, adecuado para entornos de desarrollo con requisitos de privacidad.
- Análisis de capturas de pantalla y diagramas: el proyector de visión permite describir o extraer información de imágenes junto con texto de contexto.
- Investigación sobre alineación y seguridad: al ser una variante "abliterated" sin censura, puede utilizarse para estudiar el efecto de la eliminación de direcciones de rechazo en modelos MoE.
- Evaluación de motores de inferencia: el repositorio incluye configuración de servicio y mediciones de prefill/decode, útil para comparar el rendimiento de Basalt frente a otros runtimes (vLLM, llama.cpp).
- Generación de texto con contexto muy largo en un único equipo: con KV int8 y 13,91 GiB de VRAM en el benchmark del autor, es viable ejecutar ventanas de 256K en GPUs de consumo con suficiente memoria del sistema (51 GiB de RAM en la medición).

## Benchmarks y rendimiento

El autor publica una única medición de rendimiento de inferencia (no de calidad) en una RTX 5060 Ti de 16 GB con 64 GB de DDR4 y Basalt 0.8.0.230.g8d3b9c4b4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de borrador | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | int8 | 2.048 | 513,3 | 47,3 | 72,0% | 13,91 | 51,01 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,91 GiB en el benchmark del autor con contexto de 262.144 tokens, KV int8 y `--vision dynamic` sobre RTX 5060 Ti 16 GB.
- RAM del sistema: 51,01 GiB en la misma medición, necesaria porque el fichero de pesos ocupa 81,86 GiB y parte se descarga desde memoria del host.
- GPU recomendadas: NVIDIA Blackwell (sm_120) con al menos 16 GB de VRAM; el requisito de Basalt 0.6.0+ y sm_120 limita el soporte a esa generación.
- GPU de consumo: sí, cabe en una RTX 5060 Ti de 16 GB según la medición del autor, siempre que el sistema tenga suficiente RAM (64 GB en el benchmark).
- Opciones de despliegue: Basalt (`basalt-inference serve`) es el runtime documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 513,3 t/s de prefill y 47,3 t/s de decode a 262.144 tokens de contexto según la medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Basalt, IQ3_S) | no disponible | 262.144 | 47,3 t/s decode (RTX 5060 Ti) | Apache 2.0 (base Qwen Community License 1.0) | Hugging Face, 1 fichero de 81,86 GiB |
| DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, GGUF en 2 shards IQ3_S |
| jesdga/Qwen3.8-Flash-Next-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato Basalt |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es una variante "abliterated" y sin censura: sus salvaguardas de contenido están deliberadamente reducidas, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación: no hay datos de evaluación de calidad; al tratarse de una cuantización IQ3_S de un modelo modificado, la degradación respecto al original no está cuantificada.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento multilingüe.
- Restricción de licencia: aunque el paquete se publica bajo Apache 2.0, el modelo base Qwen/Qwen3.8-Flash-Next está bajo Qwen Community License 1.0, con condiciones adicionales para uso comercial que deben verificarse.
- Requisito de hardware muy específico: Basalt 0.6.0+ y GPU NVIDIA Blackwell (sm_120); no funciona en GPUs anteriores ni en otros runtimes sin conversión.
- Huella de memoria elevada: 81,86 GiB de pesos y ~51 GiB de RAM del sistema en el benchmark, lo que exige equipos con 64 GB de RAM o más.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- No se documentan parámetros totales ni activos, lo que dificulta estimar costes de despliegue en otros hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/DavidAU_Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-basalt
- Modelo base GGUF: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-V2.0-50x-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
