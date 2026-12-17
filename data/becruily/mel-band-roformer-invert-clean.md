# becruily/mel-band-roformer-invert-clean

## Resumen

`becruily/mel-band-roformer-invert-clean` es un modelo de separacion de fuentes musicales basado en la arquitectura Mel-Band RoFormer, publicado por el usuario becruily en Hugging Face. Su tarea concreta y poco habitual es la restauracion de "acapellas invertidas": pistas vocales obtenidas al restar la instrumental oficial a la mezcla original (es decir, `cancion - instrumental`), una tecnica muy extendida en la comunidad de produccion musical y remezclas.

El problema que resuelve es que esa resta matematica no produce una vocal limpia: deja residuos de instrumentacion, picos, clics y artefactos de fase. El modelo actua como un denoiser especializado en ese tipo de senal, eliminando esos restos para aproximar una acapella utilizable.

Es relevante porque cubre un nicho especifico (restauracion de stems derivados por inversion) que los separadores generalistas como Demucs o los RoFormer vocales estandar no abordan de forma optimizada. El repositorio ocupa aproximadamente 0,5 GB y acumula 52 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atencion en bandas de frecuencia, orientado a separacion de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de audio configurada en el pipeline de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo ocupa 0,5 GB; el autor indica usar la config del modelo `becruily/mel-band-roformer-vocals`) |

## Arquitectura y entrenamiento

La arquitectura Mel-Band RoFormer es una variante de RoFormer (Rotary Position Embedding Transformer) adaptada a separacion de audio, donde la atencion se aplica sobre bandas Mel segmentadas en frecuencia y tiempo. Este diseno reduce el coste computacional frente a atencion completa en el espectrograma y ha demostrado buen rendimiento en tareas de source separation.

El autor indica que el modelo fue entrenado especificamente para "limpiar inversos de acapella", es decir, pistas obtenidas mediante la resta `cancion - instrumental oficial`. La model card menciona que debe eliminar picos, pops, clics y cualquier residuo instrumental. No se proporcionan datos sobre numero de tokens, horas de audio de entrenamiento, composicion del dataset, ni si se empleo alguna fase de ajuste fino supervisado con pares (invert sucio, acapella limpia).

Como innovacion practica, el modelo reutiliza la configuracion del modelo hermano `becruily/mel-band-roformer-vocals`, lo que sugiere que se trata de un ajuste fino o reentrenamiento sobre la misma arquitectura y pipeline de inferencia, cambiando unicamente la tarea objetivo.

## Capacidades

- Restauracion de pistas vocales obtenidas por inversion (resta de instrumental oficial).
- Eliminacion de picos, pops, clics y artefactos de fase en la senal vocal invertida.
- Reduccion de residuos instrumentales que quedan tras la resta.
- Procesamiento de audio estereo o mono segun la configuracion del pipeline (no detallado en la model card).
- Integracion en pipelines de separacion basados en Mel-Band RoFormer usando la config del modelo `mel-band-roformer-vocals`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de audio.
- No se menciona soporte de vision, audio-texto ni modo "thinking".

## Casos de uso

- Restauracion de acapellas para remezclas: el modelo se aplica sobre la pista resultante de restar la instrumental oficial a la mezcla, limpiando clics y residuos para obtener una vocal mas utilizable en produccion musical.
- Creacion de versiones a cappella de calidad: a partir de un par (cancion, instrumental) se genera una acapella limpia para publicar como bonus track o para uso en karaoke.
- Entrenamiento de modelos de voz y covers: las acapellas restauradas sirven como dataset de entrenamiento para modelos de sintesis vocal o para covers con IA, donde los artefactos de la inversion degradarian la calidad.
- Analisis musical y transcripcion: una vocal mas limpia mejora la precision de herramientas de transcripcion melodica, alineacion de letras o extraccion de pitch.
- Postproduccion en DAW: insertar el modelo como paso de limpieza en un pipeline de separacion (por ejemplo, tras Demucs o tras la resta manual) para reducir el ruido de fondo antes de mezclar.
- Archivo y remasterizacion de material legacy: recuperar pistas vocales de grabaciones donde solo se conserva la mezcla y una instrumental de baja calidad, limpiando los artefactos introducidos por la resta.
- Investigacion en separacion de audio: servir como baseline especifico para tareas de restauracion de stems invertidos, un subproblema poco cubierto por los benchmarks habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como SDR, SI-SDR, SIR, SAR ni comparaciones cuantitativas con otros separadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 0,5 GB, lo que sugiere un modelo de tamano moderado (probablemente en el rango de decenas de millones de parametros, coherente con Mel-Band RoFormer), pero no se confirma.
- GPU recomendadas: no disponibles. Por el tamano del repo, es probable que quepa en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, pero es una estimacion no verificada.
- Cabe en GPU consumer: probablemente si, dado el peso de 0,5 GB, aunque la VRAM real dependera de la longitud de audio procesada y del tamano de batch.
- Opciones de despliegue: el autor indica usar la config del modelo `becruily/mel-band-roformer-vocals`, lo que apunta a pipelines de Mel-Band RoFormer (por ejemplo, implementaciones en PyTorch o ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| becruily/mel-band-roformer-invert-clean | Mel-Band RoFormer (restauracion de invert) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| becruily/mel-band-roformer-vocals | Mel-Band RoFormer (separacion vocal) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Demucs (htdemucs) | Hybrid transformer | no disponible | no disponible | no disponible | MIT (segun version) | GitHub / PyTorch Hub |
| Mel-Band RoFormer (original, ZFTurbo) | Mel-Band RoFormer | no disponible | no disponible | no disponible | MIT (segun repo) | GitHub / Hugging Face |

La comparativa se limita a modelos de la misma familia y a separadores generalistas; no se dispone de datos cuantitativos para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- La licencia no esta especificada en la informacion disponible; antes de uso comercial es imprescindible consultar al autor o revisar el repositorio.
- El modelo esta disenado exclusivamente para invertir acapellas derivadas de la resta `cancion - instrumental oficial`; su comportamiento sobre otras fuentes (vocales ya limpias, mezclas sin instrumental de referencia) no esta documentado.
- No se han publicado metricas objetivas (SDR, SI-SDR, etc.), por lo que la calidad de la restauracion no puede verificarse de forma cuantitativa.
- Riesgo de artefactos y alucinacion auditiva: como cualquier modelo generativo de audio, puede introducir distorsiones o inventar contenido en pasajes con mucha instrumentacion residual.
- El modelo depende de la configuracion de `mel-band-roformer-vocals`; cambios en esa configuracion o en la version del pipeline pueden afectar al resultado.
- No hay informacion sobre sesgos (por ejemplo, sesgo hacia generos musicales concretos o hacia voces de un determinado registro).
- El numero de descargas (52) y likes (5) es bajo, lo que sugiere poca validacion por parte de la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/becruily/mel-band-roformer-invert-clean
- Modelo hermano con la configuracion recomendada: https://huggingface.co/becruily/mel-band-roformer-vocals
