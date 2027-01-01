# lastlaugh/AeroTutor-Qwen3-4B-E8-GGUF

## Resumen
AeroTutor-Qwen3-4B-E8 es un adaptador LoRA en formato GGUF para llama.cpp, entrenado sobre el modelo base Qwen/Qwen3-4B. Lo publica el usuario lastlaugh dentro del proyecto AeroTutor, una aplicación que reproduce vuelos grabados y explica lecturas de instrumentación apoyándose en pasajes de manuales de la FAA. No es un modelo completo: el repositorio solo contiene el adaptador (66 MB), no los pesos del modelo base.

El adaptador está orientado a educación y simulación aeronáutica en inglés. El proyecto lo presenta como una alternativa seleccionable dentro de AeroTutor, pero el modelo base sin modificar sigue siendo la opción por defecto porque E8 no completó más tareas y sus citas fueron más débiles. Con 389 ejemplos de entrenamiento y 78 de validación, el ajuste es muy pequeño y los resultados son exploratorios: no muestran una mejora global frente al base.

Su relevancia es acotada: sirve como ejemplo de adaptación ligera con QLoRA sobre un modelo de 4B ejecutable en consumo, pero las propias métricas del autor advierten de que el adaptador empeora la fidelidad de las citas y añade rechazos innecesarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen/Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) |
| Parámetros totales | No disponible para el adaptador; el modelo base Qwen3-4B tiene aproximadamente 4B parámetros (el recuento no está verificado en el repo) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF; probado con Qwen3-4B en GGUF Q4_K_M; el adaptador se entrenó con QLoRA 4-bit NF4 con doble cuantización |
| Idiomas soportados | Inglés (`en`) |
| Licencia | CC BY-SA 4.0 para el adaptador; el base Qwen3-4B es Apache 2.0 |
| Formato de pesos | GGUF (`adapter.gguf`, 66 MB) para llama.cpp |

Otros datos: el repo ocupa 0,1 GB; el adaptador tiene rango 16; creado el 2026-12-29; 60 descargas y 1 like en Hugging Face.

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer de unos 4B parámetros, mediante LoRA de rango 16 con alfa 16 y dropout 0,05 en todas las capas de atención y feed-forward. El entrenamiento fue un ajuste supervisado con QLoRA en 4-bit NF4 con doble cuantización, calculando la pérdida solo sobre los tokens de respuesta. Se usaron 389 ejemplos de entrenamiento y 78 de validación, con 3 épocas, tasa de aprendizaje 2e-4, 10 % de warm-up, 8 ejemplos por actualización y semilla 42. El checkpoint elegido fue el de la época 2, con la menor pérdida de validación (0,805; secuencia 0,851, 0,805, 0,829).

El entrenamiento se realizó en una única NVIDIA T4 durante 26 minutos con Transformers 5.24.1, PEFT 0.22.0, bitsandbytes 0.51.0 y el convertidor de llama.cpp. Los datos provienen de SQuAD 2.0 (100 ejemplos de entrenamiento, 40 sin respuesta), Dolly 15K cerrado (200), preguntas de manuales de la FAA (36, con pasajes del FAA-H-8083-25C) y preguntas de telemetría (53, a partir de NGAFID GATS y grabaciones de X-Plane). Las preguntas sin respuesta de SQuAD recibieron una frase fija de rechazo y la telemetría se redujo a extractos de seis lecturas. La mayoría de los enunciados de FAA y telemetría se redactaron con ChatGPT y los revisó el autor. Los scripts de entrenamiento, los datasets y el pipeline de evaluación no se distribuyen.

## Capacidades
- Generación de texto y respuesta a preguntas cerradas en inglés, orientada a contenido aeronáutico.
- Explicación de lecturas de instrumentación a partir de extractos breves de telemetría (seis lecturas con cambios calculados por código).
- Uso de pasajes de manuales de la FAA como evidencia para responder, aunque la calidad de las citas es baja según la evaluación del autor.
- Reconocimiento de evidencia ausente: el adaptador contestó correctamente en 5 de 9 casos de este tipo (el base, en 6 de 9), con 2 rechazos innecesarios frente a 0 del base.
- Integración en llama.cpp mediante Vulkan y en la aplicación AeroTutor, donde se selecciona como alternativa al modelo base.
- No hay información sobre tool calling, function calling, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso
- Simulación de vuelo con explicación de instrumentación: dentro de AeroTutor, el adaptador reproduce vuelos grabados y explica lecturas de instrumentos usando pasajes de manuales. Solo como herramienta educativa, nunca como soporte a decisiones reales de vuelo.
- Formación en aeronáutica para estudiantes: responder a preguntas cerradas del manual FAA-H-8083-25C con pasajes de referencia. Adecuado por su bajo coste de inferencia, pero hay que verificar manualmente las citas.
- Investigación sobre ajuste fino de LLM pequeños: el adaptador sirve como ejemplo reproducible de QLoRA (rango 16, 3 épocas, T4) con registro completo de ajustes en `run.json`.
- Evaluación de fidelidad de citas en sistemas RAG: el caso contrasta un adaptador que mejora la corrección factual (0,80 frente a 0,71) pero reduce el apoyo de la cita (0,30 frente a 0,74), útil para estudiar el equilibrio entre ambos.
- Detección de rechazo ante evidencia insuficiente: el adaptador evita inventar respuestas cuando falta evidencia en 5 de 9 casos, aunque también rechaza en 2 de 15 casos respondibles.
- Pruebas de despliegue de adaptadores GGUF en llama.cpp: permite validar el flujo de carga de LoRA en GGUF, verificación por SHA-256 y servidor local con Vulkan en hardware moderado.
- Demostración de aplicaciones educativas offline: el adaptador pesa 66 MB, se añade a Qwen3-4B en Q4_K_M y puede ejecutarse en local sin conexión para demostraciones en aula.

## Benchmarks y rendimiento
El autor evalúa el modelo base y E8 sobre las mismas 24 pruebas congeladas antes del entrenamiento, con prompts, evidencia y ajustes idénticos. Un asistente de IA puntuó las respuestas sin conocer el modelo.

| Puntuación asistida por IA | Modelo base | E8 |
|---|---:|---:|
| Respuestas con afirmación no respaldada | 10 de 24 | **7 de 24** |
| Finalización de la tarea (0 a 1) | **0,71** | 0,69 |
| Corrección factual de las conclusiones (0 a 1) | 0,71 | **0,80** |
| La cita respalda la afirmación (0 a 1) | **0,74** | 0,30 |
| Reconoce evidencia ausente | **6 de 9** | 5 de 9 |
| Rechazo innecesario | **0 de 15** | 2 de 15 |

En una segunda evaluación manual sobre 4 respuestas de cada modelo, las afirmaciones no respaldadas fueron iguales (2 de 4 en ambos) y la finalización de la tarea fue 0,75 para E8 frente a 0,50 del base. El autor concluye que los resultados son exploratorios y no muestran una mejora global. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra en la información proporcionada. Al ser un adaptador sobre Qwen3-4B, la memoria necesaria corresponde al modelo base. Con GGUF Q4_K_M de un modelo de ~4B suele quedar en el entorno de unos pocos GB de VRAM, aunque el autor no publica medidas concretas.
- GPU recomendadas: el único hardware documentado es una NVIDIA T4 para el entrenamiento (26 minutos con QLoRA 4-bit). No se indican GPU recomendadas para inferencia.
- Consumer GPU: no hay confirmación oficial. El autor solo indica que la inferencia se probó con llama.cpp y Vulkan; por el tamaño del base en Q4_K_M es razonable que quepa en GPU de consumo, pero es una inferencia no verificada.
- Despliegue: llama.cpp con Vulkan y la aplicación AeroTutor (servidor de inferencia `scripts.run_inference_server` y backend FastAPI en `backend.app`, con UI en http://127.0.0.1:8000). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Descarga de los ficheros de ejecución: `adapter.gguf` y `run.json` mediante `huggingface_hub` en la revisión `33755ec5efbf4190c31ba0365ae0cb540e16abd2`.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AeroTutor-Qwen3-4B-E8 | Qwen/Qwen3-4B | Adaptador LoRA sobre ~4B | No disponible | Preguntas aeronáuticas en inglés con citas | CC BY-SA 4.0 (adaptador); Apache 2.0 base | Hugging Face, 66 MB, 60 descargas |
| Qwen/Qwen3-4B (base) | — | ~4B | No disponible | Uso general | Apache 2.0 | Modelo completo en Hugging Face |
| `ziksy/faa-aviation-training` | — | No disponible | No disponible | Conjunto de preguntas de aviación de la FAA | Apache 2.0 | Dataset en Hugging Face |

El modelo base Qwen3-4B queda por delante de E8 en finalización de tarea (0,71 frente a 0,69) y en fidelidad de citas (0,74 frente a 0,30), mientras E8 mejora la corrección factual (0,80 frente a 0,71) y reduce las afirmaciones no respaldadas (7/24 frente a 10/24). No se identifican otros adaptadores comparables en la información disponible.

## Limitaciones y advertencias
- Solo para educación y simulación: no es un producto aeronáutico certificado y no debe usarse para decisiones reales de vuelo.
- Las citas a menudo no respaldan la afirmación que siguen: puntuación de 0,30 frente a 0,74 del base.
- No muestra una mejora global frente al base y el autor lo recomienda solo como alternativa, no por defecto.
- Añade rechazos innecesarios (2 de 15 frente a 0 del base) y a veces rechaza preguntas generales que el base responde.
- Solo inglés; no se documenta soporte multilingüe.
- Sesgos: los datos de FAA y telemetría tienen enunciados redactados con ChatGPT revisados por una persona; SQuAD y Dolly proceden de Wikipedia, con los sesgos de esas fuentes.
- Riesgo de alucinación: persisten 7 de 24 respuestas con afirmaciones no respaldadas; y la telemetría se redujo a extractos de seis lecturas.
- Restricciones de licencia: el adaptador es CC BY-SA 4.0 (obliga a compartir igual y atribuir) y el base Apache 2.0; hay que cumplir ambas al redistribuir.
- Dependencia de fijar el modelo base a la revisión `1cfa9a7208912126459214e8b04321603b3df60c`; el autor no firma versiones posteriores.
- Los scripts de entrenamiento, datasets y pipeline de evaluación no se publican, lo que limita la reproducibilidad completa.
- El repositorio no contiene el modelo base; sin Qwen3-4B en GGUF el adaptador no ejecuta nada.

## Enlaces
- Adaptador en Hugging Face: https://huggingface.co/lastlaugh/AeroTutor-Qwen3-4B-E8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio AeroTutor en GitHub: https://github.com/thelastlaughstandstrong/LLM-Assistant-for-Aviation-Training
- SQuAD: https://rajpurkar.github.io/SQuAD-explorer/
- Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Preguntas de aviación de la FAA: https://huggingface.co/datasets/ziksy/faa-aviation-training
- Manual FAA-H-8083-25C: https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak
- Telemetría NGAFID GATS: https://huggingface.co/datasets/NGAFID2025ANON/NGAFID-LOCI-GATS-Anonymous
- Grabaciones de X-Plane (Zenodo, Emy Arts, DLR): https://doi.org/10.5281/zenodo.11126713
