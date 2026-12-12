# hermitdave/FLUX.2-klein-4B-MLX-RCO-4.5bpw

## Resumen

FLUX.2-klein-4B-MLX-RCO-4.5bpw es una cuantizacion mixta de precision del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-4B (checkpoint destilado de 4B parametros), publicada por el usuario hermitdave. El paquete reduce el peso de 14,87 GiB en BF16 a 5,07 GiB manteniendo el transformer DiT a 4 bits, el codificador de texto a 6 bits (con capas muertas a 2 bits) y el VAE en BF16 sin cuantizar. Esta pensado para ejecutarse sobre Apple Silicon mediante la libreria mflux y el framework MLX.

La relevancia de este paquete es practica: permite ejecutar un modelo de difusion de la familia FLUX.2 en hardware de consumo con memoria unificada, con una fidelidad medida de 18,33 dB PSNR frente al pipeline BF16 puro, superior a la cuantizacion uniforme de 4 bits de mlx-community (16,38 dB) con solo 0,77 GiB mas de peso. La innovacion principal es el asignador RCO, que combina capas en BF16 donde importa y comprime agresivamente las capas del codificador de texto que no afectan a la condicion de FLUX.2.

El modelo es unicamente texto-a-imagen, no conversacional, y hereda la licencia Apache-2.0 del modelo base. Su uso esta orientado a generacion de imagenes en local con 4 pasos de muestreo, no a tareas de lenguaje, codigo o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) FLUX.2 destilado, con codificador de texto y VAE |
| Parametros totales | 4B (modelo base); no se detalla desglose por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | DiT 4-bit affine grupo 64; globals y normas DiT en BF16; codificador de texto 6-bit (capas 0-26) y 2-bit (capas 27-35); VAE BF16 |
| Idiomas soportados | no disponible (el prompt se procesa mediante el codificador de texto del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout de empaquetado de mflux), libreria mflux / MLX |

## Arquitectura y entrenamiento

El paquete es una cuantizacion del checkpoint destilado FLUX.2-klein-4B, que combina un transformer de difusion (DiT) con un codificador de texto y un VAE. La cuantizacion se realizo con el pipeline rco-mlx, que aplica un presupuesto de precision mediante programacion dinamica sobre una base de datos de error RTN por tensor (relMSE a 2, 3, 4, 6 y 8 bits con grupo 64). El resultado a 4,5 bpw es una asignacion uniforme de 4 bits en el DiT, manteniendo globals, modulaciones y normas en BF16.

La innovacion estructural clave es el tratamiento del codificador de texto: las capas 27-35 se cuantizan a 2 bits porque la condicion de FLUX.2 solo lee los estados ocultos 9, 18 y 27 (salidas de las capas 8, 17 y 26), de modo que la ablacion de esas capas mide exactamente cero efecto aguas abajo, tanto en mflux como en diffusers. El autor documenta que la asignacion por tensor (RTN, ponderada por Hessiano y ablacion aguas abajo) apenas aporto frente a la cuantizacion uniforme; lo determinante fue que componentes se mantienen en BF16 y el recorte de capas muertas.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) con el scheduler destilado de 4 pasos.
- Resoluciones soportadas en la practica: 512x512 y 1024x1024 (MLX-Serve fija su backend FLUX a 1024x1024).
- Muestreo determinista mediante semilla (ejemplo con seed 42), lo que permite reproducibilidad.
- Compatibilidad con mflux (CLI `mflux-generate-flux2`) y MLX-Serve (API HTTP `/v1/images/generations`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de audio o vision de entrada.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.

## Casos de uso

- Generacion de imagenes en local en Apple Silicon: el paquete permite ejecutar FLUX.2-klein-4B en equipos con memoria unificada (64 GB medidos) sin GPU dedicada, usando mflux o MLX-Serve.
- Prototipado rapido de pipelines de difusion: con ~4,4 s/imagen a 512x512, sirve para iterar sobre prompts y semillas antes de lanzar lotes mayores a 1024x1024 (~22 s/imagen).
- Servicio de generacion de imagenes autoalojado: MLX-Serve expone una API compatible con `/v1/images/generations`, lo que facilita integrarlo en aplicaciones web o backends sin depender de servicios en la nube.
- Generacion de assets para entornos creativos: ilustraciones, paisajes y escenas (el ejemplo de la model card es una ciudad futurista cyberpunk) para maquetas, storyboards o pruebas de concepto.
- Experimentacion con cuantizacion mixta: el paquete y sus artefactos de calibracion publicados permiten reproducir y comparar estrategias de precision (4-bit uniforme, 6-bit uniforme, RCO) sobre el mismo modelo base.
- Evaluacion de fidelidad de compresion: los datos en `validation/` (100 prompts de DiffusionDB, seed 42) sirven como referencia para medir PSNR y LPIPS de otras cuantizaciones del mismo checkpoint.

## Benchmarks y rendimiento

Fidelidad medida frente al pipeline BF16 puro, 100 prompts de DiffusionDB, seed 42, 4 pasos, a 512x512:

| Paquete @512² (n=100) | PSNR vs BF16 | LPIPS | Tamano |
|---|---|---|---|
| Este paquete (RCO45 DiT + TE 6-bit) | 18,33 ± 5,78 dB | 0,253 ± 0,084 | 5,07 GiB |
| mlx-community 4-bit | 16,38 ± 5,41 dB | 0,331 ± 0,099 | 4,30 GiB |
| mlx-community 6-bit | 20,16 ± 6,14 dB | 0,190 ± 0,080 | 6,14 GiB |
| Mismo DiT + codificador de texto BF16 | 19,40 ± 5,87 dB | 0,217 ± 0,083 | ~9,9 GiB |

Comparaciones pareadas: +1,95 ± 0,39 dB frente a mlx-community 4-bit (90/100 victorias); -1,84 dB frente a mlx-community 6-bit. A 1024x1024 (n=20) el paquete mide 16,16 dB y LPIPS 0,320, con el mismo orden. Los embeddings del codificador de texto frente a BF16 dan un relRMSE de 0,050 (frente a 0,122 del codificador 4-bit de mlx-community).

Rendimiento de generacion medido en este paquete (Apple Silicon, 64 GB): ~4,4 s/imagen a 512x512 y ~22 s/imagen a 1024x1024.

## Requisitos de hardware

- VRAM/memoria: el paquete pesa 5,07 GiB en disco; en ejecucion se necesita memoria unificada adicional para activaciones. Las mediciones se hicieron en un equipo Apple Silicon con 64 GB.
- Hardware recomendado: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en equipos de consumo Apple con 16-32 GB de memoria unificada para resoluciones de 512x512; para 1024x1024 conviene 32 GB o mas.
- Despliegue: mflux (CLI y libreria) y MLX-Serve (API HTTP). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato MLX.
- Latencia estimada: ~4,4 s/imagen a 512x512 y ~22 s/imagen a 1024x1024 en el hardware de referencia; no se publica throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Fidelidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (RCO 4.5bpw) | 4B (base) | 512² y 1024² | 18,33 dB PSNR, LPIPS 0,253 | Apache-2.0 | Hugging Face, mflux/MLX-Serve |
| mlx-community flux2-klein-4b-4bit | 4B (base) | 512² y 1024² | 16,38 dB PSNR, LPIPS 0,331 | Apache-2.0 (base) | Hugging Face |
| mlx-community FLUX.2-Klein-4B-6bit | 4B (base) | 512² y 1024² | 20,16 dB PSNR, LPIPS 0,190 | Apache-2.0 (base) | Hugging Face |
| FLUX.2-klein-4B BF16 (base) | 4B | 512² y 1024² | referencia (14,87 GiB) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Compresion con perdida: la fidelidad frente a BF16 es de 18,33 dB PSNR, inferior a la cuantizacion uniforme de 6 bits (20,16 dB), que ocupa 1,1 GiB mas.
- Solo texto-a-imagen: no sirve para tareas de lenguaje, codigo, razonamiento ni conversacion.
- Los metadatos de los shards llevan niveles nominales (transformer 4, codificador de texto 6) como solucion provisional hasta que se fusione mflux-community/mflux#1033; la precision por capa se infiere de las formas almacenadas al cargar.
- El tratamiento a 2 bits de las capas 27-35 asume que el consumidor lee los estados ocultos 9, 18 y 27 (cierto en mflux, diffusers y MLX-Serve). No debe reutilizarse el codificador de texto como un codificador Qwen3 de proposito general que lea el estado oculto final.
- Las cifras de fidelidad son de una sola semilla (42) con el schedule destilado de 4 pasos; no cubren otras semillas ni otros schedulers.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base FLUX.2-klein-4B; no se documentan en la model card.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribucion al modelo base y al pipeline de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-4B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Detalles y mediciones del metodo (PR): https://github.com/hermitdave/rco-mlx/pull/3
- Artefactos de calibracion y ablacion: https://huggingface.co/datasets/hermitdave/flux2-klein-4b-rco-calibration
- Runtime mflux: https://github.com/mflux-community/mflux
- Issue de mflux sobre metadatos: https://github.com/mflux-community/mflux/issues/1033
- Paquetes de comparacion mlx-community: https://huggingface.co/mlx-community
