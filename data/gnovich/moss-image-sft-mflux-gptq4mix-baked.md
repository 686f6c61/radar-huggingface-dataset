# GNovich/moss-image-sft-mflux-gptq4mix-baked

## Resumen

MOSS-Image-SFT mflux GPTQ4-mix baked es una redistribucion cuantizada y optimizada para Apple Silicon del modelo de generacion de imagenes MOSS-Image-SFT, desarrollado originalmente por OpenMOSS-Team / MOSI.AI. El autor de esta variante, GNovich, la publica en formato mflux (la implementacion MLX de Filip Strand) para ejecutar text-to-image en hardware Apple con memoria unificada, sin necesidad de GPU dedicada. No es un modelo nuevo: es una conversion, cuantizacion y fusion de pesos de modelos existentes bajo licencia Apache-2.0.

El modelo parte del checkpoint MOSS-Image-SFT en BF16 (27,23 GB), lo cuantiza con GPTQ mixto (4 bits con capas sensibles en 8 bits en el text encoder, y bloques 24-41 del transformer en 6 bits round-to-nearest) y fusiona dentro del transformer el LoRA de destilacion a 4 pasos de lvladikov (rank 64, checkpoint chk00015000). El resultado pesa 8,41 GB frente a los 13,98 GB de la conversion Q8, y permite generar imagenes con 3 pasos y CFG 1 sin aplicar un LoRA de velocidad por separado.

Su relevancia es practica: demuestra que un modelo de difusion text-to-image de tamano medio puede ejecutarse en un Mac con 16 GB de memoria unificada con una asignacion pico de MLX de 1,26 GiB y unos 12 segundos por imagen de 512 x 320. Esta pensado para la app de lectura Phantasia, que genera ilustraciones de escenas en el dispositivo, y se publica para que la app pueda descargarlo sin autenticacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (MOSS-Image-SFT); text encoder Qwen, VAE decoder FLUX.2 small-decoder de Black Forest Labs; implementacion MLX via mflux |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ mixto: text encoder 168 capas GPTQ-4, 80 GPTQ-8, 1 RTN-4; transformer 144 GPTQ-4, 17 template-8, 108 RTN-6 |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el text encoder es Qwen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX, snapshot mflux 0.23.0 (`mflux_model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente, MOSS-Image-SFT, es un modelo de difusion text-to-image que combina un text encoder basado en Qwen con un VAE decoder FLUX.2 small-decoder de Black Forest Labs, segun se detalla en el informe tecnico MOSS-Image (arXiv:2610.23374). Esta variante no entrena nada: aplica cuantizacion GPTQ (Frantar et al., arXiv:2210.17323) con una receta mixta por capas y fusiona el LoRA de destilacion a 4 pasos de lvladikov (rank 64) directamente en los pesos del transformer, marcado como `lora_baked: true`.

La receta `cand_mix_baked` asigna precision variable segun la sensibilidad de cada capa: el text encoder mantiene 80 capas en 8 bits y una en RTN-4, mientras que el transformer deja los bloques 24-41 en 6 bits round-to-nearest y el resto en GPTQ-4, con 17 capas en template-8. El objetivo es reducir el peso de 27,23 GB (BF16) a 8,41 GB manteniendo la fidelidad suficiente para generacion de escenas. Al estar el LoRA de velocidad fusionado, la inferencia se hace con 3 pasos y CFG 1, sin cargar un adaptador adicional.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural.
- Inferencia acelerada por destilacion: 3 pasos de muestreo con CFG 1 gracias al LoRA fusionado.
- Ejecucion en Apple Silicon mediante MLX y la libreria mflux, con memoria unificada.
- Cuantizacion mixta que reduce el peso a 8,41 GB y la asignacion pico de MLX a 1,26 GiB en el caso medido.
- Soporte de prompts descriptivos de escena (el ejemplo de la model card es un cartel de madera en un bosque con el texto HELLO WORLD).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking; es exclusivamente generacion de imagen.

## Casos de uso

- Ilustracion de escenas en apps de lectura: el caso para el que se construyo; la app Phantasia dibuja arte de escena en el dispositivo a partir del texto de la narracion, y el modelo cabe en un Mac de 16 GB con 1,26 GiB de pico de MLX.
- Generacion de imagenes offline en portatiles Apple: al ejecutarse con MLX y no requerir GPU dedicada, permite crear ilustraciones sin conexion en un MacBook.
- Prototipado rapido de conceptos visuales: con 3 pasos y CFG 1, un render de 512 x 320 tarda unos 12 segundos en un M4, lo que facilita iterar sobre prompts.
- Creacion de assets para juegos o narrativa interactiva: escenas pequenas generadas localmente que se pueden producir en lote durante el desarrollo.
- Demostraciones y docencia sobre cuantizacion: sirve como ejemplo practico de receta GPTQ mixta y fusion de LoRA en un pipeline de difusion.
- Integracion en herramientas de escritorio para macOS: al usar el formato snapshot de mflux 0.23.0, se puede empaquetar en una app que descargue los pesos sin login.
- Evaluacion de tecnicas de compresion: comparar la fidelidad de esta receta frente al Q8 y al BF16 original en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. La model card incluye una medicion de rendimiento en un unico escenario (M4, 16 GB, imagen vertical de 512 x 320), que no constituye un benchmark de calidad:

| Metrica | Q8 + LoRA de velocidad separado | Este modelo |
|---|---:|---:|
| Asignacion pico de MLX | 2,37 GiB | 1,26 GiB |
| RSS pico del proceso | 1,70 GiB | 1,32 GiB |
| Tiempo de render | 14,0 s | 12,1 s |

El autor advierte que es una escena y una maquina, y que la cuantizacion tiene un coste de fidelidad frente al original en BF16.

## Requisitos de hardware

- VRAM/memoria: 8,41 GB de pesos en disco; en el caso medido, 1,26 GiB de asignacion pico de MLX y 1,32 GiB de RSS en un M4 de 16 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; el caso documentado es un M4 con 16 GB.
- GPU dedicadas: no aplica; el formato es MLX y la libreria es mflux, no CUDA.
- Despliegue: mflux (version que soporte el layout `lowbit`; la app Phantasia fija mflux `d39c963`), con el comando `mflux-generate-moss-image`.
- Latencia: 12,1 s por imagen de 512 x 320 en el caso medido; el throughput en lote no esta documentado.
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (mflux GPTQ4-mix baked) | no disponible | no disponible | safetensors MLX | Apache-2.0 | Hugging Face, 0 descargas |
| OpenMOSS-Team/MOSS-Image-SFT (BF16) | no disponible | no disponible | safetensors | Apache-2.0 | Hugging Face (upstream) |
| mflux-community/moss-image-sft-mflux-q8 | no disponible | no disponible | safetensors MLX | Apache-2.0 | Hugging Face (referencia de layout) |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de rendimiento ni de parametros para contrastar con otros modelos de difusion de la misma categoria.

## Limitaciones y advertencias

- No es un lanzamiento oficial ni esta respaldado por OpenMOSS-Team, lvladikov, Filip Strand ni Black Forest Labs.
- La cuantizacion introduce perdida de fidelidad frente al original en BF16; el autor lo reconoce explicitamente.
- Las mediciones de rendimiento provienen de una sola escena y una sola maquina (M4, 16 GB), por lo que no son representativas de todos los hardware.
- Requiere una version de mflux que soporte el layout `lowbit`; los nombres de los flags de pasos y guidance pueden variar entre versiones.
- No hay datos publicados de sesgos, tasas de alucinacion visual ni evaluacion multilingue de prompts.
- El uso comercial esta permitido por Apache-2.0, pero se recomienda revisar las model cards upstream por si hubiera restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, y se creo y actualizo el mismo dia; conviene fijar un commit hash al descargar y verificar el `MANIFEST.sha256`.
- Al estar pensado para Apple Silicon, no es utilizable en entornos CUDA sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GNovich/moss-image-sft-mflux-gptq4mix-baked
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de destilacion a 4 pasos: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Conversion Q8 de referencia: https://huggingface.co/mflux-community/moss-image-sft-mflux-q8
- mflux (repositorio): https://github.com/filipstrand/mflux
- Informe tecnico MOSS-Image: https://arxiv.org/abs/2610.23374
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
