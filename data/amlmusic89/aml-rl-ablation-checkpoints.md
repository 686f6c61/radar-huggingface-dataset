# AmlMusic89/aml-rl-ablation-checkpoints

## Resumen

`AmlMusic89/aml-rl-ablation-checkpoints` es un conjunto de adaptadores LoRA (rango 16) sobre el decodificador de `facebook/musicgen-melody`, desarrollado por el usuario AmlMusic89, orientado a la transferencia de estilo musical y a la generación de covers instrumentales y acompañamientos. El modelo no parte de cero: reutiliza el checkpoint base de MusicGen-Melody y añade dos tipos de checkpoint (`instrumental_cover` y `accompaniment`) junto con una proyección aprendida que mapea las 12 clases de altura (chroma) del audio de referencia al espacio de condicionamiento del modelo.

La propuesta técnica combina un LoRA rank-16 en `model.decoder` con un tensor `audio_enc_to_dec_proj.pt` que sustituye a la proyección original. Los checkpoints permiten, por un lado, reinterpretar una melodía cantada o un extracto instrumental con un instrumento concreto; por otro, generar una base instrumental alineada con una voz existente, dejando la mezcla final al usuario tras separar stems y ajustar la rejilla de tempo.

Su relevancia es acotada pero concreta: el repo pertenece a una ablación de RL sobre adaptadores de estilo musical, tiene 0 descargas y 1 like en el momento de la consulta, y la documentación describe un pipeline reproducible en CUDA con versiones fijadas de PyTorch, Transformers y PEFT. Es un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el decodificador de MusicGen-Melody, más proyección de chroma aprendida (`audio_enc_to_dec_proj`) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base `facebook/musicgen-melody` ronda 1.500 M, cifra no confirmada en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la generación se controla con `max_new_tokens` y la duración del audio de referencia; el ejemplo usa 10 s) |
| Tipos de cuantizacion | No disponible (el ejemplo carga en `torch.float16`; no se documentan GGUF ni int8/int4) |
| Idiomas soportados | `en` (etiqueta de la model card); el condicionamiento melódico es independiente del idioma |
| Licencia | MIT |
| Formato de pesos | `safetensors` (adaptador LoRA) y `.pt` (proyección `audio_enc_to_dec_proj.pt`) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 aplicado sobre el decodificador de `facebook/musicgen-melody`. Se distribuye en dos checkpoints con usos diferenciados: `instrumental_cover`, pensado para reinterpretar una melodía cantada o un fragmento instrumental con un instrumento concreto, y `accompaniment`, pensado para generar una base instrumental que acompañe a una interpretación vocal existente. Ambos comparten la misma proyección aprendida que traduce las 12 clases de altura del audio de referencia (chroma) al espacio de condicionamiento de MusicGen.

El pipeline de preparación del condicionamiento está descrito en la model card: para mezclas densas se separan voz y acompañamiento (con BS-RoFormer), se estima el tono vocal con pYIN y se resintetiza una guía de pitch; en tramas con voz se combinan la guía y el chroma armónico del acompañamiento con pesos 0,75/0,25, y en el resto se usa solo el chroma armónico. El resultado es un tensor one-hot de forma `[batch, frames, 12]` que reemplaza a `inputs["input_features"]`. Para fuentes instrumentales se emplea únicamente el chroma armónico. La alineación de tempo puede hacerse con Beat This! y el ranking opcional de tomas con LAION CLAP. El nombre del repo indica que se trata de una ablación de RL, pero la información disponible no detalla el algoritmo de refuerzo, la función de recompensa ni el volumen de datos de entrenamiento.

## Capacidades

- Generación y transferencia de estilo musical en modo audio-to-audio, condicionada por la melodía o armonía del audio de referencia.
- Producción de covers instrumentales: sustitución del timbre o instrumentación manteniendo la línea melódica de la fuente.
- Generación de acompañamiento instrumental a partir de una voz o de una mezcla, con control de estilo y tempo mediante prompt de texto.
- Condicionamiento melódico explícito mediante chroma one-hot de 12 clases y proyección aprendida hacia el decodificador.
- Control por prompt textual en inglés (instrumentación, tempo, estilo, ausencia de voces).
- Integración con herramientas externas de preprocesado: separación de stems (BS-RoFormer), estimación de pitch (pYIN), beat tracking (Beat This!) y ranking de estilo (LAION CLAP).
- Generación por bloques con `torch.manual_seed` y `do_sample=True`, con `guidance_scale` configurable (3,0 en el ejemplo).
- No se documentan capacidades de visión, audio-to-text, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Covers instrumentales de canciones cantadas**: usar el checkpoint `instrumental_cover` con un extracto de 2-10 s de la voz aislada (vía BS-RoFormer) para generar una versión con piano, trío de jazz u otra instrumentación definida en el prompt.
- **Creación de bases instrumentales para vocalistas**: con el checkpoint `accompaniment`, generar un backing track al tempo de la grabación original y mezclarlo con la voz aislada tras alinear la rejilla de tempo.
- **Prototipado rápido de arreglos**: reordenar un extracto instrumental existente pidiendo un estilo distinto (por ejemplo, jazz trío o swing) sin volver a grabar.
- **Producción musical asistida por código**: integrar el script de la model card en un pipeline Python sobre CUDA que reciba una referencia WAV y devuelva una toma en un formato reproducible con versiones fijadas de torch 2.10, torchaudio 2.10, transformers 4.57.1 y peft 0.22.
- **Investigación en transferencia de estilo musical**: usar los dos checkpoints como punto de comparación en experimentos de ablación sobre adaptadores LoRA en decodificadores de audio, documentando el efecto de la proyección de chroma.
- **Evaluación de tomas con ranking automático**: combinar la generación con LAION CLAP para puntuar varias tomas por similitud de estilo con la descripción textual.
- **Generación de librerías de acompañamiento para karaoke o ensayo**: producir bases instrumentales sin melodía líder alineadas con una interpretación vocal previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el ejemplo carga el modelo base en `torch.float16` sobre CUDA y genera 10 s de audio, por lo que se requiere una GPU con memoria suficiente para MusicGen-Melody en fp16 (el repo ocupa 1,2 GB en disco).
- GPU recomendadas: no disponibles en la documentación; el quickstart asume CUDA, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: el único flujo documentado es Python con `transformers` (`MusicgenMelodyForConditionalGeneration`), `peft` (`PeftModel`), `librosa` y `soundfile`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo usa `use_cache=False` y `max_new_tokens=frames + num_codebooks - 1` con `frames=(len(audio)+639)//640`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AmlMusic89/aml-rl-ablation-checkpoints` | LoRA rank 16 sobre MusicGen-Melody | Referencia de 2-10 s en el ejemplo | Sin benchmarks publicados | MIT | Hugging Face (0 descargas) |
| `facebook/musicgen-melody` (base) | No disponible en la información | Mismo esquema de condicionamiento melódico | Sin datos en esta ficha | No disponible en la información | Hugging Face |
| `facebook/musicgen-large` | No disponible en la información | No disponible | No disponible | No disponible | Hugging Face |
| `laion/clap-htsat-unfused` | No disponible | N/A (encoder de audio y texto) | Uso como evaluador, no generador | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto experimental derivado de una ablación de RL; la model card no describe el algoritmo, la recompensa ni los datos de entrenamiento, lo que dificulta reproducir los resultados.
- Cero descargas y un solo like: no hay evidencia pública de uso ni de calidad subjetiva de las tomas generadas.
- La generación depende de checkpoints externos no incluidos: BS-RoFormer para separación de stems, Beat This! para alineación de tempo y LAION CLAP para ranking. Cada uno arrastra su propia licencia y requisitos.
- El prompt textual está en inglés en los ejemplos; no se documenta soporte multilingüe.
- La duración del ejemplo está limitada a 10 s de referencia; no se indica comportamiento fuera de ese rango.
- La extracción de chroma con pYIN y pesos 0,75/0,25 está pensada para mezclas; en fuentes ya limpias puede introducir artefactos si se aplica el pipeline completo en lugar del chroma armónico.
- Riesgo de alucinación musical: MusicGen puede desviarse de la melodía de referencia en pasajes con mezclas densas o voces no aisladas.
- Restricciones de licencia: el adaptador es MIT, pero el uso comercial del modelo base `facebook/musicgen-melody` se rige por su licencia (no detallada en la información proporcionada) y debe verificarse antes de producción.
- Los pesos son adaptadores LoRA más una proyección `.pt`: cargar `audio_enc_to_dec_proj.pt` con `weights_only=True` y mantener juntos `adapter_config.json`, `adapter_model.safetensors` y la proyección es obligatorio; una carga parcial produce salidas degradadas.

## Enlaces

- Hugging Face: https://huggingface.co/AmlMusic89/aml-rl-ablation-checkpoints
- Checkpoint `instrumental_cover`: https://huggingface.co/AmlMusic89/rl-style-transfer/tree/main/checkpoints/instrumental_cover
- Checkpoint `accompaniment`: https://huggingface.co/AmlMusic89/rl-style-transfer/tree/main/checkpoints/accompaniment
- Modelo base MusicGen-Melody: https://huggingface.co/facebook/musicgen-melody
- BS-RoFormer (pesos): https://github.com/TRvlvr/model_repo/releases/download/all_public_uvr_models/model_bs_roformer_ep_317_sdr_12.9755.ckpt
- BS-RoFormer (configuración YAML): https://raw.githubusercontent.com/TRvlvr/application_data/main/mdx_model_data/mdx_c_configs/model_bs_roformer_ep_317_sdr_12.9755.yaml
- Beat This!: https://github.com/CPJKU/beat_this
- Beat This! (checkpoint final0): https://cloud.cp.jku.at/public.php/dav/files/7ik4RrBKTS273gp/final0.ckpt
- LAION CLAP: https://huggingface.co/laion/clap-htsat-unfused
