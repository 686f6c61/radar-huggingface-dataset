# echevemaster/plan-risk-es-qwen3-1.7b-lora

## Resumen

`plan-risk-es-qwen3-1.7b-lora` es un adaptador LoRA experimental para Qwen3-1.7B en cuantizacion 4-bit (via mlx-community), publicado por el usuario echevemaster y entrenado sobre un dataset sintetico propio, `echevemaster/plan-risk-es`. Su tarea es la extraccion de informacion estructurada en castellano: recibe la descripcion informal de un proyecto (en espanol latinoamericano hablado) y devuelve un plan en JSON con tareas, dependencias, duraciones minima/probable/maxima y una fecha limite.

El proyecto es relevante no por su rendimiento absoluto, sino como ejemplo transparente de adaptacion de un modelo de 1,7 mil millones de parametros en hardware de consumo: el autor lo entreno en un MacBook Air con `mlx-lm`, y publica tanto los aciertos como los fallos. El salto sobre el modelo base en su conjunto de prueba es notable en tareas concretas (F1 de tareas del 69 % al 88 %, duraciones exactas del 16 % al 85 %, dependencias del 2 % al 62 %, fecha limite correcta en 10 de 10 frente a 6 de 10), pero ninguno de los 10 planes de prueba salio completamente correcto.

Es, por tanto, un artefacto de investigacion y prototipado, no un sistema listo para produccion. La licencia es Apache 2.0 y el formato de pesos es el adaptador LoRA en safetensors para la libreria MLX, lo que limita el despliegue a equipos con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) con adaptador LoRA; base Qwen3-1.7B cuantizado a 4 bits |
| Parametros totales | 1,7 mil millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-1.7B-4bit); el adaptador se publica en precision nativa para MLX |
| Idiomas soportados | Espanol (`es`), con especial atencion al espanol latinoamericano coloquial |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA para MLX (libreria `mlx`), no safetensors ni GGUF independientes |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado a las ultimas 16 capas de Qwen3-1.7B en su conversion 4 bits de mlx-community. El entrenamiento se hizo con `mlx-lm` 0.32.2, learning rate 1e-4, batch size 1, y los pesos publicados corresponden al paso 150 de 200, seleccionado porque minimizaba la perdida sobre los cuatro temas apartados para validacion.

Los datos son 100 textos sinteticos generados por codigo: planes aleatorios de dos a nueve tareas descritos con 54 plantillas cortas escritas a mano por el autor con vocabulario de varios paises y adaptadas a plantilla con ayuda de un asistente de IA (Claude); un modelo local, `qwen3.5:4b`, propuso los nombres de las tareas. Se cubren 23 temas, 19 usados en entrenamiento y ninguno compartido con los proyectos de evaluacion. El autor senala ademas lo que no funciono: 400 textos mas variados y 600 pasos apenas mejoraron la validacion respecto a 100 textos. No se menciona RLHF, DPO ni decodificacion especulativa; el autor equivocadamente senala que un prompt distinto al de entrenamiento (`prompt.txt`) empeora los resultados.

## Capacidades

- Generacion de texto y extraccion de informacion estructurada: convierte descripciones coloquiales de proyectos en JSON con tareas, dependencias, duraciones y fecha limite.
- Estimacion de duraciones: distingue duraciones minima, probable y maxima por tarea, expresadas en dias laborables.
- Deteccion de dependencias entre tareas y ordenacion del plan resultante.
- Deteccion parcial de duraciones ausentes en la entrada (2 de 4 en el conjunto de prueba, 4 de 5 en validacion).
- Calculo de fecha limite: acerto en 10 de 10 textos de prueba.
- Extraccion de tareas con F1 del 88 % sobre texto sintetico en espanol coloquial.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible.

## Casos de uso

- Prototipado de extraccion de requisitos: a partir de chats o notas de reunion, generar borradores de plan de proyecto en JSON para luego revisarlos manualmente. Es adecuado porque reduce la tarea de estructuracion de un parrafo informal, aunque las dependencias requieren revision humana.
- Investigacion de adaptaciones LoRA en hardware de consumo: sirve como referencia reproducible de pipeline `mlx-lm` + dataset sintetico + evaluacion comparativa frente al modelo base.
- Automatizacion de seguimiento de proyectos en pequenas organizaciones: introducir la descripcion hablada de un encargo y obtener tareas con rangos de duracion para alimentar una hoja de calculo o un gestor de tareas.
- Generacion de estimaciones iniciales para presupuestos: las duraciones minima/probable/maxima permiten calcular intervalos PERT de forma rapida antes de refinarlos con el equipo.
- Extraccion desde espanol coloquial y no estandar: el entrenamiento con plantillas de varios paises lo hace util para mensajes informales, aunque los textos de prueba los genero un LLM.
- Inferencia local en Mac: al ser un adaptador para MLX, permite experimentar en portatiles Apple Silicon sin GPU dedicada ni conexion a servicios externos.
- Generacion de datos de entrenamiento para tareas relacionadas: los esquemas JSON de salida (tareas, duraciones, dependencias, fecha limite) sirven como plantilla de migracion hacia un modelo mayor.

## Benchmarks y rendimiento

Resultados sobre el split de test de `echevemaster/plan-risk-es`: 10 textos, sin ejemplo resuelto en el prompt, con todas las reglas de codigo activas.

| Metrica | Qwen3-1.7B 4-bit (base) | Adaptador LoRA |
|---|---|---|
| Tareas encontradas (F1) | 69 % | 88 % |
| Duraciones exactas | 16 % | 85 % |
| Dependencias (F1) | 2 % | 62 % |
| Fecha limite correcta | 6 de 10 | 10 de 10 |
| Duracion ausente detectada | 0 de 4 | 2 de 4 |
| Duracion ausente inventada | 0 de 4 | 0 de 4 |
| Respuestas ilegibles | 4 | 0 |
| Planes sin errores | 0 | 0 |

En los 12 textos de validacion obtuvo 89 % en tareas, 79 % en duraciones y 57 % en dependencias, y detecto 4 de 5 duraciones ausentes. Como referencia externa, `qwen3.5:4b` con un ejemplo resuelto y las mismas reglas de codigo alcanza 99 %, 96 % y 93 % en los mismos textos.

Advertencias de metodologia: el split de test se uso dos veces (una version anterior puntuo 84 %, 77 % y 54 %), y las cifras incluyen tres reglas de codigo de pequeno tamano (lectura de planes cerrados antes de tiempo, emparejamiento de dependencias por nombre aproximado y eliminacion de ciclos); sin las dos ultimas, la F1 de dependencias baja al 38 %. Las respuestas ilegibles se contabilizan como plan vacio.

## Requisitos de hardware

- Requiere un Mac con Apple Silicon y `pip install mlx-lm`; no se documenta despliegue en CUDA.
- El modelo base pesa 1,7 mil millones de parametros en 4 bits, de modo que cabe en la memoria unificada de cualquier equipo Apple Silicon reciente; no se publica una cifra de VRAM concreta en la informacion disponible.
- El autor indica que el entrenamiento se realizo en un MacBook Air.
- Opciones de despliegue documentadas: MLX (`mlx-lm`) mediante `example.py` y `hf download`; vLLM, llama.cpp, Ollama o TGI no estan soportados con este formato de adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en la misma tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `plan-risk-es-qwen3-1.7b-lora` | 1,7 B base + LoRA | No disponible | 88 % tareas, 85 % duraciones, 62 % dependencias (test) | Apache 2.0 | Hugging Face, solo MLX |
| `qwen3.5:4b` (con ejemplo resuelto) | 4 B (tamano indicado en la model card) | No disponible | 99 % tareas, 96 % duraciones, 93 % dependencias (test) | No disponible | Local, segun la model card |
| `Qwen3-1.7B` 4-bit (base, sin adaptador) | 1,7 B | No disponible | 69 % tareas, 16 % duraciones, 2 % dependencias (test) | Apache 2.0 | Hugging Face / mlx-community |

El autor recomienda explicitamente usar `qwen3.5:4b` con ejemplo resuelto si se necesita calidad. No hay otros modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Ninguno de los 10 planes de prueba salio sin errores; el autor pide explicitamente no usar la salida sin revisar.
- Se pierden aproximadamente 4 de cada 10 dependencias y, sin las reglas de codigo del ejemplo, la F1 de dependencias cae al 38 %.
- Se pierden o fusionan tareas en algunos textos y solo se detectan 2 de 4 duraciones ausentes.
- Los textos de evaluacion los genero un LLM, no personas reales; el rendimiento sobre mensajes reales sera peor.
- El conjunto de prueba tiene 10 textos: un solo documento mueve varios puntos porcentuales.
- Los textos de entrenamiento repiten patrones de frases; el orden implicito rara vez se detecta.
- Las duraciones se expresan en dias laborables.
- El prompt de entrenamiento esta fijado en `prompt.txt`; cualquier otro prompt degrada los resultados.
- Sesgos conocidos: no se documentan sesgos especificos, pero el vocabulario proviene de plantillas escritas a mano con terminos de varios paises latinoamericanos.
- Riesgo de alucinacion: bajo en duraciones (0 de 4 inventadas), pero el autor documenta invencion de tareas en una version anterior.
- Licencia Apache 2.0 heredada de Qwen3-1.7B y de la conversion 4-bit de mlx-community; el repositorio solo contiene los pesos del adaptador.
- Limitacion de formato: al ser un adaptador MLX, no es portable a otros runners sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/echevemaster/plan-risk-es-qwen3-1.7b-lora
- Dataset: https://huggingface.co/datasets/echevemaster/plan-risk-es
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Conversion 4-bit de mlx-community: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
