# ggufvault/cellgemma-e4b-GGUF

## Resumen

cellgemma-e4b es un modelo de lenguaje especializado en biología computacional y transcriptómica de célula única, desarrollado originalmente por Google a partir de la familia Gemma 4 (linaje google/gemma-4-E4B-it). El repositorio que nos ocupa, ggufvault/cellgemma-e4b-GGUF, es una cuantización GGUF en formato Q8_0 realizada por el usuario ggufvault mediante llama.cpp, pensada para despliegue local en Ollama, LM Studio, llama.cpp y Jan. El modelo base aborda tareas como la predicción de perturbaciones génicas y el análisis de expresión génica, si bien la model card del repositorio cuantizado no detalla el pipeline biológico concreto.

Técnicamente se trata de un transformer causal (arquitectura Gemma4ForCausalLM, variante gemma4_text) con 7.730.531.626 parámetros totales y una ventana de contexto máxima de 131.072 tokens. La cuantización Q8_0 ocupa 8,26 GB en disco y requiere aproximadamente 10,1 GB de VRAM o RAM combinadas para inferencia, lo que la sitúa al alcance de GPUs de consumo de gama alta.

Su relevancia actual radica en la combinación de un dominio muy específico (biología de célula única) con un formato de pesos ligero y compatible con el ecosistema llama.cpp, lo que permite ejecutar análisis transcriptómicos asistidos por LLM en hardware local sin depender de infraestructura en la nube. La licencia Apache 2.0 facilita además el uso comercial y la integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (gemma4_text), transformer causal |
| Parametros totales | 7.730.531.626 (7,73B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0 (incluido en el repo); la model card menciona Q6_K, Q5_K_M y Q4_K_M como metodos de conversion, aunque solo Q8_0 esta publicado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal autorregresivo de la familia Gemma 4, con 7,73B parámetros y una ventana de contexto de 131.072 tokens. La model card del repositorio cuantizado no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la arquitectura base de Gemma 4.

La información disponible se limita a los metadatos de la cuantización: conversión estática K-Quant mediante llama.cpp, con Q8_0 como única variante publicada. El modelo base google/cellgemma-e4b se presenta como especializado en biología, célula única, transcriptómica, predicción de perturbaciones y expresión génica, aunque la model card no describe el corpus ni el proceso de ajuste que le confiere esas capacidades.

## Capacidades

- Generación de texto con ventana de contexto de hasta 131.072 tokens.
- Capacidades orientadas a biología computacional: análisis de datos de célula única, transcriptómica, predicción de perturbaciones y expresión génica (según los tags del repositorio).
- Formato de prompt conversacional Gemma (turnos user/model con tokens de inicio y fin de turno).
- Compatibilidad con tool calling nativo a través de llama-server con la opción `--jinja` (indicado en la model card).
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI mediante API compatible con OpenAI.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Análisis exploratorio de datos transcriptómicos: el modelo puede procesar descripciones largas de experimentos de célula única y resumir patrones de expresión génica, aprovechando su contexto de 131K tokens para ingerir múltiples muestras en una sola consulta.
- Predicción asistida de perturbaciones génicas: en un pipeline de investigación, se usaría para generar hipótesis sobre los efectos de perturbaciones a partir de descripciones textuales de experimentos, como paso previo a la validación experimental.
- Asistente de laboratorio en local: investigadores que trabajan con datos sensibles pueden desplegarlo en una estación de trabajo con GPU de consumo mediante Ollama o LM Studio, sin enviar datos a servicios externos.
- Documentación y anotación de experimentos: generación de resúmenes y anotaciones de protocolos biológicos y resultados de secuenciación en formato conversacional.
- Integración en cuadernos de investigación: conexión a un servidor llama.cpp compatible con OpenAI para invocar el modelo desde scripts de Python en flujos de bioinformática.
- Prototipado rápido de aplicaciones de biología: al ocupar 8,26 GB en Q8_0 y requerir ~10,1 GB de memoria, permite iterar en un portátil con GPU de gama alta sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~10,1 GB para la cuantización Q8_0 (archivo de 8,26 GB más margen para caché KV).
- GPU recomendadas: no especificadas en la model card; por tamaño, encaja en GPUs de consumo de gama alta (24 GB o más) y en GPUs de datacenter como A100 o H100 con holgura.
- GPU de consumo: sí, en tarjetas con 12-16 GB o más de VRAM si se limita el contexto; el archivo Q8_0 completo requiere ~10 GB, por lo que una RTX 4090 (24 GB) lo ejecuta con comodidad.
- Opciones de despliegue: Ollama (`ollama run hf.co/ggufvault/cellgemma-e4b-GGUF:Q8_0`), llama.cpp CLI y servidor OpenAI-compatible, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cellgemma-e4b (este repo, Q8_0) | 7,73B | 131.072 | Apache 2.0 | GGUF | Especializado en biología de célula única |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | safetensors | Modelo base del que deriva; capacidades generales |
| google/cellgemma-e4b | 7,73B | 131.072 | Apache 2.0 | safetensors | Modelo original sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card del repositorio cuantizado no documenta sesgos conocidos ni evaluación de alucinación; se desconoce el comportamiento en dominios fuera de la biología.
- Los idiomas soportados no están especificados, por lo que no puede garantizarse un rendimiento adecuado en castellano u otras lenguas.
- El modelo está especializado en biología y transcriptómica; su uso como LLM generalista puede dar resultados inferiores a modelos de propósito general del mismo tamaño.
- Solo se publica la cuantización Q8_0; no hay variantes más pequeñas (Q4_K_M, Q5_K_M, Q6_K) disponibles en este repositorio pese a mencionarse en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base google/cellgemma-e4b antes de un despliegue en producción.
- Al ser una cuantización, puede existir una degradación mínima de precisión respecto al modelo en BF16, aunque Q8_0 se describe como prácticamente indistinguible.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/cellgemma-e4b-GGUF
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Linaje upstream: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil del autor de la cuantización: https://huggingface.co/ggufvault
