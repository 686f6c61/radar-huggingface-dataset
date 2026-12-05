# iwr-redmond/Qwen3.8-27B-Uncensored-Q4-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Q4-GGUF es una publicación de pesos cuantizados en formato GGUF subida por el usuario iwr-redmond, que combina tres elementos: la cuantización dinámica UD-Q4_K_XL del modelo Qwen3.8-27B generada por Unsloth, el parche de "abliteración" (eliminación de rechazos) de Huihui, y un conjunto de artefactos auxiliares para decodificación especulativa (un modelo draft DFlash2 y un proyector multimodal mmproj). No se trata de un modelo entrenado desde cero, sino de un empaquetado derivado de un modelo base de la familia Qwen.

El nombre comercial "27B" no se corresponde con el recuento real de parámetros almacenados en safetensors que reporta el repositorio: 1.924.404.480 parámetros (aproximadamente 1,9 mil millones), un dato que entra en contradicción directa con la denominación del modelo y que conviene tratar con cautela. El tamaño total del repositorio es de 21,1 GB, coherente con un modelo de mayor entidad y con la presencia de múltiples artefactos (pesos cuantizados, draft y proyector).

La relevancia de esta ficha es doble: por un lado, documenta un caso típico de redistribución comunitaria de pesos cuantizados con modificación de comportamiento (eliminación de rechazos); por otro, sirve de advertencia sobre la trazabilidad y la fiabilidad de los metadatos en publicaciones de terceros, donde el nombre del modelo, el recuento de parámetros y la licencia pueden no coincidir con el contenido real del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 1.924.404.480 segun safetensors; el nombre indica 27B (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth); draft en Q4_K_M; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos principales, draft y mmproj) |

## Arquitectura y entrenamiento

La informacion disponible no permite reconstruir la arquitectura interna del modelo base. Se trata de un derivado de Qwen3.8-27B, un transformer de la familia Qwen, pero la model card no detalla numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora componentes tipo MoE. Tampoco se especifican los datos de entrenamiento, el volumen de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO.

Lo que si documenta la publicacion es el proceso de derivacion. Primero se aplica la cuantizacion dinamica UD-Q4_K_XL de Unsloth sobre los pesos originales, una tecnica que asigna precision de forma no uniforme segun la sensibilidad de cada tensor. Despues se aplica el parche de abliteracion de Huihui, que modifica los pesos para reducir la probabilidad de respuestas de rechazo. Finalmente se anaden dos artefactos para el backend Gufo de Lemonade: un modelo draft DFlash2 en Q4_K_M para decodificacion especulativa y un proyector multimodal mmproj en BF16, lo que sugiere capacidades de vision en el modelo base. El autor indica explicitamente que la combinacion esta "currently untested".

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno (tag "conversational" en el repositorio).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen3.8-27B, si bien no se documentan evaluaciones.
- Capacidades multimodales potenciales: la inclusion de un proyector mmproj en BF16 apunta a soporte de entrada de imagenes, aunque no se detalla su alcance.
- Decodificacion especulativa mediante el modelo draft DFlash2, orientada a reducir latencia en el backend Gufo.
- Comportamiento sin rechazos (uncensored) por aplicacion del parche de abliteracion de Huihui.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Experimentacion con decodificacion especulativa: el repositorio incluye un draft DFlash2 y un proyector mmproj empaquetados para el backend Gufo de Lemonade, de modo que sirve como banco de pruebas para medir la ganancia de throughput de la decodificacion especulativa frente a la generacion estandar.
- Evaluacion de parches de abliteracion: util para investigadores que quieran medir el impacto del parche de Huihui sobre la tasa de rechazos, la calidad de las respuestas y la coherencia en dominios sensibles, siempre en entornos controlados.
- Despliegue local en hardware de gama media: al estar en GGUF Q4, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, lo que facilita prototipos de asistentes conversacionales sin infraestructura dedicada.
- Pruebas de pipelines multimodales: el proyector mmproj permite validar flujos de imagen mas texto en el backend Gufo, por ejemplo para descripcion de imagenes o respuesta a preguntas visuales.
- Investigacion sobre sesgos y seguridad: al tratarse de un modelo sin rechazos, es un caso de estudio para analizar como la eliminacion de mecanismos de negativa afecta a la generacion de contenido danino y a la fiabilidad factual.
- Comparacion de cuantizaciones: permite contrastar la calidad de UD-Q4_K_XL frente a otras cuantizaciones del mismo modelo base en tareas de generacion y razonamiento.
- Integracion en entornos de desarrollo con Lemonade: el comando documentado en la model card facilita incorporar el modelo a un stack local de asistentes con backend Gufo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 21,1 GB, pero ese total incluye pesos principales, draft y proyector. Para inferencia solo con los pesos Q4_K_XL, una estimacion razonable se situa en el rango de 16 a 20 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: no disponible. Por volumen de pesos, encajaria en GPUs con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4) y en soluciones de datacenter (A100, H100) con margen amplio.
- GPU consumer: previsiblemente si en RTX 4090 (24 GB) y modelos con 24 GB o mas; en GPUs de 16 GB requeriria offloading parcial a CPU o cuantizaciones mas agresivas.
- Opciones de despliegue: llama.cpp, Ollama y el backend Gufo de Lemonade, segun el comando documentado por el autor. vLLM y TGI no se mencionan y su compatibilidad con este empaquetado no esta confirmada.
- Latencia y throughput: no disponibles. La presencia del draft DFlash2 sugiere que el autor busca mejorar la latencia mediante decodificacion especulativa, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| iwr-redmond/Qwen3.8-27B-Uncensored-Q4-GGUF | 1,9B segun safetensors (nombre indica 27B) | no disponible | Apache 2.0 | GGUF | Parche de abliteracion, draft y mmproj incluidos; sin probar |
| unsloth/Qwen3.8-27B-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de la cuantizacion UD-Q4_K_XL |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF | no disponible | no disponible | no disponible | GGUF | Origen del parche de abliteracion |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Discrepancia grave de metadatos: el nombre indica 27B pero safetensors reporta 1.924.404.480 parametros. Cualquier decision de despliegue debe basarse en la verificacion directa de los ficheros, no en el nombre.
- El propio autor declara que la combinacion esta "currently untested"; no hay garantias de que el parche de abliteracion y la cuantizacion sean compatibles sin degradacion.
- El parche de abliteracion elimina mecanismos de rechazo, lo que incrementa el riesgo de contenido danino, ofensivo o ilegal y complica el cumplimiento de politicas de uso en productos comerciales.
- Riesgo elevado de alucinacion y de afirmaciones no verificadas, especialmente al haberse alterado los pesos del modelo base.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.
- No se especifica la longitud de contexto real, lo que impide planificar casos de uso con ventanas largas.
- La licencia Apache 2.0 se declara en el repositorio, pero la cadena de derivacion (modelo base, cuantizacion, parche) deberia revisarse para confirmar que los terminos se mantienen en todos los eslabones.
- La fecha de creacion del repositorio (2026-11-24) y el nombre del modelo base generan incertidumbre sobre la version exacta de Qwen subyacente.
- El tag endpoints_compatible no garantiza compatibilidad con la API de Hugging Face Inference Endpoints para este formato GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iwr-redmond/Qwen3.8-27B-Uncensored-Q4-GGUF
- Discusion de Unsloth sobre la cuantizacion dinamica: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/discussions/143
- Parche de abliteracion de Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/blob/main/patch-unsloth/README-patch-unsloth.md
