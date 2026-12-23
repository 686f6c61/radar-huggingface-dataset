# memgraph/text2memgraph-1b

## Resumen

text2memgraph-1b es un modelo de 1.080 millones de parámetros especializado en traducción de lenguaje natural a Cypher para la base de datos de grafos Memgraph. Lo desarrolla Memgraph y se obtiene mediante un ajuste fino con LoRA sobre openbmb/MiniCPM5-1B, con el adaptador fusionado en los pesos finales. Su función es convertir una petición en lenguaje natural junto con un esquema de grafo en una única consulta Cypher válida, o bien responder en texto plano cuando la petición está fuera de dominio o el esquema no permite responderla.

El modelo se distribuye en dos formatos: pesos safetensors (2,2 GB) para transformers, vLLM y servidores GPU, y una cuantización GGUF Q4_K_M de 0,7 GB pensada para ejecutarse en CPU de portátil con llama.cpp. El repositorio ocupa 2,8 GB y la licencia es Apache 2.0. El soporte de idiomas declarado es únicamente inglés.

Se trata de una versión pública marcada explícitamente como trabajo en curso por el autor, por lo que su comportamiento y sus resultados pueden cambiar en futuras revisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: openbmb/MiniCPM5-1B) |
| Parametros totales | 1.080.632.832 (aproximadamente 1,08 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | GGUF Q4_K_M (0,7 GB); pesos completos en safetensors (2,2 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-1B, un transformer decoder-only de aproximadamente 1.080 millones de parámetros, y se ajusta mediante LoRA sobre el conjunto de datos memgraph/text2memgraph. El adaptador LoRA se fusiona posteriormente en los pesos, de modo que el artefacto publicado es un modelo denso estándar cargable con transformers sin necesidad de merge adicional.

El entrenamiento está orientado a una tarea muy concreta: dado un mensaje de sistema fijo, un esquema de grafo con etiquetas de nodo, propiedades tipadas y patrones de relación, y una petición del usuario, el modelo debe emitir una única consulta Cypher envuelta en etiquetas `<cypher>...</cypher>`, o bien una respuesta breve en texto plano si la petición no requiere consulta. La model card indica que el formato de prompt debe replicarse exactamente como en entrenamiento, incluyendo el mensaje de sistema y el bloque `Schema:` seguido de `Request:`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de consultas Cypher para Memgraph a partir de lenguaje natural y un esquema de grafo dado.
- Emisión de una única consulta por petición, delimitada por etiquetas `<cypher>`.
- Respuesta en texto plano cuando la petición está fuera de dominio o el esquema no permite responderla.
- Creación de nombres coherentes para nuevos tipos de datos cuando la base de datos está vacía o la petición crea entidades nuevas: etiquetas en PascalCase, propiedades en camelCase y tipos de relación en UPPER_SNAKE_CASE.
- Respeto del esquema proporcionado: el modelo está entrenado para usar solo etiquetas, tipos de relación y propiedades presentes en el esquema, y para reproducir literalmente los valores nombrados por el usuario.
- Generación determinista recomendada (greedy por defecto en transformers, `temperature: 0` en llama.cpp).
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Asistente de consultas sobre grafos en producción: el modelo recibe el esquema extraído de una instancia Memgraph en vivo y la pregunta del usuario, y devuelve la consulta Cypher lista para ejecutar. Es adecuado porque el formato de prompt está fijado y el modelo está entrenado específicamente para respetar el esquema.
- Integración en herramientas de BI y paneles internos: permite que usuarios no técnicos pregunten por relaciones entre entidades (por ejemplo, qué aplicaciones son alcanzables desde un dispositivo de red) sin escribir Cypher a mano.
- Generación de consultas de creación de datos: cuando el esquema está vacío o el usuario pide crear nuevas entidades, el modelo propone nombres consistentes con las convenciones indicadas (PascalCase, camelCase, UPPER_SNAKE_CASE), lo que facilita mantener un esquema homogéneo.
- Enrutado y filtrado de peticiones: al responder en texto plano cuando la petición no requiere consulta, el modelo puede actuar como primera capa de un chatbot que decide si debe ir a la base de datos o responder conversacionalmente.
- Despliegue en entornos con recursos limitados: la cuantización Q4_K_M de 0,7 GB se ejecuta en CPU de portátil con llama.cpp, lo que permite ofrecer un asistente de Cypher local sin GPU.
- Prototipado y evaluación de pipelines text-to-Cypher: al ser un modelo de 1 B con licencia Apache 2.0, sirve como base para experimentar con esquemas propios y comparar con modelos mayores antes de escalar.
- Servicio HTTP compatible con OpenAI: el ejemplo con `llama-server` expone `/v1/chat/completions`, lo que permite integrarlo en aplicaciones existentes sin adaptadores específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a su sección de resultados y advierte de que las cifras del blog post asociado corresponden a un modelo experimental distinto entrenado con otros datos y no son aplicables a esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia en safetensors: alrededor de 2,2 GB solo para pesos en precisión de almacenamiento, más overhead de activaciones y caché KV; con `device_map="auto"` puede ejecutarse en GPU consumer.
- GPU recomendadas: no se especifican en la model card. Por tamaño, el modelo cabe en cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) y en GPUs de servidor como A100 o H100.
- Ejecución en CPU: la cuantización GGUF Q4_K_M de 0,7 GB está pensada para CPU de portátil mediante llama.cpp.
- Opciones de despliegue: transformers (4.57.3 y 4.x), vLLM y otros servidores GPU para safetensors; llama.cpp y runtimes GGUF para CPU. El ejemplo oficial usa `llama-server -hf memgraph/text2memgraph-1b:Q4_K_M -c 8192 --port 8080`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: transformers 4.57.3 a 4.x puede mostrar un aviso sobre `fix_mistral_regex=True`; la model card indica que es un falso positivo y que no debe activarse el flag, ya que cambia la tokenización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| text2memgraph-1b | 1,08 B | no disponible | Text-to-Cypher para Memgraph | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| openbmb/MiniCPM5-1B | aproximadamente 1 B | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face |
| Alternativas text-to-Cypher de otros autores | no disponible | no disponible | Text-to-Cypher | no disponible | no disponible |

La única comparación directa documentada es con su modelo base, MiniCPM5-1B, del que hereda arquitectura y tokenizador y sobre el que se aplica el ajuste LoRA. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Versión marcada como trabajo en curso: el autor advierte de que el modelo cambiará y que los resultados publicados en su blog corresponden a otro modelo experimental.
- Solo inglés: el campo `language` declara únicamente `en`; no hay garantía de comportamiento en castellano u otros idiomas.
- Dependencia estricta del formato de prompt: el mensaje de sistema, el bloque `Schema:` y la línea `Request:` deben replicarse exactamente como en entrenamiento. La model card señala además que no deben incluirse marcadores de índice (`*`) en el esquema, aunque el prompt de sistema los mencione.
- Riesgo de alucinación en nombres de etiquetas, propiedades o valores: el modelo está entrenado para ceñirse al esquema, pero no se documentan tasas de error ni mecanismos de validación.
- Salida de una sola consulta: no está diseñado para generar múltiples consultas ni planes de ejecución complejos.
- Sin datos de benchmarks: no es posible evaluar su precisión frente a alternativas con cifras publicadas.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- Advertencia técnica de carga: el aviso de `fix_mistral_regex=True` en transformers 4.57.3 a 4.x es un falso positivo; activarlo altera la tokenización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/memgraph/text2memgraph-1b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/memgraph/text2memgraph
- Blog post del autor: https://memgraph.com/blog/small-language-model-text-to-cypher
- Web de Memgraph: https://memgraph.com
