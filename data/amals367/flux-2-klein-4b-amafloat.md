# AmaLS367/FLUX.2-klein-4B-AmaFloat

## Resumen

FLUX.2-klein-4B-AmaFloat es un repack sin pérdida del transformer de difusión del modelo FLUX.2-klein-4B de Black Forest Labs, publicado por el usuario AmaLS367 bajo el formato propietario AmaFloat. No es un modelo nuevo ni un fine-tuning: los pesos son bit a bit idénticos a los del release original en BF16 y solo cambia el formato de almacenamiento, que reduce el tamaño del archivo de pesos de 7,751 GB a 5,225 GB (un 32,59 % menos, 2,526 GB ahorrados).

El interés práctico es logístico: permite descargar y almacenar el transformer con menos ancho de banda y espacio en disco, a cambio de un paso de descompresión previo con la CLI de AmaFloat antes de poder usarlo. El modelo base es un modelo texto-a-imagen de la familia FLUX.2 en su variante klein de 4B, con arquitectura de diffusion transformer.

La relevancia es limitada y acotada al nicho de gestión de artefactos: el repo tiene 0 descargas y 0 likes en el momento de la consulta, la librería declarada es `amafloat` (no `diffusers`) y el autor no ha publicado benchmarks de velocidad, calidad de imagen ni VRAM. Para inferencia real hay que reconstruir los safetensors y combinar el transformer con el resto del pipeline (VAE, text encoder, scheduler y tokenizers) descargados del repo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (FLUX.2-klein-4B); el repack solo incluye el transformer |
| Parametros totales | No disponible de forma explicita en la informacion proporcionada; el nombre del modelo base indica 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | BF16 (sin conversion a menor precision); el empaquetado AmaFloat es compresion sin perdida |
| Idiomas soportados | No disponible (los prompts de texto dependen del text encoder del pipeline upstream) |
| Licencia | Apache-2.0 |
| Formato de pesos | Archivos `.amaf` (archivo CLI de AmaFloat) que se descomprimen a `.safetensors`; no son checkpoints `.amaf.safetensors` de ComfyUI ni pesos Diffusers cargables directamente |

Datos adicionales del repo: 1 archivo de pesos, 169 tensores verificados, tamaño total del repo 5,2 GB, SHA-256 de cada shard original verificado contra el upstream.

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2-klein-4B, un modelo de generacion de imagen texto-a-imagen basado en diffusion transformer. Este repositorio no aporta entrenamiento propio: es un repack del transformer de difusion del release BF16 de Black Forest Labs (revision `e7b7dc27f91deacad38e78976d1f2b499d76a294` del directorio `transformer`). El autor indica explicitamente que no se aplico ninguna conversion a menor precision y que solo cambio el formato de almacenamiento.

La innovacion tecnica del repo es el formato AmaFloat, una compresion sin perdida orientada a pesos de modelos. La verificacion se realizo con `amafloat verify`, que decodifica cada tensor y compara sus bits con el original; los SHA-256 de los shards fuente coinciden con los del upstream. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline `text-to-image`), heredada del modelo base FLUX.2-klein-4B.
- Compresion sin perdida de pesos BF16: los tensores reconstruidos son identicos a los originales, por lo que la calidad de salida deberia ser equivalente a la del release upstream.
- Verificacion de integridad mediante `sha256sum -c SHA256SUMS` y `amafloat verify`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.
- Capacidades multilingues: no disponibles; dependen del text encoder del pipeline upstream.
- No incluye VAE, text encoder, tokenizers, scheduler ni configuracion de pipeline; hay que obtenerlos del repositorio de Black Forest Labs.
- No es directamente cargable en Diffusers ni en ComfyUI sin descompresion previa.

## Casos de uso

- Almacenamiento y distribucion de pesos en entornos con ancho de banda limitado: el repack reduce la descarga del transformer en 2,526 GB (de 7,751 GB a 5,225 GB), util en granjas de inferencia que replican el modelo en muchos nodos.
- Archivado a largo plazo de checkpoints BF16: al ser compresion sin perdida y con hashes verificables, sirve como copia de respaldo reducida del transformer original sin riesgo de degradacion.
- Pipelines de CI/CD de modelos: el paso de verificacion (`sha256sum -c` y `amafloat verify`) permite validar la integridad de los pesos antes de desplegarlos en produccion.
- Investigacion sobre compresion de modelos: el repo y la CLI de AmaFloat son un caso de estudio reproducible de compresion sin perdida aplicada a un diffusion transformer de 4B.
- Generacion de imagenes en local tras restaurar el transformer: una vez descomprimido a `restored/transformer`, se puede sustituir el directorio del transformer original en el pipeline de FLUX.2-klein-4B para tareas de texto-a-imagen.
- Gestion de cuotas de disco en servidores de inferencia: el ahorro del 32,59 % en el transformer libera espacio en volumenes donde se almacenan varias versiones del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ningun benchmark de velocidad de inferencia, calidad de imagen ni VRAM para este repack.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el transformer pesa 7,751 GB en BF16 antes de comprimir y 5,225 GB en formato `.amaf`; la VRAM real depende del pipeline completo (VAE, text encoder y activaciones), cuyos requisitos no se detallan.
- GPU recomendadas: no disponible. No se han publicado pruebas en A100, H100, RTX 4090 ni otras GPU.
- Compatibilidad con GPU de consumo: no disponible; no hay datos de VRAM pico ni de cuantizaciones alternativas (el repo solo ofrece BF16 sin perdida).
- Opciones de despliegue: requiere la CLI de AmaFloat (`cargo build --locked --release -p amafloat-cli`) para descomprimir los `.amaf` a `.safetensors`; despues, el transformer restaurado se usa con el pipeline de FLUX.2-klein-4B del upstream. No es compatible directamente con vLLM, llama.cpp, Ollama, TGI, Diffusers ni ComfyUI sin ese paso previo.
- Latencia y throughput: no disponibles; no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| FLUX.2-klein-4B (upstream) | 4B (segun nombre) | Safetensors BF16 | Apache-2.0 | Release original de Black Forest Labs; carga directa en Diffusers/ComfyUI |
| FLUX.2-klein-4B-AmaFloat (este) | 4B (segun nombre) | `.amaf` (descomprime a safetensors) | Apache-2.0 | Repack sin perdida del transformer; requiere CLI AmaFloat; 32,59 % menos de tamano |
| Otras variantes de la familia FLUX.2 | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada |

Comparativa de rendimiento: no disponible; no se han publicado benchmarks para este repack.

## Limitaciones y advertencias

- No es un modelo autonomo: solo contiene el transformer. Sin VAE, text encoder, tokenizers, scheduler y configuracion del pipeline upstream no puede generar imagenes.
- Los archivos `.amaf` no son cargables directamente por Diffusers ni por ComfyUI; confundirlos con checkpoints `.amaf.safetensors` es un error documentado por el autor.
- Dependencia de una herramienta externa (CLI AmaFloat) compilada desde un repositorio de GitHub en una revision concreta; hay que fijar esa revision y disponer de Rust/Cargo para compilarla.
- No se han medido velocidad de inferencia, calidad de imagen ni VRAM: cualquier afirmacion de equivalencia de rendimiento con el original se basa unicamente en la verificacion bit a bit de los pesos, no en pruebas de ejecucion.
- Sesgos conocidos y riesgo de alucinacion visual: no disponibles en la informacion proporcionada; dependen del modelo base y de su model card upstream.
- Idiomas soportados no declarados: el comportamiento multilingue de los prompts depende del text encoder del pipeline upstream.
- Licencia Apache-2.0: permite uso comercial, pero el autor remite a la model card upstream para los usos previstos y las limitaciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de soporte de la comunidad.
- El tamaño de 5,2 GB corresponde al repo empaquetado; tras descomprimir se recuperan los 7,751 GB del transformer original, por lo que el ahorro es de almacenamiento en reposo, no durante la inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat
- Modelo base (FLUX.2-klein-4B): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Directorio transformer del upstream (revision citada): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B/tree/e7b7dc27f91deacad38e78976d1f2b499d76a294/transformer
- Repositorio de la CLI AmaFloat: https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
