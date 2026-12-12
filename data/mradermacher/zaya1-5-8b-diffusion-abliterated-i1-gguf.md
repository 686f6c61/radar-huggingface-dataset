# mradermacher/ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF es una cuantizacion GGUF del modelo ZAYA1.5-8B-Diffusion-abliterated, publicada por el usuario mradermacher. Se trata de una version "abliterated" (con los rechazos del alignment reducidos) del modelo base ZAYA1.5-8B-Diffusion, convertida a formato GGUF mediante cuantizacion con imatrix para su uso en inferencia local con llama.cpp y derivados.

El repositorio contiene unicamente los pesos cuantizados en multiples variantes (desde IQ1_S hasta Q6_K), con un total de 8.840.069.624 parametros segun los safetensors del modelo original. El tamano del repositorio es de 32,3 GB, lo que refleja la suma de todas las cuantizaciones publicadas.

La relevancia de esta ficha es limitada: el autor no proporciona model card descriptiva, no se declaran idiomas, licencia ni pipeline, y no hay resultados de benchmarks publicados. La informacion disponible se reduce a los metadatos del repositorio y a la referencia al modelo original de luvette.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ZAYA1.5-8B-Diffusion; presumiblemente transformer con componente de difusion, sin confirmar) |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ZAYA1.5-8B-Diffusion en la documentacion proporcionada. El nombre sugiere un modelo de 8B parametros con algun componente de difusion, pero no se confirma en la model card. El proceso de "abliteration" consiste en modificar los pesos para reducir la tendencia del modelo a rechazar peticiones, una tecnica que suele aplicarse sobre modelos alineados con RLHF o DPO.

El unico dato tecnico disponible sobre el proceso de cuantizacion es que se han generado cuantizaciones weighted/imatrix a partir del modelo luvette/ZAYA1.5-8B-Diffusion-abliterated, con la etiqueta "convert_type: hf" y "output_tensor_quantised: 1". No se especifican tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion del modelo original.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Capacidad de difusion: el nombre del modelo base sugiere un componente de generacion por difusion, aunque no se detalla su funcionamiento ni sus capacidades concretas.
- Modo "abliterated": el modelo ha sido modificado para reducir los rechazos ante peticiones, lo que afecta al comportamiento en conversaciones.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que los pesos GGUF pueden servirse mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~8,8B parametros en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipado y experimentacion.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 reducen el peso a menos de 4 GB, permitiendo ejecucion en CPU o GPUs de gama baja para pruebas de concepto.
- Experimentacion con modelos sin filtros: la version abliterated es util para investigadores que estudian el comportamiento de modelos sin alignment y sus implicaciones de seguridad.
- Generacion de texto conversacional en local: la etiqueta "conversational" sugiere su uso en asistentes de chat autoalojados donde la privacidad de los datos es prioritaria.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion, lo que permite medir el impacto de la compresion en la calidad de salida para un mismo modelo base.
- Integracion en pipelines de Hugging Face Endpoints: la etiqueta "endpoints_compatible" facilita el despliegue gestionado sin infraestructura propia, util para pruebas A/B de la version abliterated frente a la original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB (IQ1_S) y ~7,5 GB (Q6_K) para los pesos, mas overhead de contexto KV cache (no cuantificado en los datos disponibles).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones medias y altas; A100 o H100 para despliegues con contexto largo o multiples usuarios.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4 y Q5 en GPUs con 8 GB o mas; las variantes IQ2 e IQ3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (koboldcpp, text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF | 8,84B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B (MoE) | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3.8-9B-Distill-uncensored-heretic (mradermacher) | ~9B | no disponible | no disponible | GGUF | Hugging Face |

La comparativa se limita a otras cuantizaciones del mismo autor por falta de datos verificables sobre modelos equivalentes de la misma categoria y tamano.

## Limitaciones y advertencias

- Ausencia de model card: no se documentan sesgos, datos de entrenamiento ni limitaciones conocidas, lo que impide evaluar riesgos de forma rigurosa.
- Licencia no declarada: no se especifica la licencia, por lo que el uso comercial queda en un limbo legal hasta consultar el modelo base original.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas no se puede cuantificar.
- Version abliterated: la reduccion de rechazos puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto; no se recomienda su uso en produccion orientada al publico sin moderacion adicional.
- Idiomas no declarados: no se confirma el soporte multilingue ni la calidad en castellano.
- Contexto desconocido: sin datos sobre la ventana de contexto, no se puede garantizar el rendimiento en conversaciones largas o documentos extensos.
- Cuantizaciones de baja precision: las variantes IQ1 e IQ2 pueden degradar notablemente la coherencia y la fidelidad del modelo.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ZAYA1.5-8B-Diffusion-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Perfil del autor en Hugging Face: https://huggingface.co/mradermacher
- Repositorio de peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil del autor en GitHub: https://github.com/mradermacher
