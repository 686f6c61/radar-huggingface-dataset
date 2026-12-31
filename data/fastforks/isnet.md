# fastforks/isnet

## Resumen

IS-Net es un modelo de segmentacion de imagenes dicotomica (DIS) y matting orientado a la eliminacion de fondo de alta precision, desarrollado originalmente por Qin et al. (ECCV 2022) y distribuido en este repositorio por el usuario fastforks como tarjeta de modelo sin pesos. La arquitectura es una U²-Net de codificador-decodificador con bloques residuales U, a resolucion de 1024 x 1024 con stem estridado y supervision intermedia.

El repositorio `fastforks/isnet` actua como catalogo: describe las variantes `isnet` (modelo academico entrenado en DIS5K V1.0) e `isnet-general-use` (modelo de proposito general), enlaza a los pesos originales de los autores alojados en Google Drive y verifica su integridad mediante SHA-256. La tarea declarada es matting con salida alpha `[H, W]` en el rango [0, 1], donde 1 corresponde a primer plano.

Su relevancia actual radica en el rendimiento medido sobre GPU consumer: en 1080x1920 con backend `kernels` alcanza 6,79 ms por imagen con 225 MiB de memoria pico asignada, frente a 38,5 ms y 993 MiB del codigo original, lo que lo hace viable para pipelines de eliminacion de fondo en produccion sobre hardware modesto como una RTX 5060 Ti. La licencia es Apache-2.0 y los idiomas no estan especificados, al tratarse de un modelo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net de codificador-decodificador con bloques residuales U, resolucion 1024 x 1024, stem estridado, supervision intermedia |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); tamano de entrada: cualquier H x W >= 32, con relleno a multiplo de 32; probado hasta 3000 x 4000 |
| Tipos de cuantizacion | no disponible; las mediciones usan fp16 (o fp32 donde fp16 no es soportado o no finito) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); DIS5K dispone de terminos de uso propios |
| Formato de pesos | `.pth` (PyTorch); pesos no alojados en el repositorio, descargados desde enlaces de los autores y verificados por SHA-256 |

## Arquitectura y entrenamiento

IS-Net emplea una arquitectura U²-Net, es decir, un codificador-decodificador construido a partir de bloques residuales U anidados, con un stem convolucional estridado y supervisacion intermedia en las etapas del decodificador. El modelo opera a 1024 x 1024 en su configuracion nominal y produce una mascara alpha de la misma resolucion que la entrada, con valores continuos en [0, 1]. La variante `isnet` corresponde al modelo academico entrenado sobre DIS5K V1.0 (conjunto DIS-TR), mientras que `isnet-general-use` es el modelo de los autores optimizado para uso general, cuya composicion de datos de entrenamiento no se detalla en la informacion disponible.

La innovacion principal del proyecto de fastforks no reside en el modelo sino en la implementacion: dos backends (`portable` y `kernels`) que aceleran la inferencia respecto al codigo original. Sobre 1080x1920, `portable` reduce el tiempo de 38,5 ms a 17,6 ms (2,2x) y `kernels` a 6,79 ms (5,7x frente al original y 2,6x frente a `portable`), con memoria pico asignada de 225 MiB frente a 993 MiB. El arranque tambien mejora: la carga pasa de 1,58 s a 0,31 s (`portable`) o 0,64 s (`kernels`), y la primera llamada de 0,41 s a 0,16 s o 0,03 s respectivamente. No se mencionan tecnicas de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Segmentacion dicotomica de imagenes (DIS) y matting: genera una mascara alpha continua de la misma resolucion que la entrada.
- Eliminacion de fondo automatizada: el valor 1 marca primer plano, lo que permite componer directamente sobre nuevos fondos.
- Segmentacion de objetos salientes (salient object segmentation).
- Guiado por trimap en los modelos que lo admiten: canal adicional con regiones fondo / desconocido / primer plano.
- Entrada a cualquier resolucion H x W >= 32, con relleno a multiplo de 32; probado hasta 3000 x 4000 (0,9 GiB pico asignado en fp16).
- Inferencia solo en GPU mediante CUDA y PyTorch; no se documenta soporte de CPU ni de otros aceleradores.
- Dos backends intercambiables (`portable` y `kernels`) con resultados equivalentes en calidad.
- Compatibilidad con `torch.compile` (13,1 ms en 1080x1920) y exportacion a TensorRT fp16 (6,66-6,70 ms).
- Sin capacidades de texto, razonamiento, codigo, tool calling ni agentes: es un modelo puramente de vision.

## Casos de uso

- Eliminacion de fondo en comercio electronico: procesar lotes de fotos de producto con `isnet-general-use` a 1080x1920 o superiores, generando alphas de alta precision en menos de 20 ms por imagen con `portable` y 6,8 ms con `kernels` en una RTX 5060 Ti, lo que permite recortes limpios de bordes finos.
- Edicion fotografica y composicion: extraer sujetos con textura compleja (pelo, tejidos) como capa alpha independiente para recomposicion sobre otros fondos, aprovechando la nocion continua de la mascara frente a una segmentacion binaria.
- Generacion de miniaturas y recortes automaticos en CMS: segmentar el objeto saliente dominante de una imagen para producir thumbnails centrados sin intervencion manual.
- Pipelines de alta resolucion: procesar imagenes de hasta 3000 x 4000 con un pico de 0,9 GiB asignados, apto para fotografia de 12 MP en entornos con VRAM limitada.
- Procesamiento por lotes en servidores modestos: con 225 MiB de memoria pico por inferencia en backend `kernels`, cabe ejecutar varias instancias concurrentes en una unica GPU consumer de 16 GB.
- Integracion en flujos de vision por computador como preprocesado: generar mascaras de primer plano para alimentar etapas posteriores de clasificacion, deteccion o reencuadre automatico.
- Despliegue de baja latencia mediante TensorRT: exportar a ONNX y construir un engine fp16 (aproximadamente 32-34 s de preparacion) para obtener 6,7 ms por imagen en 1080x1920, adecuado para aplicaciones interactivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar como MMLU, HumanEval o GSM8K, al no tratarse de un modelo de lenguaje. Si se aportan metricas de segmentacion y de velocidad:

| Variante | Conjunto | Original fp32 | Portable | Kernels |
|---|---|---|---|---|
| `isnet-general-use` | DIS-VD (235 imagenes, MAE / max F-beta) | 0,0157 / 0,9624 | 0,0157 / 0,9624 | 0,0157 / 0,9624 |
| `isnet` | DIS-VD (235 imagenes, MAE / max F-beta) | 0,0768 / 0,7820 | 0,0768 / 0,7821 | 0,0768 / 0,7821 |

Nota: para `isnet-general-use` sobre DIS-VD existe la advertencia de que el conjunto podria formar parte de los datos de entrenamiento.

Rendimiento en 1080x1920 (RTX 5060 Ti 16 GB, sm_120, fp16):

| Variante | Original | Portable | Kernels | torch.compile | TensorRT fp16 |
|---|---|---|---|---|---|
| `isnet` | 38,5 ms | 17,6 ms | 6,79 ms | 13,1 ms | 6,70 ms |
| `isnet-general-use` | 38,5 ms | 17,6 ms | 6,77 ms | 13,1 ms | 6,66 ms |

Memoria pico asignada / reservada en 1080x1920: original 993 / 1042 MiB; `portable` 502 / 582 MiB; `kernels` 225 / 298 MiB; TensorRT 404 / 436 MiB. En 480x640, `kernels` alcanza 11,9 ms con 472 / 508 MiB.

## Requisitos de hardware

- VRAM estimada: 225 MiB de asignacion pico y 298 MiB reservados por inferencia en 1080x1920 con backend `kernels`; 502 / 582 MiB con `portable`; hasta 0,9 GiB asignados y 1,0 GiB reservados en entradas de 3000 x 4000.
- GPU recomendadas: todas las mediciones se realizaron en NVIDIA GeForce RTX 5060 Ti 16 GB (sm_120). No se publican mediciones en A100 ni H100.
- Cabe holgadamente en GPU consumer de gama media e incluso baja, dado el consumo de alrededor de 0,3 a 1 GiB por inferencia.
- Opciones de despliegue: libreria `fastforks` con backend `portable` o `kernels`; PyTorch con `torch.compile`; exportacion a ONNX y TensorRT; el repositorio tambien menciona kernels para el backend `kernels` en `fastforks/kernel-libs`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 6,79 ms (kernels) o 17,6 ms (portable) por imagen de 1080x1920 a fp16 en una RTX 5060 Ti. Tiempos de preparacion: 33,8 s para `torch.compile` (primera llamada en frio) y 34,4 s para ONNX + build de engine TensorRT. Carga del modelo: 0,31 s (`portable`) o 0,64 s (`kernels`).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Rendimiento documentado aqui |
|---|---|---|---|---|
| IS-Net (`isnet`, fastforks) | U²-Net DIS/matting, 1024 x 1024 | H x W >= 32, multiplo de 32; hasta 3000 x 4000 | Apache-2.0 | MAE 0,0768 / F-beta 0,7821 en DIS-VD; 6,79 ms en 1080x1920 |
| IS-Net (`isnet-general-use`, fastforks) | Igual, modelo de proposito general | Igual | Apache-2.0 | MAE 0,0157 / F-beta 0,9624 en DIS-VD (posible fuga de entrenamiento) |
| BiRefNet | Segmentacion de alta resolucion; solo se cita su protocolo de evaluacion | no disponible | no disponible | no disponible en esta informacion |
| Otros modelos de matting (rembg, trimap-guided) | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar directamente las dos variantes incluidas en el repositorio; la unica referencia externa es BiRefNet, del que unicamente se menciona que su protocolo de evaluacion (FE-beta con beta² = 0,3 sobre 256 umbrales) es el adoptado en las mediciones.

## Limitaciones y advertencias

- El repositorio es solo una tarjeta de modelo: no contiene pesos. Los pesos se descargan de enlaces de Google Drive externos y se verifican por SHA-256; la disponibilidad depende de terceros.
- Los numeros de `isnet-general-use` sobre DIS-VD pueden estar contaminados por fuga de datos de entrenamiento, segun advierte la propia documentacion; no deben tomarse como metricas limpias de generalizacion.
- La variante academica `isnet` obtiene un rendimiento notablemente menor en DIS-VD (MAE 0,0768 frente a 0,0157), lo que sugiere una menor robustez fuera de su dominio de entrenamiento.
- El paquete se describe como de uso en investigacion; aunque la licencia del codigo y de los pesos es Apache-2.0, el conjunto DIS5K tiene sus propios terminos de uso que conviene revisar antes de cualquier otro uso.
- El proyecto se etiqueta como "experimental" (Tier: experimental), por lo que no debe considerarse una implementacion estabilizada para produccion critica.
- Solo se documenta ejecucion en GPU CUDA con PyTorch; no hay soporte declarado para CPU ni para aceleradores de otros fabricantes.
- No se especifican datos de sesgo, alucinacion ni soporte multilingue porque el modelo es puramente de vision.
- La composicion del dataset de entrenamiento de `isnet-general-use` no se nombra; se indica unicamente que esta "optimizado para uso general".
- Las mediciones de velocidad corresponden a un unico entorno (RTX 5060 Ti 16 GB, torch 2.14.1+cu130, fastforks 45a5c91f, 2026-11-13); los rendimientos en otras GPU no estan documentados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/isnet
- Codigo de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Tarjeta de cada variante (`card.toml`): https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/isnet/card.toml
- Documentacion de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Codigo original de DIS (IS-Net) en el commit citado: https://github.com/xuebinqin/DIS/tree/b6764e20381f
- Licencia del proyecto original: https://github.com/xuebinqin/DIS/blob/b6764e20381f6f42a70f83fa3324181529ed1403/LICENSE.md
- README del proyecto original: https://github.com/xuebinqin/DIS/blob/b6764e20381f6f42a70f83fa3324181529ed1403/README.md
- Pesos `isnet.pth` (enlace de los autores, Google Drive): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1klUkUnQFAxPdFu9XE3Vhnn-e72CVz6oM
- Pesos `isnet-general-use.pth` (enlace de los autores, Google Drive): https://drive.usercontent.google.com/download?export=download&confirm=t&id=1XHIzgTzY5BQHw140EDIgwIb53K659ENH
