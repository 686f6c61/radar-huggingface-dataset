# KTrox/Qwen3-ASR-0.6B-a8t4-mlx

## Resumen

Qwen3-ASR-0.6B-a8t4-mlx es un checkpoint de reconocimiento automatico del habla (ASR) en streaming para chino e ingles, empaquetado en formato MLX para Apple Silicon. Lo publica el usuario KTrox y deriva de `mlx-community/Qwen3-ASR-0.6B-4bit`, a su vez conversion MLX del modelo base `Qwen/Qwen3-ASR-0.6B` de Alibaba. No es un modelo entrenado desde cero: la aportacion consiste en una cuantizacion mixta que reduce el peso en disco a 538 MB y la memoria mediana de inferencia a 1.000 MB.

La innovacion concreta es aplicar cuantizacion affine de 8 bits (`group_size=64`) a las capas lineales del `audio_tower` (el codificador de audio), manteniendo el decodificador de texto en 4 bits. Frente al checkpoint 4-bit upstream, esto reduce el pico de memoria un 32,5 % y la mediana un 49,0 %, con una perdida de precision en chino de 0,10 puntos porcentuales (no significativa) y sin cambios en ingles.

El modelo esta pensado para dictado bilingue chino-ingles en Macs de 8 GB de RAM (M1/M2/M3 MacBook Air), con soporte de inyeccion de hotwords personalizadas y latencia de finalizacion de 119 ms en streaming nativo Swift. Su presupuesto de 0,6B parametros lo hace debil fuera de chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR multimodal (codificador de audio `audio_tower` + decodificador de texto), empaquetado MLX |
| Parametros totales | 0,6B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Audio encoder: affine 8-bit (`group_size=64`); text decoder: affine 4-bit |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

Datos adicionales: tamano del repositorio 0,5 GB; tamano en disco del modelo 538 MB; pipeline `automatic-speech-recognition`; requisito de runtime MLX con soporte de entradas de cuantizacion por capa en `audio_tower`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3-ASR-0.6B`: un codificador de audio (`audio_tower`) que procesa la senal de entrada y un decodificador de texto que genera la transcripcion. La model card no detalla la arquitectura interna (tipo de transformer, atencion, capas) ni los datos de entrenamiento del modelo base; esa informacion corresponde al repositorio de Qwen y no esta incluida en la informacion disponible.

El trabajo de KTrox es exclusivamente de cuantizacion y empaquetado: se toman las capas lineales del `audio_tower`, que en el checkpoint upstream estan en BF16, y se convierten a affine 8-bit con `group_size=64`, mientras el decodificador de texto permanece en affine 4-bit. No se documenta entrenamiento adicional, fine-tuning, RLHF ni DPO en este repositorio. El resultado se evalua en FLEURS-50 (800 enunciados) sobre un Apple M5 Max de 128 GB con macOS 27.2.1.

## Capacidades

- Reconocimiento automatico del habla en chino e ingles, con soporte de streaming.
- Inyeccion de hotwords personalizadas (nombres propios, terminos de empresa, jerga tecnica) en el contexto, capacidad que se conserva respecto al upstream.
- Transcripcion con baja latencia de cierre: 119 ms de mediana entre fin de habla y texto final en streaming nativo Swift Release.
- Factor de tiempo real (RTF) de 0,0154 en FLEURS-50, es decir, procesa audio unas 65 veces mas rapido que tiempo real en el hardware medido.
- Salida de texto plano con seleccion de idioma (`language="Chinese"` en el ejemplo de la model card).
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Dictado de oficina en Macs de 8 GB: el modelo cabe en un presupuesto de memoria residente inferior a 1,5 GB (1.000 MB de mediana en FLEURS-50), lo que permite dejarlo cargado de forma permanente en un MacBook Air M1/M2/M3 sin comprometer el resto del sistema.
- Dictado bilingue chino-ingles con terminologia propia: la inyeccion de hotwords permite que nombres de personas, empresas y terminos tecnicos se transcriban correctamente, algo relevante en entornos de trabajo donde se mezclan ambos idiomas.
- Aplicaciones de notas de voz y transcripcion en tiempo real: con RTF de 0,0154 y 119 ms de latencia de cierre, es adecuado para dictado interactivo donde el texto debe aparecer casi al instante.
- Integracion en apps macOS nativas via Attunz: el modelo se distribuye dentro de la aplicacion Attunz (Ajustes -> Speech Recognition -> Qwen3-ASR 0.6B (a8t4)) con descarga local en un clic y aceleracion Apple Silicon.
- Transcripcion por lotes de audio en ingles o chino: con 5,93 % de WER en ingles y 7,29 % de CER en chino en FLEURS-50, sirve para procesar grabaciones de reuniones o entrevistas en esos dos idiomas.
- Prototipado de pipelines ASR en Python con `mlx_audio.stt`: la API `load()` y `generate()` permite integrar el modelo en scripts de evaluacion o en un backend local sin dependencias de nube.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de la cuantizacion mixta audio-8/text-4 en memoria y precision frente a alternativas de 1,7B.

## Benchmarks y rendimiento

Resultados publicados por el autor en FLEURS-50 (800 enunciados), medidos en Apple M5 Max (128 GB, macOS 27.2.1):

| Metrica | Upstream `Qwen3-ASR-0.6B-4bit` | `Rumble-2-Flash-a8t8` | Este modelo (`0.6B-a8t4`) | Delta vs. upstream |
|---|---:|---:|---:|---:|
| Tamano en disco | 708 MB | 545 MB | 538 MB | -171 MB (-24,1 %) |
| Memoria pico FLEURS-50 | 2.403 MB | 1.609 MB | 1.623 MB | -780 MB (-32,5 %) |
| Memoria mediana FLEURS-50 | 1.960 MB | 1.133 MB | 1.000 MB | -960 MB (-49,0 %) |
| Factor de tiempo real (RTF) | 0,0168 | 0,0110 | 0,0154 | 8,3 % mas rapido |
| CER chino FLEURS-50 | 7,19 % | 8,55 % | 7,29 % | +0,10 pp (no significativo) |
| WER ingles FLEURS-50 | 5,93 % | 5,38 % | 5,93 % | 0,00 % |
| Inyeccion de hotwords | Si | No | Si | Conservada |

Otros datos reportados: 78,3 % de precision en 13 grabaciones reales de usuario con hotwords de produccion; tasa de acierto de terminologia en streaming Swift real del 53,8 %, frente al 65,4 % de `Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx` y el 76,9 % de `KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx`. Error medio en 16 idiomas: 13,05 % (ruso 20,20 %, vietnamita 19,54 %, turco 23,25 %, arabe 26,48 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es exclusivamente ASR.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1.000 MB de mediana y 1.623 MB de pico en FLEURS-50 segun el autor; 1,48 GB en streaming nativo Swift. Diseno objetivo: Macs Apple Silicon de 8 GB.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M5); el autor midio en un M5 Max de 128 GB. No hay soporte CUDA documentado.
- Cabe en GPU de consumo: si, en Macs de 8 GB de RAM unificada; no aplica a GPUs NVIDIA.
- Opciones de despliegue: libreria `mlx` y `mlx_audio.stt` (Python); streaming nativo Swift; aplicacion Attunz para macOS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,0154 en FLEURS-50; latencia mediana de fin de habla a texto final de 119 ms en streaming Swift Release.
- Requisito de runtime: hace falta una version de MLX que respete las entradas de cuantizacion por capa del `audio_tower`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria mediana FLEURS-50 | CER chino | WER ingles | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| `KTrox/Qwen3-ASR-0.6B-a8t4-mlx` (este) | 0,6B | No disponible | 1.000 MB | 7,29 % | 5,93 % | Apache-2.0 | Hugging Face, MLX |
| `mlx-community/Qwen3-ASR-0.6B-4bit` | 0,6B | No disponible | 1.960 MB | 7,19 % | 5,93 % | Apache-2.0 | Hugging Face, MLX |
| `KTrox/Rumble-2-Flash-a8t8-mlx` | No disponible | No disponible | 1.133 MB | 8,55 % | 5,38 % | No disponible | Hugging Face, MLX |
| `Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx` | 1,7B | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face, MLX |

La comparativa se limita a modelos MLX del mismo ecosistema porque no hay datos de alternativas no-MLX en la informacion disponible. Frente al 0,6B-4bit upstream, este modelo gana en memoria y tamano con un coste de precision en chino de 0,10 pp. Frente a Rumble-2-Flash-a8t8, es mejor en chino (7,29 % vs 8,55 %) y soporta hotwords, pero peor en ingles (5,93 % vs 5,38 %) y algo peor en RTF (0,0154 vs 0,0110). Los modelos de 1,7B ofrecen mayor techo de terminologia de dominio (53,8 % vs 65,4 % y 76,9 %).

## Limitaciones y advertencias

- Debil fuera de chino e ingles: error medio del 13,05 % en 16 idiomas, con valores de 20,20 % en ruso, 19,54 % en vietnamita, 23,25 % en turco y 26,48 % en arabe, ademas de repeticiones atipicas puntuales.
- Alucinaciones con silencio: como el upstream Qwen3-0.6B, la entrada de silencio sin filtrar provoca alucinaciones de silencio en el 100 % de los casos sin control; es obligatorio emparejarlo con deteccion de actividad de voz (VAD) en el front-end.
- Menor techo de terminologia de dominio que los modelos de 1,7B: 53,8 % de acierto en terminologia Swift real frente al 65,4 % y 76,9 % de los 1,7B; en Macs de 16 GB o mas conviene subir a 1,7B.
- Sin DFlash speculative drafter: el DFlash 8-bit solo existe para Qwen3-1.7B.
- Restriccion de runtime: requiere un runtime MLX que honre las entradas de cuantizacion por capa del `audio_tower`; versiones antiguas pueden fallar al cargar.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad de cumplir las condiciones de la licencia upstream recae en el usuario.
- Recuento de parametros no verificado por el autor del repositorio; no se debe inferir VRAM a partir de ese dato.
- No hay informacion sobre sesgos del modelo base ni sobre el dataset de entrenamiento en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KTrox/Qwen3-ASR-0.6B-a8t4-mlx
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Alternativa 1,7B audio8-text4: https://huggingface.co/Alkd/Qwen3-ASR-1.7B-audio8-text4-mlx
- Alternativa 1,7B TermFT: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
- Alternativa Rumble-2-Flash: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Aplicacion Attunz: https://attunz.com/
