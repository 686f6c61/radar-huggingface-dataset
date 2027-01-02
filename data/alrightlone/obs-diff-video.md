# Alrightlone/OBS-Diff-Video

## Resumen

OBS-Diff-Video es una coleccion de checkpoints podados del modelo de generacion de video text-to-video Wan2.1-T2V-1.3B de Alibaba, publicada por el autor Alrightlone (Junhan Zhu). El objetivo es reducir el coste computacional de la inferencia mediante poda estructurada one-shot (sin reentrenamiento posterior) aplicando el metodo OBS-Diff, acompañado de una linea base de poda por magnitud L1 con la misma tasa de sparsity para comparar.

La coleccion incluye cuatro variantes podadas al 15% y al 25% de sparsity, con reducciones de MACs del 15,5% y 23,8% respectivamente, y aceleraciones de 1,17x y 1,27x por video en una GPU H20. La evaluacion en VBench (6 dimensiones, 480p, 81 frames, 50 pasos) muestra que OBS-Diff preserva mejor la calidad que la poda L1 a igualdad de sparsity, especialmente en consistencia de sujeto, movimiento y calidad estetica.

Es relevante porque demuestra que es posible comprimir modelos de difusion de video sin finetuning y con perdida acotada de calidad, un caso poco explorado frente a la poda de LLMs. El modelo base tiene 1.300 millones de parametros y genera video a partir de texto en ingles; la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (Wan2.1-T2V-1.3B) con poda estructurada one-shot |
| Parametros totales | Reduccion del 12,1% (15% sparsity) y 19,5% (25% sparsity) respecto al base de 1,3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (generacion de video, 81 frames por defecto a 480p) |
| Tipos de cuantizacion | No disponible (checkpoints en bfloat16; repo de 9,6 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato diffusers; requiere reestructuracion de bloques antes de cargar) |

## Arquitectura y entrenamiento

Los checkpoints derivan de Wan2.1-T2V-1.3B-Diffusers, un modelo de difusion de video text-to-video con backbone transformer y un VAE (AutoencoderKLWan) para codificar y decodificar frames. La poda es estructurada y uniforme en los 30 bloques del transformer: se eliminan cabezas de atencion (attn1 y attn2) y neuronas de FFN con la misma proporcion en todos los bloques (10/12 cabezas y 7616/8960 neuronas al 15%; 9/12 y 6720/8960 al 25%). No hay finetuning posterior a la poda: los pesos supervivientes se mantienen tal cual, lo que hace que la tecnica sea estrictamente one-shot.

Un detalle tecnico importante es que Wan normaliza Q y K con un unico RMSNorm sobre todas las cabezas. Para que la estadistica de normalizacion siga siendo exacta tras eliminar cabezas, las filas Q/K podadas se conservan al final de `to_q` y `to_k`, aunque nunca entran en la atencion. Por eso la reduccion de parametros (12,1% y 19,5%) es menor que la reduccion de MACs (15,5% y 23,8%). Los indices exactos se registran en `prune_spec.json`. La carga no funciona con `from_pretrained` directo: requiere la funcion `load_pruned_transformer` del repositorio OBS-Diff-Video para reestructurar los bloques a las formas podadas.

## Capacidades

- Generacion de video text-to-video a partir de prompts en ingles (480p, 81 frames, 50 pasos, CFG 5 en la evaluacion).
- Difusion por pasos con guiado (guidance_scale) y prompt negativo.
- Poda estructurada a dos niveles (15% y 25%) con dos metodos comparables: OBS-Diff y magnitud L1.
- Compatibilidad con el pipeline `WanPipeline` de diffusers tras cargar los pesos podados.
- No soporta image-to-video; solo text-to-video.
- No cubre tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de clips de video para prototipado rapido: con 1,17x-1,27x de aceleracion sobre el denso y sin finetuning, sirve para iterar prompts en 480p/81 frames antes de pasar a una version no podada o de mayor calidad.
- Despliegue en entornos con VRAM limitada: la reduccion del 12,1% o 19,5% en parametros y del 15,5% o 23,8% en MACs permite servir videos en GPUs donde el denso queda justo de memoria.
- Investigacion sobre compresion de modelos de difusion: los pares `obs_s15`/`l1_s15` y `obs_s25`/`l1_s25` con la misma sparsity ofrecen una comparacion controlada entre poda informada por Hessian (OBS) y magnitud L1 sin reentrenamiento.
- Generacion de material grafico para pruebas automatizadas de pipelines de video: la libreria diffusers y el script `load_pruned_transformer` se integran en un flujo de CI que renderiza clips de referencia fijos con semilla determinista.
- Creacion de footage de baja resolucion para demos y redes sociales: la calidad estetica e imaging se mantienen a 0,5727/0,6889 al 15% y 0,5230/0,6808 al 25% en VBench, suficientes para previews informales.
- Experimentos repetibles de evaluacion de video (VBench): los checkpoints y el `SHA256SUMS` permiten reproducir las tablas publicadas como punto de partida en estudios de pruning.
- Base para pipelines de extraccion de conocimiento o destilacion: los checkpoints podados pueden actuar como student o como referencia de donde estan los pesos redundantes en un transformer de video.

## Benchmarks y rendimiento

Evaluacion VBench con 6 dimensiones, 5 muestras por prompt, 480p, 81 frames, 50 pasos, CFG 5 y tiempos por video en una sola GPU H20.

Sparsity del 15%:

| Metodo | Tiempo aprox. | SC | BC | MS | DD | AQ | IQ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Denso (referencia) | 342 s | 0,9445 | 0,9647 | 0,9808 | 0,6222 | 0,6135 | 0,6819 |
| L1 (linea base) | 292 s | 0,9000 | 0,9675 | 0,9417 | 0,9222 | 0,2695 | 0,4592 |
| OBS-Diff | 292 s | 0,9617 | 0,9749 | 0,9885 | 0,3861 | 0,5727 | 0,6889 |

Sparsity del 25%:

| Metodo | Tiempo aprox. | SC | BC | MS | DD | AQ | IQ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Denso (referencia) | 342 s | 0,9445 | 0,9647 | 0,9808 | 0,6222 | 0,6135 | 0,6819 |
| L1 (linea base) | 269 s | 0,9108 | 0,9554 | 0,9273 | 1,0000 | 0,2413 | 0,5411 |
| OBS-Diff | 269 s | 0,9621 | 0,9786 | 0,9913 | 0,3417 | 0,5230 | 0,6808 |

SC/BC/MS/DD/AQ/IQ corresponden a subject consistency, background consistency, motion smoothness, dynamic degree, aesthetic quality e imaging quality. El autor advierte que el DD de 1,0000 de L1 es un artefacto (colapso a ruido de alta frecuencia que infla el optical flow y hace caer AQ un 61% y subir el bitrate 4,8x), mientras que el DD mas bajo de OBS-Diff refleja una perdida real de movimiento con calidad de fotograma intacta.

## Requisitos de hardware

- Modelo base de 1,3B en bfloat16; la aceleracion reportada se midio en una H20 con el pipeline en `torch_dtype=torch.bfloat16`.
- El repo ocupa 9,6 GB, lo que agrupa los cuatro checkpoints podados; un checkpoint individual pesa menos que el denso, pero no se da el desglose por carpeta.
- VRAM estimada: no disponible de forma explicita; por tamano del base (1,3B, bf16) cabe razonablemente en GPUs consumer de gama alta tipo RTX 4090 (24 GB) con margen, aunque no se ha confirmado con mediciones del autor.
- GPUs recomendadas: H20 para reproducir los tiempos publicados (342 s denso, 292 s al 15%, 269 s al 25% por video de 81 frames). No se reportan resultados en A100, H100 ni RTX.
- Opciones de despliegue: diffusers con `WanPipeline` y `AutoencoderKLWan`, mas la funcion `load_pruned_transformer` del repo OBS-Diff-Video. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan soportadas para modelos de difusion de video.
- Latencia: se han medido entre 269 y 342 segundos por video en H20. No hay cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B (denso) | 1,3B | Text-to-video | No aplica | Apache 2.0 | Hugging Face |
| OBS-Diff-Video obs_s15 | ~1,14B (12,1% menos) | Text-to-video podado | No aplica | Apache 2.0 | Hugging Face |
| OBS-Diff-Video obs_s25 | ~1,05B (19,5% menos) | Text-to-video podado | No aplica | Apache 2.0 | Hugging Face |

No se han incluido otros modelos comparables (por ejemplo Wan2.1-T2V-14B u otras familias text-to-video) porque el autor explicitamente no los ha evaluado en este trabajo. La informacion disponible solo permite comparar dentro de la propia familia Wan2.1-T2V-1.3B y frente a la variante L1 con la misma sparsity.

## Limitaciones y advertencias

- Los checkpoints no se pueden cargar con `from_pretrained` directo; hay que usar `load_pruned_transformer` para reestructurar los bloques. Un intento de carga estandar dara error de formas.
- Solo se ha validado un backbone: Wan2.1-T2V-1.3B. No hay resultados en Wan 14B ni en image-to-video.
- La sparsity del 25% esta por encima del punto operativo recomendado: la calidad estetica cae un 15% y la fidelidad al prompt se degrada en algunas muestras. El autor recomienda usar 15%.
- No hay finetuning de recuperacion; los pesos son one-shot, lo que deja huecos de calidad frente a metodos que reentrenan.
- Familiaridad del repo: 0 descargas y 0 likes en el momento de la consulta; es un trabajo de investigacion individual, no un modelo con despliegue contrastado.
- Text-to-video solo en ingles (tag `language: en`); no se han documentado capacidades multilingues.
- Sesgos del modelo base Wan2.1-T2V-1.3B no se detallan en la informacion proporcionada; se esperan los habituales de los modelos de texto a video (sesgos en sujetos, entornos, ropa y estilo).
- Riesgo de alucinacion visual y de deriva de prompt, especialmente al 25% de sparsity.
- Las filas Q/K podadas se conservan a proposito en `to_q`/`to_k` para mantener exacta la estadistica del RMSNorm compartido; esto limita la reduccion real de parametros y puede confundir en analisis de tamano del modelo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del base Wan2.1-T2V-1.3B-Diffusers al redistribuir.
- Las metricas VBench son solo 6 dimensiones y 5 muestras por prompt; no cubren el espectro completo de calidad percibida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alrightlone/OBS-Diff-Video
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Articulo tecnico: https://alrightlone.github.io/blog/obs-diff-video/
- Version en chino: https://alrightlone.github.io/blog/obs-diff-video/zh/
- Codigo: https://github.com/Alrightlone/OBS-Diff-Video
- Repositorio metodo OBS-Diff: https://github.com/Alrightlone/OBS-Diff
- BibTeX: https://alrightlone.github.io/blog/obs-diff-video/obs-diff-video.bib
