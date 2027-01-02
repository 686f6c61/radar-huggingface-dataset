# AXERA-TECH/MiniMax-H3-Image-AX8860

## Resumen

MiniMax-H3-Image-AX8860 es un paquete de pesos e inferencia precompilada por AXERA-TECH para ejecutar el modelo de generacion de imagenes MiniMax-H3-Image (base Comfy-Org/MiniMax-H3-Image) integramente sobre la NPU AX8860, sin depender de GPU ni de frameworks de Python en tiempo de ejecucion. Incluye el codificador de texto (Qwen3-VL-32B truncado a 50 capas), el DiT de 50 bloques, el VAE de imagen y el codificador visual de imagenes de referencia, todos compilados como programas AXModel y cuantizados en NVFP4 en sus capas lineales.

El modelo resuelve dos tareas: generacion texto-a-imagen con resoluciones desde 256 px hasta unos 16,7 megapixeles (4096x4096, 6272x2688) y edicion con 1-3 imagenes de referencia de relacion 1:1 a 3:1. La inferencia usa muestreo destilado de 6 pasos Euler sin CFG, lo que reduce el coste frente a difusion convencional, y admite LoRA dinamico encadenable sin recargar el modelo base.

Es relevante porque demuestra que un modelo de difusion de gran tamano puede ejecutarse en un SoC con NPU de 4 nucleos y alrededor de 32 GB de memoria combinada: 1024x1024 en 6,1 s y 4096x4096 en 155,1 s en modo常驻 (con 84,1 s usando la aceleracion opcional de imagen grande). El repositorio ocupa 33,5 GB y las descargas acumuladas son 367 a fecha de la ultima actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 bloques con codificador de texto Qwen3-VL-32B (primeras 50 capas), ViT de 27 capas y VAE de imagen 2D ViT de 24 capas |
| Parametros totales | no disponible (no se declara el recuento total; el repo pesa 33,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens de texto; secuencia maxima 16896 para texto-a-imagen y 20480 para edicion (texto + salida + referencia) |
| Tipos de cuantizacion | NVFP4 en lineales de DiT y del codificador de texto (E2M1 con escala E4M3 por bloque de 16 y un global FP32); bf16 en normas, embeddings, AdaLN, cabezas PDD, ViT y VAE |
| Idiomas soportados | no disponibles (no declarados; el codificador de texto es `Qwen3-VL` y la documentacion de uso esta en chino e ingles) |
| Licencia | no disponible (la model card se trunca en el apartado de licencia) |
| Formato de pesos | safetensors; los tensores NVFP4 se almacenan como `uint8` (dos valores E2M1 por byte) mas escalas; pesos compilados en AXModel dentro de `axmodels/` |

Datos adicionales de arquitectura recogidos en la model card:

| Componente | Dimensiones |
|---|---|
| DiT | 50 capas, hidden 5376, 56 cabezas x 128, FFN 14336, patch 1x2x2 |
| Codificador de texto | Qwen3-VL-32B, primeras 50 capas, salida del estado no normalizado de la capa 50; las referencias se inyectan via ViT |
| Codificador visual | Qwen3-VL ViT, 27 capas, hidden 1152, patch 16, 64 parches en el lado corto |
| VAE de imagen | 2D ViT, 24 capas, 16 cabezas x 64, anchura 1024, latent de 24 canales, reduccion 16x, tiles de 256 px |
| Muestreo | 6 pasos Euler, sigma 1,0 a 0,0, sin CFG |

## Arquitectura y entrenamiento

La pieza central es un DiT de 50 bloques con ancho 5376, 56 cabezas de atencion de dimension 128 y FFN de 14336, con parche temporal-espacial de 1x2x2. El condicionamiento de texto se obtiene de las primeras 50 capas del codificador Qwen3-VL-32B, usando el estado oculto no normalizado de la capa 50; en modo edicion, las caracteristicas de las imagenes de referencia se inyectan a traves de un ViT de 27 capas (hidden 1152, patch 16). El VAE es un ViT bidimensional de 24 capas con latent de 24 canales y reduccion espacial de 16x, con codificacion y decodificacion por tiles de 256 px. La generacion se realiza con un muestreo destilado de 6 pasos Euler sin CFG, con presupuestos AdaLN especificos de 6 pasos para texto-a-imagen y para edicion.

No se publican en la informacion disponible detalles del conjunto de entrenamiento: no hay numero de tokens o imagenes, composicion del dataset, ni si se emplearon RLHF, DPO u otras fases de alineacion. Lo que si se documenta es el proceso de destilacion a 6 pasos y la compatibilidad con LoRA en formato diffusers/PEFT, ComfyUI y kohya, encadenables y aplicables tanto a texto-a-imagen como a edicion. En la implementacion para AX8860, las capas lineales del DiT y del codificador de texto se cuantizan a NVFP4 (dos valores E2M1 por byte, escala E4M3 por bloque de 16 elementos y una escala global FP32), mientras que normas, embeddings, AdaLN, cabezas PDD, VAE y ViT permanecen en bf16. Tambien se ofrecen kernels especificos por rango de LoRA (rank 64 y rank 128, con truncado por SVD por encima de 128) y una etapa opcional de refinamiento de imagen grande que genera a mitad de resolucion y aplica 1 o 2 pasos adicionales a la resolucion objetivo.

## Capacidades

- Generacion texto-a-imagen con anchura y altura multiplos de 32, desde 256 px y hasta aproximadamente 16,7 megapixeles (4096x4096, 6272x2688).
- Edicion de imagen condicionada por 1-3 imagenes de referencia con relaciones de aspecto de 1:1 a 3:1 y resolucion de salida arbitraria de hasta 4096x4096.
- Composicion basada en varias referencias, indicando explicitamente cada imagen en el prompt.
- LoRA dinamico: carga y combinacion de multiples LoRA sin recargar el modelo base; primera compilacion de la combinacion cacheada (unos 4 s) y despues sin coste de construccion.
- Aceleracion opcional de imagen grande: generacion a mitad de resolucion seguida de 1 o 2 pasos adicionales, solo para texto-a-imagen y con salidas de al menos 3 megapixeles.
- Modo de baja memoria (`--memory low`) para placas con 32 GB combinados entre memoria de NPU y memoria del sistema.
- Interfaz de servicio HTTP compatible con OpenAI Images y con A1111, ademas de linea de comandos y pagina web, mediante el binario `axdiffusion.cpp`.
- Muestreo rapido de 6 pasos sin CFG integrado en la distribucion.

## Casos de uso

- Generacion de ilustraciones a resolucion de impresion: con 4096x4096 en 155,1 s (84,1 s con aceleracion) sobre un SoC, el modelo sirve para producir arte final a 16,7 MP en dispositivos de borde sin GPU, por ejemplo en cabinas de impresion o quioscos de diseno.
- Edicion fotografica asistida en dispositivo: con soporte de 1-3 imagenes de referencia y salida de hasta 4096x4096, se pueden realzar o recomponer fotos indicando en el prompt que imagen aporta cada elemento; la primera edicion 1024x1024 tarda 19,6 s con una referencia 1:1.
- Prototipado de producto y variaciones de diseno: el encadenado de LoRA sin recargar el modelo permite aplicar estilos o identidades de marca de forma dinamica, con un sobrecoste del 3-6% en el DiT para rank 64.
- Servicio de imagen como API compatible con OpenAI Images: el binario incluye un servidor HTTP que puede sustituir llamadas a APIs en la nube en entornos cerrados, con latencias de 6,1 s a 1024x1024 y 24,7 s a 2048x2048.
- Automatizacion de contenidos para comercio electronico: generacion de fondos y variantes de producto a partir de una o varias fotos de referencia, con resoluciones flexibles y control de relacion de aspecto en la salida.
- Despliegue en placas de borde con memoria limitada: con `--memory low` y 24 GB de CMM mas 8 GB de memoria del sistema, el consumo total pico es de unos 22-25 GiB y se pueden producir imagenes de 4096x4096 en 159 s, lo que permite integrarlo en dispositivos empotrados o industriales.
- Pipelines de generacion en lote con LoRA precompilados: al quedar la combinacion de LoRA cacheada tras el primer uso, los lotes sucesivos con la misma configuracion no pagan coste de construccion, algo util en procesos de render por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos disponibles son mediciones de inferencia sobre la NPU AX8860 (SDK 0.6.0, 4 nucleos, 6 pasos, una imagen por peticion):

Texto-a-imagen (tiempo total por imagen, incluye codificacion de texto, DiT de 6 pasos, decodificacion VAE y PNG):

| Resolucion | Total | DiT 6 pasos | VAE |
|---|---|---|---|
| 512x512 | 2,4 s | 1,9 s | 0,36 s |
| 1024x1024 | 6,1 s | 5,3 s | 0,65 s |
| 1376x768 | 6,2 s | 5,2 s | 0,82 s |
| 1440x1440 | 10,5 s | 8,6 s | 1,8 s |
| 2048x2048 | 24,7 s | 21,4 s | 3,2 s |
| 2720x1536 | 24,4 s | 21,4 s | 2,9 s |
| 3840x2176 | 61,5 s | 55,6 s | 5,7 s |
| 3072x3072 | 72,0 s | 65,2 s | 6,5 s |
| 4096x4096 | 155,1 s | 143,5 s | 11,3 s |
| 1024x1024 + LoRA (rank <= 64) | 6,5 s | 5,7 s | 0,64 s |
| 2048x2048 + LoRA (rank <= 64) | 26,3 s | 23,0 s | 3,1 s |

Aceleracion opcional de imagen grande (solo texto-a-imagen, salida >= 3 MP):

| Tamano | Directo | +1 paso | +2 pasos |
|---|---|---|---|
| 2048x2048 | 24,7 s | 18,7 s | 22,4 s |
| 2720x1536 | 24,4 s | 18,8 s | 22,5 s |
| 4096x4096 | 155,1 s | 84,1 s | 107,9 s |

Edicion con imagenes de referencia (total por imagen, incluye codificacion visual y VAE de la referencia):

| Salida / referencia | Total | DiT 6 pasos |
|---|---|---|
| 1024x1024, 1 referencia 1:1 | 19,6 s | 15,5 s |
| 1024x1024, 1 referencia 4:3 | 24,6 s | 18,3 s |
| 1024x1024, 1 referencia 16:9 | 33,0 s | 24,4 s |
| 1024x1024, 2 referencias 1:1 | 35,2 s | 27,7 s |
| 2048x2048, 1 referencia 1:1 | 42,3 s | 35,7 s |
| 3840x2176, 1 referencia 16:9 | 104,2 s | 90,5 s |
| 4096x4096, 1 referencia 1:1 | 202,0 s | 186,7 s |

Modo de baja memoria con pesos en NVMe (SDK V0.13.1, `--cmm-limit 22`, pico de memoria del sistema completo):

| Tarea | Baja memoria | Modo常驻 | Pico total |
|---|---|---|---|
| Texto-a-imagen 1024x1024 | 10,2 s (5,8 s con el mismo prompt) | 6,0 s | 22,3 GiB |
| Texto-a-imagen 2048x2048 | 28,7 s | 24,9 s | 22,3 GiB |
| Texto-a-imagen 4096x4096 | 159 s | 156 s | 22,7 GiB |
| Edicion 1024x1024, 1 referencia | 23,6 s | 19,6 s | 22,6 GiB |
| Edicion 1024x1024, 3 referencias | 73 s | 70 s | 22,9 GiB |
| Texto-a-imagen 1024x1024 + LoRA | 30,3 s | no disponible | 24,4 GiB |

## Requisitos de hardware

- Plataforma objetivo: NPU AX8860 (4 nucleos), SDK 0.6.0 para las cifras de rendimiento; las cifras de baja memoria se midieron con SDK V0.13.1. No se documenta ejecucion en GPU.
- Memoria de NPU: alrededor de 27 GiB ocupados tras el arranque (carga completa de pesos en unos 23 s); picos de 27,3 GiB a 1024x1024 hasta 29,3 GiB a 4096x4096 en texto-a-imagen, y de 29,3 GiB a 31,3 GiB en edicion.
- Modo de baja memoria: placa con 32 GB entre memoria de NPU (CMM) y memoria del sistema; se recomienda 24 GB de CMM mas 8 GB de sistema. CMM minimo 16 GB permite generar a 4096x4096, con unos 13-14 s a 1024x1024 al cambiar el prompt; con LoRA se estima un minimo de 18 GB.
- Almacenamiento: los pesos (33,5 GB) deben residir en NVMe, porque en modo de baja memoria cada cambio de prompt implica releer parte del codificador de texto.
- Limitacion de memoria por peticion: si una resolucion no cabe, la peticion devuelve error indicando cuanta memoria necesita.
- Opciones de despliegue: binarios C++ `axdiffusion-cli` y `axdiffusion-server` (servicio HTTP compatible con OpenAI Images y A1111, ademas de interfaz web), con soporte de `--memory low` y `--cmm-limit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 2,4 s por imagen a 512x512 y 6,1 s a 1024x1024 en el mismo proceso del servidor (prompt de unos 20 tokens); en modo de baja memoria la primera peticion con un prompt nuevo tarda 10,2 s a 1024x1024 y 5,8 s si el prompt coincide con el anterior. No se publica throughput agregado multi-peticion.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia estructural dentro de la misma familia, la unica alternativa documentada es el modelo base sin cuantizar:

| Modelo | Formato | Cuantizacion | Ejecucion | Licencia |
|---|---|---|---|---|
| MiniMax-H3-Image-AX8860 (este) | safetensors + AXModel compilado | NVFP4 en lineales de DiT y texto, bf16 en el resto | NPU AX8860, binarios C++ `axdiffusion.cpp` | no disponible |
| Comfy-Org/MiniMax-H3-Image (base) | safetensors | no disponible | flujo ComfyUI/diffusers, requiere GPU o CPU de alto rendimiento | no disponible |

No hay datos de rendimiento comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia del modelo aparece truncada en la model card ("本模型文件遵循 MiniMax-H3-Image..."); no se puede confirmar si el uso comercial esta permitido ni bajo que condiciones. Verificar antes de cualquier despliegue productivo.
- No se declaran idiomas soportados; la calidad multilingue del condicionamiento de texto no esta documentada.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad o contenido; el riesgo de alucinacion visual y de sesgos de representacion no esta cuantificado.
- La inferencia sobre NPU no es determinista bit a bit: ejecuciones repetidas con la misma entrada pueden diferir en detalles finos, lo que descarta comparaciones pixel a pixel.
- Restricciones de resolucion: anchura y altura deben ser multiplos de 32; la secuencia (tokens de texto mas ancho/32 x alto/32) no puede superar 16896 en texto-a-imagen ni 20480 en edicion.
- La aceleracion de imagen grande solo funciona en texto-a-imagen, requiere al menos 3 megapixeles de salida y reduce el detalle; con 2 pasos extra puede aparecer ruido tipo pecas en la piel de retratos.
- Las cifras de rendimiento dependen de la plataforma y del SDK (0.6.0 frente a V0.13.1); las de baja memoria asumen pesos en NVMe.
- En edicion con LoRA el DiT se encarece un 3-6% (rank <= 64) o un 14% (rank <= 128).
- La primera edicion de un proceso tiene unos 6 s adicionales de carga de kernels; la primera combinacion de LoRA tarda unos 4 s en construirse y cachearse.
- Coste de cambio de prompt en modo de baja memoria: implica lectura de disco del codificador de texto, por lo que almacenamiento lento degrada la latencia.
- La cuantizacion NVFP4 afecta unicamente a las capas lineales; no se documenta la perdida de calidad frente al modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/MiniMax-H3-Image-AX8860
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Repositorio del motor de inferencia: https://github.com/AXERA-TECH/axdiffusion.cpp
- Organizacion en Hugging Face: https://huggingface.co/AXERA-TECH
- Organizacion en GitHub: https://github.com/AXERA-TECH
