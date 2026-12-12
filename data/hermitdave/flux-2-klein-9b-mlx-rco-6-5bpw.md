# hermitdave/FLUX.2-klein-9B-MLX-RCO-6.5bpw

## Resumen

FLUX.2-klein-9B-MLX-RCO-6.5bpw es una cuantizacion de precision mixta en formato MLX del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-9B, un transformer de difusion (DiT) de 9.000 millones de parametros en su version completa, no destilada. Lo publica el usuario hermitdave mediante su pipeline rco-mlx, que asigna distintos anchos de bit por tensor segun su error relativo de cuantizacion, con el objetivo de reducir el peso del checkpoint de unos 30 GiB en BF16 a aproximadamente 12,4 GiB sin degradar en exceso la fidelidad visual.

El paquete esta pensado para ejecutarse en hardware Apple Silicon a traves de la libreria mflux, y tambien carga en MLX-Serve. Combina el DiT cuantizado a un pool de 6,5 bits (6,87 bpw efectivos incluyendo globales en BF16), un text encoder a 6 bits y un VAE en BF16 con ocho capas lineales del mid-block a 4 bits. La licencia es Apache 2.0, lo que facilita su uso comercial.

Su relevancia practica es que permite desplegar un modelo de difusion de 9B en equipos con memoria unificada modesta (Mac con 16-24 GB), manteniendo una fidelidad medida claramente superior a la cuantizacion de 4 bits de mlx-community y algo por debajo de la de 8 bits, pero con un tamano notablemente menor que esta ultima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) FLUX.2-klein, version completa de 9B (no destilada) |
| Parametros totales | 9.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a text-to-image) |
| Tipos de cuantizacion | MLX affine, group 64; DiT a pool RCO 6,5 bits (~6,87 bpw efectivos), text encoder 6 bits, VAE BF16 con 8 lineales mid-block a 4 bits |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el modelo base no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout de pack de mflux (MLX) |
| Tamano del repositorio | ~13,3 GB (~12,4 GiB de pesos) |
| Modelo base | black-forest-labs/FLUX.2-klein-9B |
| Libreria / runtime | mflux (tambien MLX-Serve) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion de 9.000 millones de parametros para generacion de imagenes a partir de texto. Esta ficha describe exclusivamente el proceso de cuantizacion, no el entrenamiento original, del que la model card no aporta datos (numero de tokens, composicion del dataset, RLHF/DPO, etc.: no disponibles).

La cuantizacion usa el asignador RCO de rco-mlx, que resuelve un problema de presupuesto mediante programacion dinamica sobre una base de datos de error RTN por tensor a varios anchos de bit (group 64). El objetivo es un pool de 6,5 bits para el DiT; el resultado alcanza 6,87 bpw efectivos porque los globales y embeddings se mantienen en BF16 sin cuantizar. El MSE relativo ponderado reportado es de 0,00050. El text encoder se cuantiza a 6 bits affine (group 64). El VAE se genera con la funcion real `save_model` de mflux sobre el base en BF16 con `quantize=4`, produciendo 266 claves (8 lineales mid-block cuantizadas y 116 en BF16); se trata de un VAE propio, no del VAE de la comunidad, y carga tanto en mflux como en MLX-Serve. La innovacion destacable es el esquema de asignacion por tensor en lugar de una cuantizacion uniforme, que concentra los bits donde mas afectan a la fidelidad.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural, con resoluciones de 512x512 y 1024x1024 documentadas.
- Muestreo con schedule de 4 pasos (el usado en las mediciones de fidelidad).
- Control de semilla para reproducibilidad (seed 42 en todos los ejemplos).
- Carga en dos runtimes: mflux (CLI `mflux-generate-flux2`) y MLX-Serve (API HTTP con `/v1/load-model` y `/v1/images/generations`).
- Compatible con hardware Apple Silicon mediante MLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video: es exclusivamente un modelo de difusion para imagen.
- Capacidades multilingues de prompt: no disponibles en la informacion.

## Casos de uso

- Prototipado de generacion de imagenes en Mac: un desarrollador con un Mac de memoria unificada de 16-24 GB puede ejecutar un DiT de 9B localmente gracias a los ~12,4 GiB del pack, sin depender de GPUs dedicadas ni de servicios en la nube.
- Generacion de ilustraciones y concept art en estudios pequenos: el modelo completo (no destilado) a 6,5 bpw ofrece fidelidad cercana a BF16 (21,40 dB PSNR en 512² frente a BF16) con la mitad del peso, adecuado para iteracion rapida de bocetos.
- Automatizacion de assets para aplicaciones: mediante MLX-Serve se puede exponer un endpoint HTTP de generacion de imagenes a 1024x1024 e integrarlo en pipelines de contenido (fondos, avatares, placeholders) con licencia Apache 2.0.
- Investigacion en cuantizacion: el pack sirve como referencia reproducible para comparar esquemas de asignacion de bits (RCO frente a cuantizacion uniforme de 4 y 8 bits de mlx-community), con datos por prompt en el workspace rco-mlx.
- Evaluacion de fidelidad en pipelines de difusion: los scripts y mediciones (PSNR, LPIPS sobre 100 prompts de DiffusionDB) permiten validar cambios de runtime o de VAE contra una linea base BF16.
- Despliegue en estaciones de trabajo sin GPU: al cargar en MLX-Serve, equipos con Apple Silicon pueden servir generacion de imagenes en local para demos o entornos con requisitos de privacidad de datos.
- Generacion de variaciones controladas por semilla: util para pruebas A/B de prompts y para documentacion tecnica que requiera imagenes reproducibles.

## Benchmarks y rendimiento

Fidelidad medida frente al pipeline BF16 con el mismo prompt y semilla (seed 42, 4 pasos):

| Medicion | PSNR vs BF16 | LPIPS |
|---|---|---|
| Este pack (6,5 bpw), 512² (n=100) | 21,40 dB | 0,1493 |
| Mismo DiT con text encoder BF16, 512² | 19,42 dB | 0,2010 |
| mlx-community 4-bit, 512² | 16,73 dB | 0,3035 |
| mlx-community 8-bit, 512² | 24,31 dB | 0,0895 |

| Medicion | PSNR vs BF16 |
|---|---|
| Este pack, 1024² (n=10) | 18,03 dB |
| Mismo DiT con text encoder BF16, 1024² | 16,73 dB |

| Comparacion pareada (512², n=100) | Diferencia de PSNR medio |
|---|---|
| Frente a mlx-community 4-bit | +4,67 dB |
| Frente a mlx-community 8-bit | -2,91 dB |
| Frente a mismo DiT + text encoder BF16 | +1,98 dB |

| Puerta de empaquetado dual-runtime | PSNR | Resultado |
|---|---|---|
| mflux 1024² vs MLX-Serve, mismo VAE | 39,86 dB | PASS |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, al no ser aplicables a un modelo text-to-image.

## Requisitos de hardware

- VRAM/memoria estimada: ~12,4 GiB de pesos; con overhead de runtime se recomienda al menos 16 GB de memoria unificada en Apple Silicon para 512², y 24 GB o mas para 1024².
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para CUDA, A100, H100 ni RTX 4090 en esta ficha.
- Cabe en consumer hardware: si, en Mac con memoria unificada de 16 GB o superior, segun el tamano del pack.
- Opciones de despliegue: mflux (`mflux-generate-flux2`) y MLX-Serve (API HTTP). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Resolucion del backend de MLX-Serve: fija a 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | PSNR vs BF16 (512²) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (MLX-RCO-6.5bpw) | 9B | 6,5 bits RCO mixta | 21,40 dB | Apache 2.0 | Hugging Face (hermitdave) |
| mlx-community flux2-klein-9b-4bit | 9B | 4 bits | 16,73 dB | no disponible en la informacion | Hugging Face (mlx-community) |
| mlx-community flux2-klein-9b-8bit | 9B | 8 bits | 24,31 dB | no disponible en la informacion | Hugging Face (mlx-community) |
| Base BF16 (black-forest-labs/FLUX.2-klein-9B) | 9B | BF16 (~30 GiB) | referencia | Apache 2.0 (segun el pack) | Hugging Face (black-forest-labs) |

La comparacion con 8 bits es de distinto ancho de bit (referencia de bitwidth, no de igualdad de bits), tal como advierte el autor.

## Limitaciones y advertencias

- Compresion con perdida: la cuantizacion introduce diferencias medibles frente a BF16 (21,40 dB PSNR en 512²), no es una replica exacta.
- Solo text-to-image: no genera texto, codigo ni razonamiento; no dispone de tool calling ni de capacidades de agente.
- Las cifras de fidelidad son de una sola semilla (42) y con schedule de 4 pasos; el subconjunto de 1024² es de solo n=10, por lo que la senal principal es la tabla de 512² con n=100.
- No se publica un dataset de calibracion especifico de 9B; los datos por prompt viven en el workspace rco-mlx.
- El VAE es propio (generado con `save_model` de mflux) y funcionalmente equivalente al de la comunidad (~39,9 dB de puerta limpia); no es la fuente de diferencias de calidad, pero conviene tenerlo en cuenta al integrarlo.
- El backend de MLX-Serve esta fijado a 1024x1024, lo que limita resoluciones distintas en ese runtime.
- Sesgos conocidos: no disponibles en la informacion; al heredar el modelo base, pueden aparecer los sesgos propios de los datasets de entrenamiento originales.
- Riesgo de alucinacion visual (artefactos, detalles incoherentes) inherente a los modelos de difusion; no se documenta una evaluacion especifica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (mflux, MLX).
- Idioma de los prompts: no se declara una lista de idiomas soportados; el rendimiento fuera del ingles no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-9B-MLX-RCO-6.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Runtime mflux: https://github.com/mflux-community/mflux
- Packs de comparacion mlx-community: https://huggingface.co/mlx-community (flux2-klein-9b-4bit, flux2-klein-9b-8bit)
