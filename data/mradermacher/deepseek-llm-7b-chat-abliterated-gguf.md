# mradermacher/deepseek-llm-7b-chat-abliterated-GGUF

## Resumen

deepseek-llm-7b-chat-abliterated-GGUF es la distribucion en formato GGUF del modelo richardyoung/deepseek-llm-7b-chat-abliterated, una version del DeepSeek LLM 7B Chat a la que se le ha aplicado una tecnica de "abliteration" (eliminacion de rechazos) mediante ingenieria de representaciones. El modelo original DeepSeek LLM 7B fue desarrollado por DeepSeek AI; esta variante concreta la publica Richard J. Young (Ph.D.) como material de investigacion en seguridad de IA, y las cuantizaciones GGUF las produce mradermacher.

El modelo conserva la arquitectura transformer decoder-only del DeepSeek LLM 7B Chat (6.910.365.696 parametros, aproximadamente 6,9 mil millones) y su ventana de contexto de 4.096 tokens propia del modelo base. La modificacion principal es la supresion de la direccion de rechazo en el espacio de activaciones, lo que da como resultado un modelo que responde practicamente a cualquier peticion sin negativas de seguridad.

Es relevante ahora porque ofrece a investigadores de seguridad, equipos de red-teaming y desarrolladores que necesitan un modelo "sin filtros" una opcion ligera (desde 2,8 GB en Q2_K) que cabe en GPU de consumo. No obstante, su licencia es "other" con acceso restringido mediante gate en el modelo base, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DeepSeek LLM 7B original) |
| Parametros totales | 6.910.365.696 (aproximadamente 6,9 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el DeepSeek LLM 7B Chat original usa 4.096 tokens) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | other (con acceso restringido por gate en el modelo base) |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del DeepSeek LLM 7B Chat, un transformer decoder-only denso con atencion multi-cabeza estandar y preentrenamiento sobre corpus mayoritariamente ingles y chino. Sobre esa base, el autor original del modelo abliterado (Richard J. Young) aplico tecnicas de representation engineering para identificar y eliminar la direccion de activacion asociada a los rechazos, un proceso conocido como abliteration. El resultado es un modelo que mantiene las capacidades linguisticas del original pero sin las respuestas de negativa ante peticiones que el modelo base rechazaria.

Las cuantizaciones GGUF de mradermacher se generan a partir del modelo en safetensors mediante conversion a formato HF y posterior cuantizacion estatica (quantize_version 2, output_tensor_quantised 1). No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset de abliteration ni si se aplico RLHF o DPO adicional tras la modificacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones sin negativas de seguridad (refusal removal).
- Generacion de codigo y matematicas a nivel de un modelo de 7 B (capacidad heredada del DeepSeek LLM 7B Chat).
- Respuestas a peticiones que el modelo base rechazaria, util para investigacion de seguridad y red-teaming.
- Soporte de conversacion con plantilla de chat del modelo original (conversational).
- No se documenta soporte de tool calling, function calling ni modo agente en la informacion disponible.
- No se documenta vision, audio ni modo thinking.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que un modelo alineado rechazaria, lo que facilita construir conjuntos de datos de ataques y evaluar clasificadores de seguridad o filtros de contenido en pipelines de moderacion.
- Investigacion en alineacion y refusal: util para estudiar como se comporta un modelo sin direccion de rechazo, comparar activaciones con el modelo base y analizar que capacidades se degradan tras la abliteration.
- Experimentacion personal en local: con cuantizaciones Q4_K_M de 4,3 GB cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) y permite probar tecnicas de prompting sin depender de APIs externas.
- Generacion de datos sinteticos para entrenamiento: al no rechazar peticiones, puede producir corpus diversos para tareas de destilacion o aumento de datos, siempre con revision humana posterior.
- Docencia y cursos de seguridad de IA: sirve como ejemplo practico de que es la abliteration y como se manifiesta en el comportamiento del modelo, con cuantizaciones ligeras para laboratorios con hardware modesto.
- Pruebas de robustez de sistemas de moderacion: integrar el modelo en un banco de pruebas para medir la tasa de deteccion de contenido sensible por parte de filtros propios o de terceros.
- Desarrollo de asistentes sin restricciones para entornos controlados: en escenarios de investigacion cerrados donde se necesita un asistente que no bloquee consultas tecnicas legitimas (por ejemplo, analisis de vulnerabilidades en un laboratorio autorizado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en Q2_K (2,8 GB de pesos), 4-5 GB en Q4_K_M (4,3 GB), 6 GB en Q6_K (5,8 GB), 8 GB en Q8_0 (7,4 GB) y 14 GB en f16 (13,9 GB). Hay que sumar el espacio para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones altas; A100 o H100 no son necesarias para un modelo de 7 B.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs con 4 GB hasta f16 en GPUs con 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa; para ellos habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| deepseek-llm-7b-chat-abliterated-GGUF (este) | 6,9 B | no disponible | other (gate) | GGUF | Abliterado, solo ingles |
| richardyoung/deepseek-llm-7b-chat-abliterated | 6,9 B | no disponible | other (gate) | safetensors | Modelo base del que se cuantiza este |
| DeepSeek LLM 7B Chat (original) | 6,9 B | 4.096 tokens | DeepSeek License | safetensors | Modelo alineado con rechazos |
| Llama 3.1 8B Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa alineada, contexto mucho mayor |

La comparativa con modelos abliterados de otros tamanos (por ejemplo variantes de Llama 3 8B abliteradas) no esta disponible en la informacion proporcionada. La principal diferencia frente al DeepSeek LLM 7B Chat original es la eliminacion de rechazos y la disponibilidad en GGUF; frente a Llama 3.1 8B Instruct, este modelo ofrece contexto mucho menor y solo ingles, pero carece de filtros de seguridad.

## Limitaciones y advertencias

- Modelo sin alineacion de seguridad: responde a practicamente cualquier peticion, incluido contenido danino, por lo que no debe desplegarse en atencion al cliente ni en produccion abierta al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion: al ser un modelo de 7 B y haber sido modificado, la fidelidad factual puede degradarse respecto al original.
- Solo ingles: la model card declara unicamente el idioma ingles; el rendimiento en castellano no esta garantizado.
- Contexto limitado: no se documenta la ventana exacta en la informacion disponible; el DeepSeek LLM 7B Chat original usa 4.096 tokens, insuficiente para tareas de contexto largo.
- Licencia "other" con gate: el modelo base exige solicitud de acceso y declaracion de uso (investigacion de seguridad, red-teaming, docencia, experimentacion personal). El uso comercial no esta garantizado y requiere revisar los terminos del autor original.
- Sin soporte documentado de tool calling, agentes ni vision: no es adecuado para pipelines de agentes complejos.
- Sesgos: hereda los sesgos del corpus de entrenamiento del DeepSeek LLM 7B, mayoritariamente ingles y chino, y la abliteration puede amplificar respuestas estereotipadas o extremas.
- Repo de gran tamano (61,7 GB) por incluir todas las cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/deepseek-llm-7b-chat-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/richardyoung/deepseek-llm-7b-chat-abliterated
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/deepseek-llm-7b-chat-abliterated-i1-GGUF
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#deepseek-llm-7b-chat-abliterated-GGUF
- CV del autor del modelo abliterado: https://cv.deepneuro.ai
- Perfil de Hugging Face del autor: https://huggingface.co/richardyoung
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
