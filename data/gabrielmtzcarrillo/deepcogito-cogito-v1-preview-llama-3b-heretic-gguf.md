# gabrielmtzcarrillo/deepcogito-cogito-v1-preview-llama-3B-heretic-gguf

## Resumen

Deepcogito Cogito v1 Preview Llama 3B Heretic GGUF es una conversión a formato GGUF del modelo deepcogito/cogito-v1-preview-llama-3B, que a su vez deriva de meta-llama/Llama-3.2-3B. El repositorio lo publica el usuario gabrielmtzcarrillo y su particularidad es que los pesos de origen fueron modificados localmente antes de la conversión, además de aplicar una variante "heretic" que en la práctica suele implicar un ajuste orientado a reducir rechazos excesivos del modelo base. El resultado es un modelo conversacional de 3.212.749.888 parámetros empaquetado en GGUF para inferencia local.

El interés práctico de esta ficha es doble. Por un lado, permite ejecutar un modelo de la familia Llama 3.2 en hardware de consumo mediante cuantización Q4_K_M o F16 con llama.cpp. Por otro, documenta un caso de redistribución de pesos modificados bajo la Llama 3.2 Community License, con las obligaciones de atribución que ello conlleva. No hay información pública sobre los detalles del ajuste "heretic" aplicado, ni sobre el dataset o el procedimiento seguido.

La relevancia es acotada: se trata de una variante comunitaria con 182 descargas y sin likes, sin benchmarks publicados ni model card detallada más allá de la procedencia y los ficheros incluidos. Debe evaluarse como un artefacto de inferencia local, no como un modelo de referencia para producción crítica sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B); detalles del ajuste heretic no disponibles |
| Parametros totales | 3.212.749.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B emplea 128K tokens, pero la modificacion local no garantiza su conservacion) |
| Tipos de cuantizacion | F16 y Q4_K_M (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (con Acceptable Use Policy) |
| Formato de pesos | GGUF (safetensors en el modelo base de origen) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con datos multilingües y ajuste por instrucciones. Sobre esa base, deepcogito publicó cogito-v1-preview-llama-3B, presumiblemente con un post-entrenamiento adicional, y el autor de este repositorio aplicó una modificación local de los pesos antes de la conversión a GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre la naturaleza exacta de la modificación "heretic" (habitualmente orientada a reducir la tasa de rechazos, pero sin confirmación en la model card). La conversión y cuantización se realizaron con llama.cpp en el commit 5f436dd, y la model card advierte explícitamente que los ficheros GGUF difieren de los pesos upstream tanto en formato como, en el caso de Q4_K_M, en cuantización, además de la modificación previa de los pesos.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del pipeline text-generation del modelo base.
- Razonamiento y respuesta a instrucciones, sujeto a la calidad del ajuste de cogito-v1-preview y a la modificación heretic aplicada.
- Ejecución local en CPU y GPU mediante llama.cpp y ecosistemas compatibles con GGUF.
- Compatibilidad declarada con endpoints (tag endpoints_compatible), lo que facilita su exposición mediante servidores de inferencia compatibles.
- Capacidades multilingües: no confirmadas en esta variante; el modelo base Llama 3.2 soporta varios idiomas, pero no hay datos específicos de esta conversión.
- Tool calling, function calling, agentes y modos de razonamiento explícito: no disponibles en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado local de asistentes conversacionales: con Q4_K_M el modelo cabe en GPU de consumo y permite iterar sobre prompts y flujos multi-turno sin coste de API, usando llama.cpp o servidores compatibles con GGUF.
- Evaluación de variantes "uncensored" o de baja tasa de rechazo: útil para investigar cómo afecta la modificación heretic al comportamiento del modelo en tareas de redacción abierta, comparándolo con el modelo base en el mismo hardware.
- Despliegue en entornos con conectividad limitada: al ser un fichero GGUF autocontenido, puede ejecutarse en estaciones de trabajo o dispositivos edge sin depender de servicios externos.
- Generación de texto en pipelines por lotes: tareas de resumen, reescritura o clasificación ligera donde el coste por token importa y la latencia no es crítica, aprovechando la cuantización Q4_K_M.
- Base para fine-tuning o experimentación con llama.cpp: el formato GGUF y el reducido tamaño permiten probar técnicas de decodificación, plantillas de chat y parámetros de muestreo con rapidez.
- Docencia y experimentación con licencias de modelos abiertos: sirve como caso práctico para estudiar las obligaciones de la Llama 3.2 Community License al redistribuir pesos derivados y modificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 2-2,5 GB de pesos más overhead de contexto y caché KV; F16 en torno a 6,5-7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M (RTX 3050, RTX 4060, RTX 3060); para F16 se recomienda 8 GB o más (RTX 4060 Ti, RTX 4070, A10, L4).
- Cabe en GPU de consumo: sí, tanto en Q4_K_M como en F16 en tarjetas de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio, y servidores compatibles con la API de OpenAI que acepten GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles; dependerán del hardware, la cuantización y la longitud de contexto. En una RTX 4060 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| deepcogito/cogito-v1-preview-llama-3B-heretic-gguf | 3,21B | No disponible | GGUF (F16, Q4_K_M) | Llama 3.2 Community | Pesos modificados localmente; sin benchmarks |
| deepcogito/cogito-v1-preview-llama-3B | 3,21B | No disponible | Safetensors | Llama 3.2 Community | Modelo base de esta conversión; sin modificación heretic |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Safetensors, GGUF oficial | Llama 3.2 Community | Referencia upstream; benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,09B | 32K | Safetensors, GGUF | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- No hay información pública sobre el dataset, el procedimiento ni los objetivos exactos de la modificación heretic; el comportamiento puede desviarse del modelo base de formas no documentadas.
- Riesgo de alucinación inherente a un modelo de 3B parámetros, especialmente en tareas de conocimiento factual y razonamiento multi-paso.
- La modificación orientada a reducir rechazos puede aumentar la probabilidad de generar contenido inapropiado o inseguro; requiere filtros y validación en producción.
- Sesgos conocidos del modelo base Llama 3.2 no mitigados de forma documentada en esta variante.
- Idiomas soportados no confirmados; el rendimiento fuera del inglés puede degradarse respecto al modelo original.
- Longitud de contexto no verificada tras la modificación de pesos; conviene validar empíricamente antes de asumir 128K tokens.
- La Llama 3.2 Community License impone obligaciones de atribución, aceptación de la Acceptable Use Policy y restricciones para usos prohibidos; revisar antes de uso comercial.
- Repositorio con muy poca tracción (182 descargas, 0 likes) y sin mantenimiento garantizado; no hay issues ni discusiones que permitan evaluar su fiabilidad.
- Solo se ofrecen F16 y Q4_K_M; no hay cuantizaciones intermedias (Q5, Q6, Q8) ni versiones para otros backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielmtzcarrillo/deepcogito-cogito-v1-preview-llama-3B-heretic-gguf
- Modelo base: https://huggingface.co/deepcogito/cogito-v1-preview-llama-3B
- Modelo upstream de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B
- Commit de llama.cpp usado para la conversión: https://github.com/ggml-org/llama.cpp/commit/5f436dddb440a288ee5611d7d1eca564a6aca9f4
- Licencia Llama 3.2: https://huggingface.co/gabrielmtzcarrillo/deepcogito-cogito-v1-preview-llama-3B-heretic-gguf/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/gabrielmtzcarrillo/deepcogito-cogito-v1-preview-llama-3B-heretic-gguf/blob/main/USE_POLICY.md
