# ArtificialFrontiers/Arc-5.8-26B-A4B

## Resumen

Arc-5.8-26B-A4B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Brink Intelligence y publicado en Hugging Face bajo el identificador ArtificialFrontiers/Arc-5.8-26B-A4B. Cuenta con 25.233.142.046 parámetros totales (aproximadamente 26B) y 4B parámetros activos por token, lo que permite una generación rápida manteniendo una capacidad paramétrica elevada. Deriva del modelo base TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2, un ajuste destilado de la familia Gemma 4.

El modelo está orientado a flujos de trabajo técnicos: programación, auditoría de ciberseguridad, razonamiento, ciencia y modelado 3D (Blender, OpenSCAD, Three.js, GLSL). Se distribuye en formato GGUF con cuantización Q4_K_M en un repositorio de 16,8 GB, y es compatible con llama.cpp, Ollama y LM Studio, lo que facilita su despliegue en entornos locales.

Su relevancia radica en combinar una arquitectura MoE eficiente con un foco explícito en tareas técnicas de alta densidad de razonamiento, bajo licencia Apache 2.0 y con soporte para ejecución en hardware de consumo mediante cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Gemma 4 |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (distribuida); otras no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2 |
| Tamano del repositorio | 16,8 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts nativa con 26B parámetros totales y 4B activos por token. Esta configuración permite que cada token active solo una fracción del total de parámetros, reduciendo el coste computacional por token mientras se mantiene una capacidad representacional amplia. La arquitectura subyacente procede de la familia Gemma 4, según indica el modelo base TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2.

El entrenamiento se basa en un proceso de destilación desde Claude Opus sobre el modelo Gemma 4 26B-A4B-it, según se desprende del nombre del modelo base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO en esta variante concreta. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto técnico conciso y directo, orientado a dominios de ingeniería.
- Programación y generación de código en múltiples lenguajes.
- Auditoría de ciberseguridad y análisis de seguridad.
- Razonamiento multi-paso y resolución de problemas científicos.
- Modelado 3D mediante scripting en Blender, OpenSCAD, Three.js y GLSL.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar código técnico, aprovechando su foco explícito en programación y su arquitectura MoE de generación rápida.
- Auditoría de seguridad automatizada: análisis de fragmentos de código y configuraciones en busca de vulnerabilidades, dado su entrenamiento orientado a ciberseguridad.
- Scripting 3D para Blender y OpenSCAD: generación de scripts paramétricos para modelado procedural, un nicho poco cubierto por modelos generalistas.
- Asistencia en shaders GLSL y gráficos Three.js: generación y depuración de código de shaders y escenas web 3D.
- Razonamiento científico y resolución de problemas técnicos: apoyo en cálculos, derivaciones y explicaciones técnicas con salida concisa.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF Q4_K_M (~16,8 GB) y ser compatible con llama.cpp, Ollama y LM Studio, permite inferencia local sin depender de API externa.
- Integración como endpoint conversacional: la etiqueta endpoints_compatible facilita su exposición como servicio en infraestructuras propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,8 GB para la cuantización Q4_K_M distribuida; cuantizaciones menores no están documentadas.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~17-18 GB de VRAM efectiva para Q4_K_M (por ejemplo, tarjetas de gama alta con 24 GB); no se confirma compatibilidad con GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, según la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con modelos alternativos de la misma categoría (MoE de ~26B con ~4B activos). Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo de lenguaje generativo, presenta riesgo inherente de alucinación, especialmente en dominios técnicos especializados.
- Limitación de idioma: soporta únicamente inglés según la model card; no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto: no documentada, lo que impide planificar tareas que requieran ventanas largas.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligación de mantener avisos de licencia y atribución.
- Caveat de producción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo en producción.
- La cuantización Q4_K_M puede introducir degradación de calidad frente a pesos de mayor precisión; no se documentan evaluaciones de dicha degradación.

## Enlaces

- Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-26B-A4B
- Modelo base: https://huggingface.co/TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2
