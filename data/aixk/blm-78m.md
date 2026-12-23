# aixk/blm-78m

## Resumen

`aixk/blm-78m` (también denominado baarlm-77m) es un modelo de generación de texto multilingüe ultracompacto de 77 millones de parámetros, publicado por el usuario aixk en Hugging Face. Está diseñado para funcionar en entornos con recursos muy limitados (CPU, dispositivos embebidos, GPUs de gama baja) manteniendo soporte para cinco idiomas: coreano, inglés, japonés, chino simplificado y español.

La arquitectura declarada en los metadatos es `lfm2` (familia de modelos liquid foundation model) junto con la etiqueta `baarlm`, lo que sugiere un transformer compacto orientado a eficiencia. El tamaño del repositorio es de 2,1 GB, coherente con pesos en `safetensors` de precisión completa o mixta. Su relevancia radica en el nicho de modelos conversacionales extremadamente pequeños que pueden desplegarse en local sin infraestructura dedicada.

La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni licencia, por lo que esta ficha refleja únicamente lo verificable en los metadatos y la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `lfm2` (liquid foundation model), etiqueta `baarlm` |
| Parámetros totales | 77.529.728 (~77,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en `safetensors`; el repo ocupa 2,1 GB) |
| Idiomas soportados | Coreano (ko), inglés (en), japonés (ja), chino simplificado (zh), español (es) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La model card y los metadatos indican que el modelo pertenece a la familia `lfm2` (liquid foundation model) y lleva la etiqueta `baarlm`, lo que apunta a un transformer compacto optimizado para inferencia en entornos de bajos recursos. Con 77,5 millones de parámetros totales, se trata de un modelo denso (no MoE) de tamaño comparable a modelos como GPT-2 small o SmolLM-135M, pero con soporte multilingüe declarado para cinco idiomas.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se especifica la longitud de contexto ni los métodos de cuantización soportados oficialmente.

## Capacidades

- Generación de texto conversacional multilingüe en coreano, inglés, japonés, chino simplificado y español.
- Modelo etiquetado como `conversational`, orientado a diálogo multi-turno.
- Diseño ultracompacto (77 M de parámetros) apto para ejecución en CPU y dispositivos con poca memoria.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- No se documenta soporte explícito de razonamiento matemático o generación de código.

## Casos de uso

- Asistentes conversacionales en dispositivos embebidos: con 77 M de parámetros, el modelo puede ejecutarse en Raspberry Pi o móviles de gama baja para diálogos simples en los cinco idiomas soportados, sin depender de la nube.
- Prototipado rápido de chatbots multilingües: útil para validar pipelines de diálogo (tokenización, plantillas de chat, evaluación) antes de escalar a modelos mayores.
- Traducción básica entre los cinco idiomas declarados: aunque no se documenta calidad, el soporte multilingüe permite experimentar con tareas de traducción de frases cortas en entornos sin GPU.
- Filtrado y clasificación de texto en producción de bajo coste: al ser tan pequeño, puede desplegarse como microservicio para etiquetado o moderación preliminar en varios idiomas.
- Educación e investigación: modelo adecuado para estudiar el comportamiento de transformers pequeños multilingües, analizar sesgos y comparar curvas de escalado en entornos académicos con recursos limitados.
- Generación de texto en aplicaciones offline: integrable en herramientas de escritorio o CLI que necesiten completar texto o mantener conversaciones sin conexión.
- Base para fine-tuning ligero: su tamaño permite ajuste con LoRA en una única GPU consumer, sirviendo como punto de partida para tareas específicas de dominio en español o coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 155 MB para los pesos (77,5 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en cuantización de 8 bits: ~80 MB de pesos; en 4 bits: ~40 MB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs de gama baja. Para mayor throughput, cualquier GPU con ≥2 GB de VRAM es suficiente.
- Opciones de despliegue: al publicarse en `safetensors` con arquitectura `lfm2`, el despliegue dependerá del soporte de esa arquitectura en frameworks como Transformers, llama.cpp u Ollama; no se confirma compatibilidad oficial con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aixk/blm-78m | 77,5 M | No disponible | ko, en, ja, zh, es | No disponible | Hugging Face |
| SmolLM-135M | 135 M | 2.048 tokens (versión base) | Principalmente inglés | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Multilingüe amplio | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 tokens | Inglés | MIT | Hugging Face |

El modelo de aixk es el más pequeño de la comparativa y el único con soporte declarado de cinco idiomas en ese rango de tamaño, pero carece de información pública sobre contexto, licencia y benchmarks que permitan una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas multilingües.
- Longitud de contexto desconocida: limita el diseño de aplicaciones que requieran ventanas largas.
- Al ser un modelo de 77 M de parámetros, es esperable una tasa elevada de alucinaciones y errores factuales, especialmente en tareas de razonamiento complejo.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO).
- Soporte multilingüe declarado pero no verificado: la calidad relativa entre los cinco idiomas no está documentada.
- Riesgo de que la arquitectura `lfm2` no esté soportada en todos los frameworks de inferencia populares, lo que puede complicar el despliegue.
- Modelo con muy pocas descargas (240) y un único like en el momento de la ficha: ecosistema y comunidad muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/aixk/blm-78m
- Sitio web oficial declarado en la model card: https://baar.uk/model/
- Contacto del autor: admin@baar.uk
