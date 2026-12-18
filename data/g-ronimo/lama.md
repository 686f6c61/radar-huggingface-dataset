# g-ronimo/lama

## Resumen

LaMa (Large Mask inpainting) es un modelo de inpainting de imagenes desarrollado originalmente por Samsung Research, disenado para rellenar regiones enmascaradas de una imagen de forma coherente con el contexto circundante. Esta ficha corresponde a una exportacion a ONNX realizada por el usuario g-ronimo, orientada a inferencia en navegador mediante onnxruntime-web (WebGPU y WASM) y shaders WebGPU personalizados.

El modelo resuelve el problema de eliminar objetos o reconstruir zonas de una imagen a partir de una mascara binaria, manteniendo coherencia visual en resoluciones variables. Su relevancia actual radica en que permite ejecutar inpainting de forma totalmente local y privada en el navegador, sin enviar imagenes a servidores, y con variantes cuantizadas (fp16 e int8) que reducen el tamano del modelo desde 209 MB hasta 61,5 MB.

La exportacion incluye variantes optimizadas para entrada fija de 512x512 con FFT reemplazadas por multiplicaciones de matrices, lo que elimina fallbacks a CPU en WebGPU y acelera la inferencia de forma significativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con bloques FFCResnetBlocks (inpainting) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32, fp16 (weight-only y full compute), int8 (weight-only, per-channel asimetrica UINT8) |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y binario raw (lama_512_native_fp16.bin) |

## Arquitectura y entrenamiento

LaMa es una red de inpainting basada en bloques FFCResnetBlocks (Fast Fourier Convolution ResNet blocks), con una rama espacial local y una rama de convolucion en frecuencia. La arquitectura es robusta a la resolucion: acepta entradas de cualquier tamano multiple de 32 (salvo las variantes `lama_512_*`, que requieren exactamente 512x512). La entrada es un tensor `[1, 4, H, W]` con tres canales RGB (region enmascarada a cero) y un cuarto canal con la mascara binaria; la salida es `[1, 3, H, W]` con la imagen reconstruida.

El entrenamiento original corresponde a Samsung Research (repositorio advimman/lama); esta exportacion no aporta datos sobre el dataset, numero de tokens ni proceso de ajuste. La innovacion tecnica destacable de esta exportacion es la estrategia de cuantizacion: una conversion ingenua a fp16 o INT8 corrompe el modelo porque la rama espacial acumula activaciones muy grandes (los valores `running_var` de BatchNorm alcanzan ~480 000, por encima del maximo de fp16 y fuera del rango INT8). La solucion aplicada es compresion weight-only de los 222 tensores de pesos de convolucion, con nodos de dequantizacion antes de cada Conv y BatchNorm en fp32. Para int8 se usa cuantizacion asimetrica per-channel UINT8, que elimina artefactos presentes en la version simetrica. La variante `lama_512_fp16.onnx` re-parametriza las BatchNorm a escala/desplazamiento y sustituye las FFT por multiplicaciones con matrices DFT 64x64 precalculadas, permitiendo computo completo en fp16 y ejecucion en GPU sin fallbacks a CPU.

## Capacidades

- Inpainting de imagenes: rellena regiones enmascaradas con contenido coherente con el contexto.
- Eliminacion de objetos: borra elementos de una imagen a partir de una mascara binaria.
- Robustez a resolucion: las variantes generales aceptan H y W multiplos de 32; las variantes 512 requieren 512x512 fijo.
- Inferencia en navegador: ejecutable con onnxruntime-web (WebGPU y WASM) y con shaders WebGPU personalizados.
- Multiples niveles de precision: fp32, fp16 e int8 con distintos compromisos de tamano y velocidad.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues (es un modelo exclusivamente de vision para inpainting).

## Casos de uso

- Eliminacion de objetos en el navegador: integracion en una web que permita al usuario subir una foto, pintar una mascara y borrar objetos sin salida de datos al servidor, usando `lama_512_fp16.onnx` con WebGPU.
- Edicion de fotos privada: aplicaciones de retoque que procesan imagenes localmente en el dispositivo, aprovechando que el modelo corre en WASM o WebGPU sin backend remoto.
- Limpieza de marcas de agua o artefactos: reconstruccion de zonas danadas o con ruido en imagenes escaneadas mediante mascaras generadas automaticamente.
- Restauracion de fotografias: relleno de zonas perdidas o rasgadas en fotos antiguas, con la variante fp32 para maxima fidelidad o fp16 para menor huella.
- Procesamiento por lotes en servidor ligero: uso de `lama_512_int8.onnx` en entornos con memoria limitada (contenedores, dispositivos edge) donde el coste de 62 MB es aceptable.
- Prototipado en movil: despliegue en navegadores moviles mediante WASM con la variante int8, que es ~1,8x mas rapida en CPU que la version int8 sin FFT como matmuls.
- Integracion en pipelines de vision por computador: uso como etapa de post-procesado para eliminar detecciones no deseadas (por ejemplo, objetos marcados por un detector) antes de un analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta mediciones de latencia comparativas entre variantes:

| Variante | Tamano | Latencia 512x512 | Entorno | Notas |
|---|---|---|---|---|
| `lama_512_fp16.onnx` | 107 MB | 0,43 s | WebGPU (Mac M-series) | Recomendada con entrada fija 512x512 |
| `lama_fp16.onnx` (weight-only) | 110 MB | 2,18 s | WebGPU (Mac M-series) | Entrada arbitraria |
| `lama_512_int8.onnx` | 62 MB | 1,51 s | CPU/WASM | ~1,8x mas rapida que `lama_int8.onnx` |
| `lama_int8.onnx` (weight-only) | 61,5 MB | 2,69 s | CPU/WASM | Entrada arbitraria |

Calidad: `lama_512_fp16.onnx` no difiere en mas de 50/255 en ningun pixel respecto a fp32; `lama_fp16.onnx` tiene una diferencia maxima de 3-11/255; `lama_512_int8.onnx` produce salida identica a `lama_int8.onnx`.

## Requisitos de hardware

- VRAM/RAM estimada: entre 61,5 MB (int8) y 209 MB (fp32) solo de pesos; el pico de memoria durante la inferencia es mayor por las activaciones, aunque no se especifica en la model card.
- GPU recomendadas: no se indican modelos concretos; la model card cita pruebas en WebGPU sobre Mac con chip M-series. Cualquier GPU con soporte WebGPU puede ejecutar las variantes `lama_512_*`.
- Cabe en GPU consumer: si, con margen amplio, dado el reducido tamano de los pesos.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM), shaders WebGPU personalizados con `lama_512_native_fp16.bin`, y cualquier runtime compatible con ONNX (no se detallan otros en la informacion).
- Latencia y throughput: 0,43 s por inferencia 512x512 en WebGPU (Mac M-series) con `lama_512_fp16.onnx`; 1,51 s en CPU/WASM con `lama_512_int8.onnx`; 2,18 s y 2,69 s respectivamente para las variantes de entrada arbitraria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LaMa (esta exportacion ONNX) | no disponible (repo 0,9 GB) | H, W multiplos de 32 o 512x512 fijo | Apache 2.0 | Hugging Face (g-ronimo/lama) | Exportacion para navegador, cuantizada |
| LaMa original (advimman/lama) | no disponible | Resolucion arbitraria | Apache 2.0 | GitHub | Implementacion de referencia en PyTorch |
| Alternativas de inpainting | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos suficientes para comparar con modelos alternativos de inpainting (por ejemplo, enfoques basados en difusion) en parametros, rendimiento o contexto.

## Limitaciones y advertencias

- Modelo exclusivamente de inpainting: no genera texto, codigo ni mantiene conversaciones; no soporta tool calling ni agentes.
- Las variantes `lama_512_*` exigen entrada exactamente 512x512; para otras resoluciones hay que usar `lama_fp16.onnx` o `lama_int8.onnx`, mas lentas.
- La cuantizacion weight-only mantiene el computo en fp32, por lo que el ahorro de memoria es solo en pesos, no en activaciones.
- Una conversion ingenua a fp16/INT8 corrompe el modelo por los valores altos de `running_var` en BatchNorm; no debe re-cuantizarse sin seguir el esquema documentado.
- Riesgo de artefactos en regiones grandes o con contenido complejo: no se documentan metricas de calidad subjetiva ni tasas de fallo.
- No se especifican sesgos, limitaciones de idioma (no aplica) ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repositorio tiene 0 descargas y 5 likes; es una exportacion de terceros, no la version oficial de Samsung Research.
- No se documenta el pipeline de la tarea en Hugging Face ni el numero de parametros, lo que dificulta estimar requisitos de memoria mas alla del tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/g-ronimo/lama
- Repositorio original de LaMa (Samsung Research): https://github.com/advimman/lama
- Aplicacion wipe.photos: https://wipe.photos
- onnxruntime-web: https://github.com/microsoft/onnxruntime
