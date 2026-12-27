# abliter8-ai/lfm3-2b-omni-abliter8-mlx

## Resumen

LFM3-Omni-2B-Abliter8 MLX es una edicion "abliterada" (con reduccion de rechazos) del modelo multimodal LiquidAI/LFM3-Omni-2B de Liquid AI, publicada por el usuario abliter8-ai en formato MLX para Apple Silicon. El modelo base tiene 2,17 millones de parametros (2,17 mil millones en la nomenclatura del autor: 2.17 billion) y acepta texto, imagen y audio como entrada, con una ventana de contexto de 32K tokens. La edicion aplicada actua sobre el backbone de lenguaje para reducir la tendencia aprendida a rechazar peticiones, manteniendo intactos los componentes multimodales originales.

El repositorio distribuye el modelo en tres carpetas alternativas cuantizadas en MLX (4, 6 y 8 bits), de 1,88 GiB, 2,28 GiB y 2,68 GiB respectivamente, pensadas para ejecutarse en Mac con chip Apple Silicon. Es relevante para desarrolladores que necesitan un modelo compacto con cobertura simultanea de vision y audio en local, y que requieren un comportamiento menos restrictivo en contenidos sensibles, con la advertencia de que el autor no ha revalidado los benchmarks del modelo original ni el comportamiento multimodal completo tras la edicion.

Se trata de un modelo de tipo "non-reasoning", no entrenado con cadena de pensamiento explicita, y la licencia heredada es lfm1.0, con posibles restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (backbone de lenguaje) + encoder de vision + encoder de audio causal + LiquidCodec; modelo multimodal any-to-any |
| Parametros totales | 2,17 mil millones (2.17B) |
| Parametros activos | no disponible (no es MoE, segun la informacion) |
| Longitud de contexto | 32K tokens (declarada por Liquid AI; no revalidada a longitud completa en esta edicion) |
| Tipos de cuantizacion | MLX a 4 bits, 6 bits y 8 bits; tambien existe version GGUF en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (tag "other" con enlace a licencia de Liquid AI) |
| Formato de pesos | safetensors en formato MLX; GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Omni-2B, que integra un backbone de lenguaje LFM3 junto con un encoder de vision, un encoder de audio causal y LiquidCodec. La arquitectura base acepta texto, imagenes, video y audio como entrada, y puede generar texto y habla como salida. Es un modelo "non-reasoning", es decir, sin modo de razonamiento explicito. La edicion abliter8 aplica reduccion de rechazos (abliteration) sobre el backbone de lenguaje: se modifica la direccion interna asociada a la tendencia de rechazo para reducirla, sin anadir conocimiento, habilidades ni modalidades nuevas.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo original. El autor indica que la edicion se realizo upstream y que la version MLX cuantizada se ha probado en un Apple M4 con macOS arm64, con 3 ejecuciones registradas (una por cada nivel de cuantizacion).

## Capacidades

- Generacion de texto e interaccion multimodal any-to-any con entrada de texto, imagen y audio.
- Generacion de habla (speech) segun la arquitectura base; el autor indica que la sintesis de habla no se ha calificado en esta edicion.
- Capacidades de compresion multimodal: combinacion de vision, audio y texto en un solo modelo de 2,17B de parametros.
- Comportamiento reducido de rechazo en texto, orientado a discutir material sensible presentado como texto, imagenes o voz.
- No es un modelo de razonamiento explicito (sin modo "thinking" ni cadena de pensamiento).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling / function calling en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo en Apple Silicon en formato MLX (4/6/8 bits) para tareas de comprension de imagenes y audio sin conexion a la nube, aprovechando su tamano reducido.
- Transcripcion y analisis de audio en ingles: usar el encoder de audio para transcribir y discutir contenido hablado; el modelo original reporta un WER de ASR en ingles del 6,36%.
- Descripcion y analisis de imagenes: procesar imagenes en un asistente compacto para describir, etiquetar o responder preguntas sobre el contenido visual.
- Asistente conversacional con tolerancia a contenido sensible: aplicaciones donde el comportamiento menos restrictivo ayuda a discutir documentos o temas sensibles con respuestas mas directas.
- Prototipado de aplicaciones "omni" en un solo modelo: combinar texto, imagen y audio en lugar de encadenar varios modelos pequenos, util cuando el espacio de memoria es limitado.
- Evaluacion e investigacion sobre abliteracion: estudiar el efecto de la reduccion de rechazos en un modelo multimodal pequeno, comparando los niveles de cuantizacion y su impacto en la fidelidad.

## Benchmarks y rendimiento

El autor no ha reejecutado los benchmarks de Liquid AI sobre esta edicion ni sobre los pesos cuantizados. Los siguientes datos corresponden al modelo original sin editar, segun la model card de Liquid AI citada por el autor:

| Benchmark | LFM3-Omni-2B (original) | Qwen2.5-Omni-3B (segun Liquid) |
|---|---|---|
| Daily-Omni | 70,09 | 58,81 |
| WER ASR ingles | 6,36% | 6,30% |
| OmniBench (global) | 46,32 | 47,11 |

No se han publicado resultados de benchmarks de esta edicion abliterada ni de sus variantes cuantizadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion MLX: aproximadamente 1,88 GiB (4 bits), 2,28 GiB (6 bits) y 2,68 GiB (8 bits) para los pesos; el repo completo ocupa 7,0 GB.
- Probado en Apple M4 con macOS arm64 (3 ejecuciones registradas, una por cuantizacion). Otro hardware no esta probado segun el autor.
- Cabe en Mac con Apple Silicon (memoria unificada); no hay datos de ejecucion en GPU NVIDIA, AMD ni consumer GPU no Apple.
- Despliegue principal en MLX (libreria mlx) para Apple Silicon; existe tambien una version GGUF en repositorio hermano (abliter8-ai/lfm3-2b-omni-abliter8-gguf) para motores compatibles con GGUF.
- No se dispone de latencias ni throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-Abliter8 (MLX) | 2,17B | 32K (declarado) | Texto, imagen, audio | lfm1.0 | Edicion con reduccion de rechazos; benchmarks del original no revalidados |
| LiquidAI/LFM3-Omni-2B (original) | 2,17B | 32K | Texto, imagen, audio | lfm1.0 | Modelo base sin abliterar; benchmarks publicados por Liquid |
| Qwen2.5-Omni-3B | ~6B totales segun Liquid | no disponible | Texto, imagen, audio | no disponible | Citado en la comparativa de Liquid: 58,81 Daily-Omni, 6,30% WER ASR |

## Limitaciones y advertencias

- Sesgos y alucinacion: la abliteracion reduce la tendencia a rechazar, no elimina errores ni alucinaciones; puede aumentar respuestas directas sobre temas sensibles sin garantia de correccion.
- Cobertura multimodal no calificada: el autor indica que el comportamiento de rechazo ante imagenes y audio sensibles, la sintesis de habla y el rendimiento en video no se han calificado en esta version.
- Contexto: la ventana de 32K no se ha revalidado a longitud completa tras la edicion ni en las variantes cuantizadas.
- Idioma: solo ingles (en) segun los metadatos; el castellano no esta soportado oficialmente.
- Licencia: lfm1.0, con posibles restricciones para uso comercial; debe revisarse el enlace de licencia antes de desplegar en produccion.
- Plataforma: el formato MLX esta orientado a Apple Silicon; el hardware no Apple no esta probado en esta version.
- Cuantizacion: las variantes 4/6/8 bits pueden degradar la fidelidad respecto al modelo sin cuantizar; el autor recomienda elegir por memoria disponible.
- Modelo pequeno "non-reasoning": no dispone de modo de razonamiento explicito, por lo que tareas complejas de razonamiento multi-paso estan limitadas.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-mlx
- Repositorio GGUF: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-gguf
- Coleccion abliter8: https://huggingface.co/collections/abliter8-ai/lfm3-abliter8
- Modelo base LiquidAI/LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Model card del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/ce2458cbce4ad970f92032ed94e3d18d30b04f9c/README.md
- Licencia (lfm1.0): https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Guia AGENTS.md del repositorio: https://huggingface.co/abliter8-ai/lfm3-2b-omni-abliter8-mlx/blob/main/AGENTS.md
