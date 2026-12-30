# Lottolabs/amail-receptionist-gemma4-12b-GGUF

## Resumen
AMail Receptionist Gemma 4 12B (GGUF) es una cuantización en formato GGUF del modelo Lottolabs/amail-receptionist-gemma4-12b, desarrollado por Lottolabs y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino de Gemma 4 12B IT orientado a tareas de recepción y triaje de correo electrónico ("Mailmaxxing / AMail") y a la defensa frente a prompt injection.

El modelo está pensado para ejecutarse de forma local ("localmaxxing"): el repositorio incluye una cuantización Q8_0 de 11,80 GiB (12,7 GB), lo que permite cargarlo en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090, o en Apple Silicon. Su propósito es actuar como asistente conversacional para clasificar, resumir y responder correos, manteniendo resistencia frente a intentos de inyección de instrucciones en el contenido del correo.

Los metadatos del Hub indican 11.907.350.576 parámetros en los pesos completos y descargas y likes registrados iguales a cero en el momento de la consulta, lo que refleja un lanzamiento muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.907.350.576 (aprox. 11,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa --ctx-size 4096) |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
No se dispone de información técnica detallada sobre la arquitectura interna más allá de que el modelo base es Gemma 4 12B IT. La model card indica que el ajuste fino se realizó con "Light SFT" (supervised fine-tuning ligero) seguido de GRPO (Group Relative Policy Optimization, un método de aprendizaje por refuerzo) para las tareas de triaje de AMail y defensa frente a prompt injection.

El objetivo declarado del entrenamiento es convertir el modelo base en un recepcionista especializado en correo: clasificar, priorizar y gestionar mensajes, y detectar o resistir instrucciones maliciosas embebidas en el contenido de los correos. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni detalles adicionales del proceso de RL.

## Capacidades
- Generación de texto conversacional en inglés y probablemente multilingüe (idiomas no declarados oficialmente).
- Triaje y clasificación de correo electrónico: categorización, priorización y resumen de mensajes.
- Defensa frente a prompt injection: el ajuste está orientado a detectar instrucciones maliciosas dentro de contenido externo.
- Adaptado a flujos de trabajo de tipo recepcionista automatizado (gestión de entradas, respuestas y enrutado).
- Compatible con endpoints (etiqueta "endpoints_compatible") y con el pipeline "conversational".
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada.

## Casos de uso
- **Triaje automático de bandeja de entrada**: el modelo puede clasificar y priorizar correos entrantes en un flujo local sin enviar datos a servicios en la nube, gracias a su ejecución mediante GGUF y llama-server.
- **Defensa frente a prompt injection en correos**: al procesar mensajes de remitentes no confiables, el modelo está ajustado para identificar instrucciones maliciosas e ignorarlas, útil en asistentes de correo que resumen o reenvían contenido.
- **Asistente de recepción local en PyMEs**: gestionar consultas y redirigir mensajes mediante una API local (llama-server en el puerto 8080), manteniendo los datos dentro de la infraestructura propia.
- **Resumen y redacción de respuestas de correo**: generar borradores de respuesta o resúmenes de hilos, integrándolo en clientes de correo o sistemas de ticketing.
- **Prototipado en estaciones de trabajo con GPU de consumo**: con la cuantización Q8_0 y una RTX 3090/4090 de 24 GB se puede desplegar el modelo localmente para pruebas sin coste de API.
- **Enrutado de mensajes en sistemas de soporte**: combinar la salida del modelo con reglas para asignar tickets a departamentos según el contenido del correo.
- **Evaluación de robustez en pipelines internos**: usar el modelo como componente de detección de contenido adversarial en correos o formularios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: la cuantización Q8_0 ocupa 11,80 GiB (12,7 GB); se recomienda una GPU de 24 GB para dejar margen a la ventana de contexto y el KV cache.
- **GPU recomendadas**: RTX 3090 o RTX 4090 (24 GB) según la propia model card; también Apple Silicon con memoria unificada suficiente.
- **¿Cabe en GPU de consumo?**: sí, en tarjetas de 24 GB de VRAM con la cuantización Q8_0. No se indica si cabe en GPUs de 16 GB o menos.
- **Opciones de despliegue**: llama.cpp / llama-server (ejemplo oficial con `-ngl 99 --ctx-size 4096 --port 8080`); otras herramientas compatibles con GGUF (por ejemplo Ollama o interfaces basadas en llama.cpp) no están confirmadas en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye datos comparativos frente a otros modelos de tamaño o propósito equivalente.

## Limitaciones y advertencias
- **Alucinación**: como todo modelo generativo de este tamaño, puede inventar contenido, especialmente al resumir correos o responder consultas ambiguas.
- **Datos incompletos**: no se especifican idiomas soportados ni arquitectura interna, lo que dificulta evaluar su comportamiento fuera del inglés o en contextos técnicos.
- **Ventana de contexto**: la documentación no declara la longitud máxima; el ejemplo usa 4096 tokens, por lo que hilos de correo largos pueden requerir estrategias de troceado.
- **Sesgos**: no hay información sobre sesgos conocidos; al derivar de Gemma 4 heredará las características y sesgos del modelo base.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar que las condiciones de Gemma 4 IT del modelo base sean compatibles con el uso previsto.
- **Madurez del lanzamiento**: 0 descargas y 0 likes en el momento de la consulta; no existen benchmarks públicos ni validaciones independientes.
- **Prompt injection**: aunque está ajustado para defenderse, no debe considerarse infalible; se recomienda combinar con filtros adicionales en producción.
- **Formato GGUF Q8_0**: es una cuantización de alta precisión; no se ofrecen versiones más agresivas (Q4, Q5) en el repositorio, lo que limita el despliegue en GPUs con menos VRAM.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/Lottolabs/amail-receptionist-gemma4-12b-GGUF
- Modelo base: https://huggingface.co/Lottolabs/amail-receptionist-gemma4-12b
- Repositorio Mailmaxxing: https://github.com/LottoLottoLotto/mailmaxxing
