# Mast-LLM/Gargantua-2

## Resumen

Gargantua 2 es un modelo de lenguaje de 2B parámetros desarrollado por MastLLM, una empresa brasileña de ingeniería e inteligencia artificial, como motor principal del asistente de escritorio openTARS. Se trata de un fine-tuning de Qwen/Qwen3.5-2B orientado específicamente a la ejecución de acciones sobre el sistema operativo: abrir programas, escribir texto, hacer clic, buscar en la web, ejecutar comandos y analizar capturas de pantalla. El modelo combina capacidades de tool calling con entrada visual mediante un proyector multimodal separado.

La relevancia de este modelo reside en su enfoque: no compite en benchmarks generales, sino que se distribuye como un artefacto listo para producción local en formato GGUF, con un tamaño de 1,2 GB en cuantización Q4_0, lo que permite ejecutarlo en GPUs de consumo modestas (el autor reporta pruebas en una RTX 3050 de 6 GB). Está publicado bajo licencia Apache-2.0 y soporta portugués e inglés.

El modelo se apoya en la arquitectura de Qwen3.5-2B, de la que hereda la ventana de contexto y las capacidades base, y añade un ajuste fino sobre datos propios de tool-use, texto-acción y pantalla, incluyendo ejemplos de código. Se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B) |
| Parámetros totales | 1.881.825.088 (~1,88B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en llama-server) |
| Tipos de cuantización | Q4_0 (modelo principal), Q8_0 (proyector visual mmproj) |
| Idiomas soportados | Portugués (pt), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Gargantua 2 parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parámetros. MastLLM ha realizado un fine-tuning sobre datos propios de tres tipos: tool-use (selección y ejecución de herramientas), texto-acción (reescritura, resumen, traducción, pregunta sobre texto e ignorado de instrucciones ocultas) y datos de pantalla, incluyendo ejemplos de código. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La componente multimodal se implementa mediante un proyector visual independiente (`mmproj-gargantua-qwen3.5-2b-Q8_0.gguf`, 0,36 GB) que se carga junto al modelo principal en llama.cpp. El modelo base Qwen3.5 incorpora etiquetas think para razonamiento; la aplicación openTARS envía `think=false` a este modelo, por lo que el modo de razonamiento explícito no se utiliza en el flujo previsto. No se detallan innovaciones arquitectónicas adicionales más allá del ajuste fino y la integración multimodal.

## Capacidades

- Generación de texto y conversación multi-turno en portugués e inglés.
- Tool calling / function calling: selección de herramienta entre un conjunto de 21 casos evaluados por el autor.
- Ejecución de acciones de texto: reescritura, resumen, traducción y respuesta a preguntas sobre un texto dado.
- Resistencia a inyección de instrucciones: el autor reporta 76/76 en pruebas de ignorar instrucciones ocultas en el texto.
- Capacidad de abstención: el modelo responde "no lo sé" ante personas y cosas inexistentes (16/16 en las pruebas del autor).
- Corrección de premisas falsas en la pregunta (4/6 en las pruebas del autor).
- Visión: análisis de capturas de pantalla mediante el proyector multimodal, con debilidad reconocida en la lectura de texto pequeño.
- Generación de código (incluido en los datos de entrenamiento, sin métricas publicadas).
- Ejecución local con llama.cpp y Ollama.

## Casos de uso

- Asistente de escritorio con control del sistema: el modelo puede interpretar una orden en lenguaje natural y emitir la llamada de herramienta correspondiente para abrir un programa, escribir texto, hacer clic o ejecutar un comando, gracias a su ajuste específico en tool-use y su latencia de 0,4 s por petición en GPU de consumo.
- Automatización de tareas de texto en local: reescritura, resumen y traducción de documentos sin enviar datos a la nube, aprovechando su ventana de 8192 tokens y su ejecución en GGUF Q4_0 sobre hardware modesto.
- Agente de navegación web: búsqueda y extracción de información combinando tool calling con la capacidad de analizar capturas de pantalla de la página, adecuado para flujos de automatización de escritorio.
- Filtrado y saneamiento de instrucciones en pipelines: su rendimiento en la detección de instrucciones ocultas en texto lo hace útil como capa de preprocesado que marque contenido sospechoso antes de pasarlo a un modelo mayor.
- Asistente de soporte en portugués: conversaciones multi-turno con contexto de 8K tokens para atención al usuario en portugués, con la ventaja de ejecución local y licencia Apache-2.0 para despliegue comercial.
- Prototipado de agentes de escritorio: al ser un modelo pequeño y con proyector visual separado, permite iterar rápidamente en el diseño de flujos de automatización (abrir, escribir, clicar, capturar pantalla) sin costes de API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp u Ollama, es apto para escenarios donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

El autor publica resultados de sus propias suites de prueba de openTARS, ejecutadas en una RTX 3050 de 6 GB el 9 de noviembre de 2026. No son benchmarks públicos.

| Prueba | Resultado |
|---|---|
| Acciones de texto (reescribir, resumir, traducir, preguntar sobre el texto, ignorar instrucciones ocultas) | 76/76 |
| Elección de herramienta (21 casos) | 21/21, 0,4 s por petición en GPU |
| Preguntas sobre personas y cosas inexistentes | 16/16 responden que no lo saben |
| Corrección de premisa falsa (modelo sin app, 6 casos) | 4/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB para el modelo Q4_0 más 0,36 GB del proyector visual Q8_0; en la práctica, entre 2 y 3 GB con overhead de contexto y runtime.
- GPU recomendadas: el autor valida su funcionamiento en una RTX 3050 de 6 GB; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el modelo está claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: sí, desde GPUs con 4 GB de VRAM en adelante con la cuantización Q4_0.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ProjectOpenTARS/Gargantua-2:latest`). No se indica soporte para vLLM o TGI.
- Latencia y throughput: 0,4 s por petición de tool-call en RTX 3050 según el autor; no se publican cifras de throughput (tokens/s).
- Parámetros de muestreo recomendados: temperature 0.4, top_p 0.8, top_k 20, repeat_penalty 1.05.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gargantua 2 | ~1,88B | 8192 | Tool-use, acciones de escritorio, visión | Apache-2.0 | GGUF |
| Qwen3.5-2B (base) | ~1,88B | No disponible | Modelo generalista | Apache-2.0 | Safetensors, GGUF |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | 32K (según variante) | Modelo generalista | Apache-2.0 | Safetensors, GGUF |
| Llama 3.2 1B / 3B | 1B / 3B | 128K | Modelo generalista con visión (3B) | Llama 3.2 Community | Safetensors, GGUF |

La comparación directa con benchmarks no es posible porque Gargantua 2 no publica métricas estándar. Su diferenciación frente a los modelos base es el ajuste específico para tool-use y control de escritorio, no el rendimiento generalista.

## Limitaciones y advertencias

- Puede equivocarse en hechos: el propio autor lo reconoce y la aplicación openTARS añade advertencias y verificación web para esos casos.
- Debilidad en la lectura de texto pequeño en capturas de pantalla.
- Solo soporta portugués e inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Corrección de premisas falsas limitada: 4/6 en las pruebas del autor.
- No se han publicado benchmarks estándar, por lo que su calidad generalista frente a otros modelos de 2B no está cuantificada.
- El modo de razonamiento (etiquetas think) no se utiliza en el flujo previsto (`think=false`), por lo que su rendimiento en tareas de razonamiento complejo no está caracterizado.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte indicado en la información disponible.
- Al ser un modelo de 2B, es previsible una capacidad limitada en razonamiento multi-paso complejo y en contextos muy largos, aunque esto no se cuantifica en la información disponible.
- El modelo está diseñado para ejecutar acciones sobre el sistema (abrir programas, ejecutar comandos), lo que introduce riesgos de seguridad si se despliega sin sandboxing y validación de las acciones emitidas.

## Enlaces

- Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Web de MastLLM: https://mastllm.com
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor en Hugging Face: https://huggingface.co/Mast-LLM
