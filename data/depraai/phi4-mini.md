# DepraAI/phi4-mini

## Resumen

DepraAI/phi4-mini es un espejo (mirror) no modificado del modelo Phi-4-mini-instruct de Microsoft en cuantizacion GGUF Q4_K_M, publicado por el usuario DepraAI bajo la etiqueta "bekai" para que la aplicacion BekAI pueda descargarlo. El repositorio no contiene pesos propios ni ajustes: segun la model card, los archivos son copia byte a byte del repositorio unsloth/Phi-4-mini-instruct-GGUF, con SHA256 identico al original.

El modelo subyacente es Phi-4-mini-instruct, un transformer denso de 3.836.021.856 parametros (aproximadamente 3,8B) entrenado por Microsoft, orientado a instrucciones, razonamiento y codigo en un formato compacto apto para GPUs de consumo. El repositorio ocupa 2,5 GB y contiene un unico archivo GGUF cuantizado en Q4_K_M de 2.491.874.272 bytes.

Su relevancia practica es limitada como publicacion original: se trata de una copia de conveniencia con 14 descargas y 0 likes, creada en diciembre de 2026. Para evaluar el modelo conviene acudir a la fuente original (Microsoft y unsloth), ya que este repositorio no anade documentacion tecnica, benchmarks ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini-instruct); detalles de capas y atencion no disponibles en este repositorio |
| Parametros totales | 3.836.021.856 (aproximadamente 3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo incluido) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo: el repositorio es un espejo de un archivo GGUF y la model card se limita a documentar la correspondencia SHA256 con el original. Por los metadatos del Hub se confirma que se trata de un modelo denso de 3.836.021.856 parametros, coherente con la familia Phi-4-mini de Microsoft, pero no se proporcionan datos sobre numero de capas, dimension de atencion, ventana de contexto nativa ni mecanismos de atencion concretos.

Tampoco hay informacion sobre el entrenamiento: no se indica el volumen de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica innovacion verificable en este repositorio es operativa: la cuantizacion Q4_K_M realizada por unsloth, que reduce los pesos a 2,49 GB manteniendo el formato GGUF para inferencia en llama.cpp y derivados. Cualquier detalle adicional debe consultarse en la model card original de Microsoft o en el repositorio de unsloth.

## Capacidades

- Generacion de texto conversacional en formato instruct, segun la etiqueta "conversational" del Hub.
- Razonamiento y resolucion de problemas de complejidad media, propia de la familia Phi-4-mini (no verificable con datos de este repositorio).
- Generacion y edicion de codigo, capacidad habitual de la familia Phi-4-mini (no documentada aqui).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere uso via Inference Endpoints del Hub.

## Casos de uso

- Asistente conversacional local en aplicaciones de escritorio o movil: el archivo GGUF Q4_K_M de 2,49 GB puede cargarse con llama.cpp u Ollama en equipos con 4-8 GB de RAM/VRAM, ofreciendo un chatbot instruct sin dependencia de la nube.
- Integracion en la aplicacion BekAI: el proposito declarado del repositorio es servir como fuente de descarga directa para esa aplicacion, que consume el GGUF sin modificaciones.
- Prototipado rapido de pipelines de generacion de texto: al ser un unico archivo GGUF con licencia MIT, permite montar demos en servidores modestos sin gestionar pesos en safetensors.
- Generacion de codigo en entornos con recursos limitados: un modelo de 3,8B cuantizado a 4 bits es adecuado para autocompletado y explicacion de fragmentos de codigo en portatiles con GPU consumer.
- Clasificacion y extraccion de informacion en lotes: el bajo coste de inferencia de un 3,8B Q4 permite procesar volumenes altos de texto para etiquetado, resumen o extraccion de entidades.
- Educacion y experimentacion: util como modelo base para practicas de cuantizacion, despliegue con llama.cpp y comparativas de rendimiento entre cuantizaciones.
- Uso como respaldo offline: al no requerir conexion, sirve para entornos air-gapped donde no se pueden descargar pesos de repositorios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el repositorio no aporta evaluaciones propias.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con la cuantizacion Q4_K_M incluida (archivo de 2,49 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tarjetas consumer como RTX 3050 8 GB, RTX 3060, RTX 4060 o RTX 4090 son suficientes; en datacenter, A100 o H100 funcionan pero estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; vLLM y TGI no son la via natural para este formato, aunque existen conversores.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| DepraAI/phi4-mini (este repo) | 3,8B | No disponible | MIT | GGUF Q4_K_M | Espejo no modificado de unsloth/Phi-4-mini-instruct-GGUF |
| unsloth/Phi-4-mini-instruct-GGUF | 3,8B | No disponible | MIT | GGUF (varias cuantizaciones) | Fuente original del archivo; incluye Q4_K_M, Q5_K_M, Q8_0, etc. |
| microsoft/Phi-4-mini-instruct | 3,8B | No disponible | MIT | Safetensors | Modelo original de Microsoft, pesos completos |
| Llama 3.2 3B Instruct | 3,2B | 128K (segun documentacion publica de Meta) | Llama 3.2 Community License | GGUF, safetensors | Alternativa de tamano similar con licencia no MIT |

La comparativa se limita a lo verificable: este repositorio es funcionalmente identico a unsloth/Phi-4-mini-instruct-GGUF en el archivo Q4_K_M, y deriva de microsoft/Phi-4-mini-instruct. No hay datos de rendimiento en la informacion proporcionada para comparar calidad.

## Limitaciones y advertencias

- Es un espejo, no una publicacion original: no anade mejoras, documentacion ni soporte; cualquier problema debe reportarse al repositorio original de unsloth o Microsoft.
- La model card esta en turco y solo documenta la copia; no contiene informacion tecnica util para evaluar el modelo.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido y no debe asumirse.
- No se declara la longitud de contexto; en produccion conviene verificar la ventana real en la documentacion de Microsoft antes de disenar prompts largos.
- Riesgo de alucinacion: inherente a modelos de 3,8B; no hay evaluaciones publicadas en este repositorio que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card original.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, al ser una copia, conviene conservar el aviso de copyright original.
- El SHA256 del archivo esta documentado en la model card, lo que permite verificar integridad antes de desplegar.
- El repositorio tiene 14 descargas y 0 likes, senal de que no es una fuente mantenida ni auditada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DepraAI/phi4-mini
- Fuente original del GGUF: https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF
- Archivo Q4_K_M original (commit 78eb92a46f): https://huggingface.co/unsloth/Phi-4-mini-instruct-GGUF/blob/78eb92a46fc37e6b524df991ed9aca9bc6aa7b80/Phi-4-mini-instruct-Q4_K_M.gguf
- Modelo original de Microsoft (referencia de la familia): https://huggingface.co/microsoft/Phi-4-mini-instruct
