# Elorenzojr/Tensor-Pascal-Image

## Resumen

Tensor Pascal Image es una release de codigo fuente (no de pesos) publicada por Tensor Games que adapta stable-diffusion.cpp y su libreria ggml para acelerar modelos actuales de generacion de imagenes sobre tarjetas NVIDIA Tesla P100 de arquitectura Pascal (sm_60). La motivacion es concreta: la P100 carece de instruccion de producto entero con enteros, de modo que los modelos cuantizados en 4 y 8 bits caian en una emulacion lenta; este fork ejecuta esos productos en la aritmetica FP16 rapida de la tarjeta y permite que dos P100 calculen conjuntamente la misma imagen.

El proyecto se identifica con el build `pascal-image-v1.0`, se distribuye bajo licencia MIT y se apoya en el trabajo previo del fork Kmic-68/llama.cpp, del que incorpora los kernels "fold" en FP16 y su codigo maquina. Sobre esa base, Tensor Games anade productos INT8 exactos en FP16 con guarda de exactitud en tiempo de ejecucion, el reparto de una imagen entre dos tarjetas, el intercambio de filas K/V de 8 bits solapado con el computo y la conexion de los kernels fold con pesos INT8 y W4A8.

La relevancia practica es acotada pero clara: equipos con P100 de 16 GB (muy abundantes en infraestructura heredada) pueden reducir de 304 a 66,3 segundos por imagen de 960x1216 en MiniMax-H3-Image W4A8 con el modo de dos tarjetas, frente al stock de stable-diffusion.cpp. Al tratarse de una release de codigo, el repositorio tiene tamano 0.0 GB y no contiene binarios ni pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: es un parche de kernels sobre stable-diffusion.cpp/ggml para modelos de difusion de imagen (MiniMax-H3-Image, Qwen-Image 2.1 Turbo) |
| Parametros totales | no disponible (el repositorio no incluye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8, W4A8; productos ejecutados en FP16 exacto con guarda de exactitud |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no incluye pesos; los modelos soportados se usan en `.safetensors` con GGUF/ggml como backend de ejecucion |

## Arquitectura y entrenamiento

Tensor Pascal Image no entrena ningun modelo. Es un conjunto de parches para leejet/stable-diffusion.cpp (commit upstream `da36a8e`) y su ggml (commit `9bad7ce3328d8e28bf989c8589cbcf82eb9fa429`) que modifica la ruta de computo de productos matriciales y atencion en CUDA para `sm_60`. Dado que Pascal no dispone de instrucciones DP4A/IMMA, los productos cuantizados de 4 y 8 bits se emulaban; este fork los reorienta a FP16. Los kernels "fold" de matrix product y de atencion, incluido su codigo maquina colocado a mano, proceden del fork Kmic-68/llama.cpp y Tensor Games los porta y adapta a stable-diffusion.cpp.

Las aportaciones propias del autor son: productos INT8 exactos en FP16 con una guarda de exactitud en tiempo de ejecucion y un modo de comprobacion; el reparto en dos tarjetas de una misma imagen; el intercambio de filas K/V de 8 bits solapado con el computo; y la integracion de los kernels fold con pesos INT8 y W4A8. El modo de dos tarjetas esta disenado especificamente para MiniMax-H3-Image, mientras que el producto INT8 beneficia a pesos INT8 y W4A8 en general y el kernel de atencion a cualquier modelo con formas compatibles.

## Capacidades

- Aceleracion en CUDA de productos matriciales cuantizados (INT8 y W4A8) sobre Tesla P100 mediante FP16 en lugar de emulacion.
- Ejecucion distribuida en dos P100 de una misma generacion de imagen (reparto del trabajo entre tarjetas).
- Kernel de atencion Pascal ("fold attention") aplicable a modelos de difusion con formas compatibles.
- Intercambio de filas K/V en 8 bits solapado con el computo entre las dos tarjetas.
- Modo de comprobacion y guarda de exactitud para validar los productos INT8 ejecutados en FP16.
- Generacion de imagenes condicionada por texto via stable-diffusion.cpp (`sd-cli`, `--diffusion-fa`, muestreo euler, sigmas especificos del modelo).
- Soporte multi-GPU (2x P100) para el modelo MiniMax-H3-Image.
- No es un modelo generativo en si: no ofrece tool calling, agentes, razonamiento multilingue ni modalidades de texto/audio.

## Casos de uso

- Inferencia de MiniMax-H3-Image en flotas heredadas de P100: permite generar imagenes 960x1216 en 66,3 s con dos P100 frente a 304 s con el stock de stable-diffusion.cpp, sin necesidad de renovar hardware.
- Prototipado y desarrollo de aplicaciones creativas en entornos academicos: universidades y laboratorios con servidores P100 pueden ejecutar modelos de difusion modernos con una sola tarjeta y una reduccion de ~40 % en tiempo por imagen (180,5 s frente a 304 s con productos FP16 exactos).
- Servicios de generacion de imagenes por lotes en instalaciones con tarjetas Pascal: el reparto de una misma imagen entre dos P100 permite optimizar el uso de servidores con GPU antiguas que no admiten CUDA 13.
- Validacion de cuantizacion W4A8 e INT8 en produccion: el modo de comprobacion y la guarda de exactitud permiten verificar que las imagenes generadas coinciden bit a bit con la referencia FP16 antes de pasar al modo rapido con PSNR de 36,5 a 39,1 dB.
- Integracion en pipelines locales de generacion de imagen con `sd-cli`: el fork mantiene la interfaz de linea de comandos de stable-diffusion.cpp, por lo que se puede invocar desde scripts de automatizacion en Linux x86-64 con CUDA 12.x.
- Evaluacion comparativa de kernels para modelos de difusion: el parche de atencion mejora Qwen-Image 2.1 Turbo de 157,8 s a 139,5 s, util para quienes investigan optimizaciones especificas de arquitectura Pascal.
- Recuperacion de equipamiento de segundo uso: organizaciones con Quadro GP100 o P100 SXM2 (arquitectura identica, aunque no probada oficialmente) pueden desplegar generacion de imagen sin migrar a Ampere o superior.

## Benchmarks y rendimiento

| Medicion (MiniMax-H3-Image W4A8, 960x1216, 6 pasos, P100-PCIE-16GB) | Segundos por imagen |
|---|---|
| stable-diffusion.cpp stock, una P100 | 304 |
| Productos FP16 exactos de este fork, una P100 | 180,5 |
| Dos P100 sobre la misma imagen (productos exactos) | 121,8 |
| Tensor Pascal Image completo, dos P100 | 66,3 |

Las tres primeras filas producen imagenes identicas bit a bit. La ultima fila sacrifica esa identidad a cambio de velocidad, con PSNR de 36,5 a 39,1 dB contra ellas y la misma persona, ropa, colores y pose a simple vista. El parche de atencion redujo Qwen-Image 2.1 Turbo de 157,8 s a 139,5 s. Los detalles completos estan en `docs/PERFORMANCE.md` del repositorio.

## Requisitos de hardware

- GPU principal: dos Tesla P100-PCIE-16GB (`sm_60`), la configuracion desarrollada, probada y usada por el autor.
- Una sola P100 funciona pero es mas lenta (180,5 s por imagen en MiniMax-H3-Image W4A8).
- Tesla P100 SXM2 y Quadro GP100: misma arquitectura, no probado. Otras Pascal (GTX 10 series, P40, P4) no estan soportadas porque `sm_61` tiene FP16 lento.
- Las GPU NVIDIA mas recientes, AMD, Intel y Apple no deben usar este fork; el proyecto recomienda el stable-diffusion.cpp stock.
- VRAM: no disponible como cifra especifica; los modelos de ejemplo se reparten entre `diffusion=cuda0, te=cuda1, vae=cuda1`, lo que implica dos tarjetas de 16 GB.
- Software: Linux x86-64, driver NVIDIA serie 580, CUDA 12.x (probado con 12.9). CUDA 13 elimino Pascal.
- Compilacion con CMake y Ninja: `cmake -DSD_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=60`. CUTLASS se incluye solo como cabeceras.
- Opciones de despliegue: `sd-cli` del propio fork, o el programa propio del autor (sus ejecuciones no pasan por `sd-cli`). No se indica soporte de vLLM, Ollama o TGI.
- Putting en produccion: los tiempos arriba sirven como referencia de latencia en MiniMax-H3-Image W4A8 a 6 pasos; el throughput en otros modelos no esta publicado.

## Comparativa con modelos similares

| Solucion | Plataforma | Cuantizacion | Contexto/velocidad | Licencia | Notas |
|---|---|---|---|---|---|
| Tensor Pascal Image (este fork) | 2x Tesla P100 sm_60 | INT8, W4A8 con productos FP16 | 66,3 s/imagen MiniMax-H3-Image 960x1216 | MIT | Release de codigo, sin pesos ni binarios |
| stable-diffusion.cpp stock | Multitud de GPU NVIDIA/AMD/Intel/Apple | ggml (incluye Q4/Q8 con emulacion en Pascal) | 304 s/imagen en P100 | MIT | Referencia upstream; no optimiza Pascal |
| Kmic-68/llama.cpp (fork Pascal) | Tesla P100 y otras Pascal | FP16 "fold" | Provee los kernels fold, sin cifras de imagen publicadas | no disponible | Fuente de los kernels fold y de su codigo maquina |
| Qwen-Image 2.1 Turbo en stock | GPU modernas | W4A8 | 157,8 s en stock, 139,5 s con el parche de atencion en P100 | no disponible | Modelo base distinto, util como control de optimizacion |

## Limitaciones y advertencias

- No contiene pesos ni binarios: solo arboles de codigo fuente y parches. El repositorio ocupa 0.0 GB y hay que compilarlo y conseguir los modelos por separado.
- Solo soporta Pascal `sm_60` (P100, Quadro GP100). Otras Pascal `sm_61` (GTX 10, P40, P4) no funcionan por su FP16 lento.
- CUDA 13 ya no soporta Pascal; queda atado a CUDA 12.x y drivers de la serie 580.
- No es un fork oficial de stable-diffusion.cpp, ggml, MiniMax, Qwen ni NVIDIA; los autores piden no reportar problemas a esos proyectos.
- El modo de dos tarjetas esta disenado unicamente para MiniMax-H3-Image; su aplicacion a otros modelos no esta cubierta.
- El modo rapido con dos P100 renuncia a la identidad bit a bit: las imagenes tienen 36,5 a 39,1 dB de PSNR frente a las exactas, lo que puede no ser aceptable en flujos con requisitos de reproducibilidad.
- P100 SXM2 y Quadro GP100 no estan probados a pesar de compartir arquitectura.
- Las propias pruebas del autor se ejecutan con su programa, no con `sd-cli`, por lo que los resultados con `sd-cli` pueden variar.
- El proyecto no publica datos de sesgos, alucinacion o idiomas, porque no es un modelo generativo ni un modelo de lenguaje.
- Licencia MIT sin restricciones de uso comercial explicitas, pero debe respetarse la licencia de los modelos base (MiniMax-H3-Image, Qwen-Image) y de las dependencias (CUTLASS, ggml), no detalladas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image
- Sitio del proyecto: https://arcade.tensorgames.org
- Repositorio base: https://github.com/leejet/stable-diffusion.cpp
- Fork aportante de kernels: https://github.com/Kmic-68/llama.cpp
- Documento de rendimiento: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/blob/main/docs/PERFORMANCE.md
- Contribuciones detalladas: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/blob/main/docs/CONTRIBUTIONS.md
- Descarga completa: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/pascal-image-v1.0-src.tar.gz
- Parche para stable-diffusion.cpp: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/patches/pascal-image-v1.0-stable-diffusion.cpp.patch
- Parche para ggml: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/patches/pascal-image-v1.0-ggml.patch
- Arbol de codigo fuente: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/tree/main/source
- Checksums: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image/resolve/main/SHA256SUMS
