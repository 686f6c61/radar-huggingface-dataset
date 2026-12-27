# AmaLS367/FLUX.2-klein-4B-AmaFloat

## Resumen

FLUX.2-klein-4B-AmaFloat es un reempaquetado del transformer BF16 del modelo de difusion text-to-image black-forest-labs/FLUX.2-klein-4B, publicado por el usuario AmaLS367 bajo el formato propio AmaFloat. No es un modelo nuevo ni un fine-tune con pesos distintos: es el mismo transformer de FLUX.2-klein-4B (aproximadamente 4.000 millones de parametros, segun la nomenclatura del modelo base) almacenado con compresion sin perdida en archivos `.amaf` en lugar de safetensors, con una reduccion declarada del 32,59 % en disco (de 7,751 GB a 5,225 GB) y 169 tensores verificados por SHA-256 contra el release original.

Su relevancia es de infraestructura, no de calidad: permite reducir el peso en disco del transformer y, con el runtime amafloat-torch, decodificar pesos en la GPU capa a capa durante la inferencia, lo que segun las mediciones del autor rebaja el pico de VRAM de 7,90 GiB a 6,00 GiB a 512x512 en una Tesla T4 (24,1 %) a cambio de un 5,6 %-16,3 % de tiempo extra por forward pass. El modelo base es un modelo de difusion para generacion de imagenes a partir de texto, con licencia Apache 2.0 y pipeline `text-to-image`.

El repo tiene 32 descargas y 1 like, con 5,2 GB de tamano total y actualizacion del 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo base: FLUX.2-klein-4B); formato de almacenamiento propietario AmaFloat (`.amaf`) con decodificacion en runtime |
| Parametros totales | Aproximadamente 4.000 millones (segun la denominacion "4B" del modelo base; no se detalla el desglose en la informacion disponible) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de difusion; el benchmark usa 512 tokens de texto de entrada) |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdida de pesos BF16; el ejemplo de inferencia usa computo FP16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (archivos de archivo AmaFloat, no cargables directamente por Diffusers ni ComfyUI); tras decompresion, safetensors BF16 |

## Arquitectura y entrenamiento

El transformer subyacente corresponde a FLUX.2-klein-4B de Black Forest Labs, un modelo de difusion text-to-image. La aportacion de este repo no es arquitectonica sobre el modelo, sino de representacion: los pesos BF16 originales se comprimen sin perdida en archivos `.amaf`, verificados tensor a tensor (169 tensores) con SHA-256 frente a los shards upstream. En inferencia, el runtime decodifica cada capa en la GPU a medida que se ejecuta, de modo que el ahorro se produce en disco y, con `amafloat-torch`, tambien en VRAM.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion de datos ni si el modelo base empleo RLHF o DPO, ya que la model card se centra exclusivamente en el formato de compresion y las mediciones de rendimiento. El scheduler empleado en los ejemplos es FlowMatchEulerDiscreteScheduler, con 4 pasos de muestreo y guidance 1.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline de Diffusers y el transformer restaurado o cargado con el runtime AmaFloat.
- Resolucion de trabajo de 1024x1024 con 4 pasos de muestreo y guidance 1 en los ejemplos publicados.
- Compresion sin perdida de pesos BF16: la restauracion reproduce bit a bit los tensores originales, y las pruebas de precision indican coincidencia bit a bit con la linea base en ambas resoluciones probadas.
- Decodificacion de pesos en GPU capa a capa mediante `amafloat-torch` para reducir el pico de VRAM.
- No se declaran capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento; es un modelo de generacion de imagenes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue de generacion de imagenes en GPU de gama media: el ahorro de VRAM con `amafloat-torch` (pico de 6,00 GiB frente a 7,90 GiB a 512x512 en T4) permite cargar el transformer en GPUs con menos memoria efectiva disponible, siempre que se asuma el sobrecoste de tiempo del 5,6 %-16,3 %.
- Distribucion de modelos con ancho de banda limitado: la reduccion de 2,526 GB en disco (32,59 %) acelera la descarga en entornos con conexiones lentas o cuotas de almacenamiento restringidas.
- Archivo y trazabilidad de checkpoints: los 169 tensores verificados con SHA-256 y el archivo `SHA256SUMS` facilitan la integridad reproducible de pesos en pipelines de MLOps.
- Prototipado en notebooks gratuitos (Kaggle con Tesla T4): los ejemplos de la model card demuestran generacion a 1024x1024 en 4 pasos sobre T4, un escenario tipico de experimentacion con presupuesto de VRAM ajustado.
- Investigacion sobre compresion sin perdida de modelos de difusion: sirve como caso reproducible para comparar formatos de almacenamiento y estrategias de decodificacion en runtime frente a cuantizacion.
- Evaluacion comparativa de precisión: al preservar BF16 exacto, es adecuado para ejecutar evaluaciones de calidad de imagen donde no se admite perdida por cuantizacion, contrastando con variantes GGUF o FP8.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre el transformer exclusivamente (batch 1, entradas sinteticas, 512 tokens de texto, sin CPU offload, Tesla T4, PyTorch 2.14.1+cu130 y Diffusers 0.43.0):

| Metrica | Dense (linea base) | AmaFloat | Diferencia |
|---|---:|---:|---:|
| Tiempo FP16, 512x512 | 585,1 ms | 680,5 ms | +16,3 % |
| Tiempo FP16, 1024x1024 | 2.360,5 ms | 2.492,2 ms | +5,6 % |
| VRAM residente BF16 antes de entradas | 7,22 GiB | 5,32 GiB | -26,4 % |
| Pico BF16, 512x512 | 7,90 GiB | 6,00 GiB | -24,1 % |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion disponible. Las pruebas de tiempo usan entradas sinteticas, no las imagenes de la galeria, y no incluyen el coste end-to-end de generacion de imagen.

## Requisitos de hardware

- VRAM estimada: el transformer BF16 ocupa 7,22 GiB residentes en linea base y 5,32 GiB con AmaFloat; el pico a 512x512 baja de 7,90 GiB a 6,00 GiB. Esto excluye VAE, text encoder y contextos adicionales de CUDA.
- GPU recomendadas: Tesla T4 (validada por el autor); cualquier GPU con al menos 8 GB para BF16 sin compresion o alrededor de 6-7 GB en modo AmaFloat.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, siempre que se sumen los requisitos de los componentes adicionales del pipeline.
- Opciones de despliegue: Diffusers (guia oficial de AmaFloat para inferencia comprimida), `amafloat-torch` para decodificacion en GPU y CLI `amafloat` (Rust, `cargo build --locked --release -p amafloat-cli`) para restaurar a safetensors. No es compatible directamente con ComfyUI ni con carga directa en Diffusers sin restaurar.
- Latencia y throughput: por forward pass del transformer, 585-2.360 ms en FP16 denso y 680-2.492 ms con AmaFloat en T4, segun resolucion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato de pesos | Compresion | Licencia | VRAM transformer (BF16) |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-AmaFloat | ~4B | `.amaf` (restaurable a safetensors) | 32,59 % en disco, 24,1 % pico VRAM | Apache 2.0 | 5,32 GiB residente / 6,00 GiB pico a 512x512 |
| black-forest-labs/FLUX.2-klein-4B | ~4B | safetensors BF16 | Ninguna | Apache 2.0 | 7,22 GiB residente / 7,90 GiB pico a 512x512 |
| Variantes GGUF/FP8 de FLUX.2-klein-4B | ~4B | GGUF / FP8 | Cuantizacion con perdida | Apache 2.0 (heredada) | Menor, pero con perdida de precision |

La comparativa se limita al propio modelo base y a formatos de cuantizacion alternativos; no hay datos de otros modelos de difusion de 4B en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.amaf` no es cargable directamente por Diffusers ni ComfyUI; requiere la CLI `amafloat` o `amafloat-torch`. Los archivos `.amaf` no son checkpoints `.amaf.safetensors`.
- La restauracion a safetensors no reduce la VRAM: el ahorro en memoria solo se obtiene con inferencia comprimida mediante `amafloat-torch`.
- El modelo no incluye VAE, text encoder, tokenizers ni configuracion del pipeline; deben obtenerse del release upstream.
- El autor advierte que los tiempos publicados son solo del transformer, con entradas sinteticas, y no representan tiempos end-to-end de generacion ni calidad de imagen.
- Se desconoce el impacto en calidad de imagen frente al modelo base en entrenamiento adicional o fine-tunes, ya que no se publican metricas de calidad.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; aplican los del modelo base FLUX.2-klein-4B, no documentados aqui.
- Licencia Apache 2.0 declarada, pero el uso comercial deberia verificarse contra la licencia del modelo base upstream.
- Proyecto con muy baja adopcion (32 descargas, 1 like); el runtime y la CLI se distribuyen desde un repositorio de GitHub personal y revisiones de commit concretas, lo que implica riesgo de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Release upstream de referencia: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/e7b7dc27f91deacad38e78976d1f2b499d76a294
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- CLI AmaFloat (revision fijada): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Guia de inferencia con Diffusers: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md
- Crate amafloat-torch: https://github.com/AmaLS367/AmaFloat/tree/de3ff7e2ba8fb3ee31f016352aaff637d1fc44cf/crates/amafloat-torch
- Manifest: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat/blob/main/manifest.json
- Directorio del transformer: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat/tree/main/transformer
