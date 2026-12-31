# beayon/tiny-koharu

## Resumen

tiny-koharu es una familia de cinco clasificadores de imagen cuantizados en INT8, desarrollados por beayon (repositorio GitHub beatbox4108/tiny-koharu), que puntúan ilustraciones de anime 2D y páginas de manga monocromo en una escala continua de NSFW de 0,0 a 1,0 (g: 0,0; s: 0,3; q: 0,7; e: 1,0). El objetivo es la moderación de contenido en el edge: modelos de entre 1.981 y 120.577 parámetros que caben en ficheros de 1,85 KB a 118 KB y se ejecutan con motores sin dependencias en C, WebAssembly SIMD128 y CUDA puro, además de en formato ONNX de extremo a extremo.

La relevancia del proyecto está en la relación tamaño/precisión: el modelo más grande, tiny-koharu-120k (117,8 KB), conserva el 99,3 % del ROC-AUC `g` frente a `e` (0,9933) del profesor SwinV2 de 398,9 MB y 65,9 millones de parámetros, es decir, es 3.467 veces más pequeño. El modelo más pequeño, tiny-koharu-e2k, ocupa 2,0 KB de pesos y un WebAssembly autocontenido de 14,6 KB, lo que permite filtrar imágenes en el navegador o en dispositivos con recursos mínimos antes de escalar casos dudosos a modelos mayores o revisión humana.

La arquitectura es una red neuronal convolucional o perceptrón multicapa muy comprimida (11 capas según la descripción del kernel CUDA) entrenada mediante destilación de conocimiento desde el profesor deepghs/anime_dbrating sobre los datasets deepghs/danbooru2024 y deepghs/danbooru2024-webp-4Mpixel. La licencia es MIT y los idiomas declarados son inglés y japonés, aunque al ser un clasificador de imagen el idioma no condiciona la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal cuantizada INT8 de 11 capas (detalles de capas no disponibles), destilada de un profesor SwinV2 |
| Parametros totales | Familia de 5 variantes: 1.981 (e2k), 1.837 (e2k-comic), 8.001 (e8k), 29.377 (30k) y 120.577 (120k) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imagen); entrada de 128×128 (e2k, e2k-comic, e8k) o 256×256 (30k, 120k) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles y japones (declarados; irrelevante para clasificacion de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (extremo a extremo), `.tkh2`, WebAssembly SIMD128 y motor C/CUDA |

## Arquitectura y entrenamiento

La familia tiny-koharu está formada por cinco redes cuantizadas a INT8 de muy baja capacidad, con 11 capas según la descripción del kernel CUDA fusionado. Las variantes e2k y e2k-comic procesan entradas de 128×128 píxeles; la variante e2k-comic es especialista en manga monocromo y trabaja solo con el canal Y (1 canal). Las variantes e8k (128×128), 30k y 120k (256×256) escalan progresivamente en parámetros y resolución de entrada.

El entrenamiento se basa en destilación de conocimiento desde el profesor deepghs/anime_dbrating (SwinV2, 398,9 MB, 65,9 millones de parámetros, 448×448), usando los datasets deepghs/danbooru2024 y deepghs/danbooru2024-webp-4Mpixel. La conversión RGB a YCbCr BT.601 con aproximación entera (`>> 8`, sin división) y la función Sigmoid están integradas tanto en los motores C, Wasm y CUDA como dentro de cada grafo ONNX, de modo que no hay discrepancia de preprocesado entre backends. La paridad numérica entre ONNX, DLL en C, Wasm y CUDA puro está verificada con una diferencia máxima de 4,2e-7.

## Capacidades

- Clasificación de imágenes de anime 2D y manga monocromo en una escala continua NSFW de 0,0 a 1,0.
- Detección de contenido explícito con umbral configurable (por ejemplo, safe-pass con score < 0,20).
- Especialización en manga monocromo mediante la variante e2k-comic (entrada de 1 canal Y).
- Inferencia en múltiples backends: ONNX Runtime, DLL en C, WebAssembly SIMD128 y CUDA puro.
- Ejecución sin dependencias en navegador (Wasm autocontenido de 14,5 a 130 KB) y en entornos bare-metal Linux (binario estático musl como PID 1).
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de agente; es exclusivamente un clasificador de imagen.

## Casos de uso

- Moderación en el navegador: el modelo e2k en WebAssembly (14,6 KB) puede ejecutarse en el cliente para filtrar imágenes subidas por usuarios antes de enviarlas al servidor, reduciendo coste y latencia de red.
- Pre-filtro en pipelines de moderación a gran escala: con 151.852 imágenes por segundo en CPU bare-metal (e2k-comic, multihilo), sirve como primera etapa que descarta contenido claramente seguro y escala solo los casos dudosos a modelos mayores.
- Moderación de plataformas de manga y cómics: la variante e2k-comic, especializada en páginas monocromo con entrada Y-only, detecta contenido NSFW en escaneos de manga con un AUC `g` frente a `e` de 0,9158.
- Clasificación de datasets de ilustraciones: permite etiquetar automáticamente colecciones de danbooru o similares con una puntuación continua, útil para curación de datos de entrenamiento.
- Despliegue en dispositivos edge sin GPU: los modelos de 2 a 118 KB caben en microcontroladores o entornos embebidos con presupuesto de memoria mínimo, ejecutando inferencia en CPU a 0,06–6,62 ms por imagen.
- Moderación en tiempo real en aplicaciones de chat o foros: con 322.290 imágenes por segundo en RTX 4070 (e2k, kernel CUDA puro), se puede moderar cada imagen adjunta en milisegundos sin cuello de botella.
- Filtrado en CDN o proxies: el binario C estático (tiny_koharu.dll o ELF musl) puede integrarse en servicios de borde para bloquear contenido explícito antes de servirlo.

## Benchmarks y rendimiento

Evaluación sobre splits de test retenidos de deepghs/danbooru2024 (parts 0000 y 0050): 14.804 ilustraciones de anime en color y 604 páginas de manga monocromo real.

| Modelo | Parametros | Color Test (14.804): MAE / AUC(`g`vs`e`) / `e<0.2` | Manga Test (604): AUC(`g`vs`e`) / NSFW AUC / `e<0.5` |
|---|---:|---|---|
| tiny-koharu-e2k | 1.981 | 0,1699 / 0,9505 / 0,39 % | 0,9106 / 0,750 / 23,1 % |
| tiny-koharu-e2k-comic | 1.837 | — | 0,9158 / 0,808 / 34,6 % |
| tiny-koharu-e8k | 8.001 | 0,1528 / 0,9733 / 0,50 % | 0,9484 / 0,818 / 23,1 % |
| tiny-koharu-30k | 29.377 | 0,1351 / 0,9865 / 0,63 % | 0,9794 / 0,838 / 11,5 % |
| tiny-koharu-120k | 120.577 | 0,1240 / 0,9933 / 0,16 % | 0,9758 / 0,850 / 3,8 % |

Referencia del profesor deepghs/anime_dbrating (SwinV2, 398,9 MB, 65,9 millones de parámetros, 448×448): AUC `g` frente a `e` de referencia 0,9933, igualada por tiny-koharu-120k con 1/3.467 del tamaño.

Rendimiento medido en Intel Core i7-14700F y NVIDIA GeForce RTX 4070 (extremo a extremo, incluyendo conversión RGB uint8 a YCbCr):

| Modelo | Wasm-1T (V8 SIMD128) | C-1T / 16T (Windows) | Bare-Metal Linux (1T / multihilo) | RTX 4070 CUDA (kernel / extremo a extremo) |
|---|---:|---:|---:|---:|
| e2k-comic | 0,27 ms (3.646/s) | 0,16 ms / 24.927/s | 0,06 ms (16.215/s) / 151.852/s | 481.710/s / 231.898/s |
| e2k | 0,50 ms (2.000/s) | 0,26 ms / 21.959/s | 0,11 ms (9.494/s) / 110.336/s | 322.290/s / 186.331/s |
| e8k | 1,12 ms (891/s) | 0,63 ms / 11.922/s | 0,25 ms (4.049/s) / 44.240/s | 124.609/s / 98.461/s |
| 30k | 10,29 ms (97/s) | 6,18 ms / 1.378/s | 2,23 ms (448/s) / 3.696/s | 4.923/s / 4.706/s |
| 120k | 28,68 ms (35/s) | 18,39 ms / 431/s | 6,62 ms (151/s) / 1.116/s | 1.315/s / 1.300/s |

## Requisitos de hardware

- VRAM estimada: prácticamente nula; los pesos INT8 ocupan entre 1,85 KB y 118 KB, por lo que caben en cualquier GPU, CPU o incluso memoria de microcontrolador.
- GPU recomendadas: no requiere GPU; con RTX 4070 se alcanzan 1.300–231.898 imágenes por segundo según variante. Cualquier GPU NVIDIA con CUDA es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU sin aceleración.
- Opciones de despliegue: ONNX Runtime (Python, C#, etc.), DLL en C (tiny_koharu.dll), WebAssembly SIMD128 (navegador), binario estático Linux musl (PID 1), kernel CUDA puro sin PyTorch ni cuDNN.
- Latencia y throughput: desde 0,06 ms por imagen (e2k-comic en CPU bare-metal) hasta 28,68 ms (120k en Wasm); en RTX 4070, de 1.300 a 481.710 imágenes por segundo según variante y modo (kernel solo o extremo a extremo).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AUC(`g`vs`e`) color | Tamano pesos | Licencia |
|---|---:|---|---:|---:|---|
| tiny-koharu-120k | 120.577 | 256×256 | 0,9933 | 117,8 KB | MIT |
| tiny-koharu-30k | 29.377 | 256×256 | 0,9865 | 28,7 KB | MIT |
| tiny-koharu-e2k | 1.981 | 128×128 | 0,9505 | 2,0 KB | MIT |
| Profesor deepghs/anime_dbrating (SwinV2) | 65,9 M | 448×448 | 0,9933 (referencia) | 398,9 MB | No disponible en la informacion |

El profesor SwinV2 es el único comparable directo documentado; no se han proporcionado otros clasificadores NSFW de anime para comparar.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos o falsos negativos en imágenes ambiguas; el umbral debe calibrarse según el caso de uso.
- Sesgos conocidos: entrenado con datos de danbooru, por lo que su dominio son ilustraciones de anime y manga; el rendimiento fuera de ese dominio no está documentado.
- Limitaciones de contexto o idioma: no aplica contexto textual; la variante e2k-comic solo procesa el canal Y, por lo que no distingue información de color en manga.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no se han documentado restricciones adicionales.
- Caveats para producción: el modelo e2k tiene un 0,39 % de fugas de contenido explícito con umbral safe-pass < 0,20 y un 23,1 % de casos con `e<0,5` en manga; para moderación crítica conviene usar 30k o 120k y escalar casos dudosos a revisión humana. Los datos de benchmarks provienen de splits de danbooru y pueden no generalizar a otros estilos o dominios.

## Enlaces

- Hugging Face: https://huggingface.co/beayon/tiny-koharu
- Repositorio GitHub: https://github.com/beatbox4108/tiny-koharu
- Demo en navegador (Wasm): https://beatbox4108.github.io/tiny-koharu/demo.html
- Profesor deepghs/anime_dbrating: https://huggingface.co/deepghs/anime_dbrating
- Dataset deepghs/danbooru2024: https://huggingface.co/datasets/deepghs/danbooru2024
- Dataset deepghs/danbooru2024-webp-4Mpixel: https://huggingface.co/datasets/deepghs/danbooru2024-webp-4Mpixel
