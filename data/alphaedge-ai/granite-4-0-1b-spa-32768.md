# alphaedge-ai/granite-4.0-1b-spa-32768

## Resumen

`alphaedge-ai/granite-4.0-1b-spa-32768` es una version recortada (trimmed) del modelo `ibm-granite/granite-4.0-1b` de IBM, optimizada para espanol mediante reduccion del vocabulario del tokenizador de 100.352 a 32.768 tokens. El recorte elimina el 67,35 % de las entradas del vocabulario y reduce el numero total de parametros en un 8,48 %, pasando de 1.631.750.144 a 1.493.338.112 parametros.

El modelo conserva la arquitectura original `granitemoehybrid` de Granite 4.0 (hibrida entre atencion y capas recurrentes/Mamba) y esta pensado para despliegues en espanol con menor huella de memoria, manteniendo un comportamiento similar al modelo base en ese idioma. La seleccion de tokens a conservar se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante porque demuestra una via practica de especializacion linguistica de sub-2B sin reentrenamiento completo: solo se recorta el vocabulario y se ajustan las matrices de embeddings y de salida. La licencia Apache 2.0 y el formato safetensors lo hacen directamente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (hibrida transformer/MoE, segun tag del Hub) |
| Parametros totales | 1.493.338.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el nombre del repo indica 32768, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,0 GB |
| Vocabulario | 32.768 tokens (original: 100.352) |
| Modelo base | ibm-granite/granite-4.0-1b |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `granitemoehybrid` de Granite 4.0 de IBM Research, que combina capas de atencion con capas recurrentes de tipo Mamba en un diseno hibrido. No se ha realizado un reentrenamiento desde cero: el proceso de trimming consiste en reducir el vocabulario del tokenizador a 32.768 tokens seleccionados a partir del minado de 200.000 textos en espanol de `lbourdois/fineweb-2-trimming`, y en recortar en consecuencia las matrices de embedding y de proyeccion de salida.

El resultado es una reduccion del 67,35 % en el tamano del vocabulario y del 8,48 % en el numero total de parametros (de 1.631.750.144 a 1.493.338.112). No se dispone de informacion sobre el numero de tokens de entrenamiento original de Granite 4.0 1B, la composicion del dataset de preentrenamiento ni si hubo fases de RLHF o DPO; esos datos no aparecen en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en espanol, con plantilla de chat aplicable mediante `apply_chat_template`.
- Razonamiento y generacion de codigo heredados del modelo base Granite 4.0 1B (no verificados especificamente tras el trimming).
- Soporte de conversaciones multi-turno mediante formato de chat.
- Capacidad multilingue limitada al espanol: los tokens no frecuentes en espanol fueron eliminados del vocabulario, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de texto en espanol en entornos con memoria limitada: el recorte del 8,48 % en parametros y del 67,35 % en vocabulario reduce la huella de embeddings, adecuado para despliegues en GPU consumer o CPU.
- Chatbots de atencion al cliente en espanol: el modelo soporta plantilla de chat y conversaciones multi-turno, con un tamano que permite servir varias instancias en una sola GPU.
- Clasificacion y etiquetado de texto en espanol: al ser un modelo de 1,49B parametros, puede ejecutarse en pipelines de procesamiento por lotes con bajo coste por token.
- Prototipado rapido de aplicaciones NLP en espanol: carga directa con `transformers` en CUDA o CPU, ideal para validar ideas antes de escalar a modelos mayores.
- Generacion aumentada por recuperacion (RAG) en espanol: el modelo puede integrarse como generador en pipelines RAG donde el contexto se inyecta en el prompt; su tamano reducido facilita el despliegue junto al retriever.
- Fine-tuning ligero en espanol: al tener un vocabulario ya adaptado al espanol, el ajuste con LoRA o QLoRA sobre datos en espanol requiere menos pasos de adaptacion de embeddings.
- Educacion y demostraciones: modelo pequeno y de licencia Apache 2.0 adecuado para talleres y entornos docentes donde se necesita un LLM en espanol ejecutable localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en espanol, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3 GB para los pesos (1,49B parametros x 2 bytes) mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,5-2 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con cuantizacion.
- Opciones de despliegue: `transformers` (documentado en la model card con `AutoModelForCausalLM` y `device_map`), y por compatibilidad con safetensors y arquitectura estandar, vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF (no documentado explicitamente en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-4.0-1b-spa-32768 | 1.493.338.112 | 32.768 | no disponible | apache-2.0 | es |
| ibm-granite/granite-4.0-1b | 1.631.750.144 | 100.352 | no disponible | apache-2.0 | multilingue |
| Otros modelos sub-2B en espanol | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente al base, la version trimmed reduce parametros un 8,48 % y vocabulario un 67,35 %, a cambio de perder cobertura multilingue.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del espanol puede degradarse significativamente, ya que se eliminaron tokens no frecuentes en espanol del vocabulario.
- Riesgo de alucinacion inherente a modelos de 1,49B parametros; no se han publicado evaluaciones de fidelidad.
- No hay datos publicados de benchmarks que confirmen la afirmacion de que el rendimiento es similar al modelo base en espanol.
- La longitud de contexto no esta documentada en la model card; el nombre del repositorio sugiere 32.768 tokens, pero no se confirma.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero se recomienda revisar los terminos del modelo base de IBM.
- El modelo tiene 0 likes y 66 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documenta soporte de tool calling ni capacidades de agente; no asumir su disponibilidad en produccion.
- Al ser un modelo derivado por trimming, cualquier comportamiento anomalo en tokens raros en espanol (nombres propios, jerga tecnica) es posible y debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-4.0-1b-spa-32768
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Repositorio Granite 4.0: https://github.com/ibm-granite/granite-4.0-language-models
