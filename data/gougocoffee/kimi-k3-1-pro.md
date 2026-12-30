# gougocoffee/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo y orientado a agentes, desarrollado por Moonshot AI y publicado en abierto mediante la cuenta de espejo `gougocoffee`. Es el primer modelo de la serie K3.1 y se presenta como el modelo de clase 3T más capaz de la compañía hasta la fecha. Parte de Kimi K3 y se ha entrenado con posentrenamiento de aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, con mejoras destacadas en programación, creación 3D, investigación financiera y precisión fáctica.

Arquitectónicamente es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, 93 capas y una ventana de contexto de un millón de tokens. La composición de atención combina 69 capas KDA y 24 capas Gated DSA, con 896 expertos de los que se seleccionan 16 por token, más 2 expertos compartidos. El pipeline declarado es `image-text-to-text`, por lo que el modelo procesa entrada de imagen y texto y genera texto.

Su relevancia reside en la combinación de escala (2,8T), contexto de 1M tokens, multimodalidad nativa y un conjunto muy amplio de expertos con un 3,7 % de parámetros activados, lo que reduce el coste de inferencia por token frente a una alternativa densa equivalente. El repositorio ocupa 1561,4 GB y el recuento de parámetros disponible no está verificado por el alcance, por lo que conviene tratar las cifras de tamaño como declaradas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8T (declarados por la model card) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit (tag `8-bit`); compatibilidad con `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | `other` con `license_name: kimi-k3.1-pro` (denominada license kimi-k3.1-pro) |
| Formato de pesos | safetensors (repo 1561,4 GB), integracion transformers con `custom_code` |

Detalle adicional de arquitectura: 93 capas, 1 capa densa, dimensión de atención 7168, 96 cabezas de atención, dimensión de cabeza de índice DSA 128 con 32 cabezas de índice y top-K de índice DSA de 2048, dimensión MoE latente 3584, dimensión oculta MoE de 3072 por experto, 896 expertos, 16 expertos seleccionados por token, 2 expertos compartidos y vocabulario de 160.000 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con enrutamiento disperso. Cada una de las 93 capas usa atención, salvo una capa densa; las capas de atención se reparten entre bloques KDA y bloques Gated DSA con un índice disperso de top-K 2048, un mecanismo de atención dispersa que permite manejar secuencias de hasta un millón de tokens sin un coste cuadrático por token. El bloque MoE opera en espacio latente de 3584 dimensiones, con 896 expertos de 3072 dimensiones ocultas, 16 seleccionados por token y 2 expertos compartidos siempre activos, lo que da una ratio de activación de aproximadamente el 3,7 % de los parámetros. Las 96 cabezas de atención apuntan a una dimensión de 7168.

El entrenamiento se describe como poseentrenamiento desde Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, sin desglose publicado del número de tokens de pretraining, composición del dataset ni de los volúmenes de datos por dominio. La model card no informa de técnicas concretas de alineación como RLHF o DPO, ni de métodos auxiliares como decodificación especulativa. Las innovaciones que sí se explicitan son la combinación híbrida KDA y Gated DSA con índice disperso top-K, la dimensión MoE latente reducida, la multimodalidad nativa y el contexto efectivo de un millón de tokens.

## Capacidades

- Generación de texto y razonamiento multi-paso: modelo de chat conversacional con postentrenamiento en cientos de dominios.
- Programación y desarrollo de software: la model card destaca mejoras sustanciales en tareas de código.
- Creación 3D: capacidad destacada explícitamente entre las mejoras de la versión K3.1 Pro.
- Investigación financiera: dominio citado como mejora principal, orientado a análisis y síntesis de información financiera.
- Precisión fáctica: mejora declarada en corrección de hechos.
- Multimodalidad nativa de imagen y texto: pipeline `image-text-to-text`, con entrada de imágenes junto con texto.
- Capacidades agénticas: el modelo se describe como "agentic model", orientado a ejecución de tareas y uso de herramientas en entornos interactivos.
- Contexto largo de hasta 1M tokens: adecuado para documentos extensos, repositorios y sesiones de agente prolongadas.
- Soporte de API compatible con endpoints: tags `endpoints_compatible` y `conversational`.
- Idiomas concretos: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (thinking), audio u otras modalidades: no disponibles en la información proporcionada.
- Tool calling / function calling: no se documenta de forma explícita en la información disponible; sí aparece la orientación agéntica general.

## Casos de uso

- **Asistentes de programación sobre repositorios completos**: con 1M tokens de contexto el modelo puede cargar un subsistema de código completo junto con su documentación e historial de cambios y generar refactorizaciones o revisiones que tienen en cuenta dependencias cruzadas, algo inviable con ventanas convencionales de 128K o 256K.
- **Agentes autónomos de larga duración**: las sesiones de agente que acumulan observaciones, llamadas a herramientas y resultados intermedios crecen rápido; la ventana de 1M tokens evita truncados y compactaciones agresivas del estado de la tarea.
- **Análisis de documentación financiera**: informes anuales, prospectos y transcripciones de resultados ocupan cientos de miles de tokens; el modelo, con mejoras declaradas precisión fáctica e investigación financiera, permite extracción de datos y comparación entre ejercicios en una sola pasada.
- **Atención al cliente multimodal multi-turno**: la entrada `image-text-to-text` permite que el usuario adjunte capturas o fotos de producto o de errores, y el contexto largo mantiene el historial de casos previos del cliente.
- **Generación y edición asistida de escenas 3D**: la model card cita mejoras en creación 3D; el modelo puede actuar como capa de razonamiento que traduce descripciones o imágenes a especificaciones de escena o scripts para herramientas de modelado.
- **Procesamiento de bases de conocimiento internas**: ingesta de manuales, contratos o normativa que superan el millón de tokens por lotes agregados y generación de respuestas con trazabilidad sobre el documento fuente.
- **Investigación y revisión de artículos científicos**: carga de un artículo completo con apéndices, figuras descritas y material suplementario para síntesis y detección de inconsistencias entre resultados y conclusiones.
- **Generación de código en pipelines de CI/CD**: revisión automática de diferencias y propuesta de parches condicionados al contexto del repositorio y del registro de fallos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona mejoras cualitativas en programación, creación 3D, investigación financiera, precisión fáctica y capacidades agénticas respecto a Kimi K3, pero no incluye cifras de MMLU, HumanEval, GSM8K, SWE-bench ni de ningún otro conjunto de evaluación en los datos proporcionados.

## Requisitos de hardware

- **Tamaño del repositorio**: 1561,4 GB, lo que marca el orden de magnitud mínimo de almacenamiento necesario para alojar los pesos completos en safetensors.
- **VRAM para inferencia en 8 bits**: con 2,8T de parámetros y cuantización de 8 bits, los pesos ocupan aproximadamente 2,8 TB, de modo que la inferencia requiere un clúster multi-nodo; no se dispone de mediciones exactas de VRAM en la información proporcionada.
- **GPU recomendadas**: no disponibles explícitamente; por tamaño, el despliegue realista pasa por nodos con GPUs de centro de datos (H100/H200 de 80-141 GB o A100 de 80 GB) agregadas en varios nodos, ya que ninguna GPU individual puede alojar los pesos.
- **GPU de consumo**: no cabe en ninguna GPU consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) ni en configuraciones de escritorio con memoria unificada; la cuantización a 4 bits seguiría requiriendo alrededor de 1,4 TB de memoria.
- **Opciones de despliegue**: el repositorio se distribuye para `transformers` con `custom_code` y usa `compressed-tensors`, lo que orienta el despliegue a servidores que soporten ese formato (por ejemplo vLLM con soporte de compressed-tensors). No hay confirmación en la información disponibles de soporte en llama.cpp, Ollama o TGI. Existe además una API gestionada de Moonshot AI con quickstart propio.
- **Latencia y throughput**: no disponibles en la información proporcionada. Cualquier cálculo debe partir de los 104B de parámetros activos por token, no de los 2,8T totales.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Modalidad | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T (MoE) | 104B | 1M | Texto e imagen | license kimi-k3.1-pro (`other`) | no disponible |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | no disponible | citado como base de partida del K3.1 |
| Alternativas MoE de clase ~1T | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos verificables de modelos competidores de la misma clase en la información disponible, por lo que la comparativa cuantitativa queda limitada al propio modelo y a la referencia a Kimi K3 como antecesor directo. Tampoco hay cifras de benchmarks que permitan situar al modelo frente a alternativas abiertas de tamaño comparable.

## Limitaciones y advertencias

- **Recuento de parámetros sin verificar**: la información proporcionada advierte de que el recuento de parámetros no está verificado por el alcance; las cifras de 2,8T y 104B proceden de la model card y no de una auditoría independiente. Planifica el hardware con esa reserva.
- **Licencia no comercialmente aclarada**: la licencia aparece como `other` con nombre `kimi-k3.1-pro`, sin texto de condiciones en la información disponible. Antes de usar el modelo en producción es obligatorio revisar el archivo LICENSE del repositorio para conocer restricciones de uso comercial, atribución y redistribución.
- **Repositorio espejo**: el ID `gougocoffee/Kimi-K3.1-Pro` no es la cuenta oficial de Moonshot AI y presenta 0 descargas y 0 likes en el momento de la consulta. Conviene cotejar la integridad de los pesos con el repositorio oficial antes de desplegar.
- **Idiomas no declarados**: no se especifica la lista de idiomas soportados ni el nivel de rendimiento en castellano; es necesario evaluarlo empíricamente antes de usarlo en producción en español.
- **Riesgo de alucinación**: como en cualquier modelo generativo de gran escala, existe riesgo de afirmaciones plausibles pero falsas, especialmente en tareas de investigación financiera y precisión fáctica, que precisamente se citan como áreas de mejora. Aplíquese verificación con fuentes y trazabilidad.
- **Escala prohibitiva**: con unos 1561 GB de pesos, el modelo no es desplegable en infraestructura de un solo servidor ni en GPU de consumo; queda restringido a clústeres o a la API gestionada del proveedor.
- **Sesgos**: no hay información sobre evaluación de sesgos ni de comportamiento diferencial por grupo demográfico en los datos disponibles.
- **Formato de despliegue restrictivo**: el requisito de `custom_code` y `compressed-tensors` obliga a versiones de librerías y servidores compatibles, lo que añade riesgo de rupturas en actualizaciones.
- **Contexto de 1M tokens**: el uso máximo efectivo puede degradarse en tareas de recuperación de información en posiciones intermedias; no se han publicado evaluaciones de captura de contexto largo.
- **Caveat de licencia y de citación de marcas**: la model card reutiliza logotipos y enlaces de Kimi y Moonshot AI; el modelo se publica bajo `license: other` y no está claro en la información disponible si el autor del espejo tiene relación con Moonshot AI.

## Enlaces

- Hugging Face (espejo consultado): https://huggingface.co/gougocoffee/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Archivo de licencia referenciado: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Página corporativa de Moonshot AI: https://www.moonshot.ai
- Discord: https://discord.gg/TYU2fdJykW
- X/Twitter: https://twitter.com/kimi_moonshot
- ModelScope: https://modelscope.cn/organization/moonshotai
