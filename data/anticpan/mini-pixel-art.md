# AnticPan/mini-pixel-art

## Resumen

mini-pixel-art es una familia de cuatro modelos de difusion de texto a imagen extremadamente pequenos (entre 1,93 M y 8,75 M de parametros) desarrollados por AnticPan para generar sprites de pixel art de 16x16 pixeles. A diferencia de los modelos de difusion convencionales, operan directamente en espacio de pixeles, sin VAE y sin codificador de texto preentrenado: el texto se procesa mediante una tabla de 10.944 palabras construida a partir de las captiones de entrenamiento. Esto reduce el peso de los pesos a entre 4,5 MB (int8) y 17,4 MB (fp32), lo que permite ejecutarlos en un navegador con WebGPU o incluso en CPU.

La familia se compone de cuatro variantes: s-p1 (1,93 M), m-p1 (4,35 M, recomendada), l-p1 (8,75 M) y m-p2 (4,36 M, con patch de 2x2 que reduce el numero de tokens de 256 a 64 y acelera la inferencia unas 2,5 veces). Todos son DiT de un solo flujo con 4 cabezas de atencion y comparten el mismo esquema de muestreo Euler de 16 pasos con classifier-free guidance.

El modelo es relevante por su eficiencia extrema: demuestra que la generacion de imagenes con difusion no requiere miles de millones de parametros cuando el dominio esta acotado (sprites de 16x16 con una paleta fija de 4.096 colores). Esta pensado para videojuegos independientes, prototipado rapido de assets y aplicaciones interactivas en el navegador donde el coste computacional y el tamano de descarga son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de un solo flujo, 4 cabezas de atencion |
| Parametros totales | 1,93 M (s-p1) / 4,35 M (m-p1) / 8,75 M (l-p1) / 4,36 M (m-p2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 tokens de caption (cap_ids [B,12]) |
| Tipos de cuantizacion | fp32 e int8 (int8 para m-p1 y l-p1 en la demo web) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (opset 17, fp32, batch dinamico) |

## Arquitectura y entrenamiento

Cada modelo es un Diffusion Transformer (DiT) de un solo flujo con 4 cabezas. La anchura y el numero de bloques varian segun la variante: 128x6 para s-p1, 192x8 para m-p1 y m-p2, y 256x10 para l-p1. El texto se tokeniza dividiendo la caption en palabras y buscandolas en una tabla de 10.944 entradas construida a partir del dataset de entrenamiento; las palabras fuera del vocabulario se ignoran. La imagen se predice como RGBA continuo en el rango [-1, 1] y despues cada pixel se ajusta al color mas cercano de la paleta de 4.096 colores del dataset; los pixeles con alfa negativo se vuelven transparentes.

El entrenamiento utiliza flow matching con una perdida que aplica `max(t, 0.05)`, lo que sesga las predicciones por debajo de t = 0.05; por eso el sampler debe detenerse en t_stop = 0.05. El dataset es Angais/pixel-art-atlas-1.4m. El muestreo por defecto es Euler de 16 pasos con classifier-free guidance de 1,5 en RGB y 1,5 en alfa (1,0 en alfa para l-p1). La variante m-p2 usa un patch de 2x2, de modo que cada token cubre 2x2 pixeles (64 tokens en lugar de 256), lo que la hace unas 2,5 veces mas rapida que m-p1 a costa de algo menos de detalle. No se especifica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto a imagen de sprites de pixel art de 16x16 pixeles en formato RGBA.
- Generacion directa en espacio de pixeles, sin VAE ni codificador de texto preentrenado.
- Soporte de captiones en ingles con frases nominales cortas, opcionalmente precedidas por palabras de vista (`front-view`, `three-quarter-view`, `top-down`, `side-view`).
- Inferencia en navegador mediante WebGPU, con fallback a CPU.
- Exportacion a ONNX para ejecucion sin PyTorch (onnxruntime + numpy).
- Generacion por lotes con semilla configurable (resultados deterministas en PyTorch; en ONNX el ruido numpy difiere del de torch).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio segun la informacion disponible.

## Casos de uso

- Prototipado rapido de assets para videojuegos: un desarrollador indie puede generar sprites de objetos, personajes y elementos de interfaz (pociones, llaves, cofres, slimes) escribiendo frases nominales cortas, sin necesidad de GPU dedicada ni de descargar modelos de varios GB.
- Generacion de assets en el navegador: la demo WebGPU permite a disenadores probar variaciones de un sprite en tiempo real sin enviar datos a un servidor, lo que es util para herramientas de creacion colaborativa o educativa.
- Integracion en pipelines de CI/CD para juegos: al ser modelos de menos de 18 MB y con exportacion ONNX, se pueden incluir en un repositorio y generar variaciones de sprites de forma determinista (semilla fija) como parte de la build de assets.
- Aplicaciones interactivas de bajo consumo: al caber en CPU y en navegador, el modelo puede alimentar generadores de sprites en dispositivos moviles o en entornos sin GPU, como demos de game jams o herramientas de ensenanza de pixel art.
- Generacion de conjuntos de datos sinteticos de pixel art: util para aumentar datasets de sprites con variaciones controladas por caption y semilla, manteniendo la paleta de 4.096 colores del dataset original.
- Filtrado y aumento de assets en herramientas de modding: un modder puede generar rapidamente iconos o sprites de items coherentes con la paleta de un juego retro, usando la variante m-p1 por su equilibrio entre calidad (subject hit 0,692) y velocidad.

## Benchmarks y rendimiento

Los numeros usan 4.096 captiones retenidas con sus imagenes reales (filas del split oficial de train nunca usadas en entrenamiento). La comparacion con modelos de la comunidad no es homogenea segun el propio autor.

| Modelo | Parametros | Subject hit (real 0,733) | Feature Frechet | Real/fake AUC (0,5 = indistinguible) | Colores / imagen (real 22,3) |
|---|---|---|---|---|---|
| s-p1 | 1,93 M | 0,609 | 6,02 | 0,557 | 53,6 |
| m-p1 | 4,35 M | 0,692 | 5,41 | 0,533 | 50,7 |
| l-p1 | 8,75 M | 0,714 | 4,96 | 0,528 | 47,9 |
| m-p2 | 4,36 M | 0,684 | 5,84 | 0,536 | 66,7 |
| UbaNova-16 | 42,4 M | 0,448 | 9,62 | 0,786 | 21,1 |
| tessera-small | 47,6 M | 0,693 | 13,31 | 0,703 | 19,5 |
| pixelsprite-canvas-v2 | 39,1 M | 0,430 | 7,16 | 0,630 | 23,8 |

Notas del autor: la comparacion no es equitativa; los modelos de la comunidad usan sus ajustes por defecto sin tuning, sus propias paletas (mapeadas a la del modelo para puntuar), y sus numeros provienen de una ejecucion anterior con 32 pasos. Los recuentos de parametros de la competencia excluyen sus codificadores de texto congelados. Ninguna de las 4.096 imagenes generadas es copia exacta de una imagen de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en todas las variantes; los pesos van de 4,5 MB (int8) a 17,4 MB (fp32), y el grafo de computacion es minimo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la demo en navegador; para PyTorch, cualquier GPU CUDA (incluidas GTX 1050 o superiores) es mas que suficiente. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU y en navegador con WebGPU (con fallback a CPU).
- Opciones de despliegue: script Python con PyTorch (`mini_pixel_art.py`), ONNX Runtime con numpy (`mini_pixel_art_onnx.py`), y demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: la model card indica que m-p2 es unas 2,5 veces mas rapida que m-p1 y que l-p1 es unas 1,8 veces mas lenta que m-p1, pero la tabla de velocidades por modelo aparece truncada en la informacion proporcionada; no se dispone de cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Subject hit | Feature Frechet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mini-pixel-art m-p1 | 4,35 M | DiT en espacio de pixeles, sin VAE ni text encoder | 0,692 | 5,41 | MIT | Hugging Face, ONNX, demo web |
| UbaNova-16 | 42,4 M | no disponible | 0,448 | 9,62 | no disponible | no disponible |
| tessera-small | 47,6 M | no disponible | 0,693 | 13,31 | no disponible | no disponible |
| pixelsprite-canvas-v2 | 39,1 M | no disponible | 0,430 | 7,16 | no disponible | no disponible |

La comparativa se basa en los datos aportados por el autor del modelo; los detalles de arquitectura, licencia y disponibilidad de los modelos de la comunidad no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: solo genera sprites de 16x16 pixeles con la paleta de 4.096 colores del dataset; no es un modelo de proposito general.
- Solo ingles: las captiones deben escribirse en ingles y con el estilo del entrenamiento (frases nominales cortas); las palabras fuera del vocabulario de 10.944 entradas se ignoran.
- Sesgo de muestreo: las predicciones por debajo de t = 0.05 estan sesgadas por el entrenamiento con `max(t, 0.05)`; usar mas de 16 pasos con una rejilla uniforme empeora la calidad. Es obligatorio mantener t_stop = 0.05.
- Riesgo de alucinacion: el autor no reporta tasas de alucinacion, pero la variante s-p1 tiene una precision de sujeto notablemente inferior (0,609 frente a 0,733 de las imagenes reales).
- La comparacion con modelos de la comunidad no es equitativa (paletas distintas, pasos distintos, posible solapamiento de datos de entrenamiento); debe interpretarse como referencia aproximada.
- Licencia MIT: permite uso comercial, pero no se especifican restricciones adicionales sobre el dataset de entrenamiento (Angais/pixel-art-atlas-1.4m) en la informacion disponible.
- El ruido generado con numpy en el script ONNX difiere del de torch, por lo que la misma semilla produce imagenes distintas entre ambos scripts.
- No se han publicado datos sobre sesgos demograficos, etnicos o de otro tipo; el dominio (sprites de fantasia) limita la exposicion, pero no la elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnticPan/mini-pixel-art
- Repositorio de codigo: https://github.com/AnticPan/mini-pixel-art
- Demo en navegador (WebGPU): https://anticpan.github.io/mini-pixel-art/
- Dataset de entrenamiento: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
