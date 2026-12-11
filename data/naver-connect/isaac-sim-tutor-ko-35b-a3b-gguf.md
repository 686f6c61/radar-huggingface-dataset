# naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf

## Resumen

Isaac Sim Tutor 35B (MoE) es un modelo de lenguaje especializado en responder preguntas en coreano sobre NVIDIA Isaac Sim 5.1 e Isaac Lab 2.3.2, el stack de simulación y entrenamiento por refuerzo para robótica. Lo desarrolla la NAVER Connect Foundation en el marco de la NAVER Connect Robotics Cup (NCRC) 2026, una competición nacional de aprendizaje por refuerzo para estudiantes de secundaria en la que se ofreció un tutor de IA gratuito por Discord. Esta ficha corresponde a la versión grande del tutor, publicada tras el certamen para que estudiantes y docentes puedan ejecutarla localmente.

El modelo parte de Ornith-1.0 35B, un modelo de arquitectura MoE construido sobre Qwen3.5, y se ha ajustado con Unsloth mediante LoRA sobre 33.696 pares de instrucción-respuesta en coreano del dataset público `naver-connect/isaac-sim-tutor-ko-sft`. El resultado se ha fusionado y cuantizado a GGUF Q4_K_M (21,17 GB), lo que permite ejecutarlo en equipos con unos 24 GB de RAM o VRAM.

Su relevancia es doble: por un lado, es un ejemplo de ajuste fino vertical sobre un dominio técnico muy concreto (simulación robótica con Isaac Sim e Isaac Lab) y en un idioma distinto del inglés; por otro, demuestra un caso de uso educativo real a escala nacional con datos de entrenamiento publicados y licencia MIT, lo que facilita su replicación y auditoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen3.5 vía Ornith-1.0 |
| Parámetros totales | 34.660.610.688 (≈34,7 mil millones) |
| Parámetros activos | no disponible (la nomenclatura a3b sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | 262.144 tokens según el modelo base; en la práctica se recomiendan 8K–32K |
| Tipos de cuantización | GGUF Q4_K_M (única publicada en este repositorio) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`ornith_35b-Q4_K_M.gguf`, 21,17 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Ornith-1.0 35B, que a su vez es un ajuste posterior de Qwen3.5 con arquitectura de mezcla de expertos. La model card no detalla el número de expertos, el tamaño de cada uno ni el número exacto de parámetros activos por token; solo indica que, al ser MoE, resulta rápido en relación con su tamaño total. El contexto nativo del modelo base es de 262.144 tokens, aunque el autor señala que para el caso de uso real bastan ventanas de 8K a 32K.

El ajuste fino se realizó con Unsloth mediante LoRA sobre 33.696 pares de instrucción-respuesta en coreano procedentes del dataset `naver-connect/isaac-sim-tutor-ko-sft`. Los datos cubren preguntas conceptuales sobre Isaac Sim e Isaac Lab, procedimientos, resolución de errores y ejemplos de código (teleoperación, configuración de entrenamiento por refuerzo, depuración de escenas). Tras el entrenamiento, los adaptadores se fusionaron con el modelo base y el resultado se cuantizó a GGUF Q4_K_M. La model card no especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; tampoco menciona innovaciones de decodificación o atención más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional en coreano e inglés, orientada a preguntas y respuestas técnicas.
- Explicación de conceptos de Isaac Sim 5.1 e Isaac Lab 2.3.2: escenas, físicas, sensores, controladores y flujos de trabajo.
- Resolución de errores habituales en simulación robótica (robots mal orientados, problemas de configuración, fallos de importación).
- Generación de ejemplos de código Python para Isaac Sim e Isaac Lab, incluida teleoperación y configuración de entrenamiento por refuerzo.
- Respuestas sobre ajuste de hiperparámetros y organización de experimentos de RL para robots humanoides y cuadrúpedos.
- Soporte de conversación multi-turno con configuración de muestreo recomendada (temperature 1.0, top_p 0.95, top_k 20).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Tutor para estudiantes de robótica: un estudiante de secundaria o universidad puede preguntar en coreano cómo configurar una escena en Isaac Sim o cómo lanzar un entrenamiento en Isaac Lab, y obtener una explicación paso a paso adaptada a su nivel. El ajuste sobre preguntas reales de estudiantes hace que el tono y el nivel sean adecuados.
- Asistencia en resolución de errores: ante mensajes de error o comportamientos extraños (un robot que aparece tumbado, una importación que falla), el modelo propone causas probables y pasos de depuración basados en los patrones vistos en el dataset.
- Generación de código de ejemplo: para tareas como teleoperar dos robots a la vez (H1 y Go2) o cambiar rutas de navegación en una escena, el modelo produce fragmentos de código Python que el usuario puede adaptar.
- Formación de docentes: un profesor que prepara material sobre Isaac Lab puede usar el modelo para generar explicaciones, ejemplos y preguntas de práctica en coreano, reduciendo la dependencia de documentación en inglés.
- Soporte en competiciones de RL: organizadores de certámenes similares pueden desplegar el modelo como tutor automatizado en Discord o en una interfaz web, con la ventaja de que corre localmente y no requiere enviar consultas a servicios externos.
- Prototipado de asistentes técnicos verticales: equipos que quieran construir un asistente especializado en un stack concreto (por ejemplo, ROS 2 o MuJoCo) pueden usar este modelo como referencia de pipeline: ajuste LoRA con Unsloth sobre pares de instrucción y despliegue en GGUF con llama.cpp u Ollama.
- Ejecución en entornos con recursos limitados: al estar cuantizado a Q4_K_M y ocupar 21,17 GB, puede desplegarse en estaciones de trabajo con 24 GB de memoria sin necesidad de GPUs de datacenter, lo que facilita su uso en aulas y laboratorios modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se elaboró una tabla comparativa de rendimiento porque el modelo es el mismo que respondía a las preguntas de los estudiantes durante la competición.

## Requisitos de hardware

- VRAM/RAM estimada: unos 24 GB para cargar el archivo Q4_K_M de 21,17 GB con margen para el contexto y el runtime. Con ventanas de contexto largas (32K o más) el consumo de memoria KV aumenta y puede requerir más de 24 GB.
- GPU recomendadas: no se especifican en la model card. Por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían poder cargar el modelo en Q4_K_M; para contextos largos o mayor throughput se necesitarían GPUs con más memoria (A100 40/80 GB, H100).
- ¿Cabe en GPU de consumo? Sí, en GPUs con 24 GB de VRAM o más, siempre que se limite el contexto. También puede ejecutarse en CPU con suficiente RAM (24 GB o más), aunque con latencia mayor.
- Opciones de despliegue: LM Studio (recomendado por el autor por su sencillez), Ollama (`ollama run hf.co/naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf`), llama.cpp (`llama-server`). No se documenta soporte para vLLM o TGI en formato GGUF.
- Latencia y throughput: no disponibles. El autor indica que, al ser MoE, el modelo es rápido para su tamaño, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Isaac Sim Tutor 35B (este modelo) | 34,7B totales (MoE) | 262.144 (base); 8K–32K recomendado | ko, en | MIT | GGUF Q4_K_M | Ajuste vertical sobre Isaac Sim 5.1 / Isaac Lab 2.3.2 |
| Isaac Sim Tutor 9B (`naver-connect/isaac-sim-tutor-ko-9b-gguf`) | no disponible | no disponible | ko, en | MIT (según repositorio del autor) | GGUF | Versión pequeña del mismo tutor, publicada por el mismo autor |
| Ornith-1.0 35B (`ornith-ai/Ornith-1.0-35B-GGUF`) | 35B (MoE) | 262.144 | no disponible | MIT | GGUF | Modelo base sin ajuste específico de dominio |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento acotado a Isaac Sim 5.1 e Isaac Lab 2.3.2: en otras versiones las APIs y los flujos de trabajo pueden diferir y las respuestas pueden ser incorrectas.
- Riesgo de alucinación en código: la model card advierte que, aunque los ejemplos pasaron una comprobación sintáctica, el modelo puede generar funciones inexistentes o respuestas erróneas; se recomienda verificar contra la documentación oficial.
- Cobertura lingüística limitada: solo coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Exclusión deliberada de contenido de competición: se retiraron de los datos las reglas del certamen y las respuestas específicas de equipos (por ejemplo, valores de recompensa), por lo que el modelo no responderá a ese tipo de preguntas.
- Sin benchmarks publicados: no hay métricas objetivas de calidad que permitan comparar su rendimiento con alternativas.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está afiliado ni respaldado por Ornith, Qwen o NVIDIA, y el usuario asume la responsabilidad sobre el uso del contenido generado.
- Contexto efectivo recomendado muy inferior al nativo: aunque el modelo base soporta 262.144 tokens, el autor aconseja trabajar en el rango de 8K a 32K, lo que limita el análisis de documentos o trazas muy extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf
- Dataset de ajuste fino: https://huggingface.co/datasets/naver-connect/isaac-sim-tutor-ko-sft
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B-GGUF
- Versión pequeña del tutor (9B): https://huggingface.co/naver-connect/isaac-sim-tutor-ko-9b-gguf
