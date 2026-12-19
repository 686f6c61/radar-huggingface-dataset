# infosave/Lumina-Image-2.0cmf

## Resumen

Lumina-Image-2.0cmf es una version cuantizada a 4 bits del modelo de difusion texto-a-imagen Alpha-VLLM/Lumina-Image-2.0, empaquetada por el usuario infosave en un unico fichero CMF de 3,27 GB y ejecutable mediante cortiq, un motor de inferencia escrito en Rust puro. El modelo original combina un text encoder, un DiT (Diffusion Transformer) y un VAE; esta distribucion los agrupa todos en un solo fichero y elimina por completo las dependencias de Python, PyTorch, diffusers y CUDA, de modo que basta un binario y el fichero de pesos para generar imagenes sobre CUDA, Vulkan o Metal.

La propuesta no es de velocidad sino de despliegue: reduce el peso en disco de los 19,8 GB de la referencia a 3,27 GB y el pico de VRAM de 10,5 GB a 3,25 GB, a cambio de un coste en tiempo de generacion (14,7 s frente a 2,2 s en una RTX PRO 6000 Blackwell a 512x512, 30 pasos y CFG 4). Esta pensado para maquinas que no pueden ejecutar el stack de referencia: Apple silicon sin CUDA, portatiles con poca memoria libre, aplicaciones distribuidas sin entorno Python o equipos sin conexion.

El modelo se publica bajo licencia Apache 2.0, ocupa 6,7 GB en el repositorio y acumula 136 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer, Next-DiT) con text encoder y VAE, cuantizada a 4 bits en formato CMF |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen, sin contexto de texto) |
| Tipos de cuantizacion | 4 bits (variante q4tp); el motor soporta codecs de 4 bits para pesos |
| Idiomas soportados | no disponible (prompts en texto libre; la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico de 3,27 GB); el modelo base usa safetensors |
| Resolucion de salida | 256x256, 512x512 y 1024x1024 (medidas en la model card) |
| Pasos de muestreo | 30 pasos con CFG 4 en las mediciones publicadas |
| Backends de ejecucion | CUDA, Vulkan, Metal, CPU (48 hilos medidos) |
| Libreria | cortiq (Rust) |

## Arquitectura y entrenamiento

El modelo base Alpha-VLLM/Lumina-Image-2.0 es un modelo de difusion texto-a-imagen con arquitectura Next-DiT: un transformer de difusion que procesa los latentes de la imagen condicionados por el text encoder, seguido de un VAE que decodifica los latentes a pixeles. La distribucion de infosave no reentrena el modelo: empaqueta los tres componentes (text encoder, DiT y VAE) en un unico fichero CMF con pesos cuantizados a 4 bits y los ejecuta con el motor cortiq.

El motor incorpora optimizaciones especificas: ejecucion de un bloque Next-DiT completo en una sola llamada CUDA (normas sandwich, productos q/k/v, atencion con grouped-query attention y rotacion intercalada, residuales con gate y feed-forward SwiGLU), decodificador VAE en cadena sobre GPU (CUDA y Vulkan), y GEMM ejecutado en unidades matriciales mediante cooperative matrices en f16 16x16 con acumulador f32, lo que llevo el kernel aislado de 5.605 a 50.730 GFLOP/s. La ruta tensorial es desactivable con `CMF_COOP=0`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen a 256x256, 512x512 y 1024x1024.
- Control de semilla y de ruido inicial mediante la variable `CMF_INIT_LATENT`, que permite comparaciones pixel a pixel con la referencia.
- Ejecucion sin dependencias de Python, PyTorch, diffusers ni toolchain de C++: un binario y un fichero.
- Aceleracion por GPU en CUDA (con tensor cores), Vulkan y Metal, con backend CUDA compilable como feature.
- Ejecucion en CPU con 48 hilos (468 s por imagen a 512x512 en el equipo de referencia).
- Fidelidad medida frente a la referencia en bf16: 22,3 dB PSNR y diferencia media de 11,8 sobre 255 con la misma semilla y el mismo ruido inicial.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente un generador de imagenes.

## Casos de uso

- Despliegue en portatiles y equipos de escritorio sin CUDA: el fichero de 3,27 GB y 3,25 GB de VRAM permiten generar imagenes en una maquina con 13 GB libres, donde la referencia de 19,8 GB no cabe.
- Aplicaciones distribuidas sin entorno Python: al ser un binario Rust con un solo fichero de pesos, se puede integrar en un instalador de escritorio o en un contenedor minimo sin arrastrar torch ni diffusers.
- Generacion de imagenes en Apple silicon: el backend Metal funciona en un MacBook Air M4 (212 s a 512x512, 67 s a 256x256), escenario donde la referencia no se puede medir porque no cabe en disco.
- Equipos aislados o sin conexion: al no requerir descargas de dependencias ni instalacion de CUDA, es adecuado para entornos offline con un pipeline de generacion local.
- Arranque rapido de pipelines de imagen: la model card cita un arranque de un segundo frente a doce de la referencia, util en servicios que deben responder con baja latencia de inicializacion.
- Prototipado y evaluacion de prompts con presupuesto de VRAM reducido: 3,25 GB de pico permiten iterar en tarjetas de gama media o compartir GPU con otros procesos.
- Comparacion de fidelidad entre cuantizacion y referencia: la combinacion de semilla fija y `CMF_INIT_LATENT` permite medir el impacto de la cuantizacion a 4 bits (22,3 dB PSNR) en un pipeline de control de calidad.

## Benchmarks y rendimiento

Mediciones publicadas en la model card (equipo: NVIDIA RTX PRO 6000 Blackwell y AMD EPYC 9B45 de 48 hilos; 512x512, 30 pasos, CFG 4, semilla 7, extremo a extremo):

| Metrica | Este fichero (cortiq) | Referencia (diffusers) |
|---|---|---|
| Render en GPU | 14,7 s (Vulkan) | 2,2 s (CUDA, bf16) |
| Primera imagen incluyendo carga | 14,7 s | 11,8 s |
| Pico de VRAM en GPU | 3,25 GB | 10,5 GB |
| Render en CPU, 48 hilos | 468 s | 158 s (fp32) |
| Pico de RSS en CPU | 3,16 GB | 20,6 GB |
| Tamano en disco | 3,27 GB | 19,8 GB |
| Dependencias en tiempo de ejecucion | ninguna | torch + diffusers + CUDA |

Backend CUDA frente a Vulkan en NVIDIA RTX A5000 (24 GB), semilla 7, 30 pasos, CFG 4, binario de release:

| Resolucion | CUDA | Vulkan |
|---|---|---|
| 512x512 | 18,4 s | 49,5 s |
| 1024x1024 | 83,2 s | 205,4 s |

Apple silicon, MacBook Air M4 (24 GB, sin ventilador), Metal, cortiq 0.5.57:

| Resolucion | 30 pasos |
|---|---|
| 512x512 | 212 s |
| 256x256 | 67 s |

Fidelidad frente a la referencia: 22,3 dB PSNR y diferencia media de 11,8 sobre 255 (ruta escalar); 22,5 dB con la ruta tensorial. La imagen CUDA actual queda a 62,6 dB del render por operacion y a 40,7 dB del render Vulkan.

## Requisitos de hardware

- VRAM estimada: 3,25 GB de pico en GPU para el fichero cuantizado a 4 bits (frente a 10,5 GB de la referencia en bf16).
- Memoria en CPU: 3,16 GB de pico de RSS con 48 hilos (frente a 20,6 GB de la referencia).
- GPU recomendadas: NVIDIA RTX A5000 (24 GB) con CUDA o Vulkan; NVIDIA RTX PRO 6000 Blackwell; cualquier GPU con soporte Vulkan; Apple silicon con Metal (probado en MacBook Air M4 de 24 GB).
- Cabe en GPU de consumo: si, con 3,25 GB de VRAM el modelo entra en tarjetas consumer de gama media; la model card no publica mediciones en RTX 4090 ni en tarjetas de 8 GB.
- Opciones de despliegue: motor cortiq en Rust (`cargo install cortiq-cli`, con `--features cuda` para el backend CUDA y las librerias CUDA 12.x); descarga con `hf download infosave/Lumina-Image-2.0cmf lumina-q4tp.cmf`. No se soportan vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusion.
- Latencia y throughput: 18,4 s por imagen a 512x512 en RTX A5000 con CUDA; 83,2 s a 1024x1024; 14,7 s en RTX PRO 6000 Blackwell con Vulkan; 212 s a 512x512 en MacBook Air M4; 468 s en CPU de 48 hilos. No se publica throughput en imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumina-Image-2.0cmf (esta ficha) | no disponible (cuantizado a 4 bits, 3,27 GB en disco) | 256x256 a 1024x1024 | 18,4 s a 512x512 en RTX A5000 (CUDA); 22,3 dB PSNR frente a la referencia | Apache 2.0 | Hugging Face, motor cortiq en Rust |
| Alpha-VLLM/Lumina-Image-2.0 (referencia) | no disponible (19,8 GB en disco en bf16) | 256x256 a 1024x1024 | 2,2 s a 512x512 en RTX PRO 6000 Blackwell; 10,5 GB de VRAM | Apache 2.0 | Hugging Face, requiere torch + diffusers |
| Otras alternativas de difusion texto-a-imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada el detalle fino: la model card reporta 22,3 dB PSNR frente a la referencia, con diferencias visibles en texturas como pelaje, ramas y nieve, aunque la composicion, la pose y la luz se mantienen.
- Es entre 3 y 6,7 veces mas lento que la referencia en hardware capaz de ejecutarla (14,7 s frente a 2,2 s en RTX PRO 6000 Blackwell; 468 s frente a 158 s en CPU); la propia model card recomienda usar la referencia si la maquina soporta 20 GB de pesos y el stack de torch.
- El backend CUDA no viene incluido en los binarios precompilados: hay que compilar con `--features cuda` y disponer del driver y las librerias CUDA 12.x.
- La ruta tensorial usa multiplicaciones en f16 con acumulador f32, lo que altera los ultimos bits de la imagen; puede desactivarse con `CMF_COOP=0`.
- No se dispone de informacion sobre sesgos, idiomas de los prompts, composicion del dataset de entrenamiento ni riesgos de alucinacion visual del modelo base.
- El repositorio tiene un uso muy bajo (136 descargas, 1 like) y no hay garantia de mantenimiento por parte del autor de la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones y avisos del modelo base Alpha-VLLM/Lumina-Image-2.0.
- Las mediciones publicadas corresponden a ejecuciones unicas en equipos concretos y no incluyen intervalos de variabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Lumina-Image-2.0cmf
- Modelo base: https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
