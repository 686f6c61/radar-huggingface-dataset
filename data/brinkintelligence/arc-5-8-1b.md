# BrinkIntelligence/Arc-5.8-1B

## Resumen

Arc-5.8-1B es un modelo de lenguaje de 1.235 millones de parámetros publicado por BrinkIntelligence el 28 de diciembre de 2026, distribuido en formato GGUF con cuantización Q4_K_M de aproximadamente 770 MB. Se trata de un ajuste derivado del modelo base `saidutta69/Llama-3.2-1B-Instruct-heretic`, orientado a entornos locales con recursos limitados: portátiles de poca RAM y flujos de trabajo de terminal.

El modelo está etiquetado para tareas de programación, ciberseguridad, ciencia y llamadas a herramientas estructuradas, con respuestas técnicas concisas. Su propuesta principal es ofrecer inferencia en CPU con huella mínima de memoria, lo que lo sitúa en la categoría de modelos de bolsillo para automatización local y pruebas autorizadas de seguridad.

Su relevancia radica en la combinación de licencia Apache 2.0, compatibilidad con `llama.cpp`, Ollama y LM Studio, y un tamaño que permite ejecutarlo sin GPU. Es importante señalar que el autor lo describe explícitamente como construido sobre una base "heretic" no alineada, destinada a investigación local y pruebas autorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Llama 3.2 1B (base: `saidutta69/Llama-3.2-1B-Instruct-heretic`) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (aproximadamente 770 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 0,8 GB) |

## Arquitectura y entrenamiento

La información disponible indica que Arc-5.8-1B es un derivado cuantizado del modelo `saidutta69/Llama-3.2-1B-Instruct-heretic`, que a su vez parte de la familia Llama 3.2 de 1B parámetros en su variante instruct. Los metadatos del Hub confirman la relación `base_model:quantized` sobre ese checkpoint, lo que implica un proceso de cuantización a GGUF Q4_K_M más que un reentrenamiento completo documentado.

No se han publicado detalles sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo fases de ajuste por refuerzo (RLHF o DPO). Tampoco consta información técnica sobre innovaciones concretas como decodificación especulativa o mecanismos de atención lineal. El autor lo describe como un modelo "directo" y de respuestas concisas, que corre en CPU con RAM mínima.

## Capacidades

- Generación de texto en inglés con respuestas técnicas concisas.
- Programación: generación y asistencia de código según las etiquetas del modelo.
- Ciberseguridad: orientado a pruebas de seguridad autorizadas y networking.
- Ciencia y matemáticas básicas: etiquetado como foco del modelo.
- Llamadas a herramientas estructuradas (tool calling): mencionado explícitamente en la model card.
- Conversación multi-turno: el repositorio incluye la etiqueta `conversational`.
- Ejecución local en CPU con `llama.cpp`, Ollama y LM Studio.
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistente de terminal para desarrollo: el modelo puede ejecutarse con `llama.cpp` u Ollama directamente en local, respondiendo consultas de comandos, scripting y errores con latencia baja y consumo de memoria inferior a 1 GB.
- Autocompletado y revisión de código en local: con 1B de parámetros y cuantización Q4_K_M, puede integrarse en editores o scripts para explicar fragmentos y proponer correcciones sin enviar código a servicios externos.
- Automatización de tareas con tool calling: permite definir funciones y estructuras JSON para orquestar scripts en flujos de trabajo locales de CI o utilidades de escritorio.
- Pruebas de seguridad autorizadas: etiquetado para ciberseguridad, puede asistir en la generación de payloads de laboratorio, análisis de cabeceras de red y documentación de hallazgos en entornos controlados.
- Explicación de conceptos científicos y de redes: útil en entornos educativos o notas técnicas donde se requiere una respuesta breve y sin dependencia de red.
- Prototipado rápido de agentes locales: su tamaño y formato GGUF permiten iterar rápidamente sobre prompts y flujos multi-paso en máquinas sin GPU.
- Filtrado y clasificación de texto en pipelines ligeros: como modelo pequeño y conversacional, puede etiquetar consultas o clasificar entradas en herramientas de automatización local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con Q4_K_M ocupa aproximadamente 770 MB en disco y una huella de RAM del orden de 0,8–1,2 GB durante la generación.
- GPU recomendadas: no disponibles ni necesarias; el modelo está diseñado para CPU. Cualquier GPU moderna con más de 2 GB de VRAM puede ejecutarlo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual; también en dispositivos con 2 GB de VRAM o incluso solo CPU.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio, según la model card. El autor no documenta despliegue con vLLM o TGI.
- Latencia y throughput: no disponibles. Dado el tamaño, caben esperar velocidades de decenas de tokens por segundo en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Arc-5.8-1B | 1,235 B | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face (78 descargas) |
| Llama 3.2 1B Instruct | 1,23 B | 128K tokens (familia base) | Licencia Llama 3.2 | Safetensors, GGUF | Hugging Face / Meta |
| saidutta69/Llama-3.2-1B-Instruct-heretic | 1,23 B (aprox.) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen2.5-1.5B Instruct | 1,5 B | 32K tokens | Apache 2.0 | Safetensors, GGUF | Hugging Face |

Los datos de contexto de la familia Llama 3.2 y del modelo Qwen proceden de la documentación pública de esos proyectos, no del repositorio de Arc-5.8-1B. No hay datos de rendimiento comparativo publicado para Arc-5.8-1B.

## Limitaciones y advertencias

- Base "heretic": el autor advierte de que el modelo parte de una base no alineada y lo destina a investigación local y pruebas autorizadas. No debe desplegarse en aplicaciones de cara al usuario sin evaluar la seguridad de las respuestas.
- Idiomas: solo inglés; no hay evidencia de soporte multilingüe en la información disponible.
- Contexto: no se documenta la longitud de contexto efectiva del checkpoint cuantizado. No asumir los 128K de Llama 3.2 sin verificar.
- Alucinación: al ser un modelo de 1B cuantizado a Q4, la fiabilidad factual es limitada, especialmente en ciberseguridad y ciencia.
- Licencia: Apache 2.0 permite uso comercial, pero la base original es un derivado de Llama 3.2 y pueden aplicarse condiciones de la licencia de Meta; revisar antes de distribuir.
- Trazabilidad: hay 78 descargas y 0 me gusta en el momento de la consulta; el modelo es recién publicado y carece de validación externa o benchmarks.
- Modelo base no verified: `saidutta69/Llama-3.2-1B-Instruct-heretic` no está verificado y no se detalla su proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Modelo base: https://huggingface.co/saidutta69/Llama-3.2-1B-Instruct-heretic
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
