# lyber-ai/Hy4-UNCENSORED-FP8

## Resumen

Hy4-UNCENSORED-FP8 es un ajuste fino (finetune) del modelo multimodal Hy4 de Tencent, publicado por el usuario lyber-ai en Hugging Face el 22 de noviembre de 2026. Se trata de un modelo de tipo Mixture of Experts (MoE) con capacidades de vision y lenguaje, orientado a tareas de razonamiento, generacion de codigo y tool calling, y comercializado con la etiqueta "uncensored", lo que implica que sus filtros de contenido han sido relajados respecto al modelo base.

El modelo cuenta con aproximadamente 774.434 millones de parametros totales segun los metadatos del Hub, un tamano de repositorio de 1018,6 GB y pesos cuantizados en FP8 mediante la libreria compressed-tensors. Soporta siete idiomas (ingles, chino, espanol, frances, japones, coreano y ruso) y su pipeline es image-text-to-text, lo que lo habilita para entrada multimodal.

Su relevancia actual radica en que ofrece una alternativa sin censura sobre un modelo frontera de gran escala, con soporte de tool calling y razonamiento, aunque con acceso restringido (gated) y una licencia comunitaria propia de lyber-ai que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (familia hy_v4_vl), transformer con vision |
| Parametros totales | ~774,4 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); otras no disponibles |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | lyber-community-model-license-1.0 (acceso restringido) |
| Formato de pesos | safetensors (FP8) |
| Libreria | transformers |
| Modelo base | tencent/Hy4 |
| Tamano del repositorio | 1018,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Hy4 de Tencent, una familia MoE multimodal de tipo vision-language (etiqueta hy_v4_vl). Los metadatos indican que combina un backbone de lenguaje de tipo mixture-of-experts con un codificador visual para tareas image-text-to-text. El numero de parametros activos por token no esta disponible en la informacion proporcionada.

El ajuste realizado por lyber-ai parte del modelo base tencent/Hy4 y aplica una modulacion "uncensored", es decir, una relajacion de las restricciones de generacion de contenido. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, si se empleo RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La cuantizacion a FP8 se realiza con compressed-tensors, lo que reduce el peso del modelo respecto a su version en precision completa.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y comprension de codigo.
- Matematicas.
- Vision: entrada de imagen junto con texto (image-text-to-text).
- Tool calling y function calling.
- Soporte para agentes y flujos multi-turno.
- Multilingue: siete idiomas (ingles, chino, espanol, frances, japones, coreano y ruso).
- Modo de razonamiento (etiquetas think) segun los tags del modelo.
- Conversacion multi-turno.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con soporte de tool calling para consultar bases de datos o sistemas internos, gracias a su naturaleza conversacional y multilingue.
- Generacion de codigo en produccion: su soporte de function calling permite integrarlo en pipelines de CI/CD para generacion de tests, revision de codigo o autocompletado asistido.
- Analisis de imagenes con preguntas abiertas: el pipeline image-text-to-text permite describir capturas, diagramas tecnicos o documentos escaneados junto con instrucciones en lenguaje natural.
- Agentes autonomos: combinando razonamiento multi-paso y tool calling se pueden construir agentes que planifiquen y ejecuten tareas encadenadas.
- Investigacion sin restricciones de contenido: al ser un modelo "uncensored", es adecuado para estudios academicos sobre sesgos, seguridad o generacion de contenido sensible que los modelos alineados rechazan.
- Asistentes multilingues: cubre siete idiomas, lo que lo hace util para aplicaciones de traduccion o soporte regional sin necesidad de modelos separados.
- Procesamiento documental multimodal: extraccion de informacion de imagenes y texto combinados en flujos de back office.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el modelo tiene ~774 mil millones de parametros; en FP8 (1 byte por parametro) el peso ronda los 774 GB, por lo que se requieren multiples GPU de gran memoria.
- GPU recomendadas: configuraciones multi-GPU con H100 80GB (al menos 10-12 unidades en FP8) o A100 80GB; no cabe en GPU de consumo.
- GPU de consumo: no es viable en RTX 4090, 3090 ni similares por el tamano del modelo.
- Opciones de despliegue: al estar en formato safetensors y libreria transformers con compressed-tensors, es compatible con vLLM y TGI en configuraciones multi-GPU; llama.cpp/Ollama no son viables por el tamano.
- Latencia y throughput: no disponibles; dependen fuertemente del numero de GPU y del numero de parametros activos (no publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-UNCENSORED-FP8 (este) | ~774 mil M | no disponible | lyber-community-model-license-1.0 | Gated |
| tencent/Hy4 (base) | ~774 mil M (segun base) | no disponible | licencia de Tencent (no disponible en detalle) | Publico en HF |
| Alternativas MoE frontera | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "uncensored" relaja los filtros de seguridad, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado; no es apto para productos orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion propio de modelos de gran escala; no se han publicado evaluaciones de fidelidad.
- La longitud de contexto no esta documentada en la informacion disponible.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La licencia lyber-community-model-license-1.0 impone condiciones comunitarias; es imprescindible revisar sus terminos para uso comercial.
- El enorme tamano (~1 TB) y los requisitos multi-GPU limitan su despliegue en entornos modestos.
- Los parametros activos no se han publicado, lo que dificulta estimar coste de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-FP8
- Modelo base: https://huggingface.co/tencent/Hy4
