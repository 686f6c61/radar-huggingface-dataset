# fansam39/agentic-motion-editing

## Resumen

Agentic Motion Editing es un adaptador LoRA de video a video desarrollado por el usuario fansam39, publicado bajo el identificador `fansam39/agentic-motion-editing`. El modelo transforma el generador de vídeo Go-with-the-Track (basado en Wan2.2-T2V-A14B a resolución 480P) en un modelo de edición de movimiento que renderiza un vídeo editado a partir de tres entradas: el vídeo original, sus point tracks de origen y los point tracks objetivo de la edición. Forma parte del proyecto de investigación "Agentic Video Motion Editing with Point Tracks", cuyo código está disponible en GitHub.

Técnicamente se compone de dos ficheros de pesos LoRA de rango 64 (alpha 64) aplicados sobre las capas de auto-atención (`q`, `k`, `v`, `o`) y las capas feed-forward (`ffn.0`, `ffn.2`) de cada bloque del DiT, junto con una copia reentrenada del parámetro `ref_emb` del modelo base. Los checkpoints corresponden al paso 1300 de entrenamiento a 832×480 con 49 fotogramas, y el repositorio ocupa 1,6 GB.

La relevancia de esta ficha es limitada por el momento: el modelo no acumula descargas ni interacciones y la información publicada se restringe a la model card y al repositorio de código asociado. No se han publicado resultados de benchmarks ni detalles sobre la composición del dataset de entrenamiento, por lo que buena parte de las especificaciones quedan marcadas como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Wan2.2-T2V-A14B, variante Go-with-the-Track 480P) |
| Parametros totales | no disponible (adaptador LoRA de rango 64) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (49 fotogramas a 832×480 por muestra de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los modelos base conservan sus propias licencias) |
| Formato de pesos | safetensors (`high_step001300.safetensors`, `low_step001300.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Go-with-the-Track, un modelo construido a partir de Wan2.2-T2V-A14B en su configuración de 480P. Wan2.2-T2V-A14B emplea una arquitectura de mezcla de expertos (MoE) con dos expertos, uno de alto ruido y otro de bajo ruido, y el LoRA replica esa separación: se publican dos ficheros, `high_step001300.safetensors` para el experto de alto ruido y `low_step001300.safetensors` para el de bajo ruido. Cada fichero contiene pesos LoRA de rango 64 con alpha 64 insertados en `self_attn.q`, `self_attn.k`, `self_attn.v`, `self_attn.o`, `ffn.0` y `ffn.2` de todos los bloques del DiT, además de una versión reentrenada del parámetro `ref_emb` del modelo base.

Los checkpoints corresponden al paso 1300 de un entrenamiento realizado a resolución 832×480 con secuencias de 49 fotogramas. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La innovación principal no reside en el adaptador en sí, sino en el pipeline de edición condicionada por point tracks: el modelo recibe el vídeo original y las trayectorias de puntos de origen y destino, y genera el vídeo editado respetando el movimiento especificado por el usuario.

## Capacidades

- Edición de movimiento en vídeo: renderiza un vídeo nuevo a partir de un vídeo fuente y de trayectorias de puntos de origen y destino.
- Control fino del movimiento mediante point tracks, lo que permite desplazar objetos o regiones concretas sin regenerar la escena completa.
- Generación de vídeo condicionada por trayectorias, heredada de la arquitectura de difusión del modelo base Wan2.2-T2V-A14B.
- Separación por expertos de ruido (alto y bajo), lo que permite aplicar cada adaptador en la fase correspondiente del proceso de difusión.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada, aunque el nombre del proyecto ("agentic") sugiere un pipeline de agentes externo en el repositorio de código.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, visión o audio.

## Casos de uso

- Postproducción de vídeo con control de movimiento: el modelo permite modificar la trayectoria de un objeto en una secuencia existente proporcionando los point tracks de origen y destino, útil para correcciones en montaje sin regrabar la escena.
- Efectos visuales asistidos: un artista puede definir trayectorias precisas sobre un plano y generar la versión editada respetando la iluminación y el estilo del metraje original.
- Prototipado rápido de animaciones: a partir de un vídeo de referencia y trayectorias dibujadas, se generan variantes de movimiento para validar ideas antes de una producción completa.
- Investigación en edición de vídeo: sirve como base reproducible para experimentar con control por point tracks, dado que el código y los pesos están publicados.
- Automatización de pipelines de edición por agentes: el proyecto "Agentic Video Motion Editing" plantea un flujo donde un agente interpreta instrucciones y genera las trayectorias objetivo que alimentan al modelo.
- Docencia y divulgación: permite demostrar técnicas de difusión condicionada por trayectorias en cursos de visión por computador o generación de vídeo.
- Pruebas de concepto en publicidad: generación de variaciones de movimiento de producto sobre un plano rodado, con control explícito de la trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 1,6 GB, pero requiere cargar el modelo base Go-with-the-Track (Wan2.2-T2V-A14B, 480P) para funcionar, cuyo peso no se detalla en la información disponible.
- VRAM estimada para inferencia: no disponible; dependerá del modelo base completo y de la resolución (832×480) y longitud (49 fotogramas) de las secuencias.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (variante A14B de Wan2.2), es previsible que requiera GPUs de gama alta tipo A100 o H100, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio indica usar `v2v/sample.py` con el argumento `--lora-dir checkpoints/lora`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic Motion Editing (este) | LoRA video a video sobre Wan2.2-T2V-A14B | no disponible (rango 64) | 832×480, 49 fotogramas | Apache-2.0 | Hugging Face, 0 descargas |
| Go-with-the-Track | Modelo base de generación/edición con point tracks | no disponible | 480P | según modelo base | Hugging Face |
| Wan2.2-T2V-A14B | Generación texto a vídeo (MoE, dos expertos) | 14B (aproximado por el nombre) | no disponible | según modelo base | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones cuantitativas ni comparaciones con otros métodos de edición de vídeo, por lo que el rendimiento real es desconocido.
- El modelo no funciona de forma autónoma: requiere el modelo base Go-with-the-Track y el pipeline del repositorio de GitHub para generar resultados.
- Depende de point tracks de origen y destino de calidad; errores en las trayectorias probablemente degradan el resultado, aunque no se documenta formalmente.
- Resolución y longitud limitadas a la configuración de entrenamiento (832×480, 49 fotogramas); no se especifica comportamiento fuera de ese rango.
- Sesgos conocidos: no disponibles. Al heredar el modelo base, es probable que arrastre sesgos de los datos de entrenamiento de Wan2.2, pero no se documenta.
- Riesgo de alucinación visual: no cuantificado; los modelos de difusión de vídeo pueden generar artefactos o movimientos inconsistentes.
- Restricciones de licencia: los pesos del adaptador son Apache-2.0, pero Wan2.2 y Go-with-the-Track mantienen sus propias licencias, que deben revisarse para uso comercial.
- Proyecto con 0 descargas y 0 interacciones: no hay evidencia de uso en producción ni de validación por la comunidad.
- Idiomas soportados no documentados; al ser un modelo de vídeo, la relevancia lingüística es indirecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansam39/agentic-motion-editing
- Repositorio del proyecto: https://github.com/cdfan0627/Agentic-Video-Motion-Editing
- Modelo base Go-with-the-Track: https://huggingface.co/Eyeline-Labs/Go-with-the-Track
- Modelo base Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
