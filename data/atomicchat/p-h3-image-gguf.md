# AtomicChat/P-H3-Image-GGUF

## Resumen
AtomicChat/P-H3-Image-GGUF es el repack en formato GGUF del modelo de generacion y edicion de imagenes P-H3-Image de Pruna AI, que a su vez se construye sobre el transformer de 33B de MiniMax-H3. El modelo original funciona en 8 pasos sin CFG, admite hasta 8 megapixeles de resolucion y edicion con hasta ocho imagenes de entrada; tras plegar las ramas AdaLN en una tabla pequena, Pruna reduce el modelo a unos 20B de pesos (40,5 GB en BF16). AtomicChat publica ahora versiones cuantizadas con imatrix y layouts por tensor (prefijo AD-) para ejecutarlo en ComfyUI y stable-diffusion.cpp.

La relevancia de esta publicacion es que permite ejecutar localmente un modelo de difusion de ~20B en GPUs de consumo, con ficheros que van de 9,0 a 21,7 GB en disco, manteniendo metricas de fidelidad frente al BF16 original (error de salida y LPIPS). El repo se actualizo el 30 de diciembre de 2026 y acumula mas de 30.000 descargas, lo que indica adopcion activa por parte de la comunidad de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (base MiniMax-H3, 33B) con ramas AdaLN plegadas; modelo de imagen de ~20B pesos |
| Parametros totales | 20.150.289.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; acepta hasta 8 imagenes de edicion) |
| Tipos de cuantizacion | BF16 (referencia), Q8_0, AD-Q6_K, AD-Q5_K, AD-Q4_K, AD-Q3_K (imatrix, layout por tensor) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiqueta Hub: other) |
| Formato de pesos | GGUF |
| Tamano del repo | 72,3 GB |
| Resolucion maxima | hasta 8 megapixeles (modelo original) |
| Pasos de inferencia | 8 pasos, sin CFG |

## Arquitectura y entrenamiento
P-H3-Image parte del transformer de 33B de MiniMax-H3 y aplica un plegado de las ramas AdaLN a una tabla pequena, lo que reduce el modelo a aproximadamente 20B de pesos en BF16. La inferencia es de 8 pasos y no requiere CFG, lo que implica una carga computacional muy contenida para un modelo de este tamano. El modelo cubre tanto text-to-image como edicion con hasta ocho imagenes de entrada, y permite imagenes de hasta 8 megapixeles.

AtomicChat realiza las cuantizaciones mediante un escaneo de sensibilidad por tensor (seleccionando tipos mixtos por tensor segun la sensibilidad) y una imatrix extraida de los pesos BF16. Los nombres de fichero son nominales: los ficheros AD- mezclan tipos por tensor, por lo que la comparacion correcta se hace por tamano en disco y bits por peso. No hay datos disponibles en la informacion proporcionada sobre el dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF/DPO.

## Capacidades
- Generacion de imagenes a partir de texto (text-to-image) en 8 pasos sin CFG.
- Edicion de imagen con hasta ocho imagenes de entrada.
- Salida de hasta 8 megapixeles de resolucion.
- Generacion de texto en la imagen (lettering) y detalle fino segun la cuantizacion usada.
- Integracion con ComfyUI v0.44.0 o superior mediante ComfyUI-GGUF (nodo Unet Loader (GGUF)).
- Compatible con stable-diffusion.cpp para ejecucion en CPU/GPU sin ComfyUI.
- Soporta carga parcial en VRAM y streaming del resto de los pesos en ComfyUI.
- No incluye version descensurada: la licencia MiniMax H3 prohibe eludir los guardarrailes de seguridad.

## Casos de uso
- Generacion de ilustraciones para prototipado de producto: ejecutar AD-Q5_K (13,3 GB) en una GPU de consumo permite iterar prompts de forma local sin costes de API, con calidad cercana al BF16 (LPIPS 0,225 frente al original).
- Edicion multi-imagen en flujos de diseno grafico: el modelo admite hasta ocho imagenes de referencia, por lo que se puede usar para mantener consistencia de personaje o estilo entre variantes en un pipeline de ComfyUI.
- Generacion de material grafico de alta resolucion (hasta 8 MP) para carteleria digital: util cuando se necesita detalle suficiente sin reescalado posterior.
- Pipelines de generacion de texto en la imagen (rotulacion, carteles, maquetas): los ficheros AD-Q4_K y superiores preservan el lettering segun las mediciones del autor.
- Automatizacion en servidores sin GPU de gama alta: stable-diffusion.cpp permite ejecutar los GGUF en CPU o en GPU con poca VRAM gracias al streaming de pesos de ComfyUI.
- Reproduccion de experimentos academicos sobre cuantizacion de modelos de difusion: el repo publica renders y metricas (datasets AtomicChat/P-H3-Image-GGUF-metrics) con error de salida y LPIPS por fichero.
- Despliegue offline en entornos sin conectividad: al ser pesos GGUF con encoder de texto y VAE de Pruna, todo el pipeline se puede empaquetar localmente sin llamadas externas.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a BF16 (error de salida relativo L2 y LPIPS) sobre 40 captions con el mismo ruido inicial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que es un modelo de imagen.

| Fichero | Tamano en disco | Bits por peso | Error de salida [IC 95 %] | LPIPS [IC 95 %] | vs. nueva semilla |
|---|---:|---:|---|---|---:|
| BF16 (Pruna, referencia) | 40,47 GB | 16 | 0 | 0 | 0 % |
| Q8_0 | 21,68 GB | 8,57 | 0,036 [0,033; 0,040] | 0,117 [0,090; 0,147] | 20 % |
| AD-Q6_K | 16,79 GB | 6,64 | 0,062 [0,054; 0,070] | 0,152 [0,123; 0,182] | 26 % |
| AD-Q5_K | 13,28 GB | 5,25 | 0,110 [0,097; 0,122] | 0,225 [0,191; 0,261] | 38 % |
| AD-Q4_K | 11,60 GB | 4,59 | 0,156 [0,137; 0,175] | 0,300 [0,269; 0,333] | 51 % |
| AD-Q3_K | 8,98 GB | 3,55 | 0,255 [0,236; 0,275] | 0,390 [0,355; 0,424] | 67 % |

Comparaciones frente a alternativas del mismo modelo segun el autor: AD-Q5_K (13,3 GB) queda un 29 % mas cerca del original que el w4a8 de Pruna (13,4 GB), Q8_0 queda un 34 % mas cerca que int8_convrot de Pruna (0,5 GB mas pequeno que Q8_0), y AD-Q4_K queda un 18 % mas cerca que un Q4_K_M un gigabyte mayor.

## Requisitos de hardware
- VRAM estimada para inferencia: desde ~9 GB en AD-Q3_K hasta ~22 GB en Q8_0 solo para los pesos; hay que sumar el encoder de texto y el VAE de Pruna (no se publica el requisito total en la informacion disponible).
- GPUs recomendadas: RTX 4090 (24 GB) para Q8_0 y AD-Q6_K completos; RTX 4080/4070 Ti Super (16 GB) para AD-Q5_K; RTX 4060 Ti 16 GB o RTX 3060 12 GB para AD-Q4_K con carga parcial.
- Cabe en GPU de consumo en todas las cuantizaciones salvo Q8_0 en tarjetas de menos de 24 GB, donde ComfyUI hara streaming.
- Opciones de despliegue: ComfyUI v0.44.0 o superior con ComfyUI-GGUF (Unet Loader GGUF); stable-diffusion.cpp; llama.cpp no aplica a modelos de difusion.
- Latencia y throughput: no se publican numeros de latencia o throughput en la informacion disponible. El coste de inferencia base son 8 pasos sin CFG.
- El BF16 de referencia (40,47 GB en disco) no cabe en GPUs de consumo y exige A100/H100 o streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/P-H3-Image-GGUF | ~20B | hasta 8 MP, 8 pasos | GGUF Q8_0 / AD-Q6..Q3 | minimax-h3-community-license-agreement | Hugging Face (GGUF) |
| PrunaAI/P-H3-Image | ~20B | hasta 8 MP, 8 pasos | BF16 safetensors, w4a8, int8_convrot | minimax-h3-community-license-agreement | Hugging Face |
| MiniMax-H3 | 33B | no disponible | no disponible | MiniMax H3 | Hugging Face |
| Otros GGUF de P-H3-Image | ~20B | hasta 8 MP | Q4_K_M y otros | same | Hugging Face |

Datos de comparacion disponibles del autor: AD-Q5_K supera en fidelidad al w4a8 de Pruna (29 % mas cerca del BF16) y Q8_0 supera en un 34 % al int8_convrot de Pruna. No se dispone de comparaciones con modelos de difusion distintos (por ejemplo, FLUX o SDXL) en la informacion proporcionada.

## Limitaciones y advertencias
- Sensibilidad a la cuantizacion: incluso con ficheros de alta calidad, la composicion de la imagen cambia respecto al BF16; AD-Q3_K suele reinterpretar el caption aunque dibuje texto limpio.
- Riesgo de sesgo y alucinacion visual: no se publican datos especificos sobre sesgos demograficos o de estilo; como todo modelo de difusion, puede generar contenido erroneo o deformado en manos, texto pequeno y escenas complejas, especialmente en cuantizaciones bajas.
- Restricciones de licencia: la licencia minimax-h3-community-license-agreement es "other"; hay que revisar el fichero LICENSE antes de uso comercial y no se permite eludir los guardarrailes de seguridad, por lo que no existe una variante descensurada legitima.
- Dependencia de los ficheros de Pruna: este repo solo contiene los pesos GGUF del transformer de imagen; el encoder de texto, el VAE y el prompt upsampler deben obtenerse de PrunaAI/P-H3-Image-Comfy.
- Compatibilidad: requiere ComfyUI v0.44.0 o superior con ComfyUI-GGUF; versiones anteriores no cargan el nodo Unet Loader (GGUF).
- Idiomas: no se dispone de informacion sobre idiomas soportados ni de calidad de prompts en castellano.
- Los nombres AD- no indican un tipo puro de cuantizacion: hay que comparar por tamano en disco y bits por peso, no por nombre.
- Repositorio de 72,3 GB: la descarga completa puede no ser necesaria si solo se usa un fichero, pero complica el despliegue en entornos con almacenamiento limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AtomicChat/P-H3-Image-GGUF
- Modelo base: https://huggingface.co/PrunaAI/P-H3-Image
- Ficheros ComfyUI de Pruna: https://huggingface.co/PrunaAI/P-H3-Image-Comfy
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Metricas y renders: https://huggingface.co/datasets/AtomicChat/P-H3-Image-GGUF-metrics
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- App Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- Twitter/X de Atomic Chat: https://x.com/atomic_chat_hq
