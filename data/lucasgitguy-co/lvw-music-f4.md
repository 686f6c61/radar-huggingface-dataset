# Lucasgitguy-co/LvW-Music-f4

## Resumen

LvW-Music-f4 es un derivado del modelo de generación musical ACE Music v1 Flash, publicado por el usuario Lucasgitguy-co. Se trata de un ajuste fino por destilación del DiT (Diffusion Transformer) del modelo base, cuyo objetivo es reducir el número de pasos de muestreo necesarios para renderizar audio: de los 17 pasos del solver AB3 original a solo 4 pasos Euler, manteniendo una calidad espectral cercana a la del profesor.

El modelo no modifica el decodificador de audio ni el modelo de lenguaje del sistema original; únicamente sustituye la carpeta `dit` por una versión con un adaptador LoRA de rango 32 fusionado en bfloat16. Está entrenado con 70 canciones de 52 segundos generadas por el propio pipeline upstream, lo que da 418 ventanas de entrenamiento con dos pasadas de ruido cada una.

Su relevancia práctica es la eficiencia: en una ventana de 30,72 segundos el modelo tarda 7,2 segundos en un MacBook Air M4 frente a los 28,6 segundos del profesor de 17 pasos, con una distancia espectral de 3,13 dB respecto al profesor (frente a 4,49 dB del Euler plano de 4 pasos). El repositorio ocupa 6,0 GB y la licencia es la ACE Music v1 Flash Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 24 capas con proyección GDN, destilado por LoRA |
| Parametros totales | no disponible (adaptador LoRA de 31M parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30,72 s (768 frames) por renderizado |
| Tipos de cuantizacion | bfloat16 (pesos fusionados), float32 (adaptador LoRA); float16 probado sin mejora de velocidad |
| Idiomas soportados | no disponible (generación musical, no texto) |
| Licencia | ace-music-v1-flash-community-license |
| Formato de pesos | safetensors (carpeta `dit/` fusionada en bfloat16 y `adapter.safetensors` en float32) |

## Arquitectura y entrenamiento

El modelo es un DiT de 24 capas que actúa como red de difusión sobre latentes de audio. El ajuste consiste en un LoRA de rango 32 aplicado a todas las capas lineales del backbone (31 millones de parámetros), excepto la proyección de entrada GDN de las capas 18 a 23, que el refinador lee directamente. Los codificadores de texto, embeddings y cabezas de salida permanecen sin cambios respecto al modelo base.

El entrenamiento es una destilación de trayectoria: el profesor (AB3 con 16 intervalos, 17 pasos) guarda su estado en cada cuarto nodo de su rejilla, que coincide exactamente con la rejilla Euler de 4 pasos. El estudiante aprende, en cada uno de esos 4 nodos, la velocidad media del profesor hacia el siguiente nodo. Se usaron 70 canciones de 52 segundos de los ejemplos integrados (ninguna de las 8 prompts de validación), con dos renderizados por ventana y 418 ventanas en total. El entrenamiento fue de 1000 pasos, batch 1, AdamW con learning rate 1e-4, warm-up y decaimiento coseno, autocast bfloat16 con gradient checkpointing, sobre PyTorch en MPS: 6,8 GB de memoria, unos 8,5 s por paso y 2,5 horas en total.

## Capacidades

- Generación de música y canciones a partir de texto (caption) y letra (lyrics), con renderizado por ventanas de 30,72 segundos.
- Muestreo rápido en 4 pasos Euler, con una fidelidad espectral de 3,13 dB respecto al profesor de 17 pasos.
- Compatible con el pipeline de streaming del modelo base para generar canciones completas (52 s renderizados en 1 min 42 s frente a unos 3 min del profesor).
- Sustitución directa de la carpeta `dit` del modelo base, sin cambios en el decodificador de audio ni en el modelo de lenguaje.
- Soporte de adaptador LoRA separado (`adapter.safetensors`) para inyectarlo en tiempo de carga con el hook del repositorio de código.
- Compatibilidad con el backend MLX y con el backend PyTorch del sistema original (en PyTorch es necesario usar la carpeta fusionada).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusión de audio, no un LLM.

## Casos de uso

- Generación musical interactiva: el modelo permite iterar sobre una canción en 4 pasos por ventana, lo que reduce el tiempo de respuesta en herramientas de composición asistida donde el usuario ajusta caption y letra repetidamente.
- Producción de maquetas en hardware de consumo: al renderizar una ventana de 30,72 s en 7,2 s en un MacBook Air M4 de 16 GB, es viable generar borradores musicales en portátiles sin GPU dedicada.
- Prototipado de bandas sonoras para vídeo: la reducción de 28,6 s a 7,2 s por ventana permite generar varias variantes de un mismo fragmento y elegir la mejor sin esperas largas.
- Integración en pipelines de streaming: con 3,47 dB de distancia respecto al profesor en una canción completa de 52 s, sirve para generar música en segundo plano en aplicaciones de creación de contenido donde la latencia importa más que la fidelidad absoluta.
- Investigación sobre destilación de modelos de difusión: el repositorio incluye `gate.json`, `bench.json` y `train.jsonl` con puntuaciones, tiempos y pérdida de entrenamiento, útiles para reproducir o comparar técnicas de destilación few-step.
- Despliegue en servidores con API HTTP: el modelo acepta `"sampler": "euler", "steps": 4` en la petición, lo que permite ofrecer generación musical como servicio con menor coste de cómputo por petición.
- Evaluación comparativa de solvers: al mantener los mismos tokens, letra y ruido que el profesor, permite medir el impacto de reducir pasos de muestreo en la calidad espectral del audio final.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 24 ventanas de validación de 8 canciones no vistas en entrenamiento. Todas las configuraciones renderizan los mismos tokens, letra y ruido. Tiempos medidos con el DiT en MLX sobre un MacBook Air M4 (16 GB) para una ventana de 768 frames.

| DiT | Pasos | Error latente | Distancia espectral | Segundos por ventana |
|---|---:|---:|---:|---:|
| Upstream AB3, 16 intervalos (profesor) | 17 | 0 | 0 | 28,6 |
| Upstream AB3, 7 intervalos | 8 | 0,079 | 2,48 dB | 14,5 |
| Upstream Euler, 4 pasos | 4 | 0,220 | 4,49 dB | 7,1 |
| LvW-Music-f4, 4 pasos | 4 | 0,134 | 3,13 dB | 7,2 |

En canción completa de 52 s por el pipeline de streaming (prompt 006 de validación, misma semilla): 3,47 dB respecto a la canción del profesor, frente a 12,6 dB entre dos canciones no relacionadas. Tiempo total de 1 min 42 s frente a unos 3 min del profesor.

Pruebas adicionales en PyTorch sobre MPS (una ventana de 768 frames, mediana de 2 ejecuciones tras calentamiento):

| DiT | Variante | Pasos | Segundos | Cambio latente vs bfloat16 |
|---|---|---:|---:|---:|
| Upstream AB3 | eager bfloat16 | 16 | 31,7 | |
| Upstream AB3 | eager float16 | 16 | 32,2 | 1,2% |
| LvW-Music-f4 | eager bfloat16 | 4 | 8,0 | |
| LvW-Music-f4 | eager float16 | 4 | 7,9 | 0,7% |

`torch.compile` no funciona en MPS en este entorno (TorchInductor genera un kernel Metal que falla con `InductorError: SyntaxError`). En NVIDIA no se han probado TensorRT ni FP8 por falta de GPU del autor.

## Requisitos de hardware

- VRAM estimada: el entrenamiento usó 6,8 GB en MPS con gradient checkpointing; la inferencia del DiT fusionado en bfloat16 requiere menos, aunque no se publica una cifra exacta de VRAM de inferencia.
- GPU recomendadas: Apple Silicon (M4 probado, 16 GB unificados); en NVIDIA el modelo base ya compila el DiT con TorchInductor cuando `ACEMUSIC_COMPILE=1`, pero el autor no ha probado esta versión en NVIDIA.
- Cabe en GPU de consumo: sí, al menos en un MacBook Air M4 de 16 GB; no hay datos publicados para RTX 4090, A100 o H100 con esta versión concreta.
- Opciones de despliegue: backend MLX (con hook para fijar solver y pasos), backend PyTorch (requiere carpeta `dit` fusionada), API HTTP del sistema ACE Music v1 Flash con `"sampler": "euler", "steps": 4`, y línea de comandos upstream con el hook `AFT_STEPS=4 AFT_SAMPLER=euler`.
- Latencia y throughput: 7,2 s por ventana de 30,72 s en MLX sobre M4; 8,0 s por ventana en PyTorch eager bfloat16 sobre MPS; 1 min 42 s para una canción completa de 52 s por streaming.

## Comparativa con modelos similares

| Modelo | Pasos | Distancia espectral | Tiempo por ventana (M4) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LvW-Music-f4 | 4 | 3,13 dB | 7,2 s | ace-music-v1-flash-community-license | Hugging Face (Lucasgitguy-co/LvW-Music-f4) |
| ACE Music v1 Flash, AB3 16 intervalos | 17 | 0 dB (referencia) | 28,6 s | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| ACE Music v1 Flash, AB3 7 intervalos | 8 | 2,48 dB | 14,5 s | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |
| ACE Music v1 Flash, Euler 4 pasos | 4 | 4,49 dB | 7,1 s | ace-music-v1-flash-community-license | Hugging Face (ACE-Music/ACE-Music-V1-Flash) |

No se dispone de datos comparativos con otros modelos de generación musical de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Las ventanas de continuación (que prosiguen audio anterior) son peores que las primeras ventanas: 3,32 dB frente a 2,75 dB de distancia espectral al profesor.
- El modelo no alcanza la fidelidad de 8 pasos del original (2,48 dB), por lo que en usos donde la calidad espectral sea crítica conviene valorar el solver AB3 con 7 intervalos.
- Solo se ha validado en Apple Silicon con MLX; el rendimiento en NVIDIA, TensorRT o FP8 no está probado.
- `torch.compile` falla en MPS con este entorno, lo que limita optimizaciones adicionales en PyTorch sobre Apple.
- El hook que fija solver y pasos solo lo lee el backend MLX; el backend PyTorch exige usar la carpeta `dit` fusionada.
- Es un Model Derivative bajo la ACE Music v1 Flash Community License Agreement: se aplican las políticas de uso, atribución y términos comerciales de dicha licencia, que deben revisarse antes de un uso comercial.
- No está afiliado ni respaldado por ACE Music ni por TimeDomain, Inc.
- Al ser un modelo de difusión de audio, no ofrece capacidades de texto, razonamiento, tool calling ni agentes; no debe evaluarse como un LLM.
- No se han publicado análisis de sesgos del contenido musical generado ni evaluaciones subjetivas de calidad (MOS) en la información disponible.
- Riesgo de alucinación en el sentido de que la letra o el estilo solicitados pueden no corresponderse fielmente con el audio generado; no hay métricas publicadas al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Repositorio de código, entrenamiento y evaluación: https://github.com/Gitguy268/lvw-music-f4
- Guía de instalación de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/INSTALL.md
- Sitio de ACE Music: https://acemusic.ai
- Licencia: LICENSE dentro del repositorio del modelo
