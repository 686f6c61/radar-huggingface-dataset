# hutubros-lab/ACE-Music-V1-Flash-XDNA2

## Resumen

ACE-Music-V1-Flash-XDNA2 es un paquete de pesos cuantizados en formato `.xdna` derivado de `ACE-Music/ACE-Music-V1-Flash`, un modelo de generacion de musica de ACE Music publicado bajo licencia Apache-2.0. El repositorio, mantenido por `hutubros-lab`, no entrena un modelo nuevo: redistribuye una cuantizacion de 1 paso disenada para ejecutarse de extremo a extremo en Zig puro mediante el runtime TriHelix, sin Python, PyTorch ni ONNX.

La relevancia de este paquete es de despliegue, no de investigacion: reduce el peso original de 12,9 GB a 5,6 GB en configuracion INT4 o 6,2 GB en Dual8, manteniendo una similitud coseno frente a BF16/F32 entre 0,9973 y 0,999986 segun el componente. Incluye cuatro artefactos diferenciados: un modelo de lenguaje musical (LM), un borrador especulativo de difusion por bloques (DSpark), un DiT bidireccional de 24 capas y un decodificador VAE estéreo a 48 kHz.

El objetivo declarado es ejecutar generacion de canciones completas (letra, estilo, BPM y duracion) en hardware de consumo, en concreto en un mini-PC con AMD Ryzen AI 9 HX 370 y grafica integrada Radeon 890M, con soporte de Vulkan WMMA y AVX-512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de generacion musical: LM autorregresivo + borrador especulativo de difusion por bloques (DSpark, 5 capas) + DiT bidireccional Qwen3.5 de 24 capas + VAE estéreo (EAR_VAE2, 48 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Dual8 (Hi4+Lo4) con Planar Q8; IRON INT4 con Planar Q8; Planar Q8_BF16 |
| Idiomas soportados | no disponible (la generacion de letra y estilo se controla mediante prompt de texto; no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xdna` (formato propietario del runtime TriHelix); no se distribuyen safetensors ni GGUF |

Desglose de artefactos del repositorio:

| Fichero | Tamano | Precision | Coseno vs BF16/F32 | Funcion |
|---|---|---|---|---|
| `ace-lm-dual8.xdna` | 2,1 GB | Dual8 (Hi4+Lo4) + Planar Q8 | 0,999985 | Etapa 1 (plan) y etapa 2 (music LM) |
| `ace-lm-int4.xdna` | 1,5 GB | IRON INT4 + Planar Q8 | 0,997325 | Opcion compacta de LM |
| `ace-dspark.xdna` | 430 MB | Dual8 + Planar Q8 (deduplicado) | 0,999986 | Borrador especulativo de difusion por bloques, 5 capas |
| `ace-dit-q8.xdna` | 3,5 GB | Planar Q8_BF16 (455 tensores) | 0,999983 | DiT bidireccional Qwen3.5 de 24 capas |
| `ace-vae-q8.xdna` | 192 MB | Planar Q8_BF16 (40 tensores) | 0,999973 | Decodificador estéreo EAR_VAE2 a 48 kHz |

El tamano total declarado del repo es de 0,2 GB segun los metadatos de Hugging Face, dato que no concuerda con los tamanos de fichero listados en la model card (suma superior a 7 GB); no se dispone de informacion para resolver la discrepancia.

## Arquitectura y entrenamiento

El sistema sigue un esquema en cascada propio de la generacion musical moderna. La etapa 1 (plan) y la etapa 2 (music LM) producen la estructura y los tokens musicales a partir de una descripcion textual y una letra; el borrador DSpark de 5 capas acelera la decodificacion mediante especulacion por bloques de difusion; el DiT bidireccional de 24 capas, basado en Qwen3.5, refina la representacion latente; y el VAE estéreo EAR_VAE2 decodifica a audio PCM a 48 kHz. La cuantizacion aplicada es de un solo paso, con esquemas Dual8 (4 bits altos + 4 bits bajos), IRON INT4 y Planar Q8/Q8_BF16, con cosenos verificados frente a BF16/F32 superiores a 0,997 en todos los casos.

No se dispone de informacion sobre el entrenamiento del modelo base `ACE-Music/ACE-Music-V1-Flash`: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni detalles del proceso de ajuste. El paquete XDNA2 no realiza entrenamiento adicional; es exclusivamente una conversion de pesos y un runtime. La innovacion tecnica destacable es la decodificacion especulativa con DSpark (5 capas) y la ejecucion completa en Zig puro con backend Vulkan WMMA y AVX-512, sin dependencias de Python ni de frameworks de aprendizaje profundo.

## Capacidades

- Generacion de canciones a partir de una descripcion de estilo en texto libre (caption) y una letra estructurada con etiquetas tipo `[Chorus]`, `[Verse]`, etc.
- Control de parametros musicales: BPM, tonalidad (key), idioma y modo instrumental.
- Duracion configurable de la pista generada (ejemplos verificados de 5 s y 20 s).
- Generacion con sampler configurable (`ab3`) y numero de pasos configurable (15 pasos en los ejemplos).
- Reproducibilidad mediante semilla (`--seed`).
- Decodificacion de audio estéreo a 48 kHz en formato WAV.
- Modo servidor HTTP local (`serve-music`) con recarga en caliente, 6 presets de genero, visualizador de espectro Web Audio e historial de tomas.
- No se declara soporte de tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento extendido.

## Casos de uso

- Generacion de pistas musicales completas en local: el pipeline completo (LM + DSpark + DiT + VAE) produce un WAV estéreo a 48 kHz a partir de caption y letra, sin conexion a red ni servicios en la nube, lo que permite integrar musica generada en flujos creativos con requisitos de privacidad.
- Prototipado rapido de canciones en hardware de consumo: con 26,33 s para una pista de 20 s en una Radeon 890M, es viable iterar sobre letras, BPM y estilo en un portatil o mini-PC con grafica integrada, sin GPU dedicada.
- Servidor de musica offline para estudios y demos: el modo `serve-music` expone una interfaz web local con recarga en caliente (0 ms de recarga declarada) y presets de genero, adecuado para sesiones de composicion asistida en entornos sin internet.
- Integracion en aplicaciones nativas sin Python: al ejecutarse en Zig puro con backend Vulkan, el runtime se puede incrustar en herramientas de escritorio o pipelines de audio donde no se quiere arrastrar PyTorch ni ONNX Runtime.
- Generacion de bandas sonoras instrumentales: con el modo instrumental y control de BPM y tonalidad, el modelo sirve para producir fondos musicales para video, juegos o podcasts a partir de una descripcion textual.
- Experimentacion con cuantizacion y runtimes alternativos: el repositorio incluye dos variantes del LM (Dual8 e INT4) con metricas de coseno y de rendimiento, lo que lo convierte en un banco de pruebas para comparar precision frente a velocidad en NPU/GPU integradas AMD.
- Evaluacion de decodificacion especulativa: DSpark expone tasas de aceptacion de borrador (27,6 % en Dual8, 34,1 % en INT4) que permiten estudiar el compromiso entre velocidad y fidelidad en pipelines de difusion por bloques.

## Benchmarks y rendimiento

Datos verificados por el autor en Minisforum AI X1 Pro (AMD Ryzen AI 9 HX 370, Strix Point, Zen 5 + Radeon 890M):

| Componente | Metrica | Valor |
|---|---|---|
| LM + DSpark (`ace-lm-int4.xdna`) | Prefill | 67,6 tok/s |
| LM + DSpark (`ace-lm-int4.xdna`) | Plan | 24,31 tok/s |
| LM + DSpark (`ace-lm-int4.xdna`) | Music | 11,43 tok/s |
| LM + DSpark (`ace-lm-int4.xdna`) | Aceptacion de borrador | 34,1 % |
| LM + DSpark (`ace-lm-int4.xdna`) | Tiempo de carga | 0,11 s |
| LM + DSpark (`ace-lm-dual8.xdna`) | Prefill | 47,6 tok/s |
| LM + DSpark (`ace-lm-dual8.xdna`) | Plan | 16,62 tok/s |
| LM + DSpark (`ace-lm-dual8.xdna`) | Music | 8,18 tok/s |
| LM + DSpark (`ace-lm-dual8.xdna`) | Aceptacion de borrador | 27,6 % |
| LM + DSpark (`ace-lm-dual8.xdna`) | Tiempo de carga | 0,12 s |
| DiT (`ace-dit-q8.xdna`, 20 s, AB3, 15 pasos) | Tiempo en Radeon 890M Vulkan WMMA | 26,33 s (cos = 0,997178 vs PyTorch) |
| VAE (`ace-vae-q8.xdna`) | 5 s en Radeon 890M Vulkan WMMA | 7,18 s (16,5x frente a 118,3 s; WAV cos = 1,000000) |
| VAE (`ace-vae-q8.xdna`) | 20 s en Radeon 890M Vulkan WMMA | 30,98 s |
| VAE (`ace-vae-q8.xdna`) | 5 s en Zen 5 AVX-512 | 43,29 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son de rendimiento y fidelidad numerica, no de calidad musical subjetiva.

## Requisitos de hardware

- VRAM/espacio necesario: el pipeline completo en Dual8 ocupa aproximadamente 6,2 GB de pesos (2,1 GB LM + 0,43 GB DSpark + 3,5 GB DiT + 0,19 GB VAE); la variante INT4 reduce el LM a 1,5 GB, quedando en torno a 5,6 GB.
- GPU recomendadas: el autor ha verificado el funcionamiento en Radeon 890M (integrada en Ryzen AI 9 HX 370) mediante Vulkan WMMA. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en graficas integradas AMD con soporte Vulkan y en CPU Zen 5 con AVX-512; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: runtime TriHelix (binario `trihelix` con subcomandos `music` y `serve-music`), en modo CPU o con aceleracion Vulkan. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,33 s para una pista de 20 s en Radeon 890M; 30,98 s de decodificacion VAE para 20 s; 7,18 s para 5 s; carga de pesos en torno a 0,11-0,12 s.
- Sistemas operativos soportados segun la model card: Windows 11 y Linux x64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-XDNA2 | no disponible | no disponible | `.xdna` (TriHelix) | Apache-2.0 | Cuantizacion de 1 paso del modelo base; ejecucion en Zig puro |
| ACE-Music-V1-Flash (base) | no disponible | no disponible | no disponible | Apache-2.0 | Modelo original de ACE Music; pesos de 12,9 GB en BF16/F32 |
| Alternativas de generacion musical open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con otros modelos de generacion musical (por ejemplo, familias tipo MusicGen o Stable Audio); los unicos datos contrastables son los del propio modelo base frente a su version cuantizada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (19 de diciembre de 2026): no hay validacion independiente de la comunidad.
- El tamano declarado del repo en Hugging Face (0,2 GB) no concuerda con los tamanos de fichero descritos en la model card (mas de 7 GB en total); conviene verificar los artefactos antes de confiar en el despliegue.
- El formato `.xdna` es propietario del runtime TriHelix: no es portable a vLLM, llama.cpp, Ollama, TGI ni a frameworks de Python, lo que limita la integracion en infraestructuras existentes.
- Las metricas de rendimiento proceden de un unico equipo (Minisforum AI X1 Pro con Ryzen AI 9 HX 370 y Radeon 890M); no hay datos en GPUs NVIDIA, Apple Silicon ni otras plataformas.
- La cuantizacion INT4 reduce el coseno frente a BF16/F32 a 0,997325 en el LM, frente a 0,999985 en Dual8; en produccion musical esto puede traducirse en diferencias audibles no cuantificadas por el autor.
- No se han publicado evaluaciones de calidad musical subjetiva (MOS, preferencias humanas) ni de fidelidad de letra o estilo.
- No se declara lista de idiomas soportados; el control de idioma se realiza mediante el prompt, sin garantias documentadas.
- La licencia Apache-2.0 del modelo base se mantiene, pero el uso comercial del runtime TriHelix y del formato `.xdna` depende de las condiciones de ese proyecto, que no se detallan en la informacion disponible.
- No hay informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion en letras o atributos musicales.
- El modelo no admite audio de entrada, tool calling ni razonamiento multi-paso; su unico modo de operacion es texto a audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hutubros-lab/ACE-Music-V1-Flash-XDNA2
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Runtime TriHelix: https://github.com/mikehutu/trihelix
- Receta de un solo comando para Ryzen AI HX370: https://github.com/Mikehutu/ACE-Music-V1-Flash-XDNA2-Ryzen-AI-HX370
