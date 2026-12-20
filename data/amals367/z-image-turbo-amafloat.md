# AmaLS367/Z-Image-Turbo-AmaFloat

## Resumen

Z-Image-Turbo-AmaFloat es un repack sin perdidas (lossless) del transformer de difusion del modelo Tongyi-MAI/Z-Image-Turbo, publicado por el usuario AmaLS367 bajo licencia Apache-2.0. No es un modelo nuevo ni un fine-tune: es el mismo conjunto de pesos FP32 del transformer original, almacenado en un formato propietario llamado AmaFloat (extensión `.amaf`) que elimina los bits redundantes de los valores BF16 empaquetados en FP32. El resultado pasa de 24,620 GB a 8,303 GB en disco, una reducción del 66,28 %, con 521 tensores verificados bit a bit frente al original.

El modelo subyacente es un diffusion transformer para generación de imágenes a partir de texto (pipeline `text-to-image`). La relevancia de este repositorio es logística más que algorítmica: reduce el coste de descarga y almacenamiento del transformer en 16,317 GB, a cambio de requerir un paso explícito de descompresión con la CLI de AmaFloat antes de poder usar los pesos en Diffusers o ComfyUI.

Hay que tener en cuenta que el repositorio solo contiene el transformer. El scheduler, el VAE, el codificador de texto, los tokenizadores y la configuración del pipeline deben obtenerse de la release upstream de Tongyi-MAI/Z-Image-Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (componente transformer del pipeline Z-Image-Turbo) |
| Parametros totales | No disponible (el repo pesa 8,3 GB en formato comprimido; el original FP32 ocupa 24,620 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No es cuantizacion: compresion sin perdidas de FP32/BF16 en formato `.amaf`; pesos restaurados en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (archivos CLI de AmaFloat) que se descomprimen a `.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: redistribuye los pesos del transformer de Tongyi-MAI/Z-Image-Turbo en un formato de almacenamiento propio. Según la model card, AmaFloat puede almacenar valores BF16 rellenados a FP32 sin conservar los bits de cero redundantes, lo que explica la reducción del 66,28 % frente a la release FP32 original (no frente a una conversión BF16). La verificación se realizó decodificando cada tensor y comparando sus bits con el shard de origen; los SHA-256 de cada shard coinciden con los upstream y el manifiesto (`manifest.json`) recoge revisiones, tamaños y hashes.

No se dispone de información sobre la arquitectura interna del transformer (número de capas, dimensión, mecanismo de atención), los datos de entrenamiento, el número de tokens, ni si hubo RLHF/DPO o técnicas de destilación. Tampoco se ejecutó ningún benchmark de velocidad de inferencia, calidad de imagen o VRAM para este repack, tal como indica explícitamente la model card.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`) una vez restaurado el transformer y combinado con el resto de componentes del pipeline upstream.
- Almacenamiento comprimido sin pérdidas: los pesos restaurados son bit a bit idénticos a los del transformer original en FP32.
- Verificación de integridad mediante `sha256sum -c SHA256SUMS` y el comando `amafloat verify`.
- No incluye VAE, text encoder, tokenizadores, scheduler ni configuración de pipeline: hay que tomarlos de la release upstream.
- No soporta carga directa en Diffusers ni en ComfyUI: los `.amaf` son archivos de la CLI, no checkpoints `.amaf.safetensors`.
- No hay información sobre soporte de tool calling, agentes, multilingüismo ni modos especiales, al tratarse de un modelo de difusión de imágenes.

## Casos de uso

- Distribución de pesos en entornos con ancho de banda limitado: al reducir el transformer de 24,620 GB a 8,303 GB, se ahorran 16,317 GB de descarga; útil para réplicas internas de modelos o entornos con cuotas de transferencia.
- Almacenamiento en clústeres de investigación: mantener el transformer comprimido y descomprimir solo los nodos que vayan a ejecutar inferencia, reduciendo el espacio en disco del repositorio de modelos.
- Archivado a largo plazo de la release FP32: al ser una compresión sin pérdidas verificada bit a bit, sirve como copia de bajo coste del transformer original.
- Integración en pipelines de CI/CD de modelos: el paso de verificación (`sha256sum -c SHA256SUMS` y `amafloat verify`) permite comprobar la integridad de los pesos antes de desplegarlos.
- Reproducibilidad de experimentos: al restaurar exactamente los bits del FP32 upstream, cualquier resultado obtenido con el transformer restaurado es equivalente al de la release original.
- Base para herramientas de conversión: el formato `.amaf` y su CLI pueden servir de referencia para construir utilidades de empaquetado de otros transformers de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutó ningún benchmark de velocidad de inferencia, calidad de imagen ni VRAM para este repack. Los únicos datos cuantitativos publicados son de compresión y verificación: 24,620 GB a 8,303 GB (66,28 % de reducción, 16,317 GB ahorrados) y 521 tensores verificados bit a bit.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al restaurarse en FP32, el transformer ocupará en memoria del orden de los 24,6 GB de pesos, más las activaciones y el resto de componentes del pipeline (VAE, text encoder), pero no hay mediciones publicadas.
- GPU recomendadas: no disponible; no se han publicado requisitos ni pruebas en A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumo: no disponible; con pesos FP32 de ~24,6 GB no cabría en GPUs de 24 GB sin cuantización adicional, pero no hay datos confirmados.
- Opciones de despliegue: la CLI de AmaFloat (`cargo build --locked --release -p amafloat-cli`) para descomprimir; después, el directorio `restored/transformer` se usa en lugar del transformer original dentro del pipeline de Diffusers o ComfyUI con los componentes upstream.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|
| Z-Image-Turbo-AmaFloat | `.amaf` (CLI AmaFloat) | 8,303 GB (transformer) | Apache-2.0 | Requiere descompresión previa; verificado bit a bit |
| Tongyi-MAI/Z-Image-Turbo (transformer FP32) | `.safetensors` | 24,620 GB (transformer) | Apache-2.0 | Release original; carga directa en Diffusers/ComfyUI |
| Tongyi-MAI/Z-Image-Turbo (pipeline completo) | `.safetensors` | No disponible | Apache-2.0 | Incluye VAE, text encoder, scheduler y tokenizadores |

La comparativa se limita al propio modelo base y a su release original, ya que no se dispone de datos de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo contiene el transformer; sin el VAE, el text encoder, los tokenizadores y el scheduler del upstream no se puede generar ninguna imagen.
- Los archivos `.amaf` no son checkpoints de ComfyUI (`.amaf.safetensors`) ni pesos cargables directamente por Diffusers; requieren el paso de descompresión con la CLI.
- La CLI debe compilarse desde una revisión concreta del repositorio de AmaFloat (`cargo build --locked --release -p amafloat-cli`); no se documenta compatibilidad con versiones posteriores.
- El formato es propietario y poco extendido (0 descargas y 0 likes en el momento de la consulta), lo que implica riesgo de mantenimiento y de soporte a largo plazo.
- Al restaurarse en FP32, el ahorro es solo en disco y descarga, no en VRAM durante la inferencia.
- No hay benchmarks de calidad de imagen ni de rendimiento para este repack; la equivalencia se garantiza a nivel de bits, no mediante evaluación empírica.
- La model card remite a la del upstream para usos previstos y limitaciones del modelo base; no se detallan sesgos ni riesgos de alucinación específicos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia y condiciones del modelo upstream y de los componentes adicionales del pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Transformer upstream (revisión f332072aa78be7aecdf3ee76d5c247082da564a6): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6/transformer
- Release upstream completa: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6
- CLI de AmaFloat (revisión f047fce191ed0249bb2e16947fcce000d09f635f): https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Manifiesto de verificación: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat/blob/main/manifest.json
