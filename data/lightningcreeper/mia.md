# LightningCreeper/MIA

## Resumen

MIA (Memory Intelligence Agent) es un framework de memoria para agentes de investigación profunda (deep research agents, DRA) que transforma a los agentes de "registradores pasivos" en "estrategas activos" mediante una arquitectura Manager-Planner-Executor. Lo desarrolla LightningCreeper en colaboración con ECNU-SII y se publica como un repositorio de Hugging Face con pesos en formato safetensors y licencia MIT.

El modelo se construye como un fine-tune sobre dos bases: Qwen/Qwen2.5-VL-7B-Instruct y Qwen/Qwen3-8B, lo que le dota de capacidades de razonamiento, generación de texto y procesamiento multimodal heredadas de Qwen. Su propuesta diferencial es la gestión estruturada de memoria: el Manager almacena y comprime trayectorias de búsqueda históricas, el Planner genera planes de búsqueda y evoluciona su estrategia mediante Continual Test-Time Learning durante la inferencia, y el Executor ejecuta la búsqueda y el análisis guiado por el plan.

Es relevante porque aborda el problema del "bloat" de memoria en agentes de investigación mediante una conversión bidireccional entre memoria paramétrica y no paramétrica, junto con un paradigma de aprendizaje por refuerzo alternante que mejora la cooperación entre componentes. El repositorio ocupa 44,6 GB, coherente con la combinación de dos modelos base de 7B y 8B parámetros junto con sus checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework Manager-Planner-Executor sobre transformers (bases Qwen2.5-VL-7B-Instruct y Qwen3-8B) |
| Parametros totales | No disponible de forma agregada; bases de 7B y 8B parámetros |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MIA se estructura en tres componentes: un Manager no paramétrico que almacena y optimiza trayectorias de búsqueda históricas comprimidas; un Planner paramétrico que produce planes de búsqueda y evoluciona su estrategia mediante Continual Test-Time Learning durante la inferencia; y un Executor que busca y analiza información guiado por el plan. El framework emplea un paradigma de aprendizaje por refuerzo alternante para reforzar la cooperación entre componentes y un bucle de conversión bidireccional entre memoria paramétrica y no paramétrica.

El modelo parte de dos bases Qwen (Qwen2.5-VL-7B-Instruct, con capacidades de visión-lenguaje, y Qwen3-8B, orientado a razonamiento) y se entrena con el dataset LightningCreeper/MIA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la gestión activa de memoria: el Manager evita el crecimiento descontrolado de memoria ("bloat") comprimiendo las trayectorias históricas, mientras el Planner se adapta en tiempo de test.

## Capacidades

- Generación de texto y razonamiento gracias a la base Qwen3-8B.
- Procesamiento multimodal (visión-lenguaje) por la base Qwen2.5-VL-7B-Instruct.
- Planificación de búsqueda autónoma mediante el componente Planner.
- Gestión activa de memoria con compresión de trayectorias históricas.
- Continual Test-Time Learning: evolución de la estrategia del Planner durante la inferencia.
- Conversión bidireccional entre memoria paramétrica y no paramétrica.
- Soporte de agentes de investigación profunda (deep research) multi-paso.
- No se indica soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Investigación profunda automatizada: el framework Manager-Planner-Executor permite descomponer una consulta en planes de búsqueda, ejecutarlos y mantener memoria comprimida de las trayectorias previas, evitando la acumulación descontrolada de contexto en investigaciones largas.
- Agentes de búsqueda web multi-paso: el Executor ejecuta búsquedas guiadas por el Planner, y el Manager conserva lo esencial de iteraciones anteriores para reutilizarlo en consultas posteriores.
- Asistentes de análisis documental con memoria persistente: el Manager almacena trayectorias comprimidas que pueden reutilizarse entre sesiones, útil en tareas de análisis iterativo sobre corpus extensos.
- Sistemas de preguntas y respuestas sobre documentación técnica: el Planner planifica qué información buscar y el Executor la analiza, lo que permite construir pipelines de QA con memoria estructurada.
- Agentes de automatización de tareas de investigación con adaptación en línea: el Continual Test-Time Learning permite al Planner evolucionar su estrategia durante la inferencia, útil en entornos donde los datos cambian con frecuencia.
- Procesamiento multimodal en investigación: al heredar de Qwen2.5-VL-7B-Instruct, el modelo puede integrar información visual en flujos de búsqueda y análisis.
- Exploración de técnicas de memoria para agentes: como proyecto de código abierto con licencia MIT y paper asociado, sirve como referencia para investigadores que desarrollan mecanismos de memoria paramétrica/no paramétrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio de pesos: 44,6 GB (dos modelos base de 7B y 8B parámetros con sus checkpoints en safetensors).
- Inferencia en precisión completa (fp16/bf16): ambos modelos base combinados requieren del orden de 30-36 GB de VRAM, por lo que la carga conjunta no cabe en GPU de consumo.
- GPU recomendadas para carga completa: A100 40/80 GB o H100 para ejecutar ambos componentes simultáneamente.
- GPU de consumo: cada base por separado (Qwen3-8B o Qwen2.5-VL-7B) puede caber en una RTX 4090 (24 GB) en cuantización de 8 bits o 4 bits, aunque no se distribuyen pesos cuantizados en el repositorio.
- Opciones de despliegue: al ser un modelo de transformers con safetensors, es compatible con vLLM y TGI; llama.cpp y Ollama no están indicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightningCreeper/MIA | Bases de 7B y 8B | No disponible | MIT | Hugging Face (1 descarga, 7 likes) |
| Qwen/Qwen3-8B (base) | 8B | No disponible | No disponible | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | 7B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros frameworks de memoria de agentes con los que contrastar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al heredar de modelos base Qwen, arrastra los sesgos de estos.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido no verificado; en tareas de investigación profunda conviene validar las salidas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; el repositorio no declara idiomas disponibles.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las licencias de los modelos base Qwen (no indicadas en el repo) antes de uso en producción.
- Proyecto con muy poca adopción: 1 descarga y 7 likes en el momento de la consulta; el diseño Manager-Planner-Executor y el Continual Test-Time Learning no están validados a gran escala.
- No se distribuyen pesos cuantizados, lo que complica el despliegue en hardware de consumo.
- La información sobre entrenamiento (datos, tokens, técnicas de alineación) es escasa, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/LightningCreeper/MIA
- Paper: https://huggingface.co/papers/2604.04503
- Repositorio GitHub: https://github.com/ECNU-SII/MIA
- Dataset: LightningCreeper/MIA (referenciado en la model card)
