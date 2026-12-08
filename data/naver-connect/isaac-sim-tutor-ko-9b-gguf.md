# naver-connect/isaac-sim-tutor-ko-9b-gguf

## Resumen

Isaac Sim Tutor 9B es un ajuste fino (fine-tuning) del modelo coreano Ornith-1.0 9B, desarrollado por naver-connect para responder preguntas en coreano sobre NVIDIA Isaac Sim 5.1 e Isaac Lab 2.3.2. El modelo se entrenó con pares de instrucción en coreano recopilados de las consultas reales que estudiantes de secundaria realizaron en el Discord de la NAVER Connect Robotics Cup 2026, y se distribuye cuantizado en GGUF Q4_K_M para que cualquiera pueda ejecutarlo en local.

El modelo resuelve un problema muy concreto: la documentación de Isaac Sim e Isaac Lab está mayoritariamente en inglés, es extensa y cambia entre versiones, lo que dificulta el aprendizaje autónomo de estudiantes sin experiencia previa en robótica simulada. Este tutor responde en coreano sobre conceptos, configuración de entornos, entrenamiento con refuerzo, depuración de errores y teleoperación de robots como H1, Go2, ANYmalC o Jetbot.

Con 8.953.803.264 parámetros totales (aproximadamente 9B), arquitectura transformer derivada de Qwen3.5, ventana de contexto declarada de 262.144 tokens en el modelo base y un archivo GGUF de 5,63 GB, está pensado para ejecutarse en portátiles con 8 GB de VRAM o 16 GB de RAM. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, ajustada sobre Ornith-1.0 9B) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; el autor recomienda 8K-32K en la practica |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Ornith-1.0-9B.Q4_K_M.gguf`, 5,63 GB) |
| Libreria | gguf |
| Modelo base | ornith-ai/Ornith-1.0-9B-GGUF |
| Metodo de ajuste | LoRA con Unsloth, fusion posterior y cuantizacion a GGUF Q4_K_M |
| Tamano del repositorio | 5,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.0 9B, que a su vez es un ajuste posterior sobre Qwen3.5 (© Alibaba Cloud, Apache 2.0). La arquitectura es por tanto un transformer decoder-only de aproximadamente 9.000 millones de parametros, sin mezcla de expertos. El ajuste se realizo con Unsloth mediante LoRA sobre pares de instruccion en coreano, y posteriormente se fusionaron los adaptadores y se cuantizo el resultado a GGUF Q4_K_M.

El dataset de entrenamiento, publicado como `naver-connect/isaac-sim-tutor-ko-sft` (Apache 2.0), contiene pares pregunta-respuesta en coreano organizados por tipo: conceptos (por ejemplo, que significa que la dificultad del terreno determine el techo de aprendizaje), metodos (como desplegar robots cuadrupedos y de ruedas en la misma escena), resolucion de errores (robots que aparecen tumbados o girados en pantalla) y aplicaciones (codigo de teleoperacion por teclado para dos robots simultaneos). El autor indica que los ejemplos de codigo pasaron una comprobacion de sintaxis, pero no se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. Se excluyeron deliberadamente los contenidos especificos del concurso, como reglas o valores de recompensa de equipos concretos.

Una decision tecnica destacable es el filtrado intencionado de la API anterior a Isaac Sim 4.x (`omni.isaac.*`), de modo que el modelo solo cubre las versiones 5.1 de Isaac Sim y 2.3.2 de Isaac Lab. No se documento el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, orientada a preguntas tecnicas sobre simulacion robotica.
- Respuesta sobre conceptos de Isaac Sim 5.1 e Isaac Lab 2.3.2: fisica, sensores, escenas, terreno, iluminacion y configuracion de entornos.
- Generacion de codigo Python para configuracion de escenas, entrenamiento con refuerzo y teleoperacion de robots.
- Resolucion de errores tipicos: robots que aparecen invertidos o tumbados, problemas de orientacion, configuracion de frames y tiempo.
- Soporte de conversaciones multi-turno con contexto largo (hasta 262.144 tokens en el modelo base, aunque el autor recomienda 8K-32K).
- Cobertura de robots concretos mencionados en el dataset: H1, Go2, ANYmalC y Jetbot.
- Capacidad de explicar el significado de decisiones de diseno en el entrenamiento (por ejemplo, la relacion entre dificultad del terreno y techo de aprendizaje).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Tutor de iniciacion a Isaac Sim para estudiantes: un alumno que nunca ha abierto Omniverse puede preguntar en coreano como crear una escena, cargar un robot o lanzar una simulacion, y recibir explicaciones adaptadas a su nivel sin depender de la documentacion en ingles.
- Asistencia durante competiciones de robotica: el modelo fue entrenado con preguntas reales del Discord de la NCRC 2026, por lo que encaja en canales de soporte donde los participantes plantean dudas sobre configuracion de Isaac Lab en plazos ajustados.
- Depuracion de escenas: ante sintomas como un robot que aparece girado o tumbado, el modelo propone causas probables (ejes, convenciones de orientacion, frames) y pasos de comprobacion, gracias a los ejemplos de resolucion de errores del dataset.
- Generacion de esqueletos de codigo para teleoperacion: peticiones como controlar dos robots (H1 y Go2) simultaneamente por teclado se traducen en fragmentos de Python que el usuario puede adaptar, adecuado porque el dataset incluye este tipo de tareas.
- Formacion interna de equipos de robotica: una empresa puede desplegar el modelo en local con Ollama o LM Studio para que nuevos ingenieros consulten dudas sobre Isaac Lab sin enviar informacion a servicios externos, ya que el GGUF se ejecuta en portatil.
- Material didactico bilingue: el modelo responde en coreano e ingles, lo que permite generar explicaciones en ambos idiomas para cursos o talleres sobre simulacion robotica.
- Prototipado rapido de entornos de entrenamiento con refuerzo: el modelo puede orientar sobre parametros de entrenamiento y estructura de tareas en Isaac Lab, aunque sus respuestas deben validarse contra la documentacion oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no elaboro una tabla comparativa de rendimiento porque el modelo es el mismo que respondia a las preguntas de los estudiantes durante el concurso.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6-8 GB para el archivo Q4_K_M de 5,63 GB, incluyendo overhead de contexto.
- RAM: alrededor de 16 GB si se ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); en el segmento profesional, A100 o H100 no son necesarias para este tamano, aunque funcionarian sobradamente.
- Cabe en GPU consumer: si, el autor afirma que funciona en portatiles con 8 GB de VRAM o 16 GB de RAM.
- Opciones de despliegue: LM Studio (recomendado por el autor), Ollama (con Modelfile), llama.cpp (`llama-server`) y cualquier runtime compatible con GGUF.
- Parametros de muestreo recomendados por el autor: temperature 1.0, top_p 0.95, top_k 20, contexto de 8192 tokens en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Isaac Sim Tutor 9B (este modelo) | 8,95B | 262.144 (base); 8K-32K recomendado | ko, en | MIT | GGUF Q4_K_M | Especializado en Isaac Sim 5.1 / Isaac Lab 2.3.2 |
| Ornith-1.0 9B (modelo base) | aprox. 9B | 262.144 | no disponible | MIT | GGUF | Modelo generalista sin especializacion en robotica |
| Isaac Sim Tutor 35B-A3B | no disponible (MoE) | no disponible | ko, en | no disponible | GGUF | Version mayor del mismo proyecto, publicada por el mismo autor; no se detallan especificaciones |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estos u otros modelos.

## Limitaciones y advertencias

- Cobertura limitada a Isaac Sim 5.1 e Isaac Lab 2.3.2: la API anterior a 4.x (`omni.isaac.*`) se filtro deliberadamente y los cambios en versiones posteriores no estan cubiertos.
- Riesgo de alucinacion en codigo: el autor advierte que el modelo puede dar respuestas incorrectas o inventar funciones; los ejemplos deben verificarse contra la documentacion oficial.
- Sesgo de dominio: entrenado con preguntas de estudiantes de secundaria en un contexto de competicion, puede no cubrir casos avanzados de produccion o configuraciones empresariales.
- Idiomas limitados a coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Se excluyeron del entrenamiento las reglas del concurso y las respuestas especificas de equipos, por lo que el modelo no resuelve consultas sobre normativa o valores de recompensa concretos.
- Solo se publica una cuantizacion Q4_K_M; no hay versiones en safetensors ni otras precisiones en el repositorio.
- El modelo no esta afiliado ni respaldado por Ornith, Qwen o NVIDIA, segun indica el autor.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base Ornith-1.0 y de Qwen3.5 (Apache 2.0) por si hubiera obligaciones adicionales de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-9b-gguf
- Dataset de entrenamiento: https://huggingface.co/datasets/naver-connect/isaac-sim-tutor-ko-sft
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B-GGUF
- Version 35B-A3B del mismo proyecto: https://huggingface.co/naver-connect/isaac-sim-tutor-ko-35b-a3b-gguf
- NVIDIA Isaac Sim en NGC: http://go/v1/AWFExMPaPZuVaxdzKAF-ia5N8qaWWPuY0N-fX46ag0v5Y1eF4Nm5jtS6m7UgVzcbX1kgWFk2C1h_RuGh4JtRTaDgKoIYoX-k5E25362C9h-M32FVDLMfxtusWTxomK3fSFq-_Qt7A-vktQIL8RNxDe3689aujalnWQqM5Ic69UOtXAm_0Y0cAl_NQM0Jz7wXECjr3IPA2WAUKGMjnLjo3iyHfMN1CpA9c_r-frrqdiysCw
