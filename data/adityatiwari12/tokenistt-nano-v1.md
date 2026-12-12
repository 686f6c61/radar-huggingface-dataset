# adityatiwari12/tokenistt-nano-v1

## Resumen

Tokenistt Nano V1 es un perfil de despliegue local publicado por adityatiwari12 sobre los pesos de IBM Granite 4.0 Hybrid 350M Instruct. No se trata de un modelo entrenado desde cero: el archivo GGUF Q8_0 incluido es, según la model card, idéntico byte a byte a la release Q8_0 oficial de IBM, y lo que aporta el autor es un perfil de Ollama (Modelfile con plantilla de chat de Granite 4 y ventana de contexto configurada en 131.072 tokens) orientado a seleccionar contexto de repositorio y asistir en revisiones de estándares de código dentro del ecosistema Tokenistt.

El modelo subyacente es un transformer híbrido de IBM de 340.332.224 parámetros (aproximadamente 350M), pensado para ejecución en CPU y GPU de gama baja. Su interés práctico está en el tamaño: cabe en cualquier equipo y sirve como pieza de selección de contexto o clasificación dentro de un pipeline mayor, no como generador principal de código.

La relevancia de esta ficha es acotada: es una cuantización redistribuida con una configuración concreta de Ollama. Quien necesite el modelo real debe acudir a la release de IBM; quien quiera reproducir el flujo de Tokenistt puede usar este repositorio, que ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (IBM Granite 4.0 Hybrid), según modelo base |
| Parametros totales | 340.332.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el Modelfile de Ollama) |
| Tipos de cuantizacion | Q8_0 (GGUF); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `tokenistt-nano-v1-Q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a IBM Granite 4.0 Hybrid 350M Instruct, un transformer híbrido de aproximadamente 350M de parámetros. El autor no aporta detalles de entrenamiento: no indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Toda la información de entrenamiento y evaluación remite a la model card original de IBM.

La aportación propia de este repositorio no es de entrenamiento sino de configuración: un Modelfile de Ollama con la plantilla de chat de Granite 4, contexto de 131.072 tokens y temperatura 0. No hay ajuste fino ni modificación de pesos; el GGUF Q8_0 es idéntico al de IBM, verificable mediante el archivo `SHA256SUMS` incluido.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada de Granite 4.0 Hybrid 350M Instruct.
- Selección de contexto de repositorio: el perfil está diseñado para elegir qué fragmentos del proyecto se pasan al modelo principal.
- Asistencia en revisión de estándares de código (advisory coding-standards review), según la model card.
- Integración con Ollama mediante plantilla de chat y contexto largo configurado.
- Integración con la CLI de Tokenistt y su servidor MCP para recuperar memoria de proyecto, evidencia de grafo y convenciones del repositorio.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Selección de contexto en asistentes de código: el modelo recibe el inventario de ficheros y fragmentos de un repositorio y decide cuáles son relevantes para la consulta del usuario, aprovechando la ventana de 131.072 tokens configurada y su bajo coste de ejecución.
- Revisión de convenciones de código en local: con temperatura 0 y un prompt de sistema con las reglas del proyecto, se usa como revisor determinista que señala desviaciones de estilo antes de un commit.
- Prefiltro en pipelines de CI: al caber en CPU, puede ejecutarse en el propio runner para clasificar diffs y decidir si requieren revisión más profunda por un modelo mayor.
- Componente de un sistema multiagente vía MCP: la CLI de Tokenistt lo invoca para recuperar memoria de proyecto y evidencia de grafo, dejando la generación principal a un modelo de mayor tamaño.
- Clasificación y etiquetado de texto breve: tareas de categorización de issues, tickets o mensajes con latencia muy baja gracias a sus 350M de parámetros.
- Prototipado y pruebas de integración con Ollama: sirve para validar plantillas de chat, flujos de contexto largo y despliegues locales antes de escalar a modelos mayores de la familia Granite.
- Entornos con hardware muy limitado: despliegue en portátiles o dispositivos sin GPU para tareas de texto auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la card original de IBM Granite 4.0 Hybrid 350M para los datos de evaluación.

## Requisitos de hardware

- VRAM estimada: en torno a 0,4 GB para el archivo Q8_0 de 366 MB, más overhead de contexto; ejecutable en CPU sin GPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier GPU consumer con suficiente memoria libre (por ejemplo, GTX 1650, RTX 3060) e incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de memoria libre; también en Raspberry Pi y equipos similares.
- Opciones de despliegue: Ollama (soporte nativo mediante el Modelfile incluido), llama.cpp al ser GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; con 350M de parámetros y Q8_0 se espera una latencia baja en CPU, pero no hay cifras publicadas.
- Nota sobre contexto: aunque el Modelfile configura 131.072 tokens, la memoria necesaria crece con el contexto y el modelo base puede degradarse mucho antes de ese límite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tokenistt Nano V1 | 340M | 131.072 (configurado) | Apache 2.0 | GGUF Q8_0 | Perfil de Ollama sobre Granite 4.0 H 350M |
| IBM Granite 4.0 Hybrid 350M Instruct | 350M | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original; benchmarks en su model card |
| Qwen2.5-0.5B Instruct | 500M | 32.768 | Apache 2.0 | safetensors, GGUF | Alternativa de tamaño similar con buen soporte multilingüe |
| SmolLM2-360M Instruct | 360M | 8.192 | Apache 2.0 | safetensors, GGUF | Alternativa centrada en eficiencia en dispositivo |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: es una redistribución de pesos de IBM con una configuración de Ollama; cualquier limitación de Granite 4.0 Hybrid 350M aplica íntegramente.
- Con 350M de parámetros, la calidad en generación de código y razonamiento complejo es limitada; no debe usarse como generador principal en producción.
- Riesgo de alucinación alto en tareas abiertas y en contextos largos; la ventana de 131.072 tokens configurada no garantiza que el modelo aproveche esa longitud de forma fiable.
- Idiomas soportados no documentados en este repositorio; conviene consultar la card de IBM antes de usarlo en producción multilingüe.
- Sin datos de sesgos publicados en esta ficha; se remite a la documentación de IBM.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificarse la procedencia de los pesos con `SHA256SUMS`.
- El repositorio tiene muy poca tracción (0 likes, 371 descargas) y fue creado en diciembre de 2026; no hay garantía de mantenimiento.
- La integración con Tokenistt depende de la CLI y el servidor MCP del proyecto, cuyo soporte a largo plazo no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityatiwari12/tokenistt-nano-v1
- Versión Nano v1.1: https://huggingface.co/adityatiwari12/tokenistt-nano-v1.1
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-4.0-h-350m-GGUF
- Modelo Granite 4 en Ollama: https://ollama.com/library/granite4
- Repositorio Tokenistt (CLI y MCP): https://github.com/Complete-tokenistt/tokenistt/tree/ba1ca4a04aba8ad8cc373e60cfbd70501ba6c19a/models/tokenistt-nano-v1
