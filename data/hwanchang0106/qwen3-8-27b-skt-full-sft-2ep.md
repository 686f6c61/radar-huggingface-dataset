# HwanChang0106/Qwen3.8-27B-SKT-full-SFT-2ep

## Resumen

Qwen3.8-27B-SKT-full-SFT-2ep es un checkpoint de investigación publicado por el usuario HwanChang0106 que consiste en un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen/Qwen3.8-27B. El entrenamiento se realizó sobre SKT (full), un conjunto de datos no público de 2.487 trayectorias de agente con uso de skills, recolectadas con el harness opencode y generadas por el profesor DeepSeek-V4-Pro. El objetivo es estudiar cómo el uso de skills en los datos de SFT afecta al comportamiento del agente, manteniendo una receta idéntica entre modelos comparados y cambiando únicamente los datos.

El modelo conserva la arquitectura, configuración, tokenizador y plantilla de chat del base, con 27.781.427.952 parámetros totales y una ventana de contexto de 262.144 tokens. Solo se entrenaron los pesos del modelo de lenguaje; el codificador de visión y la cabeza MTP (multi-token prediction) se copiaron sin cambios. Es relevante como referencia reproducible para investigar el entrenamiento de agentes con skills y tool calling, aunque el propio autor indica que aún no ha sido evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con cabeza MTP; detalles internos del base no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y aplica un SFT de parámetros completos con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 16 GPU GH200 (TP4 · CP4 · DP1, recomputación completa de activaciones), con una duración total de 1 hora y 6 minutos. Se entrenaron 2 épocas (311 pasos de optimizador), con batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno hasta 0, warmup lineal de 10 pasos (3 %), AdamW con β = (0.9, 0.999), ε = 1e-8, weight decay 0 y clipping de gradiente de 1.0 por norma global. La precisión fue bf16 mixta con pesos maestros, reducción de gradientes y estado de Adam en fp32. La pérdida se calculó únicamente sobre los tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y el token de fin), promediada sobre todos esos tokens del batch global, con cada turno del asistente entrenado exactamente una vez.

Los datos de entrenamiento son SKT, un conjunto no público de 2.487 trayectorias exitosas de agente recolectadas con opencode, cada tarea con 1, 2 o 3 skills (k1/k2/k3 = 1.215 / 776 / 496). Se reconstruyeron el system prompt y el esquema de herramientas de opencode para que la entrada de entrenamiento coincida con lo que el modelo ve en ejecución; cada trayectoria se renderizó como una única muestra con la plantilla de chat del modelo, conservando el razonamiento de todos los turnos previos. El filtro de longitud se fijó en 262.144 tokens sin truncar (la muestra más larga ronda los 53k tokens). Se comprobó que no hubiera solapamiento con SkillsBench y Skill-Use-Bench (coincidencia de id, solapamiento de 13-gramas y similitud TF-IDF). Estadísticas: 37,6 M tokens por época, 4,50 M tokens de asistente entrenados por época, longitud p50 de 14,0k, p90 de 20,9k y máximo de 53,5k tokens. La pérdida media fue de 0,2336 en la época 1 (último paso 0,1839) y 0,1370 en la época 2 (último paso 0,1119), partiendo de 0,2849 en el paso 1. No se guardaron checkpoints intermedios.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, conservando el razonamiento de turnos previos en la plantilla de chat.
- Uso de herramientas y function calling, con parser `qwen3_coder` y auto tool choice en vLLM.
- Comportamiento de agente con skills: lectura y ejecución de archivos de instrucciones y scripts auxiliares de tarea.
- Razonamiento multi-paso en trayectorias largas (hasta ~53k tokens en entrenamiento, contexto de 262.144 tokens).
- Capacidad multimodal image-text-to-text heredada del base (codificador de visión sin entrenar en este checkpoint).
- Cabeza MTP (multi-token prediction) heredada del base, sin entrenar.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).

## Casos de uso

- Investigación en entrenamiento de agentes: el checkpoint sirve como referencia controlada para comparar recetas de datos de skills frente a otros conjuntos, manteniendo receta y base idénticos.
- Despliegue de agentes con skills en opencode: al haberse reconstruido el system prompt y el esquema de herramientas de opencode, el modelo reproduce la distribución de entrenamiento cuando se ejecuta dentro de ese harness.
- Automatización de tareas con herramientas: el SFT sobre trayectorias con tool calling permite integrarlo en flujos donde el agente invoca funciones y scripts auxiliares.
- Evaluación de pipelines de SFT: por su receta documentada (pasos, LR, pérdida por época) resulta útil para reproducir y validar configuraciones de entrenamiento a gran escala con Megatron.
- Análisis de razonamiento multi-turno: la plantilla conserva el razonamiento de cada turno, lo que permite estudiar cómo el modelo encadena decisiones en conversaciones largas de agente.
- Base para experimentos de destilación o ajuste posterior: al ser un SFT de parámetros completos con licencia Apache 2.0, puede servir de punto de partida para ajustes adicionales o cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el checkpoint aún no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 27,78 mil millones de parámetros en bf16 el peso ronda los 55,6 GB (tamaño del repo), por lo que se requiere hardware con memoria suficiente para cargar los pesos completos más la caché KV para contextos largos.
- GPU recomendadas: el entrenamiento usó 16 × GH200; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible; no se documenta ningún despliegue en GPU consumer.
- Opciones de despliegue: transformers, vLLM y SGLang (el autor indica que carga igual que el base). Ejemplo de servicio con vLLM: `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SKT-full-SFT-2ep | 27,78 B | 262.144 tokens | Sin evaluar | Apache 2.0 | Hugging Face (10 descargas) |
| Qwen/Qwen3.8-27B (base) | no disponible en la ficha | no disponible en la ficha | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints de la comparativa SKT | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación sin evaluación: no hay métricas de rendimiento publicadas.
- El conjunto de datos SKT no es público, lo que limita la reproducibilidad exacta del entrenamiento.
- Solo se entrenaron los pesos del modelo de lenguaje; el codificador de visión y la cabeza MTP quedan sin ajustar, por lo que las capacidades multimodales no se han adaptado al dominio de skills.
- El entrenamiento se hizo con la plantilla de chat del base conservando el razonamiento de todos los turnos y con contexto de 262.144 tokens; servir con otra configuración puede alejar la inferencia de la distribución de entrenamiento.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.
- Aunque la licencia Apache 2.0 permite uso comercial, al tratarse de un checkpoint sin evaluar conviene validarlo antes de llevarlo a producción.
- El repositorio tiene pocas descargas (10) y ningún like, lo que sugiere un uso muy limitado y escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.8-27B-SKT-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
