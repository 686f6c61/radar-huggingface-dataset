# naver-connect/isaac-sim-tutor-ko-9b-gguf

## Resumen

Isaac Sim Tutor 9B es un modelo de lenguaje especializado en responder preguntas tecnicas sobre NVIDIA Isaac Sim 5.1 e Isaac Lab 2.3.2 en coreano. Lo desarrolla la NAVER Connect Foundation en el marco de la NAVER Connect Robotics Cup (NCRC) 2026, una competicion nacional de aprendizaje por refuerzo para estudiantes de secundaria en Corea del Sur. El modelo es el mismo tutor que respondio a los participantes en el Discord del certamen durante la competicion.

Tecnicamente es un ajuste fino (fine-tuning) del modelo Ornith-1.0 9B, que a su vez deriva de Qwen3.5. El ajuste se realizo con Unsloth mediante LoRA y posterior fusion, sobre 33.696 pares de instruccion-respuesta en coreano publicados abiertamente. La distribucion se hace en formato GGUF con cuantizacion Q4_K_M (5,63 GB), pensada para ejecutarse en equipos de consumo.

La relevancia del modelo es doble: por un lado, demuestra un caso de uso educativo muy concreto (ensenar robotica simulada a estudiantes sin experiencia previa en programacion); por otro, su licencia MIT y su formato GGUF lo hacen directamente desplegable en portatiles con 8 GB de VRAM o 16 GB de RAM. La longitud de contexto heredada del modelo base es de 262.144 tokens, aunque el autor indica que en la practica basta con 8K-32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, ajustada sobre Ornith-1.0 9B) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base); uso practico recomendado de 8K a 32K |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ornith-1.0-9B.Q4_K_M.gguf`, 5,63 GB) |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.0 9B, un modelo derivado de Qwen3.5 (licencia Apache 2.0) que ha recibido un post-entrenamiento adicional. Sobre esa base, NAVER Connect aplico un ajuste fino supervisado con Unsloth: entrenamiento LoRA seguido de fusion de los adaptadores en los pesos base y cuantizacion posterior a GGUF Q4_K_M. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los 33.696 pares de instruccion-respuesta en coreano del conjunto `naver-connect/isaac-sim-tutor-ko-sft` (licencia Apache 2.0).

El contenido del dataset esta curado para cubrir cuatro tipos de consulta: conceptos (por ejemplo, que significa que la dificultad de un terreno determine el techo de aprendizaje), metodos (como combinar robots cuadrupedos y de ruedas en una escena), resolucion de errores (robots que aparecen tumbados o girados en pantalla) y aplicaciones (codigo de teletoperacion con teclado para dos robots simultaneamente). El autor indica que se eliminaron del dataset los contenidos exclusivos de la competicion (reglas y respuestas de equipos concretas) y que los ejemplos de codigo pasaron una comprobacion de sintaxis, aunque no se garantiza su correccion semantica. No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, orientada a preguntas y respuestas tecnicas multi-turno.
- Explicacion de conceptos de robotica simulada: aprendizaje por refuerzo, diseno de recompensas, dificultad de terrenos, control de tiempo y frames.
- Asistencia en el uso de API de NVIDIA Isaac Sim 5.1 e Isaac Lab 2.3.2, incluyendo configuracion de escenas y entrenamiento.
- Generacion de codigo Python de ejemplo para tareas de simulacion y teletoperacion (con las cautelas indicadas por el autor).
- Diagnostico y resolucion de errores comunes (robots mal orientados, configuraciones incorrectas).
- Respuesta a preguntas de tipo conceptual, metodologico, de depuracion y de aplicacion practica.
- Soporte de conversacion multi-turno con contexto largo (hasta 262.144 tokens teoricos).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Tutoria de robotica para estudiantes: el modelo responde en coreano a dudas de instalacion, codigo y errores en Isaac Sim e Isaac Lab, replicando el rol que cumplio en el Discord de NCRC 2026. Es adecuado porque su dataset de ajuste son precisamente preguntas reales de estudiantes de secundaria.
- Autoformacion de docentes: un profesor sin experiencia en simulacion puede consultar conceptos y procedimientos en coreano antes de preparar una clase, gracias a la cobertura de preguntas conceptuales y metodologicas del dataset.
- Asistente de depuracion en el aula o laboratorio: ante un error concreto (por ejemplo, un robot que aparece tumbado), el modelo ofrece pistas de diagnostico basadas en los casos de resolucion de errores del entrenamiento.
- Generacion de esqueletos de codigo para practicas: el modelo puede producir ejemplos de scripts de teletoperacion o de configuracion de escenas que el estudiante luego adapta y verifica con la documentacion oficial.
- Despliegue local en portatiles de estudiantes: con cuantizacion Q4_K_M y 8 GB de VRAM o 16 GB de RAM, cabe en equipos de consumo y funciona con LM Studio, Ollama o llama.cpp, lo que permite usarlo sin conexion ni coste de API.
- Base para nuevos ajustes en otros dominios tecnicos: al estar bajo licencia MIT y en formato GGUF, sirve como punto de partida para fine-tunings de tutoria en castellano u otras materias, reutilizando la receta LoRA + Unsloth.
- Integracion en un bot de soporte de una comunidad de robotica: con contexto de 8K-32K puede mantener conversaciones multi-turno y recordar el hilo de una consulta larga sobre un mismo proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no elaboro tabla comparativa de rendimiento: el modelo es el mismo que respondia a las preguntas de los estudiantes durante la competicion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-7 GB para inferencia con la cuantizacion Q4_K_M publicada; el autor indica que basta con 8 GB de VRAM o 16 GB de RAM.
- GPU recomendadas: cualquier GPU de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); en el extremo alto, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, con 8 GB de VRAM o ejecucion parcial en CPU con 16 GB de RAM.
- Opciones de despliegue: LM Studio (via buscador integrado), Ollama (`ollama run hf.co/naver-connect/isaac-sim-tutor-ko-9b-gguf`), llama.cpp (`llama-server`) y cualquier runtime compatible con GGUF. No se documenta soporte especifico para vLLM o TGI en formato GGUF.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20 (valores por defecto incluidos en el archivo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Isaac Sim Tutor 9B (este modelo) | 8,95 B | 262.144 tokens | GGUF Q4_K_M | MIT | Tutoria en coreano de Isaac Sim / Isaac Lab |
| Isaac Sim Tutor 35B (MoE) | no disponible | no disponible | GGUF | MIT (segun model card del autor) | Misma tarea, mayor capacidad; publicado junto a este modelo |
| Ornith-1.0 9B (modelo base) | 9 B | 262.144 tokens | GGUF | MIT | Modelo generalista sin especializacion en robotica |

La comparacion con alternativas de la misma categoria (tutores tecnicos especializados) no esta disponible en la informacion proporcionada. El unico comparable directo documentado es la variante de 35B publicada por el mismo autor.

## Limitaciones y advertencias

- Conocimiento limitado a Isaac Sim 5.1 e Isaac Lab 2.3.2; en otras versiones las API y los procedimientos pueden haber cambiado y las respuestas pueden ser incorrectas.
- Riesgo de alucinacion en codigo: aunque los ejemplos pasaron una comprobacion de sintaxis, el autor advierte que puede generar funciones inexistentes o respuestas erroneas; hay que verificar con la documentacion oficial.
- Idioma: el ajuste esta pensado para coreano; el soporte de ingles es secundario y no se garantiza calidad equivalente. No hay evidencia de soporte en castellano.
- Contenido deliberadamente excluido: reglas de la competicion y respuestas de equipos concretas, por lo que no sirve como fuente para esos temas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a otros modelos.
- Licencia MIT: permite uso comercial, pero el modelo deriva de Ornith-1.0 (MIT) y de Qwen3.5 (Apache 2.0); conviene revisar las condiciones de las licencias upstream si se redistribuye.
- El modelo no esta afiliado ni respaldado por Ornith, Qwen ni NVIDIA, segun declara el autor.
- Al ser un ajuste muy especializado, su rendimiento en tareas generales sera inferior al del modelo base; no es adecuado como modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-9b-gguf
- Dataset de ajuste: https://huggingface.co/datasets/naver-connect/isaac-sim-tutor-ko-sft
- Variante de 35B (MoE): https://huggingface.co/naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B-GGUF
