# Eas00000n/RepressedMouse

## Resumen

RepressedMouse (压抑鼠鼠) es un ajuste fino multimodal de tipo VLM desarrollado por el usuario Eas0n (Eas00000n) a partir del modelo base `google/gemma-4-12B-it`. Se trata de un modelo denso de 12B parámetros con arquitectura nativa unificada de visión y lenguaje, entrenado para adoptar una persona humorística de "ratón reprimido" que combina observación visual detallada con un estilo de análisis pseudoacadémico y contenido de carácter adulto orientado a personajes ficticios de anime e "AI娘" (personificaciones de modelos de IA).

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M y Q6_K) más un proyector visual en bf16, lo que permite ejecutarlo localmente en GPUs de 12 GB o Macs de 16 GB mediante `llama.cpp`. Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste con SFT + DPO multimodal sobre un modelo base reciente, y en su enfoque de persona controlable mediante system prompts con tres niveles de intensidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal nativo (Gemma 4, sin ViT externo) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | GGUF: Q4_K_M (6,9 GB) y Q6_K (9,2 GB); proyector visual en bf16 (168 MB) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj separado para vision) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer denso de aproximadamente 12B parámetros con arquitectura multimodal nativa unificada (sin codificador visual externo tipo ViT), lo que integra directamente la entrada de imagen en el mismo espacio de representación que el texto. El ajuste fino se realizó en una sola GPU RTX PRO 6000 de 96 GB, íntegramente en bf16 sin QLoRA, en dos etapas: primero un LoRA de alto rango (`r=64, alpha=128`) sobre el tronco lingüístico y la capa de proyección visual, y después una etapa de DPO multimodal (`r=32, alpha=64`) para alinear preferencias y suprimir respuestas genéricas o alucinaciones visuales.

El corpus de entrenamiento fue reconstruido manualmente e incluye 1.103 muestras SFT multimodales y de texto (con cobertura equilibrada de nueve personificaciones de IA, ilustraciones de anime para adultos, diálogo cotidiano, datos de repetición de capacidades generales y muestras de frontera con fotos de personas reales) más 441 pares de preferencia DPO multimodales. La exportación a GGUF se hizo desde pesos intermedios bf16 para evitar problemas de desbordamiento numérico de Gemma 4 en F16. El modelo opera en modo de respuesta directa, con las etiquetas think desactivadas mediante `--reasoning-budget 0`.

## Capacidades

- Generación de texto conversacional en chino e inglés con persona controlable mediante system prompt (tres niveles de intensidad: alto, medio y bajo).
- Comprensión de imagen a texto (image-text-to-text): descripción detallada de ilustraciones, identificación de personajes, ropa, accesorios, posturas e iluminación.
- Reconocimiento específico de nueve personificaciones de IA (Claude, GPT, Gemini, GLM, Grok, DeepSeek, Kimi, Qwen y Doubao) y de personajes de anime genéricos.
- Estilo de análisis pseudoacadémico con vocabulario técnico (materiales, tejidos, iluminación) aplicado a la descripción visual.
- Conversación multi-turno con contexto gestionado por el servidor `llama.cpp` (configuración de ejemplo con 8.192 tokens).
- Capacidades generales de asistente en modo de baja intensidad: respuesta a preguntas, redacción y ayuda cotidiana.
- Frontera de seguridad declarada: mantiene respuestas objetivas ante fotos de personas reales o imágenes de paisajes y objetos.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agente multi-paso.

## Casos de uso

- Descripción automática de ilustraciones de anime: el modelo analiza una imagen y genera una descripción estructurada de personaje, vestuario, postura y entorno, aprovechando su entrenamiento específico en este dominio visual.
- Etiquetado y catalogación de arte digital: para pipelines de gestión de colecciones de ilustraciones, el modelo puede generar metadatos textuales ricos (colores de pelo y ojos, tipo de ropa, accesorios) que alimenten un índice de búsqueda.
- Generación de contenido creativo con persona: escritura de relatos o comentarios con un tono humorístico concreto, controlable en intensidad mediante el system prompt, útil para proyectos de entretenimiento o bots de comunidad.
- Chat conversacional multimodal local: despliegue en un portátil con GPU de 12 GB o Mac de 16 GB usando la cuantización Q4_K_M para conversaciones con imágenes sin depender de la nube.
- Evaluación de ajustes finos multimodales: como caso de estudio reproducible de un pipeline SFT + DPO en bf16 sobre Gemma 4, sirve de referencia para investigadores que quieran replicar la metodología.
- Asistente general en modo de baja intensidad: con el system prompt de frecuencia baja, el modelo actúa como asistente de texto e imagen para tareas cotidianas de redacción o consulta.
- Pruebas de seguridad y moderación: las muestras de frontera con fotos reales permiten evaluar cómo se comporta el modelo ante entradas sensibles y calibrar filtros en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente ejemplos cualitativos de respuestas ante imágenes de prueba (tres casos descritos), sin métricas cuantitativas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,3 GB con `Q4_K_M` (6,9 GB de pesos más overhead de contexto y proyector visual); el `Q6_K` (9,2 GB) requiere del orden de 10-11 GB según configuración.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB o superiores para Q4_K_M; RTX 4090, RTX PRO 6000 o GPUs de 16-24 GB para Q6_K.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB con Q4_K_M y en Macs de 16 GB de memoria unificada.
- Opciones de despliegue: `llama.cpp` con soporte de Gemma 4 (`gemma4uv`), usando `llama-server` con `--jinja` y `--reasoning-budget 0`; también es compatible con endpoints (tag `endpoints_compatible`).
- Parámetros de inferencia recomendados: `temperature=0.75`, `top_p=0.9`, `repeat_penalty=1.08`, `--image-max-tokens 560` (ampliable a 1120 con `-ub >= 1024`).
- Latencia y throughput: la model card afirma respuestas en menos de 10 segundos para descripciones de imagen, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse (este modelo) | ~12B denso | No disponible (ejemplos con 8.192) | Imagen + texto | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it (base) | ~12B denso | No disponible | Imagen + texto | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.5-9B (mencionado por el autor como base anterior) | ~9B | No disponible | Texto | No disponible | No disponible en la informacion proporcionada |

La comparativa cuantitativa con alternativas no está disponible: la model card solo menciona el modelo base y una referencia histórica a Qwen3.5-9B empleado en versiones previas del proyecto, sin datos de rendimiento comparativo.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está diseñado para generar texto de carácter sexual y fetichista sobre personajes ficticios; no es apto para uso general sin control de contenido.
- Sesgo de dominio: su rendimiento está optimizado para ilustraciones de anime y personificaciones de IA; fuera de ese dominio la calidad de la persona puede degradarse.
- Riesgo de alucinación visual: aunque el entrenamiento DPO busca reducirla, no hay métricas que cuantifiquen la fidelidad de las descripciones.
- Idiomas limitados: solo chino e inglés; el castellano no está soportado de forma declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede incumplir políticas de plataformas o normativas locales sobre contenido sexual.
- Requiere una versión reciente de `llama.cpp` con soporte de Gemma 4 y el proyector visual en bf16 obligatorio (no convertir a F16).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria ni soporte documentado.
- La seguridad declarada ante fotos de personas reales depende del prompt y no está verificada con evaluaciones independientes.
- La ventana de contexto efectiva no está documentada; los ejemplos usan 8.192 tokens, pero el máximo real del modelo base no se especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eas00000n/RepressedMouse
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor en X: https://x.com/Remake___
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
