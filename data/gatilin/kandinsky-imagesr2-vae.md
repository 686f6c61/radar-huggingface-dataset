# gatilin/kandinsky-imagesr2-vae

## Resumen

Kandinsky ImageSR 2.0 VAE es un repositorio que contiene exclusivamente el autoencoder variacional (VAE) extraido del modelo Kandinsky ImageSR 2.0, desarrollado por el equipo Kandinsky Lab (Sber). No se trata de un modelo nuevo ni de pesos reentrenados: es un reempaquetado del fichero VAE original, que el propio autor identifica como procedente de FLUX.1-schnell (Black Forest Labs), con licencia Apache 2.0. El SHA-256 del checkpoint coincide exactamente con el VAE original de FLUX.1-schnell, lo que confirma que no hay modificacion alguna de los pesos.

El componente cumple la funcion de codificador/decodificador latente dentro de un pipeline de difusion: transforma imagenes en representaciones latentes y viceversa. Su relevancia es practica para desarrolladores que quieran reconstruir el pipeline de superresolucion de Kandinsky ImageSR 2.0 sin descargar el modelo completo, o para reutilizar el VAE de FLUX.1-schnell de forma aislada. El repositorio incluye la configuracion original del VAE, pero no el transformer ImageSR, el condicionamiento ni el scheduler.

Con 83.819.683 parametros y un tamano de repo de 0,2 GB, es un componente ligero pensado para integrarse via `diffusers.AutoencoderKL`. No dispone de datos de descargas ni de validacion a nivel de pipeline de superresolucion, solo una comprobacion de carga e inferencia basica en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKL (VAE de difusion latente) |
| Parametros totales | 83.819.683 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite `torch_dtype` configurable al cargar) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente es un `AutoencoderKL` estandar de difusion latente, con 244 tensores que cargan estrictamente en la implementacion de `diffusers` 0.35.2. No ha sido entrenado por el autor del repositorio: los pesos son identicos al VAE de FLUX.1-schnell, verificado mediante SHA-256 (`f5b59a26851551b67ae1fe58d32e76486e1e812def4696a4bea97f16604d40a3`). La configuracion original del VAE se incluye en el repositorio y es imprescindible conservar sus convenciones de escalado y desplazamiento (scaling y shift) al integrarlo en un pipeline de difusion.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o imagenes, ni sobre tecnicas de alineacion. La validacion realizada por el autor consistio en cargar los 244 tensores en `AutoencoderKL` y codificar/decodificar dos fotografias de COCO128 redimensionadas a 128x128 en CPU con FP32, comprobando que latentes y salidas eran finitas. No se evaluo ningun pipeline de superresolucion ni benchmark de reconstruccion a nivel de dataset.

## Capacidades

- Codificacion de imagenes a espacio latente y decodificacion de vuelta a pixeles mediante `AutoencoderKL`.
- Extraccion de caracteristicas latentes (pipeline declarado: `feature-extraction`).
- Integracion como componente VAE dentro de pipelines de difusion y superresolucion.
- Compatibilidad con `diffusers.AutoencoderKL.from_pretrained`.
- No incluye capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No incluye vision de alto nivel (captioning, VQA) ni procesamiento de audio.
- No incluye el transformer ImageSR, el condicionamiento baked ni el scheduler del modelo original.

## Casos de uso

- Reconstruccion del pipeline de Kandinsky ImageSR 2.0: descargar este VAE y combinarlo con el transformer ImageSR y el scheduler por separado para reproducir el pipeline completo sin bajar el repo entero.
- Reutilizacion del VAE de FLUX.1-schnell en pipelines propios: al ser identico al original, sirve como componente latente en flujos de difusion que esperen ese VAE concreto.
- Experimentacion con superresolucion de imagenes: codificar una imagen de baja resolucion, manipular el latente y decodificar para estudiar el comportamiento del espacio latente.
- Extraccion de caracteristicas para tareas downstream: usar los latentes como representacion comprimida de imagenes en clasificacion o recuperacion.
- Prototipado en CPU o entornos sin GPU: con 0,2 GB y 83,8 M de parametros, la codificacion/decodificacion en FP32 es viable en CPU para pruebas.
- Integracion en pipelines de `diffusers` personalizados: sustituir o aislar el VAE para depurar problemas de escalado y shift en flujos de difusion latente.
- Auditoria de licencias: usar este repositorio como referencia verificable de que el VAE subyacente es Apache 2.0 y coincide con FLUX.1-schnell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa: carga estricta de 244 tensores y salidas finitas en dos imagenes de COCO128 a 128x128 en CPU FP32.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el checkpoint (83,8 M de parametros, ~0,34 GB en FP32); en FP16 aproximadamente 0,17 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `diffusers` (`AutoencoderKL.from_pretrained`), integracion en pipelines de difusion; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE).
- Latencia y throughput: no disponibles; la validacion se hizo en CPU FP32 sin medicion de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatilin/kandinsky-imagesr2-vae | 83,8 M | VAE (AutoencoderKL) | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.1-schnell (VAE) | mismos pesos (SHA-256 identico) | VAE | Apache 2.0 | Hugging Face |
| kandinskylab/Kandinsky-ImageSR-2.0 | no disponible (modelo completo) | Pipeline de superresolucion | no disponible en la informacion | Hugging Face |

La comparativa se limita al VAE de FLUX.1-schnell, del que este repositorio es una copia exacta, y al modelo completo del que se extrajo. No se dispone de datos de benchmarks para comparar rendimiento de reconstruccion frente a otros VAEs.

## Limitaciones y advertencias

- No es un modelo de superresolucion funcional por si solo: faltan el transformer ImageSR, el condicionamiento y el scheduler.
- No se ha evaluado ningun pipeline de superresolucion ni benchmark de reconstruccion a nivel de dataset; la validacion es minima (dos imagenes de COCO128).
- Es un reempaquetado de pesos existentes, no un modelo entrenado; no aporta mejoras sobre el VAE original de FLUX.1-schnell.
- Es imprescindible respetar las convenciones de escalado y shift de la configuracion incluida; ignorarlas produce salidas incorrectas.
- Sin datos de sesgos, alucinacion o limitaciones de idioma porque el componente no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la documentacion upstream del modelo completo Kandinsky ImageSR 2.0 para el uso del pipeline entero.
- Repositorio sin descargas ni likes en el momento de la consulta; sin mantenimiento comunitario conocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gatilin/kandinsky-imagesr2-vae
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- VAE original de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Revision del modelo base citada: `124c46dec91d01085e2f13cb791bb8ca04ff5722`
