# AmaLS367/Z-Image-Turbo-AmaFloat

## Resumen

Z-Image-Turbo-AmaFloat es un repositorio de pesos del transformer FP32 del modelo de difusion text-to-image Tongyi-MAI/Z-Image-Turbo, redistribuido en el formato de compresion sin perdida AmaFloat (archivos `.amaf`). Lo publica AmaLS367, autor de la herramienta AmaFloat, y no introduce ningun cambio en el modelo: unicamente modifica el formato de almacenamiento de los 521 tensores del transformer, que pasan de 16,317 GB a 8,303 GB en disco (reduccion del 66,28 %) sin cuantizacion ni perdida de bits.

El modelo subyacente es un generador de imagenes a partir de texto de Tongyi-MAI, servido mediante la libreria `diffusers` y con pipeline `text-to-image`. La relevancia practica del repositorio es de infraestructura mas que de modelado: demuestra una via para almacenar y distribuir pesos FP32 exactos con menos de la mitad de espacio, decodificandolos por capas en la GPU durante la inferencia.

Para usar los pesos hay que descomprimirlos con el CLI de AmaFloat (`amafloat decompress`), que produce ficheros `.safetensors` equivalentes bit a bit a los originales; los `.amaf` no son cargables directamente por Diffusers ni por ComfyUI. Los componentes restantes del pipeline (scheduler, VAE, text encoder, tokenizers y configuracion) deben descargarse de la release upstream de Tongyi-MAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (pipeline text-to-image con FlowMatchEulerDiscreteScheduler); detalles de arquitectura del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ninguna: almacenamiento FP32 sin perdida (formato propietario `.amaf`); no se aplica cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.amaf` (archivo AmaFloat, requiere descompresion a `.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: empaqueta el transformer FP32 de Tongyi-MAI/Z-Image-Turbo en el formato AmaFloat, una compresion sin perdida que conserva los valores FP32 originales, incluidos los bits redundantes a cero. La model card no detalla la arquitectura interna del transformer (numero de capas, dimensiones, mecanismo de atencion) ni los datos de entrenamiento del modelo base; esa informacion corresponde a la model card de Tongyi-MAI/Z-Image-Turbo.

La innovacion tecnica reside en el runtime: el paquete `amafloat-torch` decodifica los pesos en la GPU a medida que se ejecuta cada capa (`amafloat.compress(transformer)` antes de mover los parametros restantes a CUDA), de modo que el ahorro de memoria en VRAM se obtiene sin modificar el calculo. La integridad se valida con `amafloat verify`, que decodifica cada tensor y compara sus bits con la fuente, y con `SHA256SUMS` sobre los ficheros descargados. El manifiesto (`manifest.json`) registra revisiones, tamanos en bytes y hashes de los 521 tensores.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), con resolucion de 1024 x 1024 en los ejemplos publicados.
- Inferencia con 9 pasos de muestreo y guidance igual a 0 (classifier-free guidance desactivado), usando FlowMatchEulerDiscreteScheduler.
- Computo en FLOAT32 con los pesos comprimidos decodificados en demanda.
- Compatibilidad con la API de `diffusers` una vez restaurados los pesos.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni multilingueismo; no disponibles.

## Casos de uso

- Generacion de imagenes en entornos con VRAM limitada: en una NVIDIA L40S de 48 GB, el incremento de VRAM del transformer baja de 23,19 GiB a 8,38 GiB, lo que permite ejecutar el modelo en tarjetas donde el FP32 completo no cabe.
- Prototipado en GPU de gama baja o en cuadernos gratuitos: la model card demuestra generacion a 1024 x 1024 en una Tesla T4 de Kaggle con los pesos comprimidos.
- Distribucion de pesos sin perdida: el archivo reduce 16,317 GB a 8,303 GB en disco, util para espejos, descargas reproducibles y entornos con cuota de almacenamiento.
- Reproduccion exacta de resultados: los tensores de salida coinciden bit a bit con la linea base FP32 para las dos semillas probadas (42 y 43), lo que sirve para auditorias y validacion de pipelines.
- Investigacion sobre compresion de pesos de difusion: permite comparar calidad de imagen, memoria y latencia frente al FP32 original con un unico cambio de runtime.
- Generacion de ilustracion y fotografia sintetica: los ejemplos publicados cubren fotografia de fauna con iluminacion natural y estilos pictoricos como la gouache, adecuados para prototipos de contenido visual.
- Base para integrar Z-Image-Turbo en codigo Python: al restaurar a `.safetensors` se obtiene un directorio `transformer` directamente usable en `diffusers` junto con los componentes de la release upstream.

## Benchmarks y rendimiento

Metricas medidas en una NVIDIA L40S de 48 GB, 1024 x 1024, batch 1, 9 pasos, sin classifier-free guidance, dos ejecuciones por configuracion (semillas 42 y 43) tras tres pasos de calentamiento, prompt "A red fox on a snowy mountain, soft morning light, photograph". Los tiempos incluyen la decodificacion del VAE y excluyen carga, compresion y codificacion del prompt; el text encoder se descargo antes de medir.

| Metrica | FP32 original | AmaFloat |
|---|---:|---:|
| VRAM del transformer (incremento al cargar) | 23,19 GiB | 8,38 GiB |
| Forward medio del transformer | 1914,6 ms | 1978,1 ms |
| Tiempo medio por imagen | 17,46 s | 17,99 s |

Entorno: PyTorch 2.8.0+cu128, Diffusers 0.37.0, `amafloat-torch` en el commit f047fce. La sobrecarga temporal es del 3,1 % y la salida es identica bit a bit al baseline FP32. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo text-to-image.

## Requisitos de hardware

- VRAM del transformer: 8,38 GiB con inferencia comprimida en FP32 (L40S) frente a 23,19 GiB para el FP32 sin comprimir; el pico incluye VAE, contexto CUDA y cache del allocator.
- Los `.amaf` se decodifican por capas durante la ejecucion; no se cargan completos en VRAM.
- GPU validadas en la model card: Tesla T4 (generacion a 1024 x 1024 en Kaggle) y NVIDIA L40S de 48 GB (mediciones de memoria y tiempo).
- GPU recomendadas: no hay mas datos disponibles; con 8,38 GiB de incremento de VRAM, una consumer GPU de 16 GB es el minimo teorico a considerar, pero no se ha validado en la informacion disponible.
- Restaurar los ficheros a `.safetensors` no reduce la memoria en tiempo de ejecucion: para inferencia comprimida hay que usar el runtime AmaFloat con Diffusers segun la guia del repositorio.
- Opciones de despliegue: `diffusers` con `amafloat-torch` (via de soporte oficial); no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni carga directa en ComfyUI.
- Latencia: 17,99 s por imagen a 1024 x 1024 y 9 pasos en L40S; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-AmaFloat (este) | no disponible | no disponible | 17,99 s/imagen y 8,38 GiB de VRAM en L40S | Apache-2.0 | Hugging Face, 27 descargas, 0 likes |
| Tongyi-MAI/Z-Image-Turbo (FP32 original) | no disponible | no disponible | 17,46 s/imagen y 23,19 GiB de VRAM en L40S | Apache-2.0 | Hugging Face, upstream del pipeline |
| FLUX.2-klein-4B-AmaFloat | 4.000 millones (segun nombre) | no disponible | no disponible | no disponible | Hugging Face, mismo autor |
| SANA 600M AmaFloat | 600 millones (segun nombre) | no disponible | no disponible | no disponible | Hugging Face, mismo autor |

La unica comparacion con datos duros es contra el FP32 upstream, que es el mismo modelo: la diferencia se limita a almacenamiento (8,303 GB frente a 16,317 GB), VRAM (8,38 GiB frente a 23,19 GiB) y un 3,1 % de latencia adicional. No hay datos de calidad de imagen frente a terceros.

## Limitaciones y advertencias

- Los archivos `.amaf` son archivos del CLI de AmaFloat: no son checkpoints `.amaf.safetensors` de ComfyUI ni pesos directamente cargables en Diffusers; hay que descomprimirlos antes de usar.
- Restaurar a `.safetensors` no reduce la memoria en ejecucion; sin el runtime `amafloat-torch` se pierde la ventaja de VRAM.
- Repositorio con muy baja adopcion (27 descargas, 0 likes) y fecha de creacion reciente (2026-12-20): no es una distribucion de referencia ni hay evidencia de uso en produccion.
- La model card no documenta sesgos, tasas de alucinacion visual, idiomas soportados ni limitaciones del modelo base; remite a la card de Tongyi-MAI/Z-Image-Turbo, que no se incluye en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo original: para uso comercial y limitaciones de uso hay que revisar la card upstream; el autor solo cambio el formato de almacenamiento.
- El modelo genera imagenes a partir de texto y no admite entradas de imagen ni tareas de NLP; no debe evaluarse con benchmarks de lenguaje.
- Uso de una revision concreta del CLI (`f047fce`) recomendado por la card; otras versiones pueden no coincidir con los archivos comprimidos.
- La generacion con 9 pasos y guidance 0 prioriza velocidad; no hay datos publicados sobre calidad comparada en configuraciones de mayor coste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat
- Modelo base (upstream): https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Revision de la release upstream citada en la card: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo/tree/f332072aa78be7aecdf3ee76d5c247082da564a6
- Directoria del transformer: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat/tree/main/transformer
- Manifiesto: https://huggingface.co/AmaLS367/Z-Image-Turbo-AmaFloat/blob/main/manifest.json
- Proyecto AmaFloat: https://github.com/AmaLS367/AmaFloat
- Revision del CLI citada: https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f
- Crate `amafloat-torch`: https://github.com/AmaLS367/AmaFloat/tree/f047fce191ed0249bb2e16947fcce000d09f635f/crates/amafloat-torch
- Guia de inferencia comprimida con Diffusers: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md
- Modelo relacionado del mismo autor: https://huggingface.co/AmaLS367/FLUX.2-klein-4B-AmaFloat
- Modelo relacionado del mismo autor: https://huggingface.co/AmaLS367/Sana
