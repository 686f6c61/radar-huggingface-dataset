# lucaelin/qwen35-0.8b-action-router-gguf

## Resumen

Qwen3.5-0.8B COVAS:NEXT Action Router (GGUF) es un modelo derivado de Qwen3.5-0.8B, publicado por el usuario lucaelin, que ha sido ajustado finamente para funcionar como enrutador de acciones ("action router") dentro del ecosistema COVAS:NEXT. No es un modelo de propósito general: su tarea es decidir, a partir de una entrada conversacional, qué acción tipada debe ejecutarse, expresada mediante un DSL tipado ("Typed-DSL"). El paquete se distribuye como pesos GGUF cuantizados en Q4_K_M acompañados de una cabeza MLP congelada de 32 unidades y activación tanh, que actúa como decisor de prefill.

El modelo base Qwen3.5-0.8B pertenece a la familia Qwen3.5, de la que no se dispone de ficha técnica en la información proporcionada. El artefacto publicado tiene 772.845.888 parámetros totales según los datos de safetensors, lo que lo sitúa en la gama sub-1B, adecuada para despliegue en entornos con recursos limitados y para inferencia de baja latencia en pipelines de agentes.

La relevancia de esta ficha es acotada: se trata de un componente especializado de un plugin concreto (COVAS-Labs/plugin-local-actions), no de un modelo generalista. Su interés para desarrolladores radica en el patrón de diseño (modelo pequeño + cabeza de decisión congelada + DSL tipado) y en la disponibilidad de pesos GGUF listos para llama.cpp, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-0.8B) con cabeza MLP de decisión de prefill (32 unidades, tanh) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model-q4_k_m.gguf); head.json y freeze.json como artefactos auxiliares |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-0.8B más allá de su tamaño (sub-1B). El artefacto publicado combina dos piezas: por un lado, los pesos del modelo ajustado para enrutamiento de acciones en formato GGUF Q4_K_M, generados con llama.cpp en la versión de build b12823; por otro, una cabeza MLP congelada de 32 unidades con activación tanh que decide el prefill, junto con unos parámetros de puerta normalizados por K también congelados (freeze.json). El ajuste fino se orienta a producir salidas en un DSL tipado que el plugin local-actions pueda interpretar como acciones ejecutables.

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación (especulativa, atención lineal, etc.). La innovación principal, tal como se describe, es el propio esquema de enrutamiento: un modelo pequeño genera una decisión estructurada y una cabeza MLP congelada controla el prefill, lo que sugiere un diseño de dos etapas pensado para latencia baja y comportamiento determinista en la selección de acciones.

## Capacidades

- Enrutamiento de acciones: dado un turno de entrada, el modelo produce una acción en un DSL tipado que el plugin COVAS:NEXT puede ejecutar.
- Decisión de prefill: la cabeza MLP de 32 unidades con tanh selecciona o condiciona el prefill de la generación.
- Integración con llama.cpp: los pesos GGUF están preparados para el runtime de llama.cpp (build b12823).
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede servirse a través de endpoints compatibles.
- Carácter conversacional: la etiqueta conversational sugiere uso en diálogo, aunque la función principal es el enrutamiento.
- Generación de texto general, razonamiento, código, matemáticas, visión, tool calling genérico, agentes multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de acciones en asistentes locales: el modelo decide qué acción tipada ejecutar a partir de la petición del usuario, integrándose en el plugin local-actions para disparar comandos del sistema, consultas o flujos predefinidos.
- Enrutamiento en pipelines de agentes: como primera etapa de un sistema mayor, clasifica la intención y delega en herramientas o subagentes, reduciendo el coste frente a usar un modelo grande para la decisión.
- Despliegue en hardware modesto: al ser un modelo sub-1B cuantizado a Q4_K_M, puede ejecutarse en CPU o en GPU de gama baja, lo que permite incluirlo en aplicaciones de escritorio o dispositivos periféricos.
- Prototipado de DSL tipados: sirve como referencia para equipos que quieran construir enrutadores con salidas estructuradas y validación estricta de tipos.
- Filtrado y clasificación de intenciones en conversaciones multi-turno: el componente conversacional permite mantener contexto de diálogo para decidir la siguiente acción.
- Investigación sobre cabezas de decisión congeladas: el par de artefactos (modelo + head.json + freeze.json) permite estudiar cómo una cabeza MLP pequeña condiciona el prefill de un LLM pequeño.
- Integración en CI/CD de plugins: al estar versionado con hashes sha256 de cada fichero, se puede verificar la integridad de los artefactos en pipelines de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,1 GB en total; los pesos Q4_K_M de un modelo de 772 millones de parámetros ocupan aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (build b12823 o compatible), y por extensión Ollama u otros frontends basados en llama.cpp; vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B Action Router (este) | 772.845.888 | no disponible | Apache 2.0 | GGUF Q4_K_M | Especializado en enrutamiento de acciones con cabeza MLP congelada |
| Qwen3.5-0.8B (base) | ~0.8B | no disponible | no disponible | no disponible | Modelo generalista del que deriva; sin datos técnicos en la información disponible |
| Alternativas de enrutamiento sub-1B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables documentados en la información proporcionada |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para el DSL y el ecosistema de COVAS:NEXT; su uso fuera de ese contexto no está validado y probablemente degrade su comportamiento.
- Dependencia de artefactos auxiliares: la cabeza MLP (head.json) y los parámetros de puerta (freeze.json) son necesarios para el funcionamiento previsto; usar solo el GGUF puede no reproducir el comportamiento del sistema completo.
- Idiomas no documentados: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingüe.
- Contexto no documentado: se desconoce la longitud de contexto efectiva, lo que limita el diseño de conversaciones largas.
- Riesgo de alucinación: al ser un modelo pequeño ajustado para producir salidas estructuradas, puede generar acciones inválidas o mal formadas; se recomienda validación estricta del DSL antes de ejecutar acciones.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo base no caracterizado en esta ficha, no se puede descartar su presencia.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y del plugin local-actions, que no se detallan aquí.
- Madurez: el repositorio tiene 283 descargas y 0 likes, con creación y actualización en diciembre de 2026; es un artefacto reciente y con poca validación comunitaria.
- Verificación de integridad: los hashes sha256 publicados deben comprobarse antes de desplegar en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lucaelin/qwen35-0.8b-action-router-gguf
- Plugin COVAS:NEXT local-actions: https://github.com/COVAS-Labs/plugin-local-actions
- llama.cpp: no disponible en la información proporcionada (se menciona el build b12823)
- Paper, blog o demo: no disponible en la información proporcionada
