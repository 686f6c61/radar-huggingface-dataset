# IndexTeam/Index-Translate-omni-35B

## Resumen

Index-Translate-Omni 35BA3B es un modelo multimodal de traduccion desarrollado por IndexTeam, construido sobre la familia Index-Translate y con una arquitectura derivada de Qwen3-Omni-MoE (etiqueta `qwen3_omni_moe` en Hugging Face). Cubre cuatro tareas en un unico checkpoint: traduccion de texto multilingue con restricciones de terminologia y formato, traduccion de imagenes, reconocimiento automatico de habla (ASR) y traduccion bidireccional de voz chino-ingles.

El modelo es un MoE con 35.000 millones de parametros totales y 3.000 millones activos por token (designacion 35BA3B), lo que lo situa en la categoria de modelos eficientes en inferencia pese a su tamano total. Emplea un unico codificador de audio y conector compartidos para las cuatro tareas de voz, lo que simplifica el despliegue frente a pipelines con modulos separados.

Su relevancia actual radica en que unifica traduccion textual de alta calidad (COMET22 de 0,8795 en FLORES y 0,8593 en WMT24++) con capacidades de vision y audio en un solo modelo, superando a su baseline Qwen3.5-35B-A3B en traduccion de imagenes en los conjuntos evaluados. El repositorio ocupa 75,4 GB en safetensors, lo que refleja pesos en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal derivada de Qwen3-Omni-MoE (texto, vision y audio) |
| Parametros totales | 35B |
| Parametros activos | 3B (aproximadamente, segun designacion 35BA3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts multimodal heredada de Qwen3-Omni-MoE, con 35B parametros totales y aproximadamente 3B activos por token. Integra un codificador de audio y un conector compartidos que alimentan las cuatro tareas de voz (ASR en chino e ingles y traduccion de voz en ambos sentidos), ademas de un codificador visual para la traduccion de imagenes. La componente de texto parte de la familia Index-Translate, afinada especificamente para traduccion con restricciones de terminologia y formato.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que las cifras de los modelos Index-Translate originales provienen de los benchmarks publicados de Index-Translate-9B, y que la referencia 35BA3B corresponde al checkpoint preview publicado. Para las tareas de voz se emplea un penalty de repeticion de 1.1 en ASR de ingles y la decodificacion original en el resto.

## Capacidades

- Traduccion de texto multilingue con soporte de restricciones de terminologia y formato (instrucciones de traduccion).
- Traduccion de imagenes (image-to-text): extraccion y traduccion de texto presente en imagenes.
- Reconocimiento automatico de habla (ASR) en chino e ingles.
- Traduccion de voz bidireccional chino-ingles.
- Seguimiento de instrucciones de traduccion (evaluado con instTrans e IFMTBench).
- Procesamiento multimodal combinado: texto, imagen y audio en un unico modelo.
- Capacidades multilingues limitadas a chino e ingles segun los metadatos del modelo.

## Casos de uso

- Localizacion de documentacion tecnica: el modelo aplica restricciones de terminologia y formato, lo que permite mantener glosarios consistentes en traducciones largas de manuales y guias entre chino e ingles.
- Traduccion de capturas y documentos escaneados: la tarea de image-to-text permite traducir texto embebido en imagenes, util en flujos de digitalizacion de contratos o interfaces.
- Subtitulado y transcripcion de reuniones: el ASR en chino e ingles combinado con traduccion de voz permite generar subtitulos bilingues en tiempo casi real en entornos corporativos.
- Interpretacion en reuniones bilingues chino-ingles: la traduccion de voz bidireccional con un unico codificador de audio simplifica el despliegue en aplicaciones de conferencia.
- Atencion al cliente en comercio internacional: traduccion de mensajes de texto y de imagenes enviadas por usuarios (capturas, fotos de productos) en un solo modelo.
- Evaluacion de calidad de traduccion automatica: sus metricas COMET22 y el uso de jueces (WMT26 Judge) permiten emplearlo como referencia o componente en pipelines de evaluacion de traduccion.
- Procesamiento de contenido multimodal en redes: traduccion de publicaciones que combinan texto, imagen y audio con un unico endpoint.

## Benchmarks y rendimiento

Traduccion de texto (mayor es mejor):

| Modelo | FLORES COMET22 | WMT24++ COMET22 | WMT26 Judge | MEME |
|---|---:|---:|---:|---:|
| Index-Translate 2B | 0.8655 | 0.8489 | 60.26 | 0.6443 |
| Index-Translate 9B | 0.8789 | 0.8601 | 75.35 | 0.7387 |
| Index-Translate 35BA3B (preview) | 0.8794 | 0.8586 | 76.76 | 0.7405 |
| Index-Translate-Omni 35BA3B | 0.8795 | 0.8593 | 78.01 | 0.7405 |

Seguimiento de instrucciones (mayor es mejor; Off-target menor es mejor):

| Modelo | instTrans Quality / IFscore | instTrans_minor Quality / IFscore / Off-target | IFMTBench XCOMET-XXL / IFscore |
|---|---:|---:|---:|
| Index-Translate 2B | 0.5391 / 0.7569 | 0.3050 / 0.6586 / 3.97% | 0.7712 / 0.7584 |
| Index-Translate 9B | 0.6771 / 0.8209 | 0.5222 / 0.7725 / 3.47% | 0.7957 / 0.8760 |
| Index-Translate 35BA3B (preview) | 0.6901 / 0.8336 | 0.5151 / 0.7715 / 4.05% | 0.7926 / 0.8991 |
| Index-Translate-Omni 35BA3B | 0.6867 / 0.8371 | 0.5163 / 0.7843 / 3.62% | 0.7934 / 0.9070 |

Voz (CER menor es mejor; BLEU y chrF2 mayor es mejor; celdas de traduccion como BLEU / chrF2 / CER objetivo):

| Modelo | ASR chino CER | ASR ingles CER | Ingles a chino | Chino a ingles |
|---|---:|---:|---:|---:|
| Index-Translate-Omni 2B | 13.8113 | 34.2560 | 36.982 / 30.357 / 43.3452 | 30.747 / 51.152 / 48.0670 |
| Index-Translate-Omni 9B | 17.8917 | 14.4097 | 43.507 / 36.312 / 41.3767 | 34.656 / 55.376 / 46.3720 |
| Index-Translate-Omni 35BA3B | 13.0053 | 15.4950 | 40.074 / 32.862 / 44.8097 | 32.411 / 53.452 / 46.1700 |

Traduccion de imagenes (COMET22 x 100, mayor es mejor):

| Modelo | MMTIT | FLORES-rendered | Vistra |
|---|---:|---:|---:|
| Qwen3.5-2B | 52.164 | 50.187 | 55.326 |
| Index-Translate-Omni 2B | 65.809 | 53.612 | 65.596 |
| Qwen3.5-9B | 73.814 | 67.804 | 68.963 |
| Index-Translate-Omni 9B | 77.604 | 68.438 | 71.815 |
| Qwen3.5-35B-A3B | 75.602 | 70.005 | 71.067 |
| Index-Translate-Omni 35BA3B | 77.011 | 69.891 | 71.482 |

Nota de la model card: las cifras de voz usan las mismas 30 muestras fijas por tarea; un caso ingles-chino alcanzo el limite de 256 tokens sin traduccion objetivo y permanece en la puntuacion; el numero de muestras difiere entre tamanos de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 75,4 GB en safetensors (precision completa), por lo que se requiere al menos ese espacio en memoria para cargar los pesos sin cuantizar.
- GPU recomendadas: para pesos completos, GPUs de centro de datos con 80 GB o mas (A100 80GB, H100 80GB, H200); con cuantizacion no documentada, el requisito podria reducirse, pero no se dispone de datos oficiales.
- Cabe en GPU de consumo: no disponible; con 35B parametros totales, una RTX 4090 de 24 GB no puede alojar los pesos completos.
- Opciones de despliegue: la model card remite a una guia de inferencia nativa (`NATIVE_INFERENCE.md`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Traduccion texto (FLORES COMET22) | Traduccion imagen (MMTIT) | Licencia |
|---|---|---:|---:|---:|---|
| Index-Translate-Omni 35BA3B | 35B totales / 3B activos | no disponible | 0.8795 | 77.011 | no disponible |
| Index-Translate 35BA3B (preview) | 35B totales / 3B activos | no disponible | 0.8794 | no evaluado | no disponible |
| Index-Translate 9B | 9B | no disponible | 0.8789 | no evaluado | no disponible |
| Qwen3.5-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | 75.602 | no disponible |

La comparativa directa con Qwen3.5-35B-A3B solo esta disponible en traduccion de imagenes, donde Index-Translate-Omni 35BA3B supera al baseline en MMTIT y Vistra, y queda ligeramente por debajo en FLORES-rendered (69.891 frente a 70.005).

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran chino e ingles; no hay evidencia de cobertura multilingue amplia.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion; es un riesgo para produccion.
- Alucinacion: no se documentan tasas de alucinacion; en traduccion de imagenes y voz, la model card reporta al menos un caso truncado sin traduccion objetivo.
- Contexto: la longitud de contexto no esta publicada, lo que impide planificar cargas de documentos largos.
- Voz: las evaluaciones se basan en 30 muestras fijas por tarea y el numero de muestras difiere entre tamanos de modelo, lo que limita la comparabilidad estricta.
- Cuantizacion: no se documentan formatos GGUF ni cuantizaciones oficiales, lo que dificulta el despliegue en hardware limitado.
- Madurez: el modelo tiene 106 descargas y 2 likes en Hugging Face, con creacion y ultima actualizacion en noviembre de 2026; la adopcion comunitaria es todavia muy baja.
- Dependencia de la guia nativa: el despliegue requiere seguir `NATIVE_INFERENCE.md`, sin soporte documentado en frameworks de inferencia estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndexTeam/Index-Translate-omni-35B
- Benchmarks publicados de Index-Translate-9B: https://huggingface.co/IndexTeam/Index-Translate-9B#evaluation
- Guia de inferencia nativa: https://huggingface.co/IndexTeam/Index-Translate-omni-35B/blob/main/NATIVE_INFERENCE.md
