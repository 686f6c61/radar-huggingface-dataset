# llmsforall/Millie-2-Q3

## Resumen

Millie 2 Q3 es una adaptación del modelo Qwen3.8-Flash-Next, desarrollada por llmsforall, orientada a la generación de texto en local. Se trata de un transformer de tipo mezcla de expertos (MoE) con aproximadamente 177 000 millones de parámetros totales, de los cuales unos 6700 millones se activan por token. El checkpoint está cuantizado a tres bits en los pesos de los expertos enrutados e incorpora embeddings de n-gramas binarios, lo que reduce el peso del GGUF hasta 56,34 GB en disco.

El modelo resuelve el problema de ejecutar un MoE de gran tamaño en hardware con memoria limitada. Para ello, el runtime propietario (Millie Runtime) emplea streaming de expertos y streaming de atención, técnicas descritas en el artículo asociado, que permiten ejecutar el modelo cuando los pesos y la caché de atención exceden la memoria disponible. Está pensado para despliegue en macOS, Linux, iPhone y Android.

La ventana de contexto nativa es de 262 144 tokens, ampliable hasta un millón mediante YaRN. La relevancia actual radica en la combinación de un contexto muy largo, un tamaño efectivo de cómputo moderado (6,7 B activos) y un formato GGUF optimizado para inferencia en dispositivo, con más de 6800 descargas desde su publicación en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | ~177 000 millones |
| Parametros activos | ~6700 millones por token |
| Longitud de contexto | 262 144 tokens nativos; hasta 1 000 000 con YaRN |
| Tipos de cuantizacion | Q3 (tres bits en expertos enrutados); embeddings de n-gramas binarios |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (56,34 GB en disco) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos. El modelo base, Qwen3.8-Flash-Next, se ha adaptado mediante fine-tuning (relación `finetune` respecto al base). El checkpoint incorpora una cabeza de predicción multi-token (MTP), que debe descargarse junto con el resto del directorio del modelo para su correcto funcionamiento. Los pesos de los expertos enrutados están cuantizados a tres bits y los embeddings de n-gramas son binarios, lo que explica la reducción de tamaño frente a un modelo de 177 B en precisión completa.

La innovación técnica principal no está en el entrenamiento sino en la inferencia: el Millie Runtime implementa streaming de expertos y streaming de atención, que permiten cargar dinámicamente los expertos y la caché de atención según se necesitan, en lugar de mantener todo en memoria. El artículo asociado (arXiv:2611.41874) describe ambos métodos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso gracias a la ventana de contexto extendida.
- Procesamiento de contextos muy largos (hasta 262 144 tokens nativos, un millón con YaRN), adecuado para documentos extensos.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Ejecución en dispositivo con memoria limitada mediante streaming de expertos y de atención.
- Soporte de despliegue en macOS, Linux, iOS y Android a través de Millie Runtime.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede mantener diálogos multi-turno en dispositivos de sobremesa o móviles, ya que el runtime permite ejecutarlo con memoria limitada mediante streaming de expertos.
- Análisis de documentos largos: con 262 144 tokens de contexto nativo, puede procesar informes, contratos o bases de código extensas en una sola pasada sin truncar.
- Resumen y extracción de información en dispositivos de borde: el formato GGUF de 56,34 GB y el soporte para iPhone y Android permiten integrar el modelo en aplicaciones móviles que requieran privacidad de datos sin enviar contenido a la nube.
- Generación de texto en estaciones de trabajo sin GPU de datacenter: el streaming de atención y de expertos posibilita la inferencia en equipos con memoria inferior al tamaño total del modelo.
- Prototipado de agentes con contexto largo: la ventana ampliable a un millón de tokens con YaRN facilita tareas de razonamiento multi-paso sobre historiales extensos.
- Investigación sobre inferencia eficiente de MoE: el modelo y su runtime sirven como banco de pruebas para estudiar técnicas de streaming de pesos y cuantización agresiva en modelos de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia una insignia de clasificación en IFBench alojada en Papers with Code, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de otras evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF ocupa 56,34 GB en disco; con streaming de expertos y de atención, el runtime puede ejecutarlo cuando los pesos y la caché exceden la memoria disponible, por lo que el requisito de VRAM no es fijo.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, cabría esperar GPUs de datacenter (A100, H100) para carga completa, pero no se confirma.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el diseño con streaming sugiere que puede ejecutarse en hardware con memoria inferior al tamaño total, pero no se especifican modelos concretos.
- Opciones de despliegue: Millie Runtime (macOS, Linux, iPhone, Android). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Millie 2 Q3 | ~177 B | ~6,7 B | 262 144 (1 M con YaRN) | Qwen Community License 1.0 | GGUF Q3 |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Qwen Community License 1.0 | no disponible |
| Otras alternativas MoE de gran escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para establecer una comparativa con datos verificables de rendimiento.

## Limitaciones y advertencias

- La cuantización a tres bits de los expertos enrutados y los embeddings binarios pueden degradar la calidad frente al modelo base en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Idiomas soportados no especificados, lo que dificulta evaluar su idoneidad para producción multilingüe.
- La licencia Qwen Community License 1.0 impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- El modelo requiere el runtime propietario Millie Runtime y la descarga del directorio completo, incluida la cabeza MTP; no se confirma compatibilidad con herramientas estándar de inferencia.
- El rendimiento real depende en gran medida del streaming de expertos y de atención, por lo que la latencia puede variar notablemente según el hardware y la memoria disponible.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llmsforall/Millie-2-Q3
- Artículo (paper): https://arxiv.org/abs/2611.41874
- Página del proyecto: https://www.llmsforall.com/blog/millie-2/
- Repositorio del runtime: https://github.com/llmsforall/millie-runtime
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/llmsforall/Millie-2-Q3/blob/main/LICENSE
- Insignia IFBench en Papers with Code: https://paperswithcode.co/api/v1/papers/2611.41874/leaderboard-badge.svg?eval=52059&live=1
