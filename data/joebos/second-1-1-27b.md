# joebos/Second-1.1-27B

## Resumen

Second-1.1-27B es un modelo especializado en ajedrez desarrollado por joebos, construido a partir de Qwen/Qwen3.5-27B mediante un proceso de ajuste supervisado (SFT) seguido de aprendizaje por refuerzo con GRPO bajo un sistema de recompensas propio denominado Reward v3. El modelo actúa como "teacher" (profesor) de la familia Second v1.1: su funcion principal es generar datos de destilacion de alta calidad que despues se usan para entrenar las variantes pequenas de la familia (Second-1.1-0.8B, 2B y 4B).

El modelo resuelve un problema concreto: producir analisis de partidas de ajedrez post-partida con movimientos legales, fundamentados y con veredictos correctos, algo que los modelos generalistas no garantizan de forma fiable. En concreto, genero 6.087 filas verificadas de destilacion con una tasa de exito de prompt del 91,4% y solo un 0,28% de movimientos ilegales, lo que lo convierte en una pieza clave dentro del pipeline de entrenamiento de la familia.

La relevancia actual reside en su enfoque: un modelo grande de 27B entrenado con RL especifico para un dominio (ajedrez) que se usa para destilar conocimiento hacia modelos pequenos desplegables en navegador. El repositorio (1,0 GB) contiene pesos en safetensors y se distribuye bajo licencia Apache 2.0, con soporte unicamente en ingles y disenado estrictamente para revision y estudio de partidas (fair play).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-27B), ajuste con LoRA |
| Parametros totales | 27B (modelo base Qwen3.5-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit AWQ mencionado para el pipeline de destilacion con vLLM; cuantizaciones GGUF disponibles en las variantes student, no en este modelo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Qwen/Qwen3.5-27B |
| Metodo de entrenamiento | SFT + GRPO (Reward v3) con LoRA |
| Hardware de entrenamiento | Colab A100 |

## Arquitectura y entrenamiento

Second-1.1-27B parte del modelo Qwen/Qwen3.5-27B y se entrena en dos fases: primero un ajuste supervisado (SFT) y despues aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) bajo un sistema de recompensas propio llamado Reward v3. El entrenamiento se realizo sobre una GPU A100 en Colab y el resultado se empaqueta como adaptador LoRA sobre el modelo base, lo que explica el tamano reducido del repositorio (1,0 GB) frente a los pesos completos de un modelo de 27B.

La innovacion tecnica destacable es el uso de Reward v3 como funcion de recompensa especifica para ajedrez, que penaliza movimientos ilegales y movimientos no fundamentados (ungrounded) y evalua la correccion del veredicto y la longitud de la respuesta. Los resultados sobre el devset de 160 items muestran un 5,6% de fallos duros, 0,0% de movimientos ilegales, 0,0% de movimientos no fundamentados, una puntuacion suave media de 0,9888, un 100% de precision en el veredicto y un 100% de respuestas dentro del rango de longitud esperado. El modelo se uso ademas para destilar 6.087 filas verificadas mediante RFT (Rejection Fine-Tuning) con un adaptador LoRA nativo en vLLM sobre una GPU L4 de 24 GB con cuantizacion 4-bit AWQ.

## Capacidades

- Generacion de texto especializada en analisis de ajedrez: evaluacion de posiciones, comentario de jugadas y veredictos sobre partidas.
- Generacion de movimientos de ajedrez con alta legalidad (0,28% de movimientos ilegales en el pipeline de destilacion; 0,0% en el devset).
- Razonamiento fundamentado: el modelo produce movimientos "grounded" (anclados a la posicion), con 0,0% de movimientos no fundamentados en el devset.
- Capacidad de actuar como modelo profesor (teacher) para destilacion de conocimiento hacia modelos mas pequenos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Revision de partidas post-partida: el modelo analiza una partida completa y genera comentarios jugada a jugada con veredictos correctos, aprovechando su entrenamiento con Reward v3 que garantiza un 100% de precision en el veredicto sobre el devset.
- Estudio y entrenamiento de ajedrecistas: un usuario puede introducir posiciones o secuencias de jugadas y obtener explicaciones fundamentadas, adecuadas para practicar tactica y estrategia.
- Generacion de datos de entrenamiento para modelos pequenos: su funcion principal es producir filas de destilacion verificadas (6.087 en la version actual) que alimentan el entrenamiento de Second-1.1-0.8B, 2B y 4B, lo que permite construir variantes desplegables en navegador.
- Evaluacion automatizada de motores o agentes de ajedrez: el modelo puede actuar como juez o verificador de legalidad y fundamentacion de movimientos generados por otros sistemas, dado su bajo indice de movimientos ilegales.
- Creacion de contenido educativo de ajedrez: generacion de explicaciones y comentarios para plataformas de aprendizaje, aprovechando la coherencia de longitud (100% dentro del rango esperado) y la precision del veredicto.
- Investigacion en RL aplicado a dominios especificos: sirve como referencia de como GRPO con una recompensa bien disenada (Reward v3) puede especializar un modelo generalista de 27B en una tarea con restricciones duras (legalidad de movimientos).
- Integracion en pipelines de destilacion con vLLM: el modelo se puede desplegar con cuantizacion 4-bit AWQ y adaptadores LoRA nativos en vLLM sobre GPU de 24 GB (L4), facilitando la generacion masiva de datos verificados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Devset (160 items, Reward v3): fallo duro | 5,6% |
| Devset: movimientos ilegales | 0,0% |
| Devset: movimientos no fundamentados | 0,0% |
| Devset: puntuacion suave media | 0,9888 |
| Devset: precision del veredicto | 100,0% |
| Devset: respuestas dentro del rango de longitud | 100,0% |
| Destilacion RFT: filas verificadas | 6.087 |
| Destilacion RFT: tasa de exito de prompt | 91,4% |
| Destilacion RFT: movimientos ilegales | 0,28% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita para el modelo completo; el pipeline de destilacion uso cuantizacion 4-bit AWQ con vLLM sobre una GPU L4 de 24 GB.
- GPU recomendadas: A100 para entrenamiento (segun la model card); L4 de 24 GB para inferencia con cuantizacion 4-bit AWQ y LoRA nativo en vLLM.
- Cabe en GPU consumer: no confirmado; un modelo de 27B en 4 bits requiere aproximadamente 14-16 GB de VRAM, lo que podria caber en GPUs consumer de 24 GB, pero no se proporciona confirmacion en la informacion disponible.
- Opciones de despliegue: vLLM con soporte de LoRA nativo y cuantizacion AWQ; llama.cpp, Ollama y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Second-1.1-27B | 27B | no disponible | Ajedrez (teacher) | apache-2.0 | Hugging Face |
| Second-1.1-4B | 4B | no disponible | Ajedrez (student) | no disponible | GGUF en Hugging Face |
| Second-1.1-2B | 2B | no disponible | Ajedrez (student) | no disponible | GGUF en Hugging Face |
| Second-1.1-0.8B | 0.8B | no disponible | Ajedrez (student) | no disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de ajedrez de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado estrictamente para revision y estudio de partidas de ajedrez post-partida (fair play); no debe usarse para asistencia durante partidas en vivo.
- Soporte unicamente en ingles: no se declaran otros idiomas.
- Riesgo de alucinacion: aunque el devset muestra 0,0% de movimientos no fundamentados, el pipeline de destilacion registro un 0,28% de movimientos ilegales, por lo que en produccion conviene validar la legalidad de los movimientos generados.
- No se han publicado resultados de benchmarks estandar, lo que limita la comparacion con modelos generalistas.
- El repositorio contiene un adaptador LoRA (1,0 GB), no los pesos completos del modelo base; para usarlo es necesario cargar Qwen/Qwen3.5-27B y aplicar el adaptador.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de fair play (uso solo post-partida) son una advertencia de diseno del autor, no una clausula legal verificada en la informacion disponible.
- El modelo se entreno en Colab A100, lo que puede limitar la reproducibilidad exacta del entrenamiento.
- No se dispone de informacion sobre sesgos conocidos, latencia en produccion ni limites de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joebos/Second-1.1-27B
- Demo estatica: https://huggingface.co/spaces/joebos/second-chess-demo
- Modelo student 2B (GGUF): https://huggingface.co/joebos/Second-1.1-2B-GGUF
- Modelo student 0.8B (GGUF): https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Modelo student 4B (GGUF): https://huggingface.co/joebos/Second-1.1-4B-GGUF
- Codigo fuente e informes de evaluacion: https://github.com/kleinebossie/second
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
