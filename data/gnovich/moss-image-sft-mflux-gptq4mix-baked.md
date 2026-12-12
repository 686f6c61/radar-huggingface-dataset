# GNovich/moss-image-sft-mflux-gptq4mix-baked

## Resumen

MOSS-Image-SFT mflux GPTQ4mix baked es una redistribucion cuantizada del modelo de generacion de imagenes MOSS-Image-SFT, desarrollado originalmente por OpenMOSS-Team / MOSI.AI bajo licencia Apache-2.0. Esta version concreta la publica el usuario GNovich y esta pensada especificamente para Apple Silicon, empaquetada en formato mflux (MLX safetensors) y con cuantizacion mixta GPTQ de 4 bits en el transformer y el codificador de texto. El objetivo es reducir el peso y el consumo de memoria del modelo original (27,23 GB en BF16) hasta 8,41 GB, manteniendo una fidelidad razonable.

El modelo base es un text-to-image de la familia MOSS-Image, que combina un transformer de difusion con un codificador de texto Qwen y un VAE decodificador FLUX.2 small de Black Forest Labs. Sobre esa base se ha integrado (baked in) el LoRA de destilacion de 4 pasos de lvladikov (rank 64, checkpoint chk00015000), de modo que no es necesario aplicar un LoRA de velocidad separado: el modelo renderiza con 3 pasos y CFG 1.

La relevancia de esta ficha radica en que demuestra un flujo de cuantizacion mixta (GPTQ-4 con capas sensibles a 8 bits, bloques 24-41 en 6 bits round-to-nearest) aplicado a un modelo de difusion para consumo en hardware de consumo Apple. No es un lanzamiento oficial ni esta respaldado por OpenMOSS-Team, lvladikov ni Filip Strand.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image) con codificador de texto Qwen y VAE FLUX.2 small-decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ-4 mixta: codificador de texto 168 capas GPTQ-4, 80 GPTQ-8, 1 RTN-4; transformer 144 GPTQ-4, 17 template-8, 108 RTN-6; bloques 24-41 en 6 bits round-to-nearest |
| Idiomas soportados | no disponible (el codificador de texto Qwen sugiere soporte multilingue, pero no se documenta) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (snapshot mflux 0.23.0, `mflux_model.json`) |

## Arquitectura y entrenamiento

El modelo es una adaptacion del MOSS-Image-SFT original, que a su vez deriva de MOSS-Image-Base. La arquitectura combina un transformer de difusion para la generacion de imagenes con un codificador de texto basado en Qwen y un VAE decodificador FLUX.2 small. Esta version concreta no entrena el modelo desde cero: parte del checkpoint `f972bd4b4b9e3852133cc5da954d87bc32cd8fb9` de OpenMOSS-Team y aplica una receta de cuantizacion mixta denominada `cand_mix_baked`.

La innovacion tecnica principal es la cuantizacion GPTQ mixta por capas, con capas sensibles preservadas a 8 bits y bloques 24-41 del transformer en 6 bits, combinada con la integracion del LoRA de destilacion de 4 pasos de lvladikov (rank 64). El resultado es un modelo que renderiza en 3 pasos con CFG 1, reduciendo el coste computacional frente al modelo BF16 original. No se documentan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Renderizado rapido en 3 pasos con CFG 1 gracias al LoRA de destilacion integrado.
- Ejecucion en Apple Silicon mediante MLX y la libreria mflux.
- Cuantizacion mixta que reduce el peso a 8,41 GB y el pico de memoria MLX a 1,26 GiB en una prueba con M4 de 16 GB.
- Soporte de prompts en lenguaje natural para escenas, objetos y texto dentro de la imagen (el ejemplo de la model card genera un cartel de madera con el texto "HELLO WORLD").
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes en local en Mac con Apple Silicon: el modelo cabe en un M4 de 16 GB con un pico de memoria MLX de 1,26 GiB, lo que permite generar imagenes sin GPU dedicada ni servicios en la nube.
- Prototipado rapido de conceptos visuales: con 3 pasos y CFG 1, el tiempo de render medido es de 12,1 s para una imagen de 512 x 320, adecuado para iterar sobre prompts en sesiones de diseno.
- Creacion de carteles y rotulos con texto integrado: el ejemplo de la model card demuestra la generacion de texto legible dentro de la imagen, util para mockups de senaletica o carteleria.
- Generacion de assets para videojuegos o aplicaciones: la reduccion de peso a 8,41 GB facilita el despliegue en estaciones de trabajo con memoria unificada limitada.
- Educacion e investigacion en cuantizacion de modelos de difusion: el repositorio documenta la receta exacta de capas GPTQ-4, GPTQ-8 y RTN-6, lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion mixta en la fidelidad de imagen.
- Automatizacion de pipelines de imagen en macOS: al integrarse con mflux mediante CLI (`mflux-generate-moss-image`), puede encadenarse en scripts de generacion por lotes en entornos Apple.
- Pruebas de fidelidad frente al BF16 original: util para comparar la perdida de calidad introducida por la cuantizacion en un caso real documentado.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento en un Apple M4 con 16 GB para una imagen de 512 x 320 en orientacion retrato. No son benchmarks de calidad, sino de memoria y tiempo.

| Metrica | Q8 + LoRA de velocidad separado | Este modelo |
|---|---:|---:|
| Pico de asignacion MLX | 2,37 GiB | 1,26 GiB |
| Pico de RSS del proceso | 1,70 GiB | 1,32 GiB |
| Tiempo de render | 14,0 s | 12,1 s |

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo pesa 8,41 GB en disco; el pico de memoria MLX medido es de 1,26 GiB en una generacion de 512 x 320, lo que sugiere que cabe en equipos con 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte para GPU NVIDIA o AMD en esta version.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 16 GB o superior; el ejemplo medido usa un M4 de 16 GB.
- Opciones de despliegue: mflux 0.23.0 o superior (verificar que la version soporte el layout de snapshot `lowbit`); instalacion via `uv tool install --upgrade mflux` y descarga con `hf download`.
- Latencia y throughput estimados: 12,1 s por imagen de 512 x 320 en un M4 de 16 GB con 3 pasos y CFG 1. No se dispone de datos de throughput para otras resoluciones o hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GNovich/moss-image-sft-mflux-gptq4mix-baked | no disponible | no disponible | MLX safetensors (mflux) | Apache-2.0 | Hugging Face, 233 descargas |
| OpenMOSS-Team/MOSS-Image-SFT (BF16) | no disponible | no disponible | safetensors (27,23 GB) | Apache-2.0 | Hugging Face, oficial |
| mflux-community/moss-image-sft-mflux-q8 | no disponible | no disponible | MLX safetensors (13,98 GB) | Apache-2.0 | Hugging Face, comunidad |
| lvladikov/MOSS-SFT-Distill-4step-LoRA | no disponible (LoRA rank 64) | no aplica | safetensors | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad frente al modelo BF16 original; la propia model card lo advierte.
- Las mediciones de rendimiento corresponden a una sola escena y una sola maquina (M4, 16 GB), por lo que no deben generalizarse.
- No es un lanzamiento oficial y no esta respaldado por OpenMOSS-Team, lvladikov, Filip Strand ni Black Forest Labs.
- Requiere una version de mflux que soporte el layout de snapshot `lowbit`; los nombres de flags de pasos y guidance pueden variar entre versiones.
- El modelo esta pensado para Apple Silicon y MLX; no se documenta compatibilidad con CUDA, ROCm ni otros backends.
- No se documentan los idiomas soportados por el codificador de texto, aunque al basarse en Qwen es probable un soporte multilingue que no esta verificado.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusion; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las tarjetas de los modelos upstream por si existieran restricciones adicionales.
- Se recomienda fijar un commit hash al descargar y verificar la integridad con `MANIFEST.sha256`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GNovich/moss-image-sft-mflux-gptq4mix-baked
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- LoRA de destilacion de 4 pasos: https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA
- Conversion Q8 de referencia: https://huggingface.co/mflux-community/moss-image-sft-mflux-q8
- Repositorio mflux: https://github.com/filipstrand/mflux
- Informe tecnico MOSS-Image: https://arxiv.org/abs/2610.23374
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
