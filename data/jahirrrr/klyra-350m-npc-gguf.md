# Jahirrrr/Klyra-350M-NPC-GGUF

## Resumen

Klyra-350M-NPC-GGUF es un modelo de lenguaje conversacional de 354 millones de parámetros, publicado por el usuario Jahirrrr en Hugging Face. Se trata de un fine-tuning del modelo base LFM2.5-350M (familia LFM2 de Liquid AI) convertido a formato GGUF mediante Unsloth, lo que lo hace directamente ejecutable con llama.cpp y compatible con endpoints de tipo OpenAI. El nombre del repositorio ("NPC") sugiere un ajuste orientado a personajes no jugadores o diálogo de videojuegos, aunque la model card no lo documenta explícitamente.

El modelo está pensado para inferencia local en hardware muy modesto: con 354 millones de parámetros y un repositorio de 0,6 GB, puede ejecutarse en CPU o en GPUs de gama baja. Su relevancia radica en la combinación de tamaño reducido, formato GGUF listo para usar y compatibilidad con el ecosistema llama.cpp, lo que facilita su integración en aplicaciones de escritorio, juegos o prototipos conversacionales sin necesidad de infraestructura de servidor.

La información pública disponible es limitada: no se especifican licencia, idiomas soportados, ventana de contexto ni datos de entrenamiento. La ficha refleja únicamente lo documentado en el repositorio y en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LFM2 de Liquid AI; detalles internos no disponibles) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint LFM2.5-350M, de la familia LFM2 desarrollada por Liquid AI. La arquitectura concreta (transformer, híbrida o basada en SSM) no se detalla en la model card; la etiqueta "lfm2" en los metadatos del Hub es el único indicio arquitectónico. El ajuste y la conversión a GGUF se realizaron con Unsloth, que según el autor permitió un entrenamiento "2x más rápido".

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona un ajuste en el comportamiento del token BOS para garantizar la compatibilidad con GGUF, un detalle relevante para la tokenización y la generación correcta en llama.cpp. Tampoco se indica si el fine-tuning fue supervisado (SFT) o si incluyó datos conversacionales específicos, más allá de la etiqueta "conversational" en los metadatos y del sufijo "NPC" del nombre.

## Capacidades

- Generación de texto conversacional, orientada presumiblemente a diálogo de personajes (NPC).
- Compatible con el ecosistema llama.cpp mediante `llama-cli` y `llama-mtmd-cli` con la opción `--jinja` para plantillas de chat.
- Compatible con endpoints de tipo OpenAI (etiqueta `endpoints_compatible`).
- Soporte de cuantizaciones Q8_0 y Q4_K_M, que permiten reducir el uso de memoria.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Tool calling, agentes, razonamiento multi-paso, visión o audio: no documentados.

## Casos de uso

- Diálogo de NPC en videojuegos: con 354 millones de parámetros y cuantización Q4_K_M, el modelo puede ejecutarse en la misma máquina que el juego o en un equipo de gama baja, gestionando respuestas de personajes sin depender de la nube.
- Prototipado de chatbots locales: su formato GGUF y compatibilidad con llama.cpp permiten levantar un servidor conversacional compatible con la API de OpenAI en minutos, útil para pruebas de concepto.
- Asistentes de escritorio offline: el tamaño reducido (0,6 GB de repositorio) facilita distribuir el modelo junto con una aplicación de escritorio para tareas de conversación básica sin conexión.
- Generación de texto en entornos con recursos limitados: adecuado para Raspberry Pi, CPUs sin GPU o GPUs de gama baja donde modelos de 7B o más no caben.
- Filtrado o clasificación conversacional ligera: puede integrarse en pipelines de preprocesado de texto donde se requiera un modelo pequeño y rápido, siempre que la tarea no exija razonamiento complejo.
- Educación y experimentación: útil para estudiar fine-tuning con Unsloth y despliegue con llama.cpp en un caso real de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4 GB en Q8_0 y 0,25 GB en Q4_K_M para los pesos, más el overhead de contexto y KV cache (variable según longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Cabe en GPUs de consumo: sí, en prácticamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 3050, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`, `llama-server`), Ollama (si se importa el GGUF), y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera una generación muy rápida en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Klyra-350M-NPC-GGUF | 354M | no disponible | no disponible | GGUF | Fine-tuning de LFM2.5-350M con Unsloth |
| LFM2.5-350M (base) | 350M | no disponible | no disponible | safetensors/GGUF | Modelo base de Liquid AI |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | Apache 2.0 | safetensors/GGUF | Alternativa popular de tamaño similar con licencia permisiva |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | safetensors/GGUF | Modelo pequeño de Hugging Face con datos de entrenamiento publicados |

La comparativa se basa en el tamaño y el formato; no hay datos de rendimiento publicados para Klyra-350M-NPC-GGUF que permitan comparar calidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Idiomas no documentados: no se puede asumir soporte de castellano u otros idiomas.
- Ventana de contexto desconocida: limita el diseño de aplicaciones que requieran conversaciones largas.
- Riesgo de alucinación: inherente a un modelo de 354 millones de parámetros; no es fiable para tareas de razonamiento complejo, matemáticas o código.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validación comunitaria.
- El ajuste del token BOS para GGUF puede provocar diferencias de comportamiento respecto al modelo original en safetensors.
- La model card menciona `llama-mtmd-cli` (multimodal) de forma genérica, pero no hay evidencia de que este modelo concreto tenga capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-NPC-GGUF
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia): https://github.com/ggml-org/llama.cpp
- Liquid AI (desarrollador de la familia LFM2): https://www.liquid.ai/
