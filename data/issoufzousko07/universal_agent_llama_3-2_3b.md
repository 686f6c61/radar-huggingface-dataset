# issoufzousko07/Universal_Agent_Llama_3.2_3B

## Resumen

Universal Agent Llama 3.2 3B es un ajuste fino de meta-llama/Llama-3.2-3B-Instruct publicado por issoufzousko07 (según la model card, desarrollado por "Universal IA Research"). El objetivo declarado es transformar un modelo instructivo generalista de 3B en un agente autónomo capaz de navegación web, búsqueda multi-salto y llamadas a herramientas mediante el protocolo MCP (Model Context Protocol).

El entrenamiento se realizó en bucle cerrado sobre GPU AMD Instinct MI300X (192 GB HBM3), empleando dos simuladores de entorno de gran tamaño: Qwen/WebWorld-32B, que simula un navegador web con trayectorias de más de 30 pasos sobre A11y Tree, HTML y Markdown, y Qwen/Qwen-AgentWorld-35B-A3B, que cubre siete dominios unificados (MCP, búsqueda, web, terminal, SWE, Android y OS). El pipeline consta de tres fases: datos de WebWorldData y AgentWorldBench, SFT con supervisión solo en turnos del asistente y GRPO online con regularización KL.

Es relevante ahora porque empaqueta en un modelo de 3B pesos en BF16 Safetensors y versiones GGUF Q4_K_M (~1,9 GB) y Q8_0 (~3,2 GB) orientadas a despliegue en móvil Android y escritorio, con soporte declarado para tool calling y agentes web. No obstante, el repositorio no publica resultados de evaluación, tarjetas de datos ni metodología detallada, y la información de idiomas no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base: Llama-3.2-3B-Instruct) |
| Parametros totales | 3B (según nomenclatura del modelo; no verificados en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q4_K_M (~1,9 GB), Q8_0 (~3,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Llama-3.2-3B-Instruct, un transformer autorregresivo de 3.000 millones de parámetros. El ajuste se ha realizado en tres fases secuenciales: generación de datos con los simuladores Qwen/WebWorld-32B y Qwen/Qwen-AgentWorld-35B-A3B (WebWorldData y AgentWorldBench), seguido de SFT con supervisión únicamente sobre los turnos del asistente, y finalmente GRPO online con regularización KL. El entrenamiento se ejecutó en AMD Instinct MI300X (192 GB HBM3).

El elemento diferencial es el uso de "world models" (simuladores de entorno) para generar trayectorias de agente en lugar de depender exclusivamente de datos estáticos. WebWorld-32B genera episodios de navegación de más de 30 pasos con representaciones A11y Tree, HTML y Markdown; AgentWorld-35B-A3B cubre siete dominios de interacción (MCP, búsqueda, web, terminal, SWE, Android y OS). El refuerzo online con GRPO y regularización KL busca preservar la distribución del modelo base mientras se optimiza la recompensa de tarea. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los detalles del algoritmo de recompensa.

## Capacidades

- Generación de texto conversacional (etiqueta "conversational").
- Tool calling y function calling, con soporte declarado para el protocolo MCP.
- Comportamiento como agente web: navegación y ejecución de trayectorias multi-paso (30+ pasos en el simulador WebWorld).
- Razonamiento multi-salto para búsqueda y recuperación iterativa.
- Cobertura declarada de dominios de agente: MCP, búsqueda, web, terminal, SWE, Android y OS (según AgentWorld).
- Modelo de mundo ("world-model" en tags): entrenado sobre representaciones A11y Tree / HTML / Markdown.
- Capacidades multilingües: no especificadas en la model card (idiomas no disponibles).
- Vision, audio y modo de razonamiento explícito (thinking): no disponibles.

## Casos de uso

- Automatización de navegación web: el modelo está entrenado con trayectorias de más de 30 pasos generadas por WebWorld-32B, por lo que es adecuado para agentes que rellenan formularios, consultan portales y extraen información de páginas de forma secuencial.
- Orquestación de herramientas MCP: el soporte nativo de MCP permite conectarlo a servidores de herramientas (ficheros, bases de datos, APIs) para construir asistentes que encadenan llamadas a herramientas.
- Búsqueda multi-salto en documentación técnica: el entrenamiento de razonamiento multi-salto encaja con tareas de búsqueda iterativa en repositorios y wikis.
- Prototipado en móvil con GGUF Q4_K_M: el archivo de ~1,9 GB cubre dispositivos Android y escritorio con recursos limitados para demos de agente local.
- Automatización de tareas de terminal y SWE en entornos simulados: dado el dominio "SWE" y "Terminal" de AgentWorld, puede emplearse en pipelines de resolución de incidencias o ejecución de comandos controlada.
- Agentes de escritorio/OS: la cobertura del dominio OS permite probar automatizaciones de escritorio en entornos sandbox.
- Evaluación de agentes en benchmark propio: AgentWorldBench se ofrece como base de comparación para agentes multi-dominio.
- Integración con endpoints compatibles (tag "endpoints_compatible") para servir el modelo mediante APIs estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16 (3B parámetros): aproximadamente 6–7 GB (pesos + KV cache para contextos cortos). Para cuantizaciones: Q8_0 ~3,2 GB, Q4_K_M ~1,9 GB.
- GPUs recomendadas: cualquiera con ≥8 GB de VRAM para BF16 (RTX 3070/4070, A10, L4). El entrenamiento declarado utilizó AMD Instinct MI300X (192 GB HBM3), pero no se indica el hardware mínimo de inferencia.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, y en GPU de 8 GB con cuantización Q4/Q8; también en CPU y móvil vía GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM/TGI para safetensors BF16; Transformers; endpoints compatibles con la API estándar (tag "endpoints_compatible").
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Universal Agent Llama 3.2 3B | 3B | no disponible | llama3.2 | Hugging Face (0 descargas, 1 like) | no disponible |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (según ficha oficial) | llama3.2 | Hugging Face oficial | Benchmarks públicos de Meta |
| Otros ajustes de agentes sobre Llama-3.2-3B | 3B | variable | llama3.2 | Comunidad HF | variable, no disponible |
| Qwen/WebWorld-32B (simulador) | 32B | no disponible | no disponible | usada como generador de datos | no disponible |

La comparativa más directa es frente al modelo base Llama-3.2-3B-Instruct, con el que comparte arquitectura, tamaño y licencia; la diferencia radica en el ajuste para agentes web y MCP, aunque no hay métricas públicas que cuantifiquen la mejora.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks ni evaluaciones independientes; se desconoce el rendimiento real frente al modelo base.
- La model card no detalla la composición del dataset de entrenamiento ni las recompensas de GRPO, lo que dificulta evaluar sesgos y generalización.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento en castellano ni en otros idiomas más allá del inglés predominante en Llama 3.2.
- Riesgo de alucinación en llamadas a herramientas y trayectorias web: al entrenarse sobre simuladores, puede generar acciones inexistentes o incoherentes con entornos reales.
- Licencia Llama 3.2 Community: incluye restricciones para empresas con más de 700 millones de usuarios mensuales, prohibiciones de uso militar/ilegal y obligación de heredar la licencia en derivados.
- Repositorio con 95,4 GB (posiblemente duplicados o checkpoints intermedios) y 0 descargas, 1 like: no hay evidencia de uso comunitario ni mantenimiento continuado.
- El conteo de parámetros no está verificado en el repositorio; no se infiere VRAM a partir de él.
- Las etiquetas "world-model" y "grpo" no vienen acompañadas de documentación técnica de soporte en la card.

## Enlaces

- Hugging Face: https://huggingface.co/issoufzousko07/Universal_Agent_Llama_3.2_3B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Simulador web citado: https://huggingface.co/Qwen/WebWorld-32B
- Simulador de agentes citado: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE.txt
