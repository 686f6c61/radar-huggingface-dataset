# kirikir13/zen-image-edit-SDNQ-uint4-f16-viggleturbo

## Resumen

Zen Image Edit es un pipeline de difusion de imagenes (text-to-image, edicion de imagenes y generacion con canal alfa RGBA) que combina el transformer DiT de Qwen-Image-2.1 con un codificador de texto mucho mas ligero, Qwen3.5-0.8B, al que se le anade un adaptador de fusion de texto de 158 M de parametros. El modelo lo publica el usuario kirikir13 en Hugging Face, de forma derivada del trabajo de AiArtLab, y permite ejecutar el modelo base sin cargar el codificador nativo Qwen3-VL-8B de 17,5 GB. El objetivo es claro: conservar la calidad de condicionamiento de Qwen-Image-2.1 con un consumo de VRAM y de disco sensiblemente menor.

La ficha tecnica declara una similitud coseno de 0,95 en texto y de 0,97 en las posiciones de vision respecto al codificador nativo, ademas de un VAE propio redisenado para eliminar una reticula de 2 pixeles que el decodificador original introduce en la salida. El repositorio ocupa 6,0 GB e incluye pesos en safetensors en precision fp16 (VAE en fp32), con una variante adicional publicada en GGUF Q5_K para tarjetas de 16 GB.

Es relevante ahora porque demuestra un patron de destilado del codificador de texto aplicable a otros modelos de imagen: sustituir un VLM grande por un LLM pequeno mas un adaptador entrenado contra las representaciones del original, reduciendo drasticamente el coste de despliegue en local sin reentrenar el DiT. La licencia es de investigacion (`qwen-research`), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Qwen-Image-2.1, 32 capas) con adaptador de fusion de texto de 158 M parametros; codificador de texto Qwen3.5-0.8B; VAE atencion espacial 16x |
| Parametros totales | No disponible de forma verificada (transformer fp16: 14,5 GB; codificador de texto fp16: 1,7 GB; adaptador: 158 M; VAE no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona condiciones de ~2000 tokens a 1024 px y una tabla de posiciones del adaptador de 2304 entradas) |
| Tipos de cuantizacion | fp16 (pesos principales), fp32 (VAE); variante externa GGUF Q5_K del transformer; el repositorio se etiqueta como 8-bit |
| Idiomas soportados | No disponible |
| Licencia | `other` / `qwen-research` (licencia de investigacion) |
| Formato de pesos | safetensors (formato diffusers, pipeline personalizado `ZenImageEditPipeline`) |

## Arquitectura y entrenamiento

El componente principal es el transformer de difusion DiT de Qwen-Image-2.1, de 32 capas y 14,5 GB en fp16, que actua como generador en el espacio latente del VAE de 16x de reduccion espacial. La innovacion clave es la sustitucion del codificador de texto nativo, Qwen3-VL-8B (17,5 GB), por Qwen3.5-0.8B (1,7 GB) mas un adaptador de fusion de texto de 158 M parametros incrustado dentro del propio DiT. Ese adaptador se entreno para reproducir las representaciones del codificador nativo tanto en texto plano como en condicionamientos que combinan texto con imagenes de referencia (el autor lo denomina "Improved using Qwen"). La revision v12 amplia la tabla de posiciones de la rama de atencion a 2304 entradas y se ajusto con la geometria real de inferencia (~2000 tokens de condicion a 1024 px), de modo que las imagenes de referencia conservan su posicion en vez de caer en un relleno de ceros.

El scheduler es `FlowMatchEulerDiscreteScheduler` con un desplazamiento estatico fijo de 5.0 y sin desplazamiento dinamico. La resolucion se controla con `output_resolution` (1024 por defecto) y respeta la relacion de aspecto de la imagen de condicion. El VAE incluido no es el original de Qwen-Image-2.1: es un decodificador reajustado derivado de `madebyollin/texture-fix-vae-for-qwen-image-2.1` y entrenado 5300 pasos (solo decodificador, 45 tensores congelados) con una funcion de perdida que suma lpips, mse, mae, edge y un termino especifico de diferencia pico-a-pico entre subreticulas 2x2. Resultado medido en 32 imagenes de validacion a 512 px: PSNR 33,397, LPIPS 0,05291 y reticula 0,000 (frente a 33,073 / 0,05316 / 2,631 del decodificador original). El codificador es identico bit a bit, por lo que el espacio latente no cambia.

## Capacidades

- Generacion de texto a imagen a partir de una descripcion en lenguaje natural, con resolucion configurable (1024 px por defecto).
- Edicion de imagen con una o varias imagenes de condicion: la primera se toma como objetivo de edicion y conserva pose, vestuario y escena; las siguientes se referencian en el prompt mediante etiquetas `<image1>`, `<image2>`, etc.
- Cambio de fondo manteniendo el sujeto, sustitucion de personajes copiando la identidad de una imagen de referencia y transferencia de color e iluminacion desde una tercera imagen.
- Generacion con canal alfa (transparente, RGBA) en el mismo pipeline.
- Condicionamiento multimodal de imagen y texto gestionado por el adaptador de fusion de texto interno, sin necesidad de cargar un VLM externo.
- Precision de ejecucion en fp16 en todos los componentes salvo el VAE (fp32).
- Compatibilidad con `enable_model_cpu_offload()` de diffusers para repartir componentes entre CPU y GPU.

## Casos de uso

- Edicion fotorrealista de producto para catalogos de comercio electronico: se parte de la foto de un objeto, se cambia el fondo o la iluminacion mediante un prompt y se conservan identidad y geometria del producto gracias a la condicion de imagen objetivo.
- sustitucion de personajes en material audiovisual o editorial: con dos imagenes de condicion se cambia la identidad del sujeto manteniendo la pose y el vestuario de la imagen original, evitando rodar de nuevo.
- Generacion de avatares y sprites con transparencia: la salida RGBA permite integrar recortes directamente en interfaces, videojuegos o presentaciones sin postprocesado de mascara.
- Recreacion de estilos y ambientes: con una tercera imagen de referencia se transfieren paleta de color y esquema de iluminacion sobre una escena existente.
- Prototipado de conceptos de diseno industrial o arquitectonico: iteracion rapida sobre renders base con cambios de escena descritos en texto, ejecutable en una GPU de consumo con la variante GGUF.
- Investigacion en pipelines de difusion y destilado de codificadores: el modelo sirve como referencia reproducible para estudiar la sustitucion de VLM grandes por LLM pequenos con adaptadores.
- Generacion de material para ilustracion y moodboards: texto a imagen a 1024 px en 30 pasos con semilla fija, util para explorar variantes controladas.
- Integracion en flujos creativos automatizados via diffusers, encadenando generacion y edicion en un mismo pipeline bajo una licencia de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible; se trata de un modelo de imagen. Las unicas metricas publicadas son de reconstruccion y de calidad de condicionamiento:

| Metrica | Valor |
|---|---|
| Similitud coseno texto frente a Qwen3-VL-8B | 0,95 |
| Similitud coseno posiciones de vision (v12) | 0,97 (0,93 en la revision anterior) |
| Reconstruccion, PSNR (32 imagenes, 512 px) | 33,397 |
| Reconstruccion, LPIPS | 0,05291 |
| Reconstruccion, reticula (/255) | 0,000 (frente a 2,631 del decodificador original) |
| Generacion 768x1280, 50 pasos, reticula (/255) | 0,09 / 0,25 / 0,17 (frente a 1,78 / 1,70 / 2,59 del original) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~17,5 GB residentes en fp16 segun la model card; el DiT de 14,5 GB y el decodificador VAE en fp32 no coexisten en una GPU de 32 GB sin offload.
- GPU recomendadas: A100 40/80 GB, H100 y GPUs de 24 GB o mas con `enable_model_cpu_offload()`; sin offload, se recomienda 24 GB o superior para fp16 completo.
- Cabe en GPU de consumo: un modelo con 16 GB puede ejecutar la variante GGUF Q5_K publicada por recoilme (transformer de 13,55 GiB a 4,52 GiB, pico de 8,9 GB de VRAM en una tarjeta de 16 GB), con el bloque `text_fusion` sin cuantizar.
- Opciones de despliegue: `diffusers` con pipeline personalizado (`trust_remote_code=True`), offload de modelos a CPU; la variante GGUF permite despliegue con backends compatibles con llama.cpp/GGUF en el transformer; no se indica soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El repository no incluye tiempos medidos de inferencia ni requisitos oficiales de GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Codificador de texto | Peso aproximado | Licencia |
|---|---|---|---|---|
| Zen Image Edit (este) | DiT + adaptador de fusion | Qwen3.5-0.8B + 158 M adaptador | ~17,5 GB VRAM pico | qwen-research |
| Qwen-Image-2.1 (base) | DiT | Qwen3-VL-8B (17,5 GB) | mayor, con codificador nativo | licencia de Qwen-Image |
| zen-image-edit-gguf | DiT cuantizado Q5_K | misma arquitectura | 4,52 GiB transformer | segun derivada |

Los datos del modelo base Qwen-Image-2.1 y de la variante GGUF se han tomado de la propia model card; no hay datos disponibles de terceros con los que comparar calidad de edicion, y no se indican benchmarks de modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `qwen-research`: orientada a investigacion; el uso comercial puede estar restringido. Es necesario revisar los terminos de la licencia enlazada antes de usarlo en produccion.
- Riesgo de alucinacion y artefactos: como todo modelo de difusion, puede generar texto ilegible, manos deformes o incoherencias cuando el prompt describe detalles finos; no hay datos publicados de tasas de fallo.
- Dependencia del codificador destilado: el condicionamiento se aproxima al de Qwen3-VL-8B con coseno 0,95/0,97; en prompts largos o muy tecnicos la fidelidad puede degradarse respecto al modelo original.
- Longitud de condicion: el adaptador fue entrenado con ~2000 tokens de condicion a 1024 px y una tabla de posiciones de 2304 entradas; prompt con imagenes de referencia muy numerosas podrian exceder ese rango.
- Consumo de VRAM: ~17,5 GB residentes sin offload; el DiT y el VAE en fp32 no caben juntos en 32 GB, por lo que en produccion conviene modelar el offload o usar la variante cuantizada.
- Sesgos: no se documentan conjuntos de datos ni evaluaciones de sesgo en la informacion disponible.
- Repositorio poco validado: 0 descargas y 0 likes en el momento de la consulta, publicacion y actualizacion el mismo dia; no hay evidencia de uso en produccion ni reportes de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kirikir13/zen-image-edit-SDNQ-uint4-f16-viggleturbo
- Modelo original de referencia: https://huggingface.co/AiArtLab/zen-image-edit
- Variante GGUF de bajo consumo de VRAM: https://huggingface.co/recoilme/zen-image-edit-gguf
- Licencia: https://huggingface.co/AiArtLab/zen-image-edit/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- VAE de origen: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- VAE del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/vae
