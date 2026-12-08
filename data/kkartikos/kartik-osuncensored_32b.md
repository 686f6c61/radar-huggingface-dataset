# KKartikos/Kartik-OSuncensored_32b

## Resumen

Kartik-OSuncensored_32b (comercializado como KARTIK OS 32B) es una distribución en formato GGUF de un modelo conversacional de 32B parámetros derivado de la familia Qwen3. Lo publica el usuario KKartikos en Hugging Face y se presenta como un proyecto de un solo archivo (`KARTIK_OS_Model.gguf`, 15,97 GB) pensado para ejecución local con llama.cpp. No es un modelo entrenado desde cero: es una cuantización empaquetada de `huihui-ai/Qwen3-32B-abliterated`, que a su vez es una variante "abliterated" (con los mecanismos de rechazo suprimidos) de `Qwen/Qwen3-32B`.

El modelo resuelve el problema de desplegar un LLM de 32B en hardware propio sin necesidad de infraestructura de servido: un único archivo GGUF, compatible con llama.cpp y llama-cpp-python, con un notebook de arranque que detecta el entorno (Colab, Kaggle o local) y gestiona la descarga. La arquitectura interna es la de Qwen3 (identificada como `qwen3` en la cabecera GGUF), con 32.762.123.264 parámetros totales según los safetensors del modelo base.

Es relevante ahora por dos motivos: por un lado, ofrece una vía de bajo roce para probar un modelo de 32B en local; por otro, su naturaleza "abliterated" implica que las salvaguardas conversacionales han sido deliberadamente atenuadas, lo que condiciona fuertemente su uso en producción. La licencia es mixta: documentación bajo Apache-2.0 y pesos sujetos a un aviso de terceros que remite a los términos de los modelos upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (identificada como `qwen3` en la cabecera GGUF) |
| Parámetros totales | 32.762.123.264 (32,76B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 40.960 tokens según metadatos del GGUF |
| Tipos de cuantización | GGUF cuantizado (el repo distribuye un único archivo de 15,97 GB; el nivel exacto de quant no se especifica en la información disponible) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3, sin listado explícito en la model card) |
| Licencia | Apache-2.0 con aviso de terceros (`apache-2.0-with-third-party-notice`); los pesos remiten a los términos de huihui-ai/Qwen3-32B-abliterated y Qwen/Qwen3-32B |
| Formato de pesos | GGUF (`KARTIK_OS_Model.gguf`); el modelo base original usa safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B: un transformer denso de 32,76B parámetros. Sobre esa base, `huihui-ai/Qwen3-32B-abliterated` aplica la técnica de "abliteration", que consiste en identificar y suprimir la dirección de activación asociada al rechazo en el espacio latente del modelo, de modo que el modelo deja de negarse a responder a determinadas peticiones. KKartikos no aporta información sobre un entrenamiento adicional propio: su contribución es el empaquetado en GGUF y la infraestructura de despliegue (notebook, guías de instalación y hardware).

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detalla la innovación técnica del Qwen3 base (por ejemplo, modos de razonamiento o decodificación) más allá de lo que hereda. La model card se limita a indicar el linaje y las instrucciones de uso con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con un contexto declarado de hasta 40.960 tokens.
- Razonamiento y respuesta a instrucciones heredados de Qwen3-32B, si bien la model card no detalla capacidades específicas.
- Ejecución local mediante llama.cpp y llama-cpp-python, con offload total o parcial a GPU (`n_gpu_layers`).
- Interfaz de chat integrada en el notebook distribuido (Colab, Kaggle o entorno local).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline de text-generation.
- Capacidades multilingües: no disponibles de forma explícita en la información; se asumen las del modelo base.
- Capacidades de código, matemáticas, tool calling o visión: no documentadas en la model card de esta distribución.
- Modo "sin censura" (abliterated): responde a peticiones que el modelo original rechazaría, por diseño.

## Casos de uso

- Chat local en estación de trabajo: cargar el GGUF con llama.cpp y mantener conversaciones multi-turno con contexto de hasta 40K tokens, aprovechando el offload a GPU para reducir latencia.
- Prototipado rápido en Google Colab o Kaggle: el notebook incluido detecta el entorno, descarga solo el archivo elegido y abre una interfaz de chat, lo que permite evaluar el modelo sin montar infraestructura.
- Experimentación en investigación sobre alineación y rechazo: al ser una variante abliterated, sirve para estudiar cómo cambia el comportamiento del modelo al suprimir la dirección de rechazo, comparándolo con Qwen3-32B original.
- Generación de texto creativo sin filtros: escritura de ficción, guiones o contenido narrativo donde las salvaguardas del modelo base resultan limitantes, en un entorno controlado y local.
- Asistente personal offline: despliegue en una máquina con ~20 GB de memoria disponible (según la guía del autor) para tareas de redacción, resumen y lluvia de ideas sin enviar datos a la nube.
- Evaluación comparativa de cuantizaciones GGUF: usar el archivo como referencia para medir throughput y calidad frente a otras quants del mismo modelo base en hardware consumer.
- Integración en pipelines de Python: mediante `llama_cpp.Llama` con `create_chat_completion`, se puede incorporar en scripts de procesamiento por lotes o herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor propone planificar ~20 GB (tamaño del archivo de 15,97 GB más un 25% de margen); no son cifras medidas en un dispositivo concreto.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU de 24 GB (RTX 3090, RTX 4090) permite offload completo con margen; A100/H100 de 40-80 GB dan holgura para contextos largos.
- ¿Cabe en GPU consumer? Sí, en tarjetas de 24 GB con offload total; en GPUs de 12-16 GB requeriría offload parcial y apoyo en RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python, y el notebook incluido para Colab/Kaggle. La Hosted Inference API no es aplicable a este repositorio solo-GGUF.
- Latencia y throughput: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Kartik-OSuncensored_32b | 32,76B | 40.960 | GGUF | Apache-2.0 con aviso de terceros | Variante abliterated empaquetada por KKartikos |
| huihui-ai/Qwen3-32B-abliterated | 32,76B | No disponible | safetensors | Según upstream | Modelo base directo de esta distribución |
| Qwen/Qwen3-32B | 32,76B | No disponible | safetensors | Apache-2.0 (Qwen) | Modelo original con salvaguardas intactas |
| Orion 32B (KKartikos) | 32B | No disponible | GGUF | No disponible | Otra distribución GGUF del mismo autor para chat local |

La comparación con alternativas de otros autores (por ejemplo, Llama 3.3 70B o Mistral Large) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": las salvaguardas de rechazo han sido suprimidas, por lo que puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo elevado de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de error; al ser una variante modificada, el comportamiento puede desviarse del Qwen3 original.
- Licencia compleja: los pesos están sujetos a un aviso de terceros que remite a los términos de huihui-ai y Qwen. Antes de redistribuir o usar comercialmente hay que revisar las condiciones upstream; la Apache-2.0 cubre solo la documentación del proyecto.
- Idiomas soportados no declarados explícitamente: el rendimiento multilingüe no está verificado para esta distribución.
- Nivel de cuantización no especificado: la model card no indica el tipo exacto de quant del GGUF, lo que dificulta estimar la pérdida de calidad frente al modelo base en safetensors.
- Contexto de 40.960 tokens declarado en metadatos, pero el autor sugiere `-c 8192` en los ejemplos; usar el máximo requiere memoria adicional considerable.
- Sin benchmarks publicados: no hay evidencia medida de rendimiento ni de calidad frente a alternativas.
- Repositorio con pocas descargas (472) y likes (2): proyecto de nicho, sin garantías de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b
- Modelo base: https://huggingface.co/huihui-ai/Qwen3-32B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3-32B
- Notebook: https://huggingface.co/KKartikos/Kartik-OSuncensored_32b/blob/main/notebook.ipynb
- Guía de instalación: docs/INSTALLATION.md (en el repositorio)
- Guía de hardware: docs/HARDWARE.md (en el repositorio)
- Perfil del autor: https://huggingface.co/KKartikos
- AI Hub Space: https://huggingface.co/spaces/KKartikos/Nhgygg
- Otros modelos del autor: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS · https://huggingface.co/KKartikos/NEXORA-Next-80B · https://huggingface.co/KKartikos/OpenAI-ChatGPT-Orion-32B
