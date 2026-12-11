# Mast-LLM/Gargantua-2.5

## Resumen

Gargantua 2.5 es un ajuste fino (fine-tune) del modelo Gemma 4 E4B de Google, desarrollado por MastLLM, una empresa brasileña de ingeniería e inteligencia artificial. El modelo está diseñado como el motor principal del asistente openTARS, un agente local capaz de abrir programas, escribir texto, buscar en la web, ejecutar comandos y leer imágenes. Se distribuye principalmente en formato GGUF cuantizado para su uso con llama.cpp y Ollama, lo que lo orienta a despliegues locales en hardware de consumo.

El modelo parte de los pesos de `unsloth/gemma-4-E4B-it` (licencia Apache-2.0) y ha sido entrenado sobre datos propios de tool-use y acciones de texto, manteniendo un contrato de 19 herramientas idéntico al de versiones anteriores de la familia Gargantua. Cuenta con 7.463.013.674 parámetros totales según los pesos en safetensors y un tamaño de repositorio de 11,6 GB.

Su relevancia actual radica en que ofrece un agente multimodal (texto, visión y audio) ejecutable en GPUs de gama baja, como una RTX 3050 de 6 GB, con resultados medidos por el propio autor en sus suites de prueba internas. No se trata de un modelo de propósito general de altas prestaciones, sino de un componente especializado para automatización de escritorio y tareas agénticas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B); detalles de atención y capas no disponibles |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de `llama-server` con `-c 8192`); máximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M (4,9 GB) para el modelo; F16 (0,99 GB) para el proyector multimodal |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors referenciados en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Gemma 4 E4B instruct, un transformer multimodal con capacidad de procesar texto, imágenes y audio. MastLLM no detalla en la model card la arquitectura interna (número de capas, tipo de atención, configuración de expertos), por lo que esos datos no están disponibles. La adaptación se realizó sobre datos propios de tool-use y acciones de texto, manteniendo el contrato de 19 herramientas de las versiones previas de Gargantua.

El entrenamiento consistió en una única época de 1.949 pasos. Los pasos 1 a 1.200 se ejecutaron en una Colab T4 en fp16; los 749 restantes en una RTX 3050 de 6 GB en bf16, con las capas del decodificador en 4 bits y excluyendo el 1,8 % de ejemplos más largos (por encima de 2.048 tokens) para que el modelo cupiera en 6 GB de VRAM. No se menciona el uso de RLHF ni DPO, ni el volumen total de tokens de entrenamiento. El autor indica que la aplicación openTARS envía `think=false` al modelo, lo que sugiere la existencia de etiquetas think en el formato de chat heredado de Gemma, aunque no se detalla su comportamiento.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Tool calling y function calling con un contrato fijo de 19 herramientas (apertura de programas, escritura, búsqueda web, ejecución de comandos).
- Razonamiento agéntico multi-paso dentro de la aplicación openTARS.
- Comprensión de imágenes: lectura y descripción de contenido visual mediante el proyector multimodal.
- Entrada de audio: transcripción de voz a texto a través del mismo proyector (marcado como experimental en llama.cpp).
- Acciones de texto: reescritura, resumen, traducción, preguntas sobre el texto e ignorado de instrucciones ocultas en el texto.
- Ejecución local sin conexión mediante llama.cpp y Ollama.

## Casos de uso

- Automatización de escritorio: el modelo puede abrir programas, escribir texto y ejecutar comandos en la máquina del usuario, integrándose en el asistente openTARS para sustituir tareas manuales repetitivas.
- Agente de búsqueda y respuesta: con tool calling sobre herramientas de búsqueda web, puede resolver consultas que requieren información actualizada, combinando el resultado de la búsqueda con generación de texto.
- Asistencia documental: reescritura, resumen y traducción de textos, con capacidad demostrada de ignorar instrucciones maliciosas incrustadas en el contenido (defensa frente a prompt injection).
- Descripción de imágenes en local: lectura de imágenes y respuesta a preguntas sobre ellas sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Dictado y transcripción de voz: conversión de audio a texto en CPU para notas de voz o comandos hablados cortos, con latencias de 2 a 3,5 segundos por petición según las pruebas del autor.
- Despliegue en hardware de consumo: suitable para prototipos y demos en equipos con GPU de 6 GB o incluso solo CPU, con 8,6 GB de RAM en el caso medido.
- Integración en pipelines de agentes: al exponer un contrato de herramientas estable, puede conectarse a orquestadores que necesiten un modelo local con función de llamada a herramientas.

## Benchmarks y rendimiento

Resultados medidos por el autor en sus propias suites (no son benchmarks públicos), ejecutados el 13 de noviembre de 2026 en una RTX 3050 de 6 GB con la aplicación openTARS y sus atajos desactivados:

| Prueba | Resultado |
|---|---|
| Elección de herramienta (21 casos) | 21/21; 1,2 s por petición en GPU, 3,1 s en CPU |
| Acciones de texto (reescritura, resumen, traducción, preguntas, ignorar instrucciones ocultas) | 75/76 |
| Respuestas inventadas o erróneas en 48 preguntas (modelo solo / dentro de la app) | 6 / 7 |
| Prueba portátil openTARS (48 tareas cotidianas) | 47/48 |
| Prueba openTARS de 80 tareas | 68/80 |
| Voz a texto, 6 peticiones cortas (3 en inglés, 3 en portugués, voces sintéticas), solo CPU | 6/6; 2 a 3,5 s cada una |

Rendimiento en CPU únicamente (llama.cpp b12032, 16 hilos, medido sobre una exportación anterior del mismo modelo): 1,4 s para una respuesta corta, 3,9 s para responder sobre una imagen, 14,1 s para un prompt de 1.200 tokens, con 8,6 GB de RAM.

No se han publicado resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5,9 GB en total con la cuantización Q4_K_M (4,9 GB) más el proyector F16 (0,99 GB); el autor confirma que cabe en una RTX 3050 de 6 GB.
- GPU recomendadas: RTX 3050 6 GB (probada por el autor), cualquier GPU consumer con 8 GB o más; en GPU de gama alta el modelo no aprovecha la capacidad adicional.
- Ejecución solo en CPU: viable, con 8,6 GB de RAM medidos en el caso del autor y 16 hilos.
- Opciones de despliegue: llama.cpp (`llama-server`, probado con build b12032) y Ollama (`ProjectOpenTARS/Gargantua-2.5:latest`). El autor no menciona vLLM ni TGI, y el formato GGUF los hace poco adecuados.
- Latencia y throughput: 1,2 s por petición de tool-call en GPU y 3,1 s en CPU; 1,4 s para respuesta corta en CPU; 14,1 s para un prompt de 1.200 tokens en CPU. No se proporciona throughput en tokens por segundo.
- Muestreo recomendado: temperature 0,4, top_p 0,95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue local | Notas |
|---|---|---|---|---|---|
| Gargantua 2.5 | 7,46 mil millones | 8.192 (usado) | Apache-2.0 | llama.cpp, Ollama | Fine-tune de Gemma 4 E4B con tool-use para openTARS |
| Gemma 4 E4B (base) | no disponible | no disponible | Apache-2.0 | llama.cpp (GGUF) | Modelo original de Google; capacidades multimodales, sin el contrato de 19 herramientas |
| Alternativas de ~7-8B con tool calling | ~7-8 mil millones | variable | variable | llama.cpp, vLLM, Ollama | No se dispone de datos de benchmarks comparables en la información proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Punto débil en la localización de elementos pequeños de interfaz por posición: 0 de 40 en la prueba de pantalla del autor; no fue entrenado con capturas de pantalla y la app openTARS hace clic por nombres de accesibilidad.
- El audio solo se probó con frases sintéticas cortas; no se han medido voces reales, ruido ni grabaciones largas, y llama.cpp marca la entrada de audio como experimental.
- Las tareas de editor de texto y las de "mirar este archivo de imagen" fallan a veces en la prueba de 80 tareas (68/80).
- Riesgo de alucinación: el autor reconoce que puede equivocarse en datos y la app añade avisos y comprobaciones web para esos casos; en la prueba de 48 preguntas se registraron 6 respuestas inventadas o erróneas con el modelo solo.
- Cobertura lingüística limitada a portugués e inglés; no se declara soporte de castellano.
- Entrenamiento corto (una época, 1.949 pasos) y con parte de los ejemplos largos excluidos por limitaciones de VRAM, lo que puede afectar a contextos extensos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del modelo base Gemma 4 E4B.
- El modelo está acoplado al contrato de 19 herramientas de openTARS; su uso fuera de ese ecosistema requiere adaptar el formato de llamadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mast-LLM/Gargantua-2.5
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Proyecto openTARS: https://mastllm.github.io/OpenTARS/
- Empresa MastLLM: https://mastllm.com
- Perfil de MastLLM en Hugging Face: https://huggingface.co/Mast-LLM
- Modelo en Ollama: `ProjectOpenTARS/Gargantua-2.5:latest`
