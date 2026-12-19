# ghitatruongle/GHM_V1_Preview

## Resumen

GHM V1 Preview es un adaptador LyCORIS (LoKr + DoRA) publicado por el usuario ghitatruongle sobre el modelo base ACE-Step/acestep-v15-base, orientado a la generacion de musica tradicional vietnamita de la region de Hue: Ca Hue (canto de camara con ensemble), Nha nhac cung dinh Hue (musica de corte) e instrumentos solistas como el dan nguyet o el ken bop. El adaptador anade 272 modulos LyCORIS con 1.081.344 parametros entrenables y se distribuye como un unico fichero `lokr_weights.safetensors` de 6,17 MB, lo que lo convierte en un complemento ligero sobre el modelo base.

El modelo resuelve un problema de nicho: los modelos text-to-audio generalistas no reproducen de forma fiable la afinacion pentatonica, los adornos vocales y la instrumentacion de la musica de Hue. GHM V1 Preview se entrena con un curriculum en tres fases (P1-A Nha Nhac, P1-B Ca Hue + replay de Nha Nhac, P2 solo + Nha Nhac nuevo + Ca Hue, P3 pulido profundo de 76 segmentos) y se activa mediante etiquetas de disparo en el prompt. Es relevante ahora porque demuestra que un adaptador de menos de 2 MB de parametros entrenables puede especializar un modelo de difusion/transformer de audio en un repertorio cultural concreto, con una version GGUF adicional para edge, Mac y movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LyCORIS (LoKr + DoRA) sobre ACE-Step/acestep-v15-base (272 modulos LyCORIS) |
| Parametros totales | 1.081.344 parametros entrenables en el adaptador; parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (version cuantizada publicada en ghitatruongle/GHM_V1_Preview-GGUF); safetensors para el adaptador |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | other (sujeta ademas a los terminos de la licencia de ACE-Step/acestep-v15-base) |
| Formato de pesos | safetensors (`lokr_weights.safetensors`, 6,17 MB) y GGUF |

## Arquitectura y entrenamiento

El adaptador emplea LyCORIS con descomposicion LoKr (Low-Rank Kronecker) y DoRA (Weight-Decomposed Low-Rank Adaptation) sobre el modelo base ACE-Step 1.5 v15-base, un modelo text-to-audio de la familia ACE-Step. El adaptador consta de 272 modulos LyCORIS y 1.081.344 parametros entrenables, lo que representa una fraccion minima del modelo base y permite cargarlo y descargarlo en segundos. El pipeline declarado es text-to-audio y la libreria de carga es `lycoris`.

El entrenamiento sigue un curriculum documentado en la model card: P1-A (Nha Nhac), P1-B (Ca Hue con replay de Nha Nhac), P2 (instrumentos solistas, Nha Nhac nuevo y Ca Hue) y P3 (pulido profundo sobre 76 segmentos). La model card indica que esta version Preview captura fraseo vocal autentico de Hue, adornos pentatonicos e instrumentacion tradicional mediante descripciones textuales; el condicionamiento estructurado con metadatos (`bpm`, `keyscale`, `timesignature`, referido como `# Metas`) esta planificado para la version oficial GHM V1 y no esta disponible en esta Preview.

## Capacidades

- Generacion de musica text-to-audio especializada en repertorio de Hue: Ca Hue (voz y ensemble de camara), Nha nhac cung dinh Hue (ensemble de corte) e instrumentos solistas (dan nguyet, ken bop).
- Activacion por etiquetas de disparo en el prompt: `hue_heritage_vocal`, `hue_heritage_nha_nhac` y `hue_heritage_solo_instrument`.
- Generacion instrumental con la etiqueta de letra `"[Instrumental]"` y generacion vocal con letras en vietnamita.
- Modo "Golden Cover" para cubrir o transformar audio existente, con parametros `cover_noise_strength` y `audio_cover_strength`.
- Soporte de inferencia con ACE-Step 1.5: `inference_steps` 32, sampler `euler` y `guidance_scale` 4.0 como ajustes recomendados.
- Capacidades multilingues limitadas a vietnamita e ingles en las etiquetas del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Preservacion cultural digital: generar grabaciones sinteticas de Ca Hue y Nha nhac para archivos y museos, usando las etiquetas de disparo para forzar el estilo y el fraseo vocal de Hue.
- Produccion de bandas sonoras para documentales sobre patrimonio inmaterial: el adaptador permite crear piezas instrumentales de corte o de camara con `"[Instrumental]"` y ajustar la fuerza de la guia para mantener coherencia estilistica.
- Educacion musical: generar ejemplos de referencia de adornos pentatonicos y fraseo vocal para estudiantes de musica tradicional vietnamita, con control sobre el estilo mediante el prompt.
- Aplicaciones moviles y de edge: la version GGUF publicada en ghitatruongle/GHM_V1_Preview-GGUF permite desplegar generacion de musica de Hue en Mac, movil o dispositivos con recursos limitados.
- Cover y remezcla de repertorio tradicional: el modo Golden Cover (con `cover_noise_strength` 0.5 y `audio_cover_strength` 0.75) sirve para transformar grabaciones existentes manteniendo la estructura armonica y ritmica.
- Investigacion en adaptacion ligera de modelos de audio: el adaptador sirve como caso de estudio de LoKr + DoRA sobre un modelo text-to-audio, con solo 1,08 millones de parametros entrenables y un curriculum documentado.
- Prototipado creativo para sellos o artistas que trabajen con fusion de musica tradicional vietnamita y generacion asistida por IA, usando el prompt en vietnamita o ingles.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Los unicos datos de evaluacion publicados son metricas acusticas de holdout y benchmark checks:

| Prueba | Metricas reportadas |
|---|---|
| Ca Hue Nam Binh Cover | Chroma Similarity 99,80 %, HNR 14,21 dB, HPR 15,01 dB |
| Ca Hue Hanh Van Cover | Chroma Similarity 99,89 %, HNR 13,03 dB, Jitter 1,102 % |
| Nha nhac Xuan nu Holdout Cover | Chroma Similarity 99,68 %, Crest Factor 14,24 dB, HPR 14,52 dB, Transients 260, Noise 700Hz 11,72 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base ACE-Step/acestep-v15-base y de la cuantizacion empleada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; existe una version GGUF orientada a edge, Mac y movil, lo que sugiere viabilidad en hardware con recursos limitados, pero no se especifican modelos concretos.
- Opciones de despliegue: carga del adaptador mediante la libreria `lycoris` sobre ACE-Step 1.5; version GGUF para entornos edge/Mac/movil. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GHM V1 Preview | Adaptador LyCORIS (LoKr + DoRA) sobre ACE-Step 1.5 | 1.081.344 entrenables | No disponible | other (sujeta a ACE-Step) | Hugging Face, safetensors y GGUF |
| ACE-Step/acestep-v15-base | Modelo base text-to-audio | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas text-to-audio generalistas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria especializados en musica tradicional vietnamita.

## Limitaciones y advertencias

- Es una version Preview: el condicionamiento estructurado con metadatos (`bpm`, `keyscale`, `timesignature`) no esta disponible y se pospone a la version oficial GHM V1.
- El adaptador no es autonomo: requiere ACE-Step/acestep-v15-base y hereda sus limitaciones y terminos de licencia.
- La licencia es `other`, con atribucion solicitada a Hue Heritage Music y ACE-Step; conviene revisar los terminos del modelo base antes de uso comercial.
- El modelo esta orientado a un repertorio muy concreto (musica de Hue) y a dos idiomas (vietnamita e ingles); fuera de ese dominio su comportamiento no esta documentado.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo generativo de audio existe riesgo de artefactos y de reproduccion inexacta de repertorio tradicional.
- El repo tiene un tamano de 0,0 GB y 0 descargas en el momento de la consulta; el ecosistema y la validacion externa son limitados.
- No hay informacion sobre latencia, throughput ni requisitos de VRAM verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghitatruongle/GHM_V1_Preview
- Version GGUF: https://huggingface.co/ghitatruongle/GHM_V1_Preview-GGUF
- Modelo base ACE-Step: https://huggingface.co/ACE-Step/acestep-v15-base
