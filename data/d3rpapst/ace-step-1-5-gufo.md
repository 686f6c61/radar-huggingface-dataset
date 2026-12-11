# D3rPapst/ace-step-1.5-gufo

## Resumen

ACE-Step 1.5 XL para gufo es un empaquetado en un unico directorio de la pila completa de sintesis de musica texto-a-audio ACE-Step 1.5 XL, desarrollada originalmente por ACE Studio y StepFun. Este repositorio, mantenido por D3rPapst, no introduce pesos nuevos: reorganiza los checkpoints oficiales (tres variantes del DiT XL en BF16, tres tamanos del planificador LM a 5 Hz, el VAE Oobleck y el codificador de texto Qwen3-Embedding-0.6B) en el formato de fichero unico que consume `gufo-studio-windows` mediante el subcomando `gufo serve music`.

La relevancia del paquete es operativa: permite ejecutar el pipeline completo de generacion musical en Windows sobre AMD Strix Halo con HIP nativo y sin Python, algo que las distribuciones originales en formato Hugging Face no ofrecen directamente. El repositorio ocupa 54,9 GB e incluye las variantes turbo (pocos pasos), sft (ajuste supervisado, 50 pasos) y base (32 pasos), ademas de los planificadores de 0,6B, 1,7B y 4B parametros.

La licencia declarada es MIT tanto en los pesos originales como en este empaquetado, y la model card afirma que el modelo se entreno con conjuntos de datos legalmente conformes y que la musica generada puede usarse con fines comerciales. El tokenizador y el codificador de texto derivan de Qwen3-Embedding-0.6B, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) XL para audio + planificador LM autorregresivo a 5 Hz + VAE Oobleck + codificador de texto Qwen3-Embedding-0.6B |
| Parametros totales | no disponible (el repo suma ~35,8 GB de pesos en BF16; el DiT XL ronda los 5B por variante y el LM 4B los 4B, pero no se publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana del planificador LM a 5 Hz; no se especifica el numero de tokens) |
| Tipos de cuantizacion | BF16 (unico formato incluido); no se distribuyen GGUF ni INT8 en este repo |
| Idiomas soportados | no disponible (la generacion musical es independiente del idioma; las letras dependen del texto de entrada) |
| Licencia | MIT (pesos ACE-Step 1.5, Copyright (c) 2026 ACEStep); tokenizador y encoder Apache-2.0 (Qwen) |
| Formato de pesos | safetensors (BF16 en todos los tensores principales; `silence_latent` en F32) |
| Frecuencia de muestreo de salida | 48 kHz estereo (WAV) |
| Tamano del repositorio | 54,9 GB |
| Libreria de inferencia | gufo (`gufo serve music`) |

## Arquitectura y entrenamiento

El pipeline combina cuatro componentes. El nucleo generativo es un DiT XL que opera sobre latentes de audio producidos por el VAE Oobleck (encoder y decoder incluidos en `vae.safetensors`, 337 MB). El texto de entrada se codifica con Qwen3-Embedding-0.6B (1,19 GB en BF16, tokenizador BPE byte-level identico al original de Qwen). El planificador LM a 5 Hz, disponible en tres tamanos (0,6B, 1,7B y 4B), genera la secuencia latente de alto nivel que el DiT refina; el fichero `lm.safetensors` corresponde al planificador de 4B y se selecciona con `--lm none|0.6b|1.7b|4b`. El latente de silencio (`silence_latent.safetensors`, tensor F32 de forma [frames, 64]) se usa para el relleno y la inicializacion.

Las tres variantes del DiT corresponden a regimenes de muestreo distintos: turbo (menos pasos, mas rapido), sft (50 pasos, ajuste supervisado) y base (32 pasos). Los pesos proceden de los checkpoints oficiales ACE-Step 1.5; el conversor `convert_hf_to_gufo.py` fusiona los shards F32/BF16 en un unico fichero BF16 con redondeo al par mas cercano y solo requiere numpy, sin ejecutar codigo del checkpoint. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El informe tecnico de referencia es arXiv:2602.00744.

## Capacidades

- Generacion de musica a partir de descripcion textual (text-to-music) con salida WAV estereo a 48 kHz.
- Tres regimenes de calidad/velocidad mediante las variantes turbo, sft y base del DiT.
- Planificacion latente a 5 Hz con LM de 0,6B, 1,7B o 4B, seleccionable por parametro; permite desactivar el planificador (`--lm none`).
- Control de duracion de la pieza generada (el ejemplo medido produce 30 s de musica).
- API HTTP compatible con el endpoint `POST /v1/audio/music` del servidor gufo.
- Ejecucion nativa en Windows sobre AMD Strix Halo con HIP, sin dependencia de Python en tiempo de inferencia.
- Soporte de multiples variantes servidas desde un unico directorio mediante secciones de preset del router de gufo.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada; el modelo es exclusivamente texto-a-musica.

## Casos de uso

- Produccion musical asistida: un compositor describe el estilo, la instrumentacion y la duracion, y obtiene un borrador en WAV de 48 kHz que puede editar en su DAW; la variante sft a 50 pasos ofrece la mayor fidelidad para tomas finales.
- Generacion rapida de bandas sonoras para prototipos de videojuegos: la variante turbo con planificador de 0,6B reduce el coste por pista y permite iterar decenas de variaciones en una sesion sobre una GPU integrada Strix Halo.
- Creacion de musica de fondo para podcasts y videos: el endpoint `POST /v1/audio/music` se integra en un pipeline de publicacion que solicita pistas de 30 s y las inserta automaticamente en la linea de montaje.
- Despliegue en estaciones de trabajo Windows sin Python: equipos con APU AMD Strix Halo pueden servir el modelo mediante `gufo serve music`, evitando entornos CUDA y dependencias de Python, lo que simplifica el mantenimiento en estudios pequenos.
- Experimentacion con planificadores de distinto tamano: investigadores pueden comparar la calidad de los LM de 0,6B, 1,7B y 4B sobre el mismo DiT cambiando solo `--lm`, aislando el efecto del planificador en la estructura musical.
- Servicio multi-variante en un solo host: el router de gufo permite exponer simultaneamente `ace-step-1.5-xl-turbo`, `-sft` y `-base` desde el mismo directorio, de modo que una aplicacion elige el equilibrio calidad/latencia por peticion.
- Evaluacion de la cadena ACE-Step 1.5 en hardware ROCm: el paquete sirve como referencia reproducible para medir latencia y consumo de VRAM en Strix Halo (10,7 GB en reposo, ~15 GB de pico en turbo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento aportada es operativa: en Strix Halo, la variante turbo con planificador a 5 Hz genera 30 s de musica en aproximadamente 22 s, con 10,7 GB de VRAM en reposo y unos 15 GB de pico.

## Requisitos de hardware

- VRAM estimada: ~10,7 GB en reposo y ~15 GB de pico para la variante turbo con planificador (medido en Strix Halo). Las variantes sft y base, con mas pasos de muestreo, requieren el mismo espacio de pesos pero mayor tiempo de computo.
- Planificadores: 0,6B (1,33 GB), 1,7B (3,71 GB) y 4B (8,38 GB) en BF16; el DiT XL ocupa 9,97 GB por variante y el codificador de texto 1,19 GB.
- GPU recomendadas: APU AMD Strix Halo con HIP nativo (objetivo declarado); no se documenta soporte para CUDA, A100, H100 ni RTX 4090 en este empaquetado.
- GPU de consumo: cabe en GPUs con 16 GB o mas de VRAM si se ejecuta en BF16; no se distribuyen cuantizaciones que permitan bajar de ese umbral.
- Opciones de despliegue: `gufo serve music` (unico runtime soportado por este repo); no se incluyen formatos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~22 s para 30 s de audio en turbo con planificador en Strix Halo; no hay datos de throughput para sft, base ni para otros planificadores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL (este repo, gufo) | DiT XL ~5B + LM 0,6-4B | no disponible | MIT | Windows/Strix Halo, formato gufo | Empaquetado de un solo directorio, sin Python |
| ACE-Step/Ace-Step1.5 (original) | DiT XL + LM | no disponible | MIT | Hugging Face, shards F32/BF16 | Requiere el codigo oficial de inferencia |
| Comfy-Org/ACE-Step-1.5 | DiT XL + LM | no disponible | Apache-2.0 (card) | Hugging Face, repackaging para ComfyUI | Tres ficheros reutilizados aqui sin cambios |
| Modelos de musica texto-a-audio de otros autores | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- El repositorio no incluye cuantizaciones: la inferencia exige BF16 y al menos ~16 GB de VRAM, lo que excluye GPUs de consumo de gama media.
- El runtime esta atado a `gufo-studio-windows` y a HIP en Windows; no hay soporte documentado para Linux, CUDA ni otros servidores de inferencia.
- El planificador LM de 4B (`lm.safetensors`) se copio sin cambios de Comfy-Org, cuya card declara Apache-2.0, mientras que el resto del paquete es MIT; conviene revisar la procedencia por componente antes de un uso comercial estricto.
- El fichero `vae.safetensors` se descargo de los repositorios de ACE-Step el 29 de octubre de 2026, pero la ruta exacta de origen no quedo registrada, lo que dificulta la trazabilidad.
- El 15 de noviembre de 2026 se corrigio la cabecera de `dit-sft.safetensors`: las descargas anteriores muestreaban los pesos sft con los valores por defecto de base (32 pasos en lugar de 50). Es necesario volver a descargar el fichero si se obtuvo antes de esa fecha.
- No se documentan sesgos, tasas de alucinacion ni limitaciones idiomaticas; al ser un modelo de audio, el riesgo principal es la generacion de material que reproduzca estilos o voces protegidas, pese a la afirmacion de entrenamiento con datos conformes.
- La calidad y la duracion maxima de las piezas generadas no se especifican; el unico dato medido es una pieza de 30 s.
- No hay informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de alineacion, lo que limita la evaluacion independiente del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/D3rPapst/ace-step-1.5-gufo
- Proyecto gufo-studio-windows: https://github.com/D3rPapst/gufo-studio-windows
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Step/Ace-Step1.5
- Variante turbo: https://huggingface.co/ACE-Step/acestep-v15-xl-turbo
- Variante sft: https://huggingface.co/ACE-Step/acestep-v15-xl-sft
- Variante base: https://huggingface.co/ACE-Step/acestep-v15-xl-base
- Planificador 0,6B: https://huggingface.co/ACE-Step/acestep-5Hz-lm-0.6B
- Planificador 4B: https://huggingface.co/ACE-Step/acestep-5Hz-lm-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repackaging ComfyUI: https://huggingface.co/Comfy-Org/ACE-Step-1.5
- Informe tecnico: https://arxiv.org/abs/2602.00744
