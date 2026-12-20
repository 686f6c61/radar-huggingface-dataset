# golbert/reflect_agent_sft

## Resumen

Reflect Agent SFT es un repositorio de dos modelos completos de ajuste fino (SFT) sobre Qwen/Qwen3.5-4B, publicados por el usuario golbert. Cada variante se distribuye en un subdirectorio independiente (M2-651 y N4-500) con pesos BF16 completos, tokenizador, procesador de visión y plantilla de conversación, sin necesidad de fusionar LoRA ni incluir estados de optimizador. El pipeline declarado es image-text-to-text, por lo que los modelos están orientados a tareas multimodales de entrada imagen+texto.

El entrenamiento se realizó con 13.880 trayectorias nativas de llamadas a herramientas (tool calling), partiendo del modelo base Qwen/Qwen3.5-4B. La propuesta es un agente reflexivo: las dos variantes comparan métodos de entrenamiento distintos (Mixed y SRPO con normalización por trayectoria) y distintos pesos de prefijo de error, lo que sugiere investigación sobre cómo penalizar errores en la trayectoria del agente durante el ajuste.

Su relevancia es principalmente experimental: el repositorio tiene 0 descargas y 0 likes, y no declara licencia ni idiomas soportados. Es un artefacto de investigación reproducible (código y dataset enlazados) más que un modelo listo para producción, y el propio autor advierte de que puede identificar mal imágenes o generar parámetros de herramienta inválidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), orientado a image-text-to-text |
| Parámetros totales | No disponible en la información proporcionada (el nombre del base indica 4B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos publicados en BF16; no se indican cuantizaciones (GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16 completo, sin LoRA) |

Variantes incluidas en el repositorio:

| Subdirectorio | Método | Learning rate | Peso de prefijo de error | Paso de exportación |
|---|---|---:|---:|---:|
| M2-651 | Mixed | 1e-5 | 0 | 651 |
| N4-500 | SRPO (normalizado por trayectoria) | 1e-5 | 0.1 | 500 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer multimodal con capacidad de procesar imagen y texto (pipeline image-text-to-text). Sobre ese base se realizó un ajuste fino supervisado (SFT) con 13.880 trayectorias nativas de llamadas a herramientas, según la model card. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Las dos variantes reflejan métodos de entrenamiento diferentes: M2-651 usa un método "Mixed" con peso de prefijo de error 0 y exportación en el paso 651; N4-500 usa SRPO con normalización por trayectoria, peso de prefijo de error 0.1 y exportación en el paso 500. El término "prefijo de error" sugiere que el entrenamiento pondera los tokens asociados a errores en la trayectoria del agente, una innovación orientada a mejorar la fiabilidad de las llamadas a herramientas. El código de entrenamiento y el dataset están publicados por el autor (enlaces en la sección final), lo que permite reproducir el proceso.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen+texto, salida de texto).
- Llamada a herramientas (tool calling) nativa, entrenada explícitamente con trayectorias de tool calling.
- Comportamiento de agente reflexivo, orientado a razonamiento multi-paso y corrección de errores en la trayectoria.
- Procesamiento de imágenes mediante el procesador de visión incluido en cada subdirectorio.
- Plantilla de conversación incluida para integración directa con `transformers`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan modo de pensamiento (etiquetas think), audio ni otras capacidades especiales.

## Casos de uso

- Agentes autónomos con herramientas: el modelo puede planificar y emitir llamadas a funciones en varios pasos, gracias al entrenamiento específico sobre 13.880 trayectorias de tool calling; adecuado para prototipos de agentes que consultan APIs o ejecutan acciones.
- Automatización de tareas sobre imágenes con herramientas: al aceptar imagen+texto y emitir llamadas a herramientas, sirve para pipelines donde un agente inspecciona una captura o documento y decide qué función invocar (por ejemplo, extraer datos y llamar a un servicio).
- Investigación en aprendizaje por refuerzo para agentes: las dos variantes (Mixed y SRPO con normalización por trayectoria) permiten comparar métodos de entrenamiento y pesos de prefijo de error en un mismo base, útil para experimentos reproducibles con el código y dataset publicados.
- Evaluación de fiabilidad de tool calling: el propio autor advierte de posibles parámetros de herramienta inválidos, por lo que el modelo es útil como banco de pruebas para diseñar capas de validación de esquemas y nombres de herramientas antes de ejecutar acciones.
- Generación asistida en entornos de desarrollo: integrado vía `transformers` con su plantilla de conversación, puede usarse para prototipar asistentes que combinen lectura de imágenes (capturas de error, diagramas) con llamadas a herramientas de desarrollo.
- Fine-tuning posterior y destilación: al publicarse pesos BF16 completos sin LoRA, el repositorio sirve como punto de partida para ajustes adicionales o para estudiar el efecto del SFT sobre el base Qwen3.5-4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los pesos se publican en BF16 completo; el repositorio ocupa 18,2 GB en total para las dos variantes, lo que implica aproximadamente 9 GB por variante en BF16 (coherente con un modelo de ~4B de parámetros más componentes multimodales). En la práctica, la inferencia en BF16 requiere VRAM adicional para el contexto y el procesador de visión.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de ~4B en BF16 cabe en GPUs de 16-24 GB (por ejemplo, RTX 4090, A10, L4); no se confirma en la documentación.
- Cabe en GPU de consumo: probablemente sí en GPUs de 16 GB o más en BF16, y en GPUs menores si se cuantiza, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` (librería declarada) y `huggingface_hub` para descarga selectiva por subdirectorio; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reflect Agent SFT (M2-651 / N4-500) | Base ~4B (no confirmado) | No disponible | SFT multimodal + tool calling reflexivo | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | 4B (según nombre) | No disponible | Multimodal generalista | No disponible en esta ficha | Hugging Face |
| Alternativas de agentes con tool calling de ~4B | No disponible | No disponible | Tool calling / agentes | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede identificar mal imágenes o generar parámetros de herramienta inválidos; en tiempo de ejecución es necesario validar nombres de herramientas, parámetros y rangos de imagen.
- Licencia no disponible: no se puede asumir uso comercial permitido sin consultar al autor.
- Idiomas soportados no disponibles; la model card está en chino, pero no se declara el conjunto de idiomas del modelo.
- Contexto máximo no disponible, lo que dificulta planificar despliegues con conversaciones largas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de uso ni de validación por terceros.
- El repositorio contiene dos modelos completos en subdirectorios; la raíz no contiene modelo, por lo que hay que descargar y cargar una ruta concreta (`M2-651` o `N4-500`).
- No se incluyen estados de optimizador, lo que limita reanudar el entrenamiento desde el checkpoint exacto.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que lo midan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/golbert/reflect_agent_sft
- Dataset de entrenamiento: https://huggingface.co/datasets/golbert/Reflect
- Código de entrenamiento: https://github.com/bogao-code/reflect-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
