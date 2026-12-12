# hermitdave/FLUX.2-klein-9B-MLX-RCO-4.5bpw

## Resumen

FLUX.2-klein-9B-MLX-RCO-4.5bpw es una cuantizacion mixta en formato MLX del modelo de generacion de imagenes black-forest-labs/FLUX.2-klein-9B, un transformer de difusion (DiT) completo de 9B parametros (no la variante destilada). Lo publica el usuario hermitdave mediante su pipeline rco-mlx, que asigna precision por tensor con un presupuesto de bits objetivo. El resultado comprime el checkpoint original de aproximadamente 30 GiB en BF16 hasta unos 10,4 GiB, manteniendo el transformer en torno a 4,95 bits por peso efectivos (pool objetivo de 4,5 bits), el codificador de texto a 6 bits y un VAE en BF16 con ocho lineales del mid-block cuantizados a 4 bits.

El modelo resuelve el problema de ejecutar un generador de imagenes de 9B en hardware Apple Silicon con memoria unificada limitada, sin renunciar por completo a la fidelidad respecto al original. Esta pensado para la libreria mflux y tambien carga en MLX-Serve. Es relevante ahora porque demuestra una estrategia de cuantizacion mixta (RCO) que supera a la cuantizacion uniforme de 4 bits de mlx-community en pruebas controladas de fidelidad, con un empaquetado que funciona en dos runtimes distintos.

La ficha describe exclusivamente la variante cuantizada; los datos sobre el modelo base FLUX.2-klein-9B (arquitectura interna, datos de entrenamiento, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para texto-a-imagen, sobre FLUX.2-klein-9B |
| Parametros totales | 9B (modelo base completo, no destilado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: DiT ~4,95 bpw efectivos (afin por tensor, grupo 64, escalas de 32 bits, pool RCO 4,5 bits); codificador de texto 6 bits (afin, grupo 64); VAE BF16 con 8 lineales mid-block a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en layout de empaquetado mflux (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion (DiT) de 9B parametros de la familia FLUX.2, orientado a generacion de imagenes a partir de texto. Esta variante no reentrena el modelo: aplica una cuantizacion de precision mixta sobre el checkpoint BF16 original. El metodo RCO (del pipeline rco-mlx) realiza una asignacion de presupuesto de bits mediante programacion dinamica sobre una base de datos de error RTN (round-to-nearest) por tensor, midiendo el error relativo MSE a varios anchos de bits con grupo 64, y apuntando a un pool global de 4,5 bits. Los tensores globales y embeddings se mantienen en BF16 sin cuantizar, lo que eleva la media efectiva a ~4,95 bpw.

El codificador de texto se cuantiza de forma uniforme a 6 bits (afin, grupo 64). El VAE se genera con la funcion real `save_model` de mflux sobre la base BF16 con `quantize=4`, produciendo una variante propia (266 claves, 8 lineales del mid-block cuantizados, 116 en BF16) que carga tanto en mflux como en MLX-Serve. No se detalla el dataset de calibracion especifico del 9B (el autor indica que aun no se ha publicado uno). No hay informacion sobre datos de entrenamiento del modelo base, RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image), resuelta a 1024x1024 en el backend de MLX-Serve y con resolucion configurable en mflux.
- Inferencia en 4 pasos con semilla fija (schedule de 4 steps reportado en las pruebas del autor).
- Ejecucion en hardware Apple Silicon mediante MLX, con la libreria mflux o MLX-Serve.
- Carga en dos runtimes distintos (mflux y MLX-Serve) desde el mismo directorio empaquetado.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es un modelo exclusivamente de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en local sobre Mac con memoria unificada: el pack ocupa ~10,4 GiB frente a ~30 GiB en BF16, lo que permite ejecutar un DiT de 9B en equipos Apple Silicon de gama alta sin depender de la nube.
- Prototipado rapido de prompts visuales: con mflux se puede iterar sobre descripciones y semillas a 1024x1024 con un solo comando, util para disenadores que prueban conceptos antes de producir en un servicio gestionado.
- Pruebas de fidelidad de cuantizacion: investigadores que comparan esquemas de cuantizacion (RCO mixta frente a uniforme de 4 y 8 bits) disponen de un pack con datos de PSNR y LPIPS medidos sobre 100 prompts de DiffusionDB.
- Integracion en pipelines de generacion por lotes en MLX-Serve: el backend expone `POST /v1/images/generations` a 1024x1024 fijo, adecuado para servicios internos de generacion de imagenes en infraestructura Apple.
- Evaluacion de empaquetado multi-runtime: sirve como referencia para validar que un VAE y un pack cuantizado cargan de forma identica en mflux y MLX-Serve (gate de 39,22 dB).
- Generacion de material visual para documentacion o demos tecnicas: al ser apache-2.0 y ejecutarse en local, encaja en entornos con requisitos de privacidad donde no se quiere enviar prompts a APIs externas.
- Comparacion de esquemas de compresion en docencia o investigacion: el modelo incluye tablas de fidelidad por prompt y notas de asignacion (`rco_allocation.json`, `RESTAMP_NOTE.md`) que facilitan reproducir el analisis.

## Benchmarks y rendimiento

Fidelidad medida por el autor frente al pipeline BF16 con el mismo prompt y semilla (42), schedule de 4 pasos, 100 prompts de DiffusionDB disjuntos de la calibracion:

| Arm (512², n=100) | PSNR vs BF16 | LPIPS |
|---|---|---|
| Este pack (MLX-RCO-4.5bpw) | 19,03 dB | 0,2165 |
| Mismo DiT, codificador de texto BF16 | 19,42 dB | 0,2010 |
| mlx-community 4-bit | 16,73 dB | 0,3035 |
| mlx-community 8-bit | 24,31 dB | 0,0895 |

| Arm (1024², subconjunto n=10) | PSNR vs BF16 |
|---|---|
| Pack hermano (MLX-RCO-6.5bpw) | 18,03 dB |
| Mismo DiT, codificador de texto BF16 | 16,73 dB |

| Comparacion pareada (512², n=100, PSNR medio) | Diferencia |
|---|---|
| Frente a mlx-community 4-bit | +2,30 dB |
| Frente a mlx-community 8-bit | −5,28 dB |
| Frente a mismo DiT + codificador BF16 | −0,39 dB |

| Gate de empaquetado dual-runtime (mflux 1024² vs MLX-Serve) | PSNR | Resultado |
|---|---|---|
| Este pack | 39,22 dB | PASS |

La columna de 8 bits corresponde a otro ancho de bits y se ofrece como referencia, no como comparacion de igual bitwidth. La cifra de 1024² de este pack no esta en el subconjunto de 10 prompts.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~10,4 GiB para el pack completo (frente a ~30 GiB en BF16).
- Hardware objetivo: Apple Silicon con MLX; no se documentan requisitos para GPU NVIDIA.
- Cabe en equipos Apple Silicon con memoria unificada suficiente para alojar los ~10,4 GiB del pack mas el overhead del runtime; no se especifica el minimo exacto.
- Despliegue: libreria mflux (`mflux-generate-flux2`) y MLX-Serve (registro del directorio local con `POST /v1/load-model` y generacion con `POST /v1/images/generations`).
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLM, no aplicables a este DiT).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (FLUX.2-klein-9B MLX-RCO-4.5bpw) | 9B | MLX safetensors | ~10,4 GiB | apache-2.0 | Cuantizacion mixta RCO; 19,03 dB PSNR (512², n=100) |
| mlx-community flux2-klein-9b-4bit | 9B | MLX | no disponible | no disponible | Cuantizacion uniforme 4 bits; 16,73 dB PSNR |
| mlx-community flux2-klein-9b-8bit | 9B | MLX | no disponible | no disponible | Cuantizacion uniforme 8 bits; 24,31 dB PSNR (otro bitwidth) |
| black-forest-labs/FLUX.2-klein-9B (BF16) | 9B | safetensors | ~30 GiB | no disponible en la informacion | Referencia de fidelidad |

No se dispone de datos de comparacion con otros generadores de imagenes fuera de la familia FLUX.2 en la informacion proporcionada.

## Limitaciones y advertencias

- Compresion con perdida: la cuantizacion introduce degradacion medible (19,03 dB PSNR frente a BF16 a 512²), inferior a la variante de 8 bits.
- Solo texto-a-imagen: no admite otras modalidades de entrada ni tareas de lenguaje.
- Las cifras de fidelidad son de una sola semilla (42) y schedule de 4 pasos; el subconjunto de 1024² es de solo 10 prompts, por lo que la senal principal es la tabla de 512² con n=100.
- La comparacion con el pack de 8 bits no es de igual bitwidth; debe interpretarse como referencia de ancho de bits.
- El VAE es propio (generado con mflux `save_model`) y funcionalmente equivalente al de la comunidad (~39,2 dB en el gate limpio); no es la fuente de diferencias de calidad.
- No hay dataset de calibracion publicado especificamente para el 9B; los datos por prompt viven en el workspace rco-mlx.
- Licencia apache-2.0 declarada en el repo, pero la licencia y condiciones del modelo base deben verificarse por separado antes de uso comercial.
- No se documentan sesgos, riesgo de alucinacion visual ni limitaciones por idioma en la informacion disponible.
- El backend de MLX-Serve esta fijado a 1024x1024, lo que limita la resolucion en ese runtime.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/FLUX.2-klein-9B-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Pipeline de cuantizacion rco-mlx: https://github.com/hermitdave/rco-mlx
- Runtime mflux: https://github.com/mflux-community/mflux
- Packs de comparacion mlx-community: https://huggingface.co/mlx-community
