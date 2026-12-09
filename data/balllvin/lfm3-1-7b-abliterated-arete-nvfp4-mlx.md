# balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX

## Resumen

LFM3-1.7B-Abliterated-Arete-NVFP4-MLX es una cuantizacion de 4 bits en formato NVFP4 y pesos MLX del modelo balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, que a su vez deriva del LFM3 de 1.700 millones de parametros de Liquid AI. El autor, balllvin, ha aplicado una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y un ajuste fino con el dataset NousResearch/arete-data-pairs, orientado a conversacion y generacion de texto en ingles. El resultado es un modelo pequeno, de 1.728.801.536 parametros reales, pensado para ejecutarse en Apple Silicon mediante la libreria MLX.

La relevancia de esta ficha es doble. Por un lado, documenta un caso tipico de la cadena de derivacion de la comunidad: modelo base, version abliterated, ajuste fino, cuantizacion NVFP4 y conversion a MLX. Por otro, permite evaluar si un modelo de este tamano y con estas modificaciones es apto para produccion, dado que combina una licencia restrictiva (lfm1.0), acceso restringido en Hugging Face y una intervencion sobre los mecanismos de seguridad del modelo original.

El repositorio ocupa 1,8 GB, declara el idioma ingles como unico soportado y no publica resultados de benchmarks. La informacion disponible no permite verificar la calidad del ajuste fino ni el impacto real de la abliteration sobre el comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; requiere codigo personalizado, custom_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, 4 bits; pesos en MLX |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (etiquetada como license:other en Hugging Face) |
| Formato de pesos | safetensors con cuantizacion NVFP4 para MLX; libreria mlx |

## Arquitectura y entrenamiento

No se dispone de la model card ni de documentacion tecnica en la informacion proporcionada, por lo que la arquitectura exacta no esta disponible. El modelo hereda la del LFM3 de Liquid AI, que el repositorio marca con custom_code, lo que implica que la carga requiere codigo propio y no funciona con un transformer estandar sin adaptaciones. El tag lfm3 y el tamano de 1,7 mil millones de parametros sitúan el modelo en la gama pequena, apta para inferencia local.

El proceso de derivacion consta de tres etapas documentadas por los tags: primero una version abliterated del LFM3, que elimina las direcciones de activacion asociadas al rechazo de peticiones; despues un ajuste fino supervisado con NousResearch/arete-data-pairs, un dataset de pares de conversacion; y finalmente una cuantizacion a NVFP4 y conversion a MLX. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la innovacion tecnica del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, segun la pipeline declarada (text-generation, conversational).
- Ajuste orientado a dialogos mediante el dataset Arete, lo que sugiere especializacion en respuestas conversacionales.
- Comportamiento abliterated: el modelo no aplica los rechazos del LFM3 original, lo que afecta a las respuestas ante peticiones sensibles.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los tags.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado de chatbots en local sobre Mac: el modelo cabe en memoria unificada de equipos Apple Silicon gracias a sus 1,8 GB de pesos, lo que permite iterar en un portatil sin GPU dedicada.
- Generacion de texto conversacional en ingles para demos y pruebas de concepto: la pipeline conversational y el ajuste con pares de dialogo lo hacen adecuado para validar flujos de producto antes de invertir en modelos mayores.
- Experimentacion con tecnicas de abliteration: investigadores pueden comparar el comportamiento del modelo con su base LFM3 para estudiar el efecto de la eliminacion de direcciones de rechazo.
- Evaluacion de cuantizacion NVFP4 en MLX: sirve como banco de pruebas para medir la perdida de calidad de NVFP4 frente a otros formatos de 4 bits en modelos pequenos.
- Fines educativos sobre cadenas de derivacion de modelos: el repositorio ilustra el flujo completo base, abliterated, fine-tune, cuantizacion y conversion de framework.
- Generacion de texto sin restricciones de contenido en entornos controlados de investigacion, siempre que la licencia y el acceso restringido lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 1,8 GB para los pesos en NVFP4, mas el overhead del runtime MLX y la cache KV, que no se especifica.
- GPU recomendadas: no disponible; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con GPU NVIDIA, ya que NVFP4 aqui es el formato de cuantizacion, no una garantia de soporte en CUDA.
- Opciones de despliegue: libreria MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el uso de custom_code complica la integracion con otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Abliterated-Arete-NVFP4-MLX | 1.728.801.536 | no disponible | lfm1.0 | acceso restringido en Hugging Face |
| balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4 | no disponible | no disponible | no disponible | repositorio base del que deriva |
| LFM3 original de Liquid AI | 1,7 mil millones (familia) | no disponible | lfm1.0 | no disponible en la informacion |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el ajuste con un unico dataset de pares conversacionales puede introducir sesgos de estilo y de contenido no evaluados.
- Riesgo de alucinacion: propio de un modelo de 1,7 mil millones de parametros; no se han publicado evaluaciones de fidelidad.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Licencia lfm1.0: impone condiciones de uso que deben revisarse antes de cualquier despliegue comercial; el tag license:other anade ambiguedad.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso automatizado.
- Abliteration: la eliminacion de rechazos reduce las salvaguardas del modelo original; no es recomendable para aplicaciones orientadas al publico sin capas de moderacion externas.
- Dependencia de codigo personalizado: la carga requiere custom_code, lo que complica la portabilidad y el mantenimiento.
- Ausencia de benchmarks: no hay evidencia publicada de calidad, lo que desaconseja su uso en produccion sin evaluacion propia.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la procedencia y la integridad de los pesos antes de usarlos.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4-MLX
- Modelo base: https://huggingface.co/balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4
- Dataset de ajuste: https://huggingface.co/datasets/NousResearch/arete-data-pairs
