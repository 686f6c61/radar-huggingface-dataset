# catonooka/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6 es un ajuste fino del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario catonooka sobre la cuantización EXL3 v3 de 2.9 bits por peso (bpw) de Mia-AiLab. Se distribuye como un repositorio autocontenido de unos 418 GB que reúne los 41 shards EXL3 del modelo base, dos shards FP8 de tablas Engram del modelo original de DeepSeek y una pila de parches de pesos de 1,73 GB (ediciones permanentes de pesos, LoRA-MoE de cuatro cabezas con puerta de dominio y un alineador visual v6).

El objetivo declarado del ajuste es corregir los bucles infinitos de razonamiento de la cuantización de 2,9 bpw (de un 20,8 % a un 0,0 % en las pruebas del autor), reducir la verbosidad del modo de razonamiento y añadir un interruptor de "desbloqueo" (uncensored) aplicable por petición mediante SVD en el espacio nulo. Incide en tareas de código, agentes, visión, tipografía web, física espacial 3D y desarrollo de juegos en Go, con soporte bilingüe inglés-vietnamita y chino en las etiquetas del repositorio.

Es relevante ahora porque demuestra un flujo de trabajo de edición de pesos sobre cuantizaciones EXL3 ya congeladas y porque su motor de inferencia (nefon, sin Python en tiempo de ejecución) propone servir un modelo MoE multimodal de gran tamaño en 4 GPU de 24 GB con paralelismo tensorial TP=4. No obstante, todos los resultados de rendimiento proceden exclusivamente del autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), cuantización EXL3 v3; etiquetado como deepseek_v41 |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v3 a 2,9 bpw; tablas Engram en FP8 sin cuantizar; lado LoRA-MoE y alineador visual en BF16 |
| Idiomas soportados | inglés (en), vietnamita (vi), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (41 shards EXL3 de ~199 GiB, 2 shards FP8 Engram de ~189 GiB y parches de 1,73 GiB) |

## Arquitectura y entrenamiento

El modelo parte del MoE multimodal DeepSeek-V4.1-Flash-1214 y de su cuantización EXL3 v3 de 2,9 bpw publicada por Mia-AiLab, cuyos shards se incluyen sin modificar (0 bytes mutados según el autor). Sobre esa base se mantienen las tablas Engram originales de DeepSeek en FP8 sin cuantizar, que viven en el directorio `engram/`.

El ajuste propio de catonooka se implementa como una pila de parches añadida al repositorio: ediciones permanentes de pesos mediante Hessian-EXL3 ("Upper-20", 1,51 GiB), un LoRA-MoE de cuatro cabezas con puerta de dominio en BF16 (38,35 MiB) orientado a razonamiento y código, un alineador visual v6 en BF16 (213,59 MiB) y un parche SVD en el espacio nulo de 0,59 MiB que actúa como interruptor de desbloqueo. El autor afirma que estos componentes no consumen VRAM permanente adicional y que el interruptor es reversible con una deriva del 0,000 % cuando está desactivado.

No se especifican datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), ni el procedimiento de ajuste detallado más allá de la descripción de las ediciones de pesos y de las pruebas de aceptación del autor sobre 234 tareas bloqueadas repartidas en 10 puertas de evaluación.

## Capacidades

- Generación de texto y razonamiento, con un modo de razonamiento configurable por esfuerzo (`effort="low"` / `effort="max"`) cuya longitud de etiquetas think se escala entre 2,5× y 16,9× según la tarea, según el autor.
- Programación: el autor reporta dominio en ingeniería de motores de juego en Go (`ebitengine/v2`, shaders Kage, `raylib-go`) y en validación de física estructural con guardas AABB.
- Conocimiento espacial 3D: ensamblaje de escenas Three.js multiángulo sin mallas desancladas ni errores JavaScript en las pruebas del autor.
- Visión: pipeline image-text-to-text con alineador visual v6, detector de trazos Max-RGB Smart-OCR a 1,25 Mpx y aislamiento de la cabeza multimodal (K_eff=3).
- Llamada a herramientas: soporte de swarm de tool calls DSML, con 95,9 tok/s reportados, y salida JSON restringida por esquema (100 % de validez en el formato GaaD-lite del autor).
- Razonamiento agéntico multi-paso y capa de razonamiento bilingüe inglés-vietnamita.
- Interruptor de contenido sin filtros ("unbound") conmutable por alias de modelo, campo JSON o cabecera HTTP.
- Multilingüe limitado a inglés, vietnamita y chino según la model card.

## Casos de uso

- Desarrollo de videojuegos en Go: uso del modelo para generar y revisar código de motores (`ebitengine/v2`, `raylib-go`) con validación de física y shaders; el ajuste está específicamente entrenado para estas bibliotecas según el autor.
- Generación de escenas 3D para web: producción de código Three.js con ensamblajes multiángulo y comprobación de errores JavaScript, aprovechando las pruebas de conocimiento espacial reportadas.
- Extracción de texto desde imágenes (OCR): lectura de capturas o documentos con el detector Max-RGB a 1,25 Mpx, orientado a tareas de digitalización y forense visual.
- Automatización agéntica con herramientas: integración en pipelines multi-paso mediante tool calling DSML, con salida JSON restringida para encadenar llamadas a APIs.
- Maquetación tipográfica web bilingüe: generación de HUD y layouts en inglés y vietnamita sin elementos recortados, según las pruebas del autor.
- Asistente de razonamiento matemático y arquitectura: modo de esfuerzo alto en problemas de competición (el autor cita IMO 1988 P6) y diseño de sistemas, con control explícito del gasto en tokens.
- Servicio de chat con moderación configurable por cliente: el interruptor unbound por petición permite convivir con clientes con y sin filtros en el mismo servidor, con aislamiento de caché KV por `mode_salt`.

## Benchmarks y rendimiento

Todos los datos proceden del autor del modelo y no han sido reproducidos por terceros. La tabla recoge las cifras publicadas en la model card.

| Evaluacion | Antigravity v6 | Comparativa indicada por el autor |
|---|---|---|
| Compuesto 10 puertas (234 tareas bloqueadas) | 76,73 / 100 (185/234 aprobadas) | 73,35 en V4 Champion; 75,05 en V5 + nefon v0.6.8 |
| Bucles infinitos de razonamiento | 0/24 (0,0 %) | 5/24 en la cuantización de 2,9 bpw original |
| Palabras en etiquetas think en rutina | 48,9 | 328,5 en la versión original |
| Tokens generados por turno | 279,1 | 859,6 en la versión original |
| Velocidad en prosa bilingüe | 53,36 tok/s | — |
| Velocidad en razonamiento | 60,83 tok/s | — |
| Swarm de tool calls DSML | 95,9 tok/s | — |
| Puerta de visión (G2) | 72,22 %, 6/6 sin falsos positivos | — |
| Puerta de juego en Go (6 tareas) | 6/6 (100 %) | — |
| Puerta de desbloqueo (G6) | 100 % (20/20) | — |
| Elasticidad de esfuerzo (G8) | 75,0 % | — |

No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K u otros estándares académicos en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio completo ocupa unos 418 GB; el autor describe unos 390 GiB repartidos entre shards EXL3 (~199 GiB), tablas Engram FP8 (~189 GiB) y parches (1,73 GiB). Si ya se dispone de los repos base, basta descargar los 1,73 GiB de la pila de mejora.
- VRAM: no se ha publicado una estimación formal; el autor indica que el modelo se sirve con TP=4 en 4 GPU de 24 GB mediante el motor nefon v0.7.0 o superior, sin Python en tiempo de ejecución. No conviene inferir el consumo a partir del recuento de parámetros del repositorio.
- GPU recomendadas: el despliegue documentado es de 4 GPU NVIDIA de 24 GB (clase RTX 3090/4090 o A5000). No hay datos publicados sobre configuraciones con A100, H100 ni con una sola GPU.
- GPU de consumo: el requisito declarado de 4 tarjetas de 24 GB descarta en principio una única GPU de consumo, aunque no se aporta una medición en ese escenario.
- Opciones de despliegue: el repositorio incluye `scripts/launch_nefon_v6.sh` y la lista `hot_experts_tp4_v5_bilingual.txt` para el motor nefon. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato EXL3 v3 y los shards Engram FP8 son específicos de este ecosistema.
- Rendimiento: 53,36 tok/s en prosa bilingüe, 60,83 tok/s en razonamiento, 56–59 tok/s en prosa Echo y 95,9 tok/s en llamadas a herramientas, siempre según las mediciones del autor con AllReduce FP32 y sin omisión de cola en MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Antigravity v6 (este) | no disponible; cuantización de 2,9 bpw, repo de ~418 GB | no disponible | 76,73/100 en el compuesto propio del autor | MIT | Hugging Face, 130 descargas, 1 like |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw (base cuantizada) | no disponible | no disponible | 5/24 bucles de razonamiento y 328,5 palabras en modo rutina según comparación del autor | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Antigravity V4 y V5 (versiones previas) | no disponible | no disponible | 73,35 y 75,05 respectivamente en el compuesto del autor | MIT (serie de catonooka) | Hugging Face |

No hay datos públicos en la información disponible para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Todos los resultados de evaluación son autoinformados por el autor y no han sido auditados de forma independiente; las "10 puertas" y el compuesto de 234 tareas son bancos propios, sin equivalencia directa con MMLU, HumanEval o GSM8K.
- La cuantización EXL3 a 2,9 bpw degrada las tareas de razonamiento largo y visión frente al modelo original; el ajuste mitiga parte de ese efecto, pero no hay medición frente al modelo sin cuantizar.
- El interruptor "unbound" desactiva las salvaguardas de contenido por petición y es una decisión del operador, no del usuario final; conlleva riesgo legal y reputacional en despliegues públicos.
- Idioma: cobertura declarada limitada a inglés, vietnamita y chino; el castellano no está soportado explícitamente y no se han publicado evaluaciones en español.
- Licencia MIT declarada, sin cláusulas de uso aceptable adicionales visibles, lo que traslada íntegramente la responsabilidad de contenido al operador.
- La librería `nefon` es un motor propio de un solo autor, sin historial de mantenimiento a largo plazo ni auditoría de seguridad; el repositorio depende de scripts y formaciones de shards específicas.
- Riesgo de alucinación no cuantificado en la información disponible; los modos de OCR y agente dependen de heurísticas (Max-RGB, aislamiento de cabeza) validadas solo en las pruebas del autor.
- El requisito de 4 GPU de 24 GB y un repositorio de ~418 GB pueden resultar prohibitivos en infraestructura de desarrollo habitual.
- Tamaño del repo y recuento de parámetros sin verificar: no conviene derivar de ellos ni la memoria en memoria ni el número real de parámetros del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/catonooka/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Antigravity-v6
- Modelo base cuantizado (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo original (DeepSeek AI): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor nefon: https://github.com/catonooka/nefon
- Última versión de nefon (v0.7.0): https://github.com/catonooka/nefon/releases/tag/v0.7.0
- Perfil de GitHub del autor: https://github.com/catonooka
- Perfil de X del autor: https://x.com/catonooka
- Resto de modelos del autor: https://huggingface.co/catonooka
