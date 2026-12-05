# DICPlay/RusMind-Zernyshko-2.0.1

## Resumen

RusMind Зёрнышко 2.0.1 es un modelo de lenguaje compacto de 342 millones de parámetros desarrollado por DICPlay, entrenado completamente desde cero con un enfoque específico en el idioma ruso. Forma parte de la línea de modelos RusMind, una familia de modelos de distintos tamaños que comparte filosofía: modelos pequeños, ejecutables en local, con un tokenizador propio entrenado en ruso y capacidades prácticas de conversación, cálculo, generación de código y llamada a herramientas.

La arquitectura es un transformer decoder con normalización RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU y atención con cabeceras agrupadas (GQA) en proporción 16/4, distribuida en 26 capas de dimensión 1024. El modelo utiliza un vocabulario de 48.000 tokens entrenado específicamente para ruso y un formato de diálogo ChatML. Su ventana de contexto es de 4096 tokens.

La relevancia de este modelo radica en su propuesta de despliegue totalmente offline en hardware de consumo (portátiles e incluso teléfonos), con versiones cuantizadas de apenas 219 MB en Q4_K_M. La versión 2.0.1 es un ajuste fino sobre la 2.0 centrado en mejorar la coherencia conversacional multi-turno, el cálculo aritmético dentro de la conversación y la precisión en definiciones de conceptos cotidianos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (RMSNorm, RoPE, SwiGLU, GQA 16/4) |
| Parámetros totales | 342.283.264 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | bf16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay) - uso no comercial gratuito, comercial bajo contrato |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 26 capas con dimensión oculta de 1024, que emplea RMSNorm para la normalización, RoPE para la codificación posicional, SwiGLU como función de activación en las capas feed-forward y atención con cabeceras agrupadas (GQA) con ratio 16/4. Tanto los pesos como el tokenizador (48.000 tokens) y los datos de entrenamiento son propios, y el entrenamiento se realizó desde cero, sin inicialización a partir de pesos preentrenados de otros modelos. Para compatibilidad con llama.cpp, LM Studio y Ollama, la versión GGUF utiliza la disposición estándar de llama.

El entrenamiento consumió 4.500 millones de tokens procedentes de Wikipedia en ruso, web en ruso, diálogos propios, código y problemas. Posteriormente se aplicó un ajuste fino orientado a habilidades prácticas: cálculo aritmético, generación de código, salida en JSON, traducción, llamada a herramientas, cortesía y honestidad ante el desconocimiento. No se menciona en la información disponible el uso de RLHF o DPO. La versión 2.0.1 es un ajuste fino adicional sobre la 2.0 centrado en la coherencia conversacional multi-turno.

## Capacidades

- Generación de texto conversacional en ruso con formato ChatML.
- Razonamiento aritmético básico dentro de la conversación (sumas, restas, problemas de velocidad).
- Generación de código y salida estructurada en JSON.
- Llamada a herramientas (tool calling / function calling): el modelo emite llamadas en formato JSON con nombre de herramienta y argumentos.
- Capacidad de admitir desconocimiento de forma explícita ("no sé") en lugar de inventar respuestas.
- Definición de conceptos cotidianos (familia, amistad, volcán, espacio).
- Mantenimiento de identidad y posiciones en la conversación.
- Capacidades multilingües: limitadas al ruso según la model card (idioma declarado: ru).
- No se menciona soporte de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente conversacional offline en ruso: el modelo puede gestionar conversaciones multi-turno con una ventana de 4096 tokens, adecuado para aplicaciones de escritorio o móvil sin conexión.
- Atención al cliente en ruso con herramientas: el modelo emite llamadas JSON a herramientas externas (por ejemplo, consulta meteorológica), lo que permite integrarlo en flujos de soporte con acceso a APIs.
- Generación de respuestas estructuradas en JSON: útil para extracción de entidades (producto y precio) en pipelines de procesamiento de texto en ruso.
- Educación y tutoría básica: resolución de problemas aritméticos paso a paso dentro de la conversación, adecuado para asistentes de aprendizaje en ruso.
- Prototipado rápido en local: con 219 MB en Q4_K_M, permite experimentar con un modelo de lenguaje en portátiles y dispositivos de gama baja sin GPU dedicada.
- Integración en aplicaciones de mensajería: el formato ChatML y el bajo requisito de recursos facilitan su despliegue en bots de Telegram u otras plataformas.
- Filtrado y clasificación de texto en ruso: la salida JSON y la capacidad de seguir instrucciones permiten usarlo para tareas de etiquetado simple.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Prueba práctica interna (120 preguntas) | 74 puntos (versión 2.0) | Frente a 53,5 de la misma base antes del ajuste fino |
| MERA 2.0 | 0,054 | Mejor resultado de la línea Зёрнышко según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de pruebas internas del autor y no son directamente comparables con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bf16 (685 MB de pesos), 0,4 GB en GGUF Q8_0 (367 MB) y 0,25 GB en GGUF Q4_K_M (219 MB), más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: transformers con `trust_remote_code=True`, llama.cpp, LM Studio y Ollama mediante el repositorio GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RusMind Зёрнышко 2.0.1 | 342 M | 4096 | Ruso | RusMind License (no comercial gratuita) | Hugging Face, GGUF |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de 342 millones de parámetros: capacidad limitada para razonamiento complejo, conocimiento factual extenso y tareas de código avanzadas.
- Entrenado principalmente en ruso: el rendimiento en otros idiomas no está garantizado y la model card solo declara soporte de ruso.
- Riesgo de alucinación inherente a modelos pequeños; el autor indica que el modelo puede admitir desconocimiento, pero no hay garantía sistemática.
- Ventana de contexto de 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia restrictiva: uso comercial, redistribución, versiones modificadas e integración en productos requieren contrato escrito con DICPlay. El uso personal, no comercial, de investigación y evaluación es gratuito.
- Requiere `trust_remote_code=True` en transformers por la arquitectura personalizada, lo que implica ejecutar código del repositorio.
- El resultado MERA 2.0 de 0,054 es muy bajo en términos absolutos y debe interpretarse en el contexto de modelos de este tamaño.
- No se han publicado evaluaciones independientes ni benchmarks estándar; los datos de rendimiento proceden de pruebas internas del autor.
- Fecha de creación del repositorio en 2026 y ausencia de likes/descargas elevadas: ecosistema y validación comunitaria limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1-GGUF
- Modelo anterior de la línea: https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Línea Momentum: https://huggingface.co/DICPlay/RusMind-Momentum
- Línea Vspyshka: https://huggingface.co/DICPlay/RusMind-Vspyshka
- Línea Sokol: https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Línea Znanie: https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto del autor (Telegram): https://t.me/DanKirillin
- Contacto del autor (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
