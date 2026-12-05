# harryfrz/pixy

## Resumen

pixy es un modelo generativo de pixel art desarrollado por el usuario harryfrz, orientado especificamente a la creacion de sprites de 16×16 pixeles a partir de texto, imagen o ambos. Su particularidad es que la paleta de colores es una entrada del modelo: el usuario puede aportar hasta 32 colores (PICO-8, Game Boy, la paleta propia de su juego o colores extraidos de una imagen) y la cabeza de salida solo puede apuntar a entradas de esa paleta, de modo que el modelo es incapaz de producir colores fuera de ella. Con aproximadamente 40 millones de parametros mas un codificador de texto CLIP congelado, es un modelo muy pequeno y eficiente.

Tecnicamente emplea difusion discreta enmascarada de estilo MaskGIT sobre una rejilla de 16×16 pixeles, con inferencia en unos 12 pasos y guiado sin clasificador. Se distribuye en formato ONNX (ejecutable en navegador mediante onnxruntime-web y WebGPU) y tambien en pesos PyTorch con safetensors. Su relevancia actual reside en la generacion de assets para gamedev con control cromatico estricto, un nicho donde los modelos texto-a-imagen generalistas fallan por no respetar paletas cerradas.

El modelo se publica bajo licencia MIT, con un dataset asociado (Angais/pixel-art-atlas-1.4m) y una demo web accesible. Esta pensado para objetos individuales sobre fondo transparente, no para escenas ni tilesets.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion discreta enmascarada (MaskGIT-style) sobre rejilla 16×16, con codificador de texto CLIP ViT-B/32 congelado |
| Parametros totales | Aproximadamente 40M (mas el codificador CLIP congelado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens de texto CLIP (padding con 49407) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`text_*.onnx`, `sprite_*.onnx`) y PyTorch safetensors (`pytorch/`) |

## Arquitectura y entrenamiento

pixy implementa una difusion discreta enmascarada de estilo MaskGIT. El proceso parte de una rejilla de 16×16 pixeles completamente enmascarada y rellena todos los pixeles en paralelo a lo largo de unos 12 pasos, desenmascarando primero los mas confiables segun un calendario coseno, con guiado sin clasificador (escala 3). La secuencia de entrada se compone de tokens de texto CLIP, tokens de paleta y 256 tokens de pixel. Los colores de la paleta se embeben desde sus valores OKLab sin informacion posicional, de modo que la paleta se trata como un conjunto no ordenado; un pixel con color k se embebe con el mismo vector que la entrada k de la paleta.

La cabeza de salida es un puntero a paleta: cada pixel puntua cada entrada de paleta mas una opcion de transparencia, y barajar la paleta baraja las salidas de forma identica. Opcionalmente admite una imagen guia de 16×16 anadida a los tokens de pixel, entrenada sobre degradaciones sinteticas de sprites reales para aprender a convertir una imagen tosca en pixel art limpio. El modelo se entreno sobre el dataset Angais/pixel-art-atlas-1.4m; la model card no detalla el numero de tokens ni la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion texto-a-sprite: dibuja un objeto por sprite sobre fondo transparente en la paleta aportada.
- Imagen-a-sprite: convierte una foto, icono o dibujo de un objeto individual en un sprite limpio de 16×16.
- Paleta como entrada: acepta de 1 a 32 colores en cualquier lista de hexadecimales, incluidas paletas nunca vistas en entrenamiento.
- Recoloreado y variaciones de sprites existentes.
- Guiado por imagen opcional combinado con prompt de texto.
- Inferencia en navegador via ONNX y WebGPU (aproximadamente medio segundo por sprite en GPU de portatil).
- Salida como array `[n, 16, 16]` de indices de paleta (0 transparente, k color k).
- Categorias dibujadas con soltura: tesoros, armas, pociones y magia, criaturas, comida, naturaleza y props.
- No soporta: escenas, tilesets, personajes mayores de 16×16, animacion ni texto.

## Casos de uso

- Generacion de iconos de inventario en videojuegos: el modelo produce sprites de objetos (pociones, llaves, monedas) directamente en la paleta del juego, garantizando coherencia cromatica sin postproceso.
- Prototipado rapido de assets en gamedev: un disenador escribe un prompt y obtiene variaciones de un objeto en segundos, acelerando la exploracion de direccion artistica antes del trabajo final.
- Conversion de arte existente a estilo pixel art: a partir de una foto o icono de un objeto individual, el modelo lo reduce a un sprite de 16×16 en la paleta elegida, util para importar referencias externas.
- Recoloreado de sprites para variantes de faccion o estado: dado un sprite base, se generan versiones en otra paleta (por ejemplo, un enemigo en tonos de hielo) manteniendo la forma.
- Herramientas creativas en navegador: la exportacion ONNX con WebGPU permite integrar el modelo en un editor web de pixel art o en una demo interactiva sin backend, con latencia de aproximadamente 0,5 s por sprite.
- Generacion de assets para game jams: con requisitos de tiempo ajustados, un equipo puede poblar un set de iconos coherente en una paleta fija (PICO-8, Game Boy) de forma automatizada.
- Aumento de datasets de pixel art: generar sprites sinteticos en paletas controladas para entrenar otros modelos o para pruebas de pipelines de arte.

## Benchmarks y rendimiento

Evaluacion medida sobre 200 sujetos completamente fuera del conjunto de entrenamiento, segun la model card:

| Tarea | Resultado |
|---|---|
| Imagen → sprite (degradaciones sinteticas), pixeles exactamente correctos | 95,7% |
| Imagen → sprite, sin prompt | 95,5% |
| Texto → sprite, precision de pixeles enmascarados | 69,9% |
| Exportacion fp16 frente a fp32 en test de pixeles enmascarados | 81,90% frente a 81,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, ya que no son aplicables a un modelo de generacion de imagenes de este tipo.

## Requisitos de hardware

- VRAM estimada: muy baja; con aproximadamente 40M de parametros mas CLIP ViT-B/32, la inferencia cabe holgadamente en cualquier GPU consumer (menos de 2 GB en fp32).
- GPU recomendadas: cualquier GPU integrada o dedicada reciente; en WebGPU funciona en GPU de portatil con latencia de aproximadamente 0,5 s por sprite. Para lotes grandes, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con soporte WebGPU.
- Opciones de despliegue: onnxruntime-web (navegador con WebGPU), PyTorch con `sample.py`, ONNX Runtime nativo; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: aproximadamente 0,5 s por sprite en GPU de portatil via WebGPU; no se han publicado cifras de throughput por lote.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables directos con control de paleta como entrada. Como referencia cualitativa de la categoria de generacion de pixel art, podrian citarse modelos texto-a-imagen generalistas (Stable Diffusion, SDXL) o modelos especializados de pixel art, pero no se dispone de sus especificaciones ni resultados en esta informacion para una comparacion rigurosa.

| Modelo | Parametros | Contexto | Paleta como entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pixy | ~40M + CLIP | 32 tokens | Si (hasta 32 colores) | MIT | Hugging Face, ONNX, PyTorch |
| Alternativas de pixel art | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo genera sprites de 16×16 de un unico objeto; no funciona bien con escenas cargadas ni fotos de marco completo.
- En paletas muy distintas a las de entrenamiento, la eleccion de color puede ser extrana: por ejemplo, una manzana roja puede salir azul en Sweetie-16.
- Un prompt vago combinado con una imagen guia poco fiel puede derivar en resultados impredecibles (la model card se interrumpe en este punto).
- No soporta tilesets, personajes mayores de 16×16, animacion ni texto.
- Idioma de prompt limitado al ingles (etiqueta `en`).
- Riesgo de alucinacion visual: el modelo puede inventar formas o detalles no solicitados, especialmente con prompts ambiguos.
- No se documentan sesgos especificos en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene verificar la procedencia del dataset de entrenamiento (Angais/pixel-art-atlas-1.4m) para usos comerciales.
- El modelo depende de CLIP ViT-B/32 (`openai/clip-vit-base-patch32`), que se descarga por separado en el primer uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harryfrz/pixy
- Demo web: https://pixy-chi.vercel.app
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
- Codificador de texto CLIP: https://huggingface.co/openai/clip-vit-base-patch32
- Documentacion de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
