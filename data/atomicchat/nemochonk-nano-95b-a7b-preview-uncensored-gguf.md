# AtomicChat/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo multimodal (entrada de imagen y texto) de arquitectura Mixture of Experts (MoE), derivada del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La publica AtomicChat, un proyecto centrado en distribuir versiones locales de modelos de codigo abierto, y se ofrece como una variante "uncensored" que elimina las capas de rechazo del modelo original. El modelo cuenta con 95.192.439.439 parametros totales y la nomenclatura A7B indica que activa aproximadamente 7.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo MoE multimodal de gran tamano en equipos de consumo, gracias a cuantizaciones que van desde 23,51 GB (IQ1_S) hasta 53,38 GB (MXFP4_MOE). El repositorio acumula 314.764 descargas y 111 likes, lo que indica una adopcion notable en la comunidad de inferencia local. El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license y esta etiquetado con la tarea image-text-to-text, por lo que admite entrada de imagenes ademas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun las etiquetas del repositorio |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (segun la nomenclatura A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF; proyector de vision BF16 separado (3,38 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts (MoE) de 95.192.439.439 parametros totales con aproximadamente 7.000 millones activos por token, segun la convencion A7B. La arquitectura concreta de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos y el uso de tecnicas de alineacion como RLHF o DPO no se detallan en la informacion proporcionada y deben consultarse en la model card del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview.

La variante publicada por AtomicChat es una edicion experimental "uncensored" que modifica el comportamiento de rechazo del modelo original, y se ofrece como cuantizacion GGUF con calibracion imatrix (la etiqueta imatrix aparece en el repositorio). El proyector de vision se distribuye por separado en BF16 (3,38 GB) y se carga con el parametro `--mmproj` de llama.cpp. La model card indica que la variante se puede ejecutar con llama.cpp o con la aplicacion Atomic Chat, y que existe una version accesible via API en aimlapi.com.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con proyector de vision BF16 separado.
- Razonamiento y generacion de codigo, por tratarse de un modelo MoE de gran escala; no se detallan capacidades especificas en la informacion disponible.
- Comportamiento "uncensored": la edicion de AtomicChat elimina los rechazos del modelo base, lo que permite respuestas sin filtros de seguridad.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la ficha de Hugging Face no lista idiomas.

## Casos de uso

- Inferencia local de un MoE de 95B en hardware de consumo: las cuantizaciones IQ1_S (23,51 GB) e IQ2_XXS (28,95 GB) permiten cargar el modelo en GPUs de 24-32 GB de VRAM, algo inviable con el modelo en BF16.
- Analisis de imagenes en local: cargando el proyector de vision BF16 con `--mmproj`, el modelo puede describir, resumir o extraer informacion de imagenes sin enviar datos a servicios en la nube.
- Asistentes conversacionales sin filtros de contenido: la variante uncensored es adecuada para investigacion en seguridad, red teaming y evaluacion de sesgos, donde se necesita observar el comportamiento del modelo sin capas de rechazo.
- Despliegue en estaciones de trabajo con multiples GPUs: la variante MXFP4_MOE (53,38 GB) permite servir el modelo con mayor fidelidad de cuantizacion en configuraciones de 2x48 GB o 4x24 GB.
- Integracion en aplicaciones de escritorio: la model card menciona Atomic Chat como cliente de ejecucion local, y el formato GGUF es compatible con llama.cpp y con interfaces que consumen GGUF.
- Experimentacion con arquitecturas MoE: investigadores pueden comparar el rendimiento de distintas cuantizaciones (IQ1 a MXFP4) sobre el mismo modelo base para estudiar el impacto de la precision en tareas de razonamiento y vision.
- Uso via API gestionada: la model card enlaza a aimlapi.com para consumir la variante uncensored sin infraestructura propia, util para prototipado rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24 GB y 54 GB segun la cuantizacion elegida (IQ1_S 23,51 GB; IQ2_XXS 28,95 GB; IQ2_S 28,79 GB; IQ2_M 34,71 GB; Q3_K_M 47,57 GB; MXFP4_MOE 53,38 GB), mas el proyector de vision BF16 de 3,38 GB si se usa entrada de imagen.
- GPU recomendadas: RTX 3090/4090 (24 GB) para IQ1_S; RTX 5090 o A6000 (32-48 GB) para IQ2; A100 80 GB o H100 para Q3_K_M y MXFP4_MOE.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con la cuantizacion IQ1_S, y en GPUs de 32 GB o superiores con IQ2.
- Opciones de despliegue: llama.cpp (con `--mmproj` para vision), Atomic Chat, y API gestionada en aimlapi.com. No se menciona soporte de vLLM, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview es el punto de comparacion directo, y AtomicChat publica tambien los builds GGUF originales (sin edicion uncensored) en AtomicChat/NemoChonk-Nano-95B-A7B-GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored (este) | 95,19B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF (IQ1 a MXFP4) | Hugging Face, Torrent, API |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,19B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | No disponible en esta ficha | Hugging Face |
| NemoChonk-Nano-95B-A7B-GGUF (builds originales) | 95,19B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF | Hugging Face |

## Limitaciones y advertencias

- La edicion "uncensored" elimina los rechazos del modelo base, por lo que puede generar contenido inapropiado, peligroso o ilegal; no es apta para productos orientados al publico general sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible; las cuantizaciones de baja precision (IQ1_S, IQ2) degradan la calidad respecto al modelo en BF16.
- La cuantizacion IQ1_S (23,51 GB) comprime un modelo de 95B a aproximadamente 2 bits por parametro, con perdida significativa de calidad esperable.
- El proyector de vision se distribuye por separado; sin el, el modelo solo procesa texto.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial que deben revisarse en el archivo LICENSE.md del repositorio antes de desplegar en produccion.
- La model card advierte de que se trata de una edicion experimental de AtomicChat; el soporte y la estabilidad no estan garantizados.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Builds GGUF originales: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Proyector de vision BF16: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API gestionada: https://aimlapi.com/models/aimlapi-nemochonk-nano-95b-a7b-uncensored
