# mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF

## Resumen

Qwen3-1.7B-Senbonzakura-Abliterated-GGUF es un derivado cuantizado en formato GGUF del modelo senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated, que a su vez parte de la familia Qwen3 de 1.7B parametros. Lo publica mradermacher, un autor conocido por generar y distribuir cuantizaciones GGUF de terceros para su uso con llama.cpp, Ollama y otros motores locales. El modelo conserva la licencia Apache 2.0 del original.

Se trata de una variante "abliterated" (sin censura): el proceso de abliteration elimina direcciones de activacion asociadas a la negativa a responder, de modo que el modelo atiende peticiones que la version alineada rechazaria. El modelo base pesa 2.031.739.904 parametros y se distribuye en 13 cuantizaciones que van de 1,0 GB (Q2_K) a 4,2 GB (f16), lo que lo hace ejecutable en GPUs de consumo y en CPU.

Su relevancia practica es doble: por un lado, permite desplegar un modelo conversacional y de razonamiento pequeno en hardware modesto mediante GGUF; por otro, ofrece una alternativa sin filtros de contenido para investigación sobre alineacion, análisis de sesgos y evaluación de modelos decensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), segun metadatos del modelo base |
| Parametros totales | 2.031.739.904 (aprox. 2,03B; etiquetado como 1.7B en el nombre) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en safetensors) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Transformer de la familia Qwen3, con 2,03B de parametros totales y precision bf16 en el repositorio original. Esta version concreta es una cuantizacion GGUF generada con el flujo habitual de mradermacher (conversion de Hugging Face a GGUF y cuantizacion con llama.cpp); la model card no documenta cambios en la arquitectura respecto al modelo base.

El componente diferencial es el proceso de abliteration aplicado antes de la cuantizacion por senbonzakura-ai: se identifican y sustraen las direcciones de activacion responsables de los rechazos, sin reentrenar los pesos. No hay informacion en la model card sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo Qwen3 original; esos datos pertenecen a la documentacion oficial de Qwen3 y no se repiten aqui.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno.
- Razonamiento: los tags incluyen "reasoning", coherente con el modo de pensamiento de Qwen3; la model card no detalla la sintaxis exacta.
- Programacion y matematicas: capacidades heredadas de Qwen3-1.7B (no cuantificadas en la model card).
- Respuestas sin filtros de contenido (decensored/uncensored) gracias al abliteration.
- Compatible con endpoints y con el pipeline text-generation de transformers.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Multilingue: solo ingles documentado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar qué cambia en el comportamiento cuando se eliminan las direcciones de rechazo, comparando respuestas con el Qwen3-1.7B original.
- Evaluacion de sesgos y taxonomias de contenido: al no bloquear peticiones sensibles, sirve para generar corpus controlados de respuestas problemáticas que alimenten evaluaciones de moderacion.
- Despliegue local en portatil o estación de trabajo sin GPU dedicada: las cuantizaciones de 1,0-1,5 GB se ejecutan en llama.cpp en CPU con consumo de RAM bajo, útil para pruebas offline.
- Prototipado rápido de chatbots en entornos con requisitos de privacidad estrictos: al ejecutarse completamente en local, no se envian datos a APIs externas.
- Generacion de datos sinteticos para ajuste fino: el modelo puede producir ejemplos de conversacion variados y sin restricciones de contenido para datasets de entrenamiento.
- Chat interactivo integrado en herramientas de escritorio vía Ollama: el formato GGUF es compatible con `ollama run` y con la API de Ollama, lo que simplifica la integración en aplicaciones locales.
- Aplicaciones de escritura creativa sin restricciones de moderacion: el abliteration evita negativas ante temáticas sensibles, aunque con el riesgo asociado de contenido indeseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead): 1,0 GB (Q2_K), 1,3-1,4 GB (Q4_K_S / Q4_K_M), 1,8 GB (Q6_K), 2,3 GB (Q8_0), 4,2 GB (f16). Sumar aproximadamente 0,5-1,5 GB para el contexto KV segun longitud.
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y GPUs integradas con 8 GB de memoria compartida.
- GPU de datacenter (A100, H100) no son necesarias; el modelo esta pensado para hardware modesto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La model card referencia la guía de TheBloke para el uso de GGUF.
- Throughput y latencia: no disponibles en la informacion proporcionada, aunque la model card marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Senbonzakura-Abliterated-GGUF (este) | 2,03B | no disponible | Apache 2.0 | GGUF | Abliterated, cuantizaciones Q2_K a f16 |
| Qwen3-1.7B (original) | 1,7B | no disponible | Apache 2.0 | safetensors, GGUF | Alineado con filtros; misma base arquitectonica |
| mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF | 2,03B | no disponible | Apache 2.0 | GGUF (imatrix) | Variante con cuantizaciones ponderadas/imatrix |
| Otros abliterated de 1-2B (p. ej. Llama-3.2-1B abliterated) | 1-2B | no disponible | variable | GGUF | Categoria similar, distinto linaje arquitectonico |

La comparativa de rendimiento frente a estos modelos no esta disponible porque la model card no publica benchmarks.

## Limitaciones y advertencias

- Modelo decensored: al eliminar las direcciones de rechazo, puede generar contenido ofensivo, peligroso o ilegal si se le solicita. No es adecuado para produccion orientada al publico sin moderacion adicional.
- Riesgo de alucinacion: propio de un modelo de 2B; no hay evaluaciones de fidelidad en la model card.
- Solo ingles documentado; el rendimiento en castellano u otros idiomas no esta verificado.
- Longitud de contexto no documentada en la model card; dependeria de la configuracion del Qwen3 original.
- El repo ocupa 18,6 GB por contener 13 cuantizaciones; descargar solo la variante necesaria.
- La abliteration puede degradar ligeramente capacidades de razonamiento y coherencia respecto al Qwen3-1.7B original; no hay mediciones publicadas.
- Licencia Apache 2.0 permite uso comercial del modelo cuantizado, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El nombre del modelo dice "1.7B" pero el recuento de parametros en los metadatos del Hub es 2,03B; conviene tenerlo en cuenta para presupuestos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Modelo base: https://huggingface.co/senbonzakura-ai/Qwen3-1.7B-Senbonzakura-Abliterated
- Cuantizaciones imatrix ponderadas: https://huggingface.co/mradermacher/Qwen3-1.7B-Senbonzakura-Abliterated-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#Qwen3-1.7B-Senbonzakura-Abliterated-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
