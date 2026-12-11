# Langzaigg/moss_anime_turbo_aio

## Resumen

MOSS Anime Turbo AIO v1.3 es un derivado no oficial del modelo de difusion MOSS-Image, orientado a la generacion de imagenes de estilo anime. Lo publica el usuario Langzaigg en Hugging Face y se construye a partir del checkpoint comunitario MossYume_v02 en BF16, que a su vez parte de OpenMOSS-Team/MOSS-Image-SFT. El repositorio distribuye unicamente el transformador de difusion (DiT) fusionado, en formatos BF16 e INT8 ConvRot, no el pipeline completo.

La receta "AIO" (all-in-one) hace referencia al conjunto de adaptadores ya integrados en los pesos: un LoRA turbo DMD2 de 8 pasos a fuerza 1.0, un LoRA de estilo a 0.3 y un DoRA de anime cute a 0.2. Al estar fusionados, no se necesita cargar LoRA ni parches de remapeo QKV en tiempo de ejecucion, lo que simplifica el despliegue en ComfyUI. El modelo esta pensado para generar imagenes en 4 pasos con CFG 1.0, lo que reduce drasticamente el coste de inferencia frente a un modelo de difusion convencional.

Es relevante ahora porque demuestra un flujo de trabajo de fusion de adaptadores heterogeneos (LoRA y DoRA) sobre un DiT de nueva generacion, con cuantizacion INT8 selectiva y validacion tensorial completa. Aun asi, se trata de un merge comunitario con evaluacion puramente cualitativa y sin benchmarks objetivos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para text-to-image, layout fused-QKV |
| Parametros totales | no disponible (el fichero BF16 del DiT pesa 9,47 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | BF16 e INT8 ConvRot (row-wise, escalas FP32, grupo 256) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fichero unico de difusion) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) derivado de MOSS-Image-SFT, con disposicion de atencion fused-QKV. Sobre el checkpoint base MossYume_v02 en BF16 se han fusionado tres adaptadores: el LoRA turbo `8-steps-dmd2-lora` a fuerza 1.0, el LoRA `moss_pussy_lora_v2.0` a 0.3 y el DoRA `moss-cute-anime` a 0.2. La fusion del DoRA se realiza aplicando la operacion de normalizacion correspondiente a las componentes de magnitud y direccion, en lugar de una suma de bajo rango simple, lo que preserva mejor el efecto del adaptador.

No se dispone de informacion sobre el dataset de entrenamiento original de MOSS-Image-SFT ni sobre el volumen de tokens o imagenes utilizadas. La version 1.3 sustituye la base MossYume_v01 de las versiones 1.1 y 1.2 por v02 y reduce el DoRA cute de 0.3 a 0.2 tras comparaciones visuales con semilla fija. El fichero BF16 final contiene 379 tensores y supero una lectura completa de tensores, 84 comprobaciones de pesos de atencion no nulos y generaciones reales en ComfyUI sin adaptadores en tiempo de ejecucion. La variante INT8 almacena 168 pesos de proyeccion de las capas del transformer como INT8 ConvRot con escalas FP32 y grupo 256, mientras que normas, embedders, capas de modulacion y cabezas de salida permanecen en BF16; contiene 715 tensores y paso validacion de metadatos y lectura completa.

## Capacidades

- Generacion de imagenes text-to-image de estilo anime a partir de prompts de texto.
- Inferencia en 4 pasos con sampler `res_multistep` y scheduler `simple`, CFG 1.0 y prompt negativo vacio.
- Sampler alternativo `euler + simple` a 4 pasos para semillas con anomalias locales.
- Generacion en resoluciones de aproximadamente 1 MP con ancho y alto divisibles por 16.
- Integracion en ComfyUI mediante flujo de tres componentes (UNETLoader, CLIPLoader, VAELoader).
- Integracion via HTTP API y MCP a traves de la extension ComfyUI-AnimaFlow.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Soporte multilingue de prompts: no disponible.

## Casos de uso

- Prototipado rapido de ilustracion anime: con 4 pasos y CFG 1.0 el coste por imagen es muy bajo, lo que permite iterar sobre prompts y semillas en segundos dentro de ComfyUI.
- Generacion de assets para videojuegos indie: el modelo produce retratos y escenas de estilo anime coherente que pueden servir como base para sprites o concept art, con retoque posterior.
- Creacion de contenido para redes sociales: pipelines automatizados que generan ilustraciones a partir de descripciones textuales, aprovechando la API HTTP de ComfyUI-AnimaFlow para encadenar peticiones.
- Exploracion de estilos mediante fusion de adaptadores: sirve como referencia tecnica para desarrolladores que quieran reproducir el flujo de merge de LoRA y DoRA sobre un DiT.
- Despliegue en hardware de gama media: la variante INT8 ConvRot reduce el peso del DiT a 5,04 GiB, lo que facilita su uso en GPUs con menos VRAM a costa de cierta perdida de precision.
- Generacion de bocetos para artistas: el modelo ofrece una primera version visual rapida que el ilustrador puede refinar, especialmente util para composicion y paleta.
- Pruebas de concepto en investigacion de difusion: permite estudiar el efecto de la fusion de adaptadores y de la cuantizacion INT8 selectiva sobre la calidad final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos en la informacion disponible. La evaluacion del autor consiste en comparaciones cualitativas con semilla fija entre cuatro variantes de receta (DMD2 1.0 + pussy 0.3 sin cute, con cute DoRA 0.2, con cute DoRA 0.3, y los resultados historicos de v1.2), seleccionando la receta final por inspeccion manual lado a lado.

## Requisitos de hardware

- VRAM estimada para el DiT: aproximadamente 9,5 GiB en BF16 y 5 GiB en INT8 ConvRot, a los que hay que sumar el codificador de texto Qwen3.5-9B INT8 y el VAE FLUX.2.
- En GPUs de 16 GB, el DiT BF16 junto con el codificador de texto grande puede generar presion de memoria y paginacion sustancial, segun advierte el autor.
- La variante INT8 ConvRot esta pensada para escenarios donde el tamano de descarga y el uso de memoria del DiT importan mas que la precision maxima.
- GPU recomendadas: no disponibles de forma explicita; por el perfil de memoria, se requieren GPUs con al menos 16 GB para BF16 y margen holgado para INT8.
- Despliegue: ComfyUI con soporte MOSS-Image (UNETLoader + CLIPLoader + VAELoader); no usar CheckpointLoaderSimple con estos ficheros DiT-only.
- Latencia y throughput: no disponibles; el autor solo indica que la inferencia recomendada es de 4 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS Anime Turbo AIO v1.3 | no disponible (DiT 9,47 GiB BF16) | no aplica | Anime, 4 pasos, adaptadores fusionados | Apache-2.0 | Hugging Face (comunitario) |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no aplica | Base text-to-image oficial | no disponible en la informacion | Hugging Face (oficial) |
| MossYume_v02 | no disponible | no aplica | Checkpoint comunitario base del merge | no disponible en la informacion | Comunitario |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la evaluacion cualitativa del autor.

## Limitaciones y advertencias

- La anatomia compleja, las interacciones entre objetos, el cumplimiento exacto del layout y la supresion de conceptos negativos pueden fallar.
- Los accesorios que definen a un personaje y los atuendos exactos no estan garantizados.
- El texto pequeno o de varios parrafos puede salir malformado; funcionan mejor las cadenas literales cortas.
- La cuantizacion INT8 reduce almacenamiento y memoria pero introduce error de cuantizacion.
- La recomendacion de 4 pasos es especifica de este derivado y no debe aplicarse sin mas al modelo SFT oficial.
- Es un merge comunitario, no una release oficial de OpenMOSS; hay que revisar las licencias del checkpoint base y de cada componente comunitario fusionado antes de redistribuir o usar en produccion.
- No se han publicado evaluaciones objetivas ni datos sobre sesgos; el riesgo de alucinacion visual (detalles inventados o incoherentes) es inherente a los modelos de difusion.
- El repositorio no incluye el codificador de texto ni el VAE, que deben descargarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Langzaigg/moss_anime_turbo_aio
- Modelo base oficial: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Extension ComfyUI-AnimaFlow: https://github.com/Langzaigg/ComfyUI-AnimaFlow
