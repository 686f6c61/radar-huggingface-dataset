# 0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix-gguf

## Resumen

Ministral-3-8B-Instruct-2512-abliterix-gguf es una cuantizacion en formato GGUF del modelo 0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix, una variante "abliterated" (sin las capas de rechazo habituales) del modelo Ministral 3 de 8B parametros de Mistral AI, publicada por el usuario 0xA50C1A1. El modelo resuelve el problema de disponer de un asistente conversacional de 8B parametros con pesos abiertos que puede ejecutarse en hardware de consumo mediante llama.cpp, y que ha sido modificado para eliminar los mecanismos de rechazo del modelo original. Es relevante porque combina un tamano manejable (8.490 millones de parametros), licencia Apache 2.0 y soporte multimodal (proyector de vision incluido), lo que facilita su despliegue local sin restricciones de uso comercial.

La publicacion incluye tres variantes de cuantizacion: Q4_K_L (5,6 GB), NVFP4/FP8 (6,4 GB) y un proyector de vision Q8_0 (469 MB). Los embeddings de tokens y las capas de salida se mantienen en Q8_0 para preservar calidad, segun indica el autor. El repositorio tiene 12,5 GB y acumula 945 descargas desde su creacion el 28 de noviembre de 2026.

No se dispone de informacion sobre la composicion exacta del dataset de entrenamiento, el proceso de abliteration aplicado ni los idiomas soportados, ya que la model card se limita a listar los ficheros GGUF y las etiquetas del repositorio. La ficha siguiente refleja unicamente los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Ministral 3 de Mistral AI; detalles no disponibles) |
| Parametros totales | 8.490.033.356 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_L (5,6 GB), NVFP4/FP8 (6,4 GB), proyector de vision Q8_0 (469 MB); embeddings y capas de salida en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Ministral-3-8B-Instruct-2512, un transformer de 8.490 millones de parametros desarrollado por Mistral AI, del que no se dispone de detalles sobre numero de capas, dimensiones ocultas ni mecanismos de atencion en la informacion proporcionada. La variante abliterix ha sido modificada mediante la tecnica de abliteration, que identifica y elimina las direcciones de activacion responsables de los rechazos en el modelo original, dando como resultado un modelo "uncensored". No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GGUF ha sido generada para su uso con llama.cpp. El autor mantiene los embeddings de tokens y las capas de salida en Q8_0 para reducir la perdida de calidad en las cuantizaciones mas agresivas (Q4_K_L). Se incluye un proyector de vision independiente en Q8_0, lo que indica que el modelo base conserva capacidades multimodales de entrada de imagen. No se dispone de informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Procesamiento de imagenes mediante el proyector de vision incluido (Q8_0), lo que permite entrada multimodal.
- Capacidad de "uncensored": el proceso de abliteration elimina los rechazos del modelo original, permitiendo generar contenido que el modelo base rechazaria.
- Compatibilidad con llama.cpp y endpoints compatibles (segun los tags del repositorio).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con llama.cpp gracias a sus cuantizaciones de 5,6-6,4 GB, gestionando conversaciones multi-turno sin depender de servicios en la nube.
- Procesamiento de documentos con imagenes: el proyector de vision Q8_0 permite pasar capturas, diagramas o documentos escaneados al modelo para extraer informacion o responder preguntas sobre ellos.
- Generacion de contenido sin restricciones de filtrado: al ser un modelo abliterated, es adecuado para tareas creativas o de investigacion donde los rechazos del modelo original resultan un obstaculo (ficcion, analisis de contenido sensible, red teaming).
- Investigacion sobre seguridad y alineacion: la variante abliterix permite estudiar el comportamiento de un modelo sin capas de rechazo frente al original, comparando respuestas y midiendo el efecto de la abliteration.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con pesos Apache 2.0, los datos no salen del equipo, lo que encaja en sectores regulados.
- Prototipado rapido de aplicaciones conversacionales: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en productos comerciales sin las restricciones de otras licencias de modelos abiertos.
- Fine-tuning posterior sobre el modelo base: la variante abliterix puede servir como punto de partida para ajustes especificos de dominio sin las limitaciones de rechazo del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB con Q4_K_L, 6,4 GB con NVFP4/FP8, mas el proyector de vision (469 MB) si se usa entrada multimodal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_L (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070); 12 GB o mas para mayor comodidad con contexto largo (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); A100 o H100 para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de GPU con 8 GB o mas para la cuantizacion Q4_K_L. Tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), endpoints compatibles segun los tags del repositorio. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512-abliterix-gguf | 8,49B | no disponible | Apache 2.0 | GGUF | Variante abliterated con vision |
| Ministral-3-8B-Instruct-2512 (base) | 8,49B | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | safetensors, GGUF | Alternativa de tamano similar, sin vision |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0, sin vision |

La comparativa se limita a datos publicos de los modelos alternativos; no se dispone de resultados de benchmarks del modelo evaluado que permitan comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- El proceso de abliteration elimina los rechazos del modelo original, lo que puede dar lugar a contenido ofensivo, inseguro o legalmente problematico; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de 8B parametros; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- No se especifican los idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo derivado no ofrece garantias sobre el comportamiento del modelo abliterated.
- El modelo base Ministral 3 puede tener terminos adicionales de Mistral AI que conviene revisar antes de un despliegue comercial, aunque la licencia declarada en este repositorio es Apache 2.0.
- La cuantizacion Q4_K_L introduce perdida de precision respecto al modelo en safetensors; para tareas sensibles se recomienda NVFP4/FP8 o el modelo base sin cuantizar.
- No hay informacion sobre el proceso de entrenamiento ni sobre posibles sesgos introducidos por la abliteration.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix-gguf
- Modelo base (abliterix): https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix
- GGUF Q4_K_L: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-8B-Instruct-2512-abliterix-Q4_K_L.gguf
- GGUF NVFP4/FP8: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-8B-Instruct-2512-abliterix-nvfp4.gguf
- Proyector de vision Q8_0: https://huggingface.co/0xA50C1A1/Ministral-3-8B-Instruct-2512-abliterix-gguf/resolve/main/Ministral-3-8B-Instruct-2512-abliterix-mmproj-Q8_0.gguf
