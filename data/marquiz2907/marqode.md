# Marquiz2907/Marqode

## Resumen

Marqode es un modelo de lenguaje orientado a generación de código, desarrollado por Marquiz2907 como un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B. Su especialización declarada es el desarrollo para servidores de videojuegos: plugins y mods de Minecraft (PaperMC, Spigot, Bukkit, Fabric, Forge, NeoForge) y scripts de FiveM (QBCore, Qbox, ESX, ox_lib, ox_inventory), además de programación en Lua, Java, JavaScript y C#. El modelo se presenta como "ligero y orientado a rendimiento", con énfasis en código eficiente, legible y con bajo consumo de recursos.

El modelo cuenta con 4.326.350.848 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de aproximadamente 4B parámetros. El repositorio ocupa 16,1 GB e incluye pesos en formato GGUF, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp u Ollama. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

Es relevante ahora por su enfoque vertical muy concreto: en lugar de competir como modelo generalista, apunta a un nicho de desarrollo de modding y scripting de videojuegos donde los modelos generales suelen producir APIs obsoletas o incorrectas. La model card, sin embargo, describe gran parte del entrenamiento en términos de "planificado" o "previsto", lo que sugiere que el ajuste fino puede estar en una fase temprana. No se publican resultados de benchmarks ni detalles completos del dataset final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3.5-4B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones no detalladas en la model card) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 16,1 GB) |

## Arquitectura y entrenamiento

Marqode se construye sobre Qwen/Qwen3.5-4B, un transformer causal de aproximadamente 4B parámetros, mediante técnicas de ajuste fino eficiente en parámetros. La model card indica que se consideran LoRA y QLoRA para adaptar el modelo base reduciendo los requisitos de recursos de entrenamiento. No se especifica la arquitectura interna exacta del modelo base (número de capas, dimensiones ocultas, mecanismos de atención) ni la longitud de contexto nativa.

Respecto a los datos de entrenamiento, la model card describe un conjunto de datos "inicial" o "preparado" centrado en desarrollo de Paper, Spigot y Bukkit; Fabric, Forge y NeoForge; scripting de FiveM; Lua, JavaScript y C#; frameworks QBCore, Qbox y ESX; integraciones de ox_lib y ox_inventory; depuración y optimización de rendimiento. Sin embargo, el documento afirma explícitamente que "el dataset final de entrenamiento y su composición aún no están completamente documentados". El preprocesado planificado incluye eliminación de duplicados. No se documentan número de tokens, composición final del dataset, ni si hubo RLHF, DPO u otras etapas de alineación.

## Capacidades

- Generación de código para plugins de Minecraft en PaperMC, Spigot y Bukkit, así como mods en Fabric, Forge y NeoForge.
- Generación de scripts y recursos para FiveM, incluyendo Lua y JavaScript, con soporte declarado para QBCore, Qbox, ESX, ox_lib y ox_inventory.
- Programación en Java, JavaScript, C# y Lua, con enfoque en código legible y mantenible.
- Depuración y resolución de errores en codebases existentes.
- Optimización de código y de rendimiento, con prioridad en bajo consumo de recursos y mínimas dependencias.
- Comprensión de código existente para tareas de análisis y refactorización.
- Integración en asistentes de código locales e IDEs.
- Capacidad conversacional (etiqueta `conversational` en el repositorio).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Desarrollo de plugins de Minecraft para PaperMC: el modelo puede generar clases Java completas con listeners de eventos, comandos y configuración YAML para servidores Paper, un nicho donde los modelos generalistas suelen producir APIs desactualizadas o incorrectas.
- Creación de mods para Fabric, Forge y NeoForge: útil para generar código de inicialización de mods, registro de ítems y bloques, y hooks de eventos, con conocimiento declarado de estas plataformas.
- Scripting de recursos FiveM: generación de scripts Lua y JavaScript para QBCore, Qbox y ESX, incluyendo integraciones con ox_lib y ox_inventory, lo que reduce el tiempo de andamiaje de recursos de servidor.
- Depuración de errores en código de servidor de juegos: el modelo puede analizar trazas de error y proponer correcciones concretas para problemas comunes de plugins y scripts.
- Optimización de rendimiento en modding: revisión de código para reducir consumo de recursos, eliminar dependencias innecesarias y mejorar la eficiencia de bucles y eventos, alineado con la prioridad declarada del modelo.
- Asistente de código local en IDE: gracias a su tamaño de ~4B parámetros y a los pesos GGUF, puede desplegarse en estaciones de trabajo de desarrolladores para autocompletado y generación de código sin depender de servicios en la nube.
- Generación de interfaces NUI para FiveM: creación de código HTML, CSS y JavaScript para interfaces de usuario en recursos de FiveM, una tarea frecuente en el ecosistema.
- Base para ajuste fino adicional: al ser un modelo pequeño con licencia MIT, puede servir como punto de partida para especializaciones más concretas en otros frameworks de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.326.350.848 parámetros, en FP16 se requieren aproximadamente 8,6 GB solo para pesos; en cuantización de 8 bits, unos 4,3 GB; en 4 bits, unos 2,2 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, una GPU con 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080, A10G); para cuantizaciones de 4-8 bits, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-8 bits en GPUs con 6-12 GB de VRAM; en FP16 requiere gama alta de consumo o GPUs de datacenter.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM y TGI si se dispone de pesos en safetensors (el repositorio parece contener principalmente GGUF); Transformers con `device_map="auto"` según la model card.
- Latencia y throughput estimados: no disponibles. El autor declara "fast inference" y "lightweight" como objetivos, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Marqode | 4,33B | No disponible | MIT | Código para Minecraft y FiveM | GGUF en HF |
| Qwen3.5-4B (base) | ~4B | No disponible | Según Qwen | Generalista y código | HF |
| CodeLlama-7B | 7B | 16k (versión extendida) | Llama 2 custom | Código generalista | HF |
| DeepSeek-Coder-6.7B | 6,7B | 16k | DeepSeek custom | Código generalista | HF |

La comparativa con modelos generalistas de código no es directa, ya que Marqode está especializado en un nicho (modding de Minecraft y FiveM) donde los modelos generalistas rinden peor por falta de datos específicos. No se dispone de benchmarks que permitan comparar rendimiento real frente a estas alternativas. La ventaja de Marqode es su licencia MIT y su tamaño reducido, que permite despliegue local; su desventaja es la ausencia de datos de evaluación públicos.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Qwen3.5-4B; no se documentan sesgos específicos del ajuste fino.
- Riesgo de alucinación: la propia model card advierte de posible uso incorrecto o desactualizado de APIs, funciones o opciones de configuración inventadas, y sugerencias de depuración incompletas.
- Conocimiento limitado de frameworks recientes: el modelo puede no conocer versiones nuevas de Paper, Fabric, FiveM u otras plataformas posteriores a su entrenamiento.
- Suposiciones incorrectas sobre el entorno del usuario: puede asumir versiones, dependencias o configuraciones que no coinciden con el entorno real.
- Código no garantizado como libre de errores: el autor indica explícitamente que el modelo no sustituye la revisión profesional de ingeniería de software ni genera código listo para producción sin pruebas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Limitación de idioma: la model card declara únicamente inglés, lo que limita su uso en entornos hispanohablantes sin prompts en inglés.
- Documentación incompleta: el dataset final y la composición del entrenamiento no están completamente documentados, y parte del texto de la model card describe el entrenamiento en términos de "planificado" o "previsto", lo que genera incertidumbre sobre el estado real del ajuste fino.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar su uso en codebases grandes.
- Advertencia de seguridad: revisar permisos y operaciones sensibles en el código generado, y perfilar el rendimiento en lugar de asumir que las optimizaciones propuestas son efectivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Marquiz2907/Marqode
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: no disponible
- Demo: no disponible
