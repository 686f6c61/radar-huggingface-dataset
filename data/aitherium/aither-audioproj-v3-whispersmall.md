# Aitherium/Aither-AudioProj-v3-WhisperSmall

## Resumen

Aither-AudioProj-v3-WhisperSmall es un conjunto de proyectores acusticos de audio (audio projectors) en formato GGUF desarrollados por Aitherium para la familia de modelos Aither. No es un modelo de lenguaje completo, sino un componente intermedio: proyecta los embeddings acusticos de un encoder Whisper-Small congelado (d_model=768, 12,5 Hz) al espacio de dimensiones ocultas de distintos modelos de lenguaje de la familia Aither, de modo que estos puedan consumir audio como entrada multimodal.

El repositorio incluye tres proyectores especificos, uno por arquitectura objetivo (qwen4, nemochonk y qwen35_dense), con dimensiones de proyeccion de 768→3072→2048, 768→4096→3072 y 768→4096→5120 respectivamente, junto con el encoder Whisper-Small cuantizado a q8_0. Los proyectores suman aproximadamente 46,2 millones de parametros en total (segun metadatos del Hub) y el repositorio ocupa 0,5 GB.

Su relevancia es acotada pero tecnica: permite dotar de capacidades de audio-text-to-text a modelos Aither en el runtime propio `awzeal-d`, con verificacion de paridad numerica frente a la implementacion CUDA (`mean_cos_parity = 1.0000`). Es una pieza de infraestructura para desarrolladores que desplieguen la familia Aither con entrada de audio, no un modelo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector acustico (Stage-1) sobre encoder Whisper-Small congelado; proyeccion MLP `768→hid→llm` con `stack_swiglu` |
| Parametros totales | 46.153.728 (metadatos del Hub, agregado del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del LLM Aither al que se acopla) |
| Tipos de cuantizacion | f16 para los proyectores `.audioproj.gguf`; q8_0 para el encoder `whisper-small-q8_0.gguf` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`.audioproj.gguf` y `whisper-small-q8_0.gguf`) |

## Arquitectura y entrenamiento

Cada proyector es una red de proyeccion que transforma los embeddings acusticos del encoder Whisper-Small (d_model=768, `n_mels=80`, frecuencia de frame de 12,5 Hz) a la dimension oculta del LLM objetivo. La arquitectura interna usa `stack_swiglu` y se distribuye en tres variantes segun la arquitectura destino: `qwen4` (768→3072→2048, 48,04 MiB), `nemochonk` (768→4096→3072, 72,06 MiB) y `qwen35_dense` (768→4096→5120, 88,06 MiB).

El entrenamiento se realizo contra embeddings de voz multi-locutor reales codificados en vivo en CUDA mediante `whisper-small-q8_0.gguf`, con el backbone y el encoder Whisper congelados. La model card reporta metricas de validacion disjunta: MSE entre 0,000016 y 0,000074, coseno entre 0,8038 y 0,8197 y norma entre 0,939 y 1,010 segun la variante. La paridad numerica frente al runtime `libawzeal_whisper.so` es de 1,0000 con error maximo entre 2,2e-5 y 4,6e-5. Se trata de una fase Stage-1 (alineamiento de embeddings); el ajuste conjunto Stage-2 con LoRA AudioVision para seguimiento de instrucciones sobre tokens intercalados de audio y vision se indica como trabajo separado.

## Capacidades

- Proyeccion de embeddings acusticos de Whisper-Small al espacio de entrada de LLMs de la familia Aither.
- Habilitacion de pipeline audio-text-to-text cuando se combina con un LLM Aither y el runtime `awzeal-d`.
- Compatibilidad con tres arquitecturas de LLM distintas (qwen4, nemochonk, qwen35_dense) mediante proyectores especificos.
- Verificacion de paridad numerica bit-accurate frente a la implementacion CUDA de referencia.
- No incluye generacion de texto, razonamiento, codigo ni tool calling por si mismo: esas capacidades residen en el LLM al que se acopla.
- No dispone de modo thinking, vision ni salida de audio.
- Soporte multilingue: no disponible (depende del LLM y del encoder Whisper acoplados).

## Casos de uso

- Transcripcion y comprension de audio en pipelines propios: integrar el proyector con un LLM Aither en `awzeal-d` para pasar audio a texto en aplicaciones de dictado o notas de voz, aprovechando la ventana de contexto del LLM subyacente.
- Asistentes de voz en local: desplegar un LLM Aither cuantizado junto con `whisper-small-q8_0.gguf` y el proyector correspondiente para construir un asistente conversacional que acepte entrada de audio sin depender de APIs externas.
- Analisis de reuniones y llamadas: alimentar el LLM con segmentos de audio de varios locutores (el entrenamiento cubre voz multi-locutor) para generar resumenes o actas.
- Investigacion en adaptadores multimodales: usar los proyectores como referencia reproducible para estudiar alineamiento de embeddings acusticos con espacios de LLM, dado que la model card publica MSE, coseno y paridad CUDA.
- Evaluacion de paridad numerica en runtimes: emplear los ficheros GGUF y los hashes SHA-256 publicados para validar implementaciones propias de `libawzeal_whisper.so` o de cargadores GGUF.
- Prototipado de interfaces voz-a-texto en entornos con GPU consumer: el encoder Whisper-Small en q8_0 (255,40 MiB) y los proyectores (48-88 MiB) son ligeros y pueden combinarse con LLMs cuantizados en una sola GPU.
- Base para futuras extensiones AudioVision: el proyecto Stage-2 previsto (LoRA conjunto de audio y vision) parte de estos proyectores como componente inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de alineamiento del proyector (MSE, coseno, norma y paridad CUDA), no resultados de tareas como MMLU, HumanEval o GSM8K.

| Metrica | AitherZeal-35B-v3 (qwen4) | AitherGale-95B-v3 (nemochonk) | AitherBonsai-27B-v3 (qwen35_dense) |
|---|---|---|---|
| Dimensiones (in→hid→llm) | 768→3072→2048 | 768→4096→3072 | 768→4096→5120 |
| Tamano | 48,04 MiB | 72,06 MiB | 88,06 MiB |
| MSE (val disjunta) | 0,000016 | 0,000074 | 0,000041 |
| Coseno (val disjunta) | 0,8197 | 0,8038 | 0,8076 |
| Norma (val disjunta) | 1,010 | 0,939 | 0,940 |
| Paridad CUDA | 1,0000 (max_err 3,7e-5) | 1,0000 (max_err 4,6e-5) | 1,0000 (max_err 2,2e-5) |

## Requisitos de hardware

- VRAM estimada para inferencia: los proyectores ocupan entre 48 y 88 MiB en f16; el encoder Whisper-Small en q8_0 ocupa 255,40 MiB. El consumo dominante sera el del LLM Aither acoplado, no estos componentes.
- GPU recomendadas: cualquier GPU con CUDA que ejecute el runtime `awzeal-d`; los componentes de audio son lo bastante pequenos para caber en GPUs consumer (RTX 3060, RTX 4090, etc.) junto con un LLM cuantizado.
- Cabe en GPU consumer: si, para los proyectores y el encoder; el LLM Aither determina el requisito real de VRAM.
- Opciones de despliegue: runtime `awzeal-d` con los flags `--model`, `--whisper-gguf` y `--audio-proj`; el formato GGUF es compatible con cargadores GGUF, aunque la integracion documentada es la de `awzeal-d`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aither-AudioProj-v3-WhisperSmall | Proyector acustico sobre Whisper-Small | 46,2 M (total repo) | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Whisper-Small (encoder) | Modelo ASR | ~244 M | no disponible | MIT (OpenAI) | Hugging Face / OpenAI |
| Proyectores audio de LLaVA-OneVision / Qwen2-Audio | Proyectores multimodales | no disponible | no disponible | variable (MIT/Apache segun modelo) | Hugging Face |

Los proyectores de este repositorio son especificos de la familia Aither y de su runtime `awzeal-d`; no son intercambiables con los de otros ecosistemas multimodales sin reentrenamiento o adaptacion.

## Limitaciones y advertencias

- Es un componente intermedio (Stage-1), no un modelo autonomo: sin un LLM Aither y el runtime `awzeal-d` no produce salida de texto.
- No se ha publicado informacion sobre sesgos; al depender de Whisper-Small, heredara los sesgos y errores de reconocimiento de ese encoder.
- Riesgo de alucinacion: no aplica directamente al proyector, pero el LLM acoplado puede alucinar sobre contenido audio no presente.
- Limitaciones de contexto e idioma: no disponibles; dependen del LLM Aither y del encoder Whisper-Small.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; verificar la licencia del LLM Aither y del encoder Whisper-Small por separado.
- Stage-2 (seguimiento de instrucciones sobre audio y vision) no esta incluido; el uso actual se limita a alineamiento de embeddings acusticos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: proyecto muy reciente o de nicho, sin comunidad validada.
- La model card no documenta idiomas soportados ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
