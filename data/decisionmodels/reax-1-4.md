# decisionmodels/REAX-1.4

## Resumen

REAX-1.4 es un modelo de decisión desarrollado por decisionmodels, el brazo de publicación de un laboratorio descentralizado que opera en la subred 92 de Bittensor, donde distintos mineros entrenan modelos de decisión en competición abierta. El modelo no genera texto libre: devuelve distribuciones de probabilidad sobre opciones tipadas que se le presentan en la petición, a través de una interfaz compatible con Jev.

Su rasgo definitorio es la composición en tres partes sobre una única GPU de referencia (RTX PRO 6000 Blackwell de 96 GB). La Parte U (utopia-lab/utopia-r2-v1, linaje Gemma 4, cargada en FP8), la Parte K (MachinePulseAI/karpo-decision-31B en cuantización NVFP4) y la Parte D (vllm-sr/d3-ultra, 27B de linaje Qwen, en FP8) responden de forma independiente a cada petición y la respuesta final es la media aritmética con pesos iguales (1/3 cada una) de sus probabilidades por opción. La razón es diversidad de errores: la Parte D, con otra arquitectura base, falla de forma distinta a las dos de linaje Gemma, y por eso aporta buena parte de la mejora del promedio.

El repositorio pesa 135,2 GB y contiene las tres partes como copias idénticas byte a byte de las revisiones upstream fijadas, además del árbol completo del REAX Engine en la carpeta `engine/`. Es relevante ahora porque demuestra una vía práctica de inferencia ensamblada con cuantizaciones mixtas (FP8 + NVFP4) en hardware Blackwell, con puerto HTTP de servicio y con el kit oficial Decision Index para puntuar. La licencia es Apache-2.0, con avisos de atribución de los colaboradores upstream en `ATTRIBUTION.md`, `NOTICE` y `licenses/`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblaje de tres modelos: dos transformers de linaje Gemma 4 (Partes U y K, 31B) y uno de linaje Qwen (Parte D, 27B), con media aritmética de probabilidades por opción |
| Parámetros totales | no disponible (tres partes: dos de 31B y una de 27B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en las Partes U y K; la Parte D atiende sola las peticiones que superan ese límite (marca `coverage: partial`) |
| Tipos de cuantización | FP8 block-128 (Partes U y D), NVFP4 (Parte K) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 (con atribuciones de licencias upstream en `licenses/`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

REAX-1.4 no es un entrenamiento nuevo desde cero, sino un ensamblaje por promediado de distribuciones. La Parte U es una entrada de Ronda 2 de la competición REAX Generalist, un fine-tune entrenado por un minero de REAX sobre linaje karpo-decision-31B/Gemma 4 y cargado en FP8. La Parte K es el modelo base MachinePulseAI/karpo-decision-31B (Jan 31B, Gemma-4-31B) en la cuantización NVFP4 publicada por machinez. La Parte D es vllm-sr/d3-ultra, un modelo de 27B de linaje Qwen cargado en FP8. Las tres partes se sirven simultáneamente en una sola GPU con una memoria asignada en pico de aproximadamente 84 GiB.

La suma de pesos es fija: cada petición va a las tres partes, se promedian sus probabilidades por opción con pesos iguales y se devuelve siempre una probabilidad para todas las opciones suministradas. No hay rechazo de peticiones. El código de inferencia es el modo `reax14` del REAX Engine (licencia MIT, con núcleos de la familia karpo procedentes de karpo-decision, Apache-2.0), fijado en la etiqueta `reax14-release-20261126` y el commit `2cccfee650459a3f49fdf33cef1080ac12ac55f6`. El modelo declara compatibilidad de interfaz con Jev; esto describe únicamente el formato de petición y respuesta y no implica aval ni salidas idénticas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en las partes. Tampoco se describe decodificación especulativa ni atención lineal.

## Capacidades

- Decisión con probabilidades por opción: devuelve una probabilidad para cada opción tipada de cada pregunta, no texto libre.
- Interfaz HTTP `/v1/systemone` y endpoint de salud `/healthz` en el REAX Engine; puerto 127.0.0.1:8080 por defecto.
- Preguntas tipadas tipo `choice` con criterios nombrados, según el ejemplo del autor (enrutado de una reclamación entre equipos de entrega y facturación).
- Soporte de cuestionarios con varias preguntas y estado contextual (`state` + `questions`).
- Puntuación offline con el kit Decision Index (`python -m decision_index run --engine reax14_engine:Reax14Engine`).
- Capacidad de razonamiento por área declarada en mediciones propias: conocimiento 65,9; lenguaje 77,2; recuperación 77,7; herramientas 89,1; artes 68,0 (índice compuesto 75,63).
- Manejo de peticiones largas: las que exceden los 32.768 tokens se delegan a la Parte D, con cobertura parcial marcada en la procedencia.
- Multilingüe: no disponible (solo inglés declarado).

## Casos de uso

- Enrutado de tickets y reclamaciones: con un campo `state` (por ejemplo, "A parcel arrived late") y una pregunta `choice` cuyos criterios son los equipos disponibles, el modelo devuelve probabilidades por equipo; la latencia mediana de 133 ms permite integrarlo en un sistema de triaje síncrono.
- Desambiguación de intención en agentes: cuando un planificador necesita elegir entre varias acciones candidatas, el modelo puntúa cada una en lugar de generar texto que luego haya que parsear, lo que elimina el fallo de formato en la salida.
- Clasificación probabilística con umbral: al devolver distribuciones calibradas por opción y no etiquetas, se pueden fijar umbrales de confianza y derivar a revisión humana los casos con entropía alta.
- Evaluación comparativa de modelos de decisión: el kit Decision Index puntúa ejecuciones completas sobre el conjunto público, útil como banco de pruebas reproducible en entornos de investigación.
- Enrutado de consultas en pipelines de datos: con el área de herramientas puntuando 89,1 en las mediciones del autor, encaja en selectores de herramienta y deplume de consultas hacia distintos back-ends.
- Filtrado y priorización de solicitudes en back-office: las preguntas `choice` con criterios permiten decidir categoría o prioridad sin heurísticas escritas a mano, y la marca `coverage: partial` permite detectar las peticiones que respondió una sola parte.
- Auditoría de sesgo y error: al conservar las tres partes por separado en el repositorio y exponer por procedencia qué modelo respondió, se puede desglosar el error por componente en experimentos de post-mortem.

## Benchmarks y rendimiento

Mediciones propias del autor, no puntuaciones oficiales de leaderboard.

| Medida | Resultado | Base de la medición |
|---|---|---|
| Public Decision Index 0.3, suite pública completa, índice nativo | 75,63 (bruto 81,33) | Ejecución extremo a extremo del motor y configuración publicados con el kit y el scorer oficiales, 26 nov 2026: 140.178 peticiones puntuables respondidas (`complete: true`), 0 ausentes, 0 rechazadas |
| Área: conocimiento | 65,9 | Misma ejecución |
| Área: lenguaje | 77,2 | Misma ejecución |
| Área: recuperación | 77,7 | Misma ejecución |
| Área: herramientas | 89,1 | Misma ejecución |
| Área: artes | 68,0 | Misma ejecución |
| Latencia mediana | 133 ms | Muestra uniforme de 1.000 llamadas de la suite pública, una RTX PRO 6000, una petición a la vez, 1.000 de 1.000 respondidas |
| Latencia media | 723 ms | Misma muestra |
| Latencia p80 | 414 ms | Misma muestra |
| Latencia p95 | 1.070 ms | Misma muestra |
| Petición más larga de la ejecución completa | 294,69 s | Ejecución completa del 26 nov 2026 |

La ejecución pública completa respondió 140.178 peticiones puntuables, de las cuales 403 de 140.620 quedaron con `coverage: partial` por exceder los 32.768 tokens de las Partes U y K y ser atendidas solo por la Parte D. No hay datos publicados para MMLU, HumanEval, GSM8K ni benchmarks convencionales de generación.

## Requisitos de hardware

- VRAM estimada: aproximadamente 84 GiB de memoria asignada en pico para las tres partes en una sola GPU (Partes U y D en FP8, Parte K en NVFP4).
- GPU de referencia: una NVIDIA RTX PRO 6000 Blackwell de 96 GB, con driver compatible con CUDA 13 y SM120.
- No cabe en GPU de consumo: con 84 GiB de pico, ninguna RTX 4090 (24 GB) ni RTX 5090 (32 GB) puede cargar el ensamblaje completo.
- Requisitos de sistema del autor: Linux, Docker con NVIDIA Container Toolkit, al menos 300 GB de disco libre y 64 GiB de RAM (128 GiB recomendados durante la carga de pesos).
- Despliegue: imagen Docker del REAX Engine construida con `reax14/Dockerfile`; servicio HTTP en `127.0.0.1:8080` o ejecución puntual con el Decision Index kit. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modo.
- Variables recomendadas: `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- Latencia y rendimiento: mediana de 133 ms, media de 723 ms, p80 de 414 ms y p95 de 1.070 ms en una muestra secuencial; la primera respuesta tras carga y calentamiento tarda varios minutos. Para peticiones muy largas hay que configurar un timeout de cliente de al menos 1.800 s.
- Hay que pasar siempre la configuración de la release (`engine/reax14/reax14-release.json`): la configuración por defecto de la imagen corresponde a un modelo anterior de dos partes.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| decisionmodels/REAX-1.4 | Ensamblaje de 3 modelos de decisión (media de probabilidades) | 2 x 31B + 1 x 27B | 32.768 tokens en U y K | 75,63 en Public Decision Index 0.3 (medición propia) | Apache-2.0 | Hugging Face, 135,2 GB |
| utopia-lab/utopia-r2-v1 (Parte U) | Modelo de decisión, fine-tune de competición | 31B | 32.768 tokens | Resultados por parte en el mismo run del Decision Index | no disponible | Hugging Face |
| MachinePulseAI/karpo-decision-31B (Parte K) | Modelo de decisión, linaje Gemma 4 | 31B | 32.768 tokens | Resultados por parte en el mismo run del Decision Index | no disponible | Hugging Face, también en NVFP4 (`machinez/karpo-decision-31B-NVFP4`) |
| vllm-sr/d3-ultra (Parte D) | Modelo de decisión, linaje Qwen | 27B | no disponible (atiende lo que excede el límite de U y K) | Resultados por parte en el mismo run del Decision Index | no disponible | Hugging Face |

No hay en la información disponible alternativas de fuera de la familia REAX ni cifras oficiales comparativas frente a otros modelos de decisión.

## Limitaciones y advertencias

- Solo inglés declarado: el conjunto de etiquetas de idioma contiene únicamente `en`; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Solo devuelve probabilidades sobre opciones suministradas: no genera texto ni razonamiento libre, y no admite opciones fuera del esquema tipado que se le pasa.
- Cobertura parcial en peticiones largas: por encima de los 32.768 tokens solo responde la Parte D. En la suite pública esto afectó a 403 de 140.620 peticiones, marcadas con `coverage: partial`.
- Los benchmarks son mediciones internas del autor, no puntuaciones oficiales de leaderboard; deben tratarse como indicativas y reproducibles solo con el motor y la configuración fijados en la release.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de decisión, el modo de fallo esperable es una asignación de probabilidad mal calibrada a opciones plausibles, no fabricación de hechos.
- Sesgos conocidos: no documentados por el autor; los sesgos heredados de las tres partes upstream no se caracterizan.
- Licencias: el modelo conjunto es Apache-2.0, pero procede de modelos upstream cuyas licencias y avisos figuran en `ATTRIBUTION.md`, `NOTICE` y `licenses/`; conviene revisarlos antes de un uso comercial, ya que los términos de cada parte pueden imponer condiciones adicionales.
- Compatibilidad de interfaz con Jev limitada a la forma de petición y respuesta; no implica salidas equivalentes.
- Restricción de hardware severa: 84 GiB de pico en una sola GPU con CUDA 13 y SM120, lo que excluye tarjetas Blackwell de consumo y exige la configuración de release correcta.
- Los resultados detallados por parte que aparecen en la model card están truncados en la información disponible, por lo que no se pueden reproducir las comparaciones parciales parcial por parcial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decisionmodels/REAX-1.4
- Resultados de la ejecución pública: https://huggingface.co/datasets/decisionmodels/REAX-1.4-decision-index/tree/main/runs/reax14-public-0.3-20261126
- Parte U: https://huggingface.co/utopia-lab/utopia-r2-v1
- Parte K: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Cuantización NVFP4 de la Parte K: https://huggingface.co/machinez/karpo-decision-31B-NVFP4
- Parte D: https://huggingface.co/vllm-sr/d3-ultra
- REAX Engine: https://github.com/reaxlabs/reax-engine
- Núcleos karpo-decision: https://github.com/machinepulse-ai/karpo-decision
