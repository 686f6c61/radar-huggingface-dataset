# naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf

## Resumen
Isaac Sim Tutor 35B (MoE) es un ajuste fino en coreano del modelo Ornith-1.0 35B, a su vez derivado de Qwen3.5 MoE, desarrollado por naver-connect para responder preguntas tecnicas sobre NVIDIA Isaac Sim 5.1 e Isaac Lab 2.3.2. El modelo esta pensado como tutor educativo para los participantes de secundaria de la NAVER Connect Robotics Cup 2026 (NCRC), que lo utilizaban en el Discord del concurso para resolver dudas de uso, API, configuracion de aprendizaje por refuerzo y depuracion de errores en robotica simulada.

Se distribuye unicamente como cuantizacion GGUF Q4_K_M de 21,17 GB, con 34.660.610.688 parametros totales y una arquitectura de mezcla de expertos (MoE) que lo hace comparativamente rapido para su tamano. La ventana de contexto teorica del modelo base es de 262.144 tokens, aunque el autor indica que en la practica basta con 8K-32K. La licencia es MIT y los idiomas soportados son coreano e ingles.

Su relevancia actual radica en que es un ejemplo de ajuste fino de dominio muy estrecho (una version concreta de un simulador) sobre un modelo MoE grande, empaquetado para ejecucion local en hardware de consumo. No es un modelo de proposito general: esta optimizado para un nicho de robotica educativa y deliberadamente excluye contenido especifico del concurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Ornith-1.0 35B y Qwen3.5 |
| Parametros totales | 34.660.610.688 |
| Parametros activos | no disponible (el nombre "a3b" sugiere aproximadamente 3B activos, dato no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens (modelo base); recomendado 8K-32K en uso real |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Ornith-1.0 35B, un modelo construido sobre Qwen3.5 (Apache License 2.0) con arquitectura de mezcla de expertos. El ajuste fino se realizo con Unsloth: entrenamiento LoRA sobre pares de instruccion en coreano y posterior fusion de los adaptadores, seguido de cuantizacion a GGUF Q4_K_M. El dataset de entrenamiento es `naver-connect/isaac-sim-tutor-ko-sft` (Apache License 2.0), compuesto por preguntas y respuestas en coreano sobre Isaac Sim 5.1 e Isaac Lab 2.3.2, incluyendo ejemplos de conceptos, metodos, resolucion de errores y aplicaciones practicas.

No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su tematica. El autor indica que los ejemplos de codigo del dataset pasaron una comprobacion de sintaxis, y que se eliminaron deliberadamente los contenidos exclusivos del concurso (reglas y respuestas de equipos concretos). No se menciona el uso de RLHF o DPO. La configuracion de generacion recomendada (temperatura 1.0, top_p 0.95, top_k 20) viene incluida como valores por defecto en el archivo del modelo.

## Capacidades
- Generacion de texto conversacional en coreano e ingles sobre Isaac Sim e Isaac Lab.
- Respuesta a preguntas conceptuales sobre robotica simulada (por ejemplo, que significa que la dificultad del terreno determine el techo de aprendizaje).
- Explicacion de metodos y procedimientos, como la colocacion conjunta de robots cuadrupedos (ANYmalC) y de ruedas (Jetbot) con criterios de organizacion del codigo.
- Resolucion de errores tipicos, como robots que aparecen invertidos o de lado en la escena.
- Generacion de codigo de ejemplo para escenarios concretos, como telemoperacion por teclado de dos robots (H1 y Go2) de forma simultanea.
- Orientacion sobre configuracion de aprendizaje por refuerzo en Isaac Lab.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se menciona modo de razonamiento explicito ni etiquetas think.

## Casos de uso
- Tutoria de robotica para estudiantes: el modelo responde en coreano a dudas de participantes de secundaria sobre Isaac Sim 5.1 e Isaac Lab 2.3.2, con un tono adaptado al nivel educativo y ejemplos progresivos.
- Soporte en comunidades y Discord: puede desplegarse como bot de atencion en el canal de un concurso o curso, gestionando preguntas repetitivas sobre instalacion, API y errores frecuentes sin intervencion humana.
- Asistencia en depuracion de escenas: ante sintomas como un robot que aparece invertido o desplazado, el modelo propone causas probables y pasos de verificacion basados en los patrones del dataset de entrenamiento.
- Generacion de esqueletos de codigo para simulacion: produce ejemplos de scripts de telemoperacion, colocacion de multiples robots o configuracion de entornos, utiles como punto de partida que el usuario valida contra la documentacion oficial.
- Formacion interna de equipos de robotica: sirve como material de consulta offline en una estacion de trabajo con 24 GB de RAM o VRAM, sin depender de servicios en la nube.
- Prototipado de asistentes de dominio en coreano: como referencia de ajuste fino LoRA con Unsloth sobre un MoE de 35B y su empaquetado en GGUF para despliegue local con Ollama o LM Studio.
- Evaluacion de tecnicas de cuantizacion: util para estudiar el comportamiento de un MoE de 35B en Q4_K_M en tareas de dominio estrecho y comparar con la variante de 9B publicada por el mismo autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no elaboro una tabla comparativa de rendimiento, ya que el modelo es el mismo que respondia a las preguntas de los estudiantes durante el concurso.

## Requisitos de hardware
- Memoria estimada: aproximadamente 24 GB de RAM o VRAM como minimo, segun el autor, para el archivo Q4_K_M de 21,17 GB.
- Cabe en GPUs de consumo de gama alta con 24 GB de VRAM, como RTX 3090 o RTX 4090, y en configuraciones con memoria unificada de 24 GB o mas.
- Tambien puede ejecutarse en CPU con suficiente RAM (24 GB o mas), aunque con mayor latencia; el caracter MoE reduce el coste computacional respecto a un modelo denso del mismo tamano.
- Opciones de despliegue documentadas: LM Studio (busqueda directa del repositorio), Ollama (descarga del GGUF y creacion de un Modelfile) y llama.cpp mediante `llama-server`.
- Parametros de generacion recomendados: `-c 8192 --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Isaac Sim Tutor 35B (este modelo) | 34,66B (MoE) | 262.144 (base) | ko, en | MIT | GGUF Q4_K_M | Ajuste fino de dominio sobre Isaac Sim / Isaac Lab |
| Isaac Sim Tutor 9B (`naver-connect/isaac-sim-tutor-ko-9b-gguf`) | no disponible | no disponible | ko, en | no disponible | GGUF | Variante menor del mismo autor, pensada para hardware mas modesto |
| Ornith-1.0 35B (`ornith-ai/Ornith-1.0-35B-GGUF`) | no disponible | no disponible | no disponible | MIT | GGUF | Modelo base sin ajuste de dominio; mayor cobertura general, menor especializacion en Isaac Sim |

## Limitaciones y advertencias
- El conocimiento esta acotado a Isaac Sim 5.1 e Isaac Lab 2.3.2; las APIs anteriores (`omni.isaac.*`) se excluyeron deliberadamente y los cambios de versiones posteriores no estan cubiertos.
- Puede generar codigo incorrecto o inventar funciones inexistentes; el autor recomienda verificar siempre contra la documentacion oficial.
- El ajuste fino se realizo en coreano, con soporte declarado de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Se excluyeron del entrenamiento las reglas del concurso y las respuestas especificas de equipos, por lo que no debe usarse para obtener ese tipo de informacion.
- No hay benchmarks publicados, lo que dificulta la comparacion objetiva con alternativas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en detalles de API y nombres de funciones.
- El modelo no esta afiliado ni respaldado por Ornith, Qwen o NVIDIA; la licencia MIT se aplica al ajuste, mientras que el modelo base tiene su propia licencia (MIT) y Qwen3.5 la suya (Apache 2.0).
- Solo se publica una cuantizacion Q4_K_M, lo que limita el ajuste fino de la relacion calidad/memoria en funcion del hardware.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/naver-connect/isaac-sim-tutor-ko-sft
- Variante de 9B: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-9b-gguf
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-35B-GGUF
