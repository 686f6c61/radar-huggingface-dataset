# mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF

## Resumen

LFM3-1.7B-Looped-Abliterated-GGUF es un conjunto de cuantizaciones estaticas en formato GGUF del modelo LFM3-1.7B-Looped-Abliterated, publicado por el usuario mradermacher en Hugging Face. Se trata de un derivado de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI, de la que este repositorio toma el modelo base de 1.700 millones de parametros, aunque la model card no aporta detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento original.

El repositorio es exclusivamente un artefacto de distribucion: no introduce pesos nuevos, sino conversiones del checkpoint original (OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated) a distintos niveles de cuantizacion para su uso con llama.cpp y herramientas compatibles. El sufijo "Looped" sugiere un ajuste o modificacion sobre el modelo base, y "Abliterated" alude a la practica de eliminar o atenuar el comportamiento de rechazo del modelo, aunque no se documenta el metodo exacto.

La relevancia de esta ficha es limitada pero practica: permite localizar rapidamente las cuantizaciones disponibles y sus formatos para quien necesite desplegar el modelo en hardware modesto. No hay informacion publicada sobre benchmarks, licencia ni idiomas soportados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia LFM3 de Liquid AI) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original se distribuye en safetensors, segun el campo convert_type: hf |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna en la model card de este repositorio. Por el nombre, el modelo base pertenece a la familia LFM3 de Liquid AI, pero no se confirma si emplea un transformer clasico, una arquitectura hibrida con componentes de espacio de estados (SSM) u otra variante. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias.

Lo unico verificable es el proceso de conversion: los metadatos indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que implica una conversion desde pesos Hugging Face con cuantizacion por tensor de salida. El sufijo "Looped" podria referirse a un esquema de capas recurrentes o a un ajuste iterativo, y "Abliterated" a la eliminacion de capas de rechazo, pero ninguno de estos extremos esta confirmado en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable en un modelo de 1.7B, aunque no se detalla en la model card.
- Razonamiento y codigo: no disponible; no hay documentacion que lo confirme.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.
- Comportamiento de rechazo atenuado: el sufijo "Abliterated" sugiere que el modelo ha sido modificado para reducir las negativas a peticiones, pero no se documenta el alcance ni el metodo.

## Casos de uso

- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar un modelo de 1.7B en GPUs con 4-6 GB de VRAM o en CPU con llama.cpp, util para prototipos locales sin conexion.
- Experimentacion con modelos pequenos en investigacion: el formato GGUF facilita pruebas rapidas de generacion de texto en entornos con recursos limitados.
- Integracion en aplicaciones de escritorio: mediante Ollama o llama.cpp se puede embeber el modelo en herramientas ofimaticas o asistentes locales de bajo consumo.
- Evaluacion de variantes "abliterated": util para investigadores que estudien el efecto de la eliminacion de rechazos en modelos pequenos, comparando con el checkpoint original.
- Generacion de texto en entornos aislados: al ser un artefacto local, encaja en flujos con requisitos de privacidad donde no se permite enviar datos a APIs externas.
- Pruebas de pipelines de cuantizacion: sirve como caso de estudio de conversion HF a GGUF con multiples niveles de precision para validar herramientas de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q2_K, 1,2 GB en Q3_K_M, 1,5 GB en Q4_K_M, 2 GB en Q6_K y 3,5 GB en f16 (estimaciones orientativas para 1.7B parametros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien funciona en CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversion adicional.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped-Abliterated-GGUF | 1.7B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |
| Llama 3.2-1B-Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, Ollama |

La comparativa es orientativa: los tres modelos alternativos cuentan con documentacion publica de contexto, licencia y benchmarks, mientras que este repositorio no ofrece ninguno de esos datos, lo que dificulta una evaluacion objetiva.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card sustantiva, ni licencia, ni idiomas, ni contexto declarados.
- Riesgo de alucinacion: esperable en un modelo de 1.7B; sin benchmarks no se puede cuantificar.
- Comportamiento "abliterated": la eliminacion de rechazos puede aumentar la probabilidad de generar contenido inapropiado o inseguro, lo que exige filtros adicionales en produccion.
- Licencia desconocida: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo en productos.
- Trazabilidad limitada: el repositorio depende de un checkpoint de un tercero (OpenIntelligenceNet) sin documentacion publica verificable.
- Sin garantias de mantenimiento: cero descargas y cero likes en el momento de la consulta; el autor no ofrece soporte documentado.
- Idiomas no confirmados: no se puede asumir un rendimiento adecuado en castellano sin evaluacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/LFM3-1.7B-Looped-Abliterated-GGUF
- Modelo original: https://huggingface.co/OpenIntelligenceNet/LFM3-1.7B-Looped-Abliterated
- Perfil del autor: https://huggingface.co/mradermacher
- Liquid AI (familia LFM): https://www.liquid.ai/
