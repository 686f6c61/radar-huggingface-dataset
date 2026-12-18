# Hygaard/NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX

## Resumen

NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX es una cuantización en formato MLX del modelo NemoChonk Nano 95B A7B en su variante "abliterated", es decir, con las direcciones de rechazo eliminadas mediante técnicas de abliteration. El modelo original procede de Mistral AI, la abliteración la firma Pliny y la conversión a MLX la ha realizado Hygaard utilizando la herramienta oMLX de Jundot.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos por token, orientado a tareas de imagen-texto y conversación. La cuantización oQ4e reduce el peso total a 54,42 GiB manteniendo los expertos en formato MXFP4 y cuantizando a 8 bits los pesos BF16 seleccionados, lo que permite ejecutar el modelo en hardware Apple Silicon de gama alta.

Su relevancia radica en que ofrece una variante sin restricciones de rechazo y optimizada para Apple Silicon, con soporte de MTP (multi-token prediction) adaptativo y una velocidad reportada de 72,1 tokens/s en un M3 Ultra de 96 GB. La licencia es la Mistral 5 Ecosystem Open-Weight License, que impone condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con MTP (multi-token prediction) |
| Parametros totales | ~95B (según nombre del modelo; recuento no verificado) |
| Parametros activos | ~7B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits efectivos; expertos en MXFP4, pesos BF16 seleccionados a 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX (safetensors), tamaño total 54,42 GiB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) basada en transformer, con aproximadamente 95.000 millones de parámetros totales de los cuales unos 7.000 millones se activan por token. Incluye soporte de MTP (multi-token prediction), lo que permite decodificación especulativa adaptativa con profundidad máxima configurable (el autor reporta una profundidad máxima de 3 en sus pruebas). La variante "abliterated" indica que se han eliminado o modificado las direcciones de rechazo en el espacio de activaciones para reducir los comportamientos de negativa del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización oQ4e de Hygaard mantiene los expertos en MXFP4 y cuantiza a 8 bits los pesos BF16 seleccionados, logrando un peso total de 54,42 GiB.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline image-text-to-text).
- Procesamiento de imagen junto con texto (entrada multimodal imagen-texto).
- Razonamiento y generación de código (capacidades inferidas de la familia Mistral Large 5, no verificadas en la información disponible).
- Soporte de decodificación especulativa mediante MTP (multi-token prediction) con profundidad adaptativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking": no disponible en la información proporcionada.
- Variante abliterated: reduce los rechazos del modelo ante determinadas solicitudes.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está convertido a MLX y optimizado para Apple Silicon, por lo que es adecuado para ejecutarse en equipos Mac con chip M-series de gama alta (M3 Ultra de 96 GB reportado por el autor) sin depender de GPU dedicadas.
- Asistentes conversacionales multimodales: al soportar entrada imagen-texto, puede emplearse en aplicaciones que requieran describir imágenes, responder preguntas sobre capturas de pantalla o analizar documentos escaneados junto con texto.
- Generación de código asistida: la familia Mistral Large 5 está orientada a tareas de código y razonamiento; el modelo puede integrarse en entornos de desarrollo para autocompletado y explicación de código, siempre que se valide su comportamiento sin restricciones.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el efecto de la eliminación de direcciones de rechazo en el comportamiento del modelo, comparando respuestas con la versión original.
- Prototipado de aplicaciones MoE de gran escala en local: con ~7B parámetros activos, permite experimentar con arquitecturas MoE de 95B en hardware de consumo de gama alta (Apple Silicon) sin infraestructura de servidor.
- Evaluación de cuantización oQ4e: sirve como referencia para medir el impacto de la cuantización mixta (MXFP4 en expertos, 8 bits en pesos BF16) en calidad y velocidad de generación.
- Despliegue en pipelines de imagen-texto: puede usarse en tareas de etiquetado automático de imágenes, moderación de contenido visual o generación de descripciones, con las advertencias de licencia y sesgo correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento reportado por el autor es la velocidad de generación: mediana de 72,1 tokens/s en un M3 Ultra de 96 GB, con tres prompts sin caché de 9.111 tokens de entrada y 1.024 tokens de salida cada uno, usando oMLX 0.8.6rc2 con soporte de Mistral 5 backported y MTP adaptativo con profundidad máxima de 3.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 58,5 GB y los pesos totales son 54,42 GiB; se requiere al menos ~55-60 GB de memoria unificada o VRAM para cargar el modelo completo en la cuantización oQ4e.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra de 96 GB reportado por el autor). No se dispone de datos para GPU NVIDIA o AMD en la información proporcionada.
- ¿Cabe en consumer GPU?: en Apple Silicon de gama alta sí (M3 Ultra 96 GB). No hay datos para GPUs de consumo tipo RTX 4090 (24 GB), que serían insuficientes para 54,42 GiB.
- Opciones de despliegue: MLX y oMLX (versión 0.8.6rc2 o superior con soporte de Mistral 5). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 72,1 tokens/s de mediana en M3 Ultra de 96 GB (tres prompts de 9.111 tokens de entrada y 1.024 de salida, MTP adaptativo profundidad 3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX | ~95B totales / ~7B activos | no disponible | 72,1 tok/s en M3 Ultra 96 GB | mistral-5-ecosystem-open-weight-license | Hugging Face (MLX) |
| OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED (base) | ~95B totales / ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral Large 5 (modelo original de la familia) | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible en la información |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido sensible, dañino o inapropiado; no es recomendable para producción sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Longitud de contexto no disponible; no se puede garantizar el rendimiento en ventanas largas.
- Idiomas soportados no disponibles; no se puede confirmar el multilingüismo.
- Licencia mistral-5-ecosystem-open-weight-license: impone condiciones específicas para uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Requiere hardware Apple Silicon de gama alta (96 GB reportados); no es viable en GPUs de consumo con 24 GB o menos.
- La conversión MLX está ligada a oMLX 0.8.6rc2 con soporte de Mistral 5 backported; versiones anteriores pueden no funcionar.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Hygaard/NemoChonk-Nano-95B-A7B-OBLITERATED-oQ4e-MLX
- Modelo base (abliterated): https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED
- Revisión específica del modelo base: https://huggingface.co/OBLITERATUS/NemoChonk-Nano-95B-A7B-OBLITERATED/tree/6478ea4cb8974d67b5e43b1d3aaba4da92720ce4
- Licencia: ./LICENSE.md (en el repositorio de Hugging Face)
