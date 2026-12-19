# myjellylabs/Helios-mederian-super

## Resumen

Helios-mederian-super es la variante "Super" de la familia Helios Meridian 27B, un conjunto de modelos densos de 27.781.427.952 parametros (~27,8 B) en precision BF16 desarrollados por MyJellyLabs. Segun la model card, la serie esta orientada a razonamiento, generacion y depuracion de codigo, salidas estructuradas y flujos agenticos, con soporte de inferencia en dos modos: respuestas directas rapidas (modo thinking desactivado) y deliberacion estructurada por cadena de pensamiento (modo thinking activado), con un parametro `reasoning_effort` controlable.

El modelo se distribuye en formato `safetensors` puro BF16 en 18 shards (55,6 GB de repositorio), sin cuantizacion preaplicada, y bajo licencia Apache 2.0, lo que permite uso comercial. La model card lo presenta como el tier equilibrado de la familia, entre la variante Fast (menor latencia) y la variante Super Thinking (razonamiento extendido). No obstante, la informacion publicada es muy escasa: no se detallan datos de entrenamiento, arquitectura interna, ni resultados de benchmarks.

Nota importante sobre la ficha: el identificador del repositorio (`myjellylabs/Helios-mederian-super`) no coincide con los repositorios citados en la model card para los tiers de la familia (`myjellylabs/Helios-Meridian-27B`, `myjellylabs/Helios-Meridian-27B-lora-merged` y `myjellylabs/Helios-Meridian-27B-super-think`), y el tag `qwen3_5` sugiere una base de la familia Qwen 3.5 que no se documenta en la model card. Se recomienda verificar la trazabilidad del checkpoint antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según model card, "dense BF16"); tag de Hub `qwen3_5` sugiere base Qwen 3.5, no confirmado |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sin cuantizacion preaplicada (BF16); la model card menciona compatibilidad con 4-bit NF4 (bitsandbytes), GGUF y AWQ |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (18 shards, BF16, 55,6 GB) |

## Arquitectura y entrenamiento

La model card describe un modelo denso de ~27 B parametros en BF16 puro, sin mezcla de expertos. El pipeline declarado en el Hub es `text-generation`, aunque los tags incluyen `image-text-to-text` y `qwen3_5`, lo que apunta a una posible base multimodal de la familia Qwen 3.5; la model card no confirma ni detalla capacidades de vision.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La unica caracteristica tecnica destacada es el doble modo de inferencia: `enable_thinking=True` con `reasoning_effort` controlable para razonamiento paso a paso, y `enable_thinking=False` para respuestas directas de menor latencia. La model card menciona ademas "safety-aligned refusals", sin detallar el metodo de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multi-paso en modo thinking activado, con esfuerzo de razonamiento ajustable mediante `reasoning_effort`.
- Generacion y depuracion de codigo.
- Adherencia a salidas estructuradas (JSON y esquemas).
- Flujos agenticos y trabajo multi-paso.
- Respuestas directas de baja latencia con el modo thinking desactivado.
- Rechazos alineados con politicas de seguridad (segun la model card).
- Capacidad multimodal (imagen-texto): el tag `image-text-to-text` aparece en el Hub, pero la model card no la documenta; tratar como no confirmada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en IDE: el modelo puede generar y depurar codigo en ingles con el modo thinking desactivado para autocompletado rapido y activarlo para tareas de refactorizacion o analisis de algoritmos, como el ejemplo de deteccion de ciclos en grafos dirigidos que incluye la model card.
- Generacion de salidas JSON para pipelines de datos: su adherencia declarada a esquemas permite usarlo como extractor estructurado en procesos ETL o APIs internas, validando la salida contra un JSON Schema.
- Agentes multi-paso: con el modo thinking activado y `reasoning_effort` ajustable, puede planificar secuencias de acciones en flujos agenticos donde se requiera deliberacion antes de invocar herramientas.
- Analisis tecnico y revision de codigo en CI/CD: integrado via vLLM o SGLang, puede revisar pull requests o generar informes tecnicos estructurados en ingles.
- Chat de soporte tecnico en ingles: su modo conversacional y el cambio entre respuestas rapidas y razonadas permite atender consultas sencillas con baja latencia y escalar a razonamiento profundo en casos complejos.
- Prototipado de investigacion en razonamiento: la familia incluye tiers Fast, Super y Super Thinking, lo que permite comparar latencia frente a profundidad de razonamiento con el mismo checkpoint base.
- Servicio de inferencia en GPU de 24 GB: cuantizado a 4-bit NF4 con bitsandbytes, segun la model card, puede desplegarse en una unica GPU consumer de 24 GB para entornos de desarrollo o demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16 completo: ~55-60 GB, segun la model card.
- GPU recomendadas para BF16: 1x A100 80 GB o 1x H100 80 GB, o 2x GPU de 40 GB.
- Cuantizacion 4-bit (NF4 con bitsandbytes, GGUF o AWQ): la model card indica que funciona en 2x 16 GB (por ejemplo, 2x T4) o en una unica GPU de 24 GB.
- GPU consumer: cabe en una RTX 3090/4090 de 24 GB solo en cuantizacion 4-bit; en BF16 no cabe.
- Frameworks de despliegue declarados: `transformers`, `vLLM` y `SGLang`. No se mencionan llama.cpp ni Ollama, aunque el tag de cuantizacion GGUF sugiere compatibilidad no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad frente a alternativas densas de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Helios-mederian-super | ~27,8 B (denso, BF16) | no disponible | Apache 2.0 | Hub de Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen 2.5 32B | ~32 B (denso) | 128 K (segun documentacion publica de Qwen) | Apache 2.0 (variantes base) | Ampliamente disponible en Hugging Face |
| Gemma 2 27B | ~27 B (denso) | 8 K | Gemma Terms of Use | Ampliamente disponible en Hugging Face |
| Mistral Small 3 (24B) | ~24 B (denso) | 32 K | Apache 2.0 | Ampliamente disponible en Hugging Face |

La comparativa de rendimiento no esta disponible porque Helios-mederian-super no publica benchmarks. El tag `qwen3_5` sugiere que el modelo podria derivar de Qwen 3.5, pero esta relacion no esta confirmada en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos ni de seguridad mas alla de la mencion a "safety-aligned refusals".
- Riesgo de alucinacion: la propia model card advierte de que las salidas pueden contener imprecisiones y recomienda verificar codigo, decisiones de seguridad, medicas o legales antes de produccion.
- Idioma: solo ingles (`en`); no se declara soporte multilingue.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar cargas de trabajo con ventanas largas.
- Trazabilidad: el ID del repositorio (`myjellylabs/Helios-mederian-super`) no coincide con los repositorios de la familia citados en la model card, y el tag `qwen3_5` no se explica; conviene auditar el checkpoint antes de uso comercial.
- Reputacion y adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia publica de evaluaciones independientes.
- Licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, pero el modelo no incluye garantias; el usuario asume la responsabilidad del cumplimiento.
- Capacidad multimodal: el tag `image-text-to-text` no esta respaldado por la model card; no asumir soporte de vision en produccion.
- Tool calling: no se documenta soporte explicito de function calling, pese a la orientacion agentica declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myjellylabs/Helios-mederian-super
- Repositorio de la familia (tier Super, segun model card): https://huggingface.co/myjellylabs/Helios-Meridian-27B
- Repositorio tier Fast (segun model card): https://huggingface.co/myjellylabs/Helios-Meridian-27B-lora-merged
- Repositorio tier Super Thinking (segun model card): https://huggingface.co/myjellylabs/Helios-Meridian-27B-super-think
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
