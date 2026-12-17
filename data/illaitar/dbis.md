# Illaitar/dbis

## Resumen

`Illaitar/dbis` es un repositorio de pesos de redes neuronales de deblurring (eliminacion de desenfoque por movimiento) reimplementadas en PyTorch puro para reproducir las salidas publicadas por sus autores originales. Lo mantiene el usuario de Hugging Face Illaitar (Nikita Alutis, Egor Chistov y Dmitriy Vatolin segun la cita del paper), dentro del proyecto "Deblurring Is Solved", un marco abierto para hacer reproducible y accesible la investigacion en motion deblurring.

El repositorio agrupa 277 modelos en carpetas individuales; cada carpeta contiene el fichero de pesos `.safetensors`, una tarjeta JSON con el sha256, el checkpoint de origen y sus argumentos de red, una model card y los terminos de licencia del checkpoint original. La libreria `dbis` permite descargar un unico modelo sin bajar los 48,9 GB del repositorio completo, verificando el sha256. Los modelos cubren arquitecturas publicadas entre 2022 y 2026 (NAFNet, BSSTNet, DSTNet+, Turtle, Concertormer, AdaIR, AdaRevD, ALGNet, BaryIR, BasicVSR++) y estan orientados a restauracion de imagen y video, con variantes entrenadas en GoPro, RealBlur, DVD o mixes all-in-one.

Su relevancia es practica: no es un modelo generativo nuevo, sino una coleccion de checkpoints verificados y listos para inferencia que resuelve el problema de reproducir resultados de papers de deblurring, con metricas PSNR declaradas por modelo y terminos de licencia diferenciados por carpeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de restauracion de imagen variadas (CNN y transformers): NAFNet, BSSTNet, DSTNet+, Turtle, Concertormer, AdaIR, AdaRevD, ALGNet, BaryIR, BasicVSR++ |
| Parametros totales | No disponible de forma agregada; por modelo varia (p. ej. DSTNet+ L ocupa 56 MB en safetensors, AdaRevD-B 610 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en precision nativa safetensors, sin versiones cuantizadas documentadas |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Mixta por carpeta: MIT, Apache-2.0, BSD-3-Clause y non-commercial (Academic Public License); 55 de 277 modelos son solo no comerciales y 59 sin licencia declarada |
| Formato de pesos | `.safetensors` (tambien etiquetado con ONNX en los tags del repo) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: reimplementa en PyTorch puro redes de deblurring ya publicadas para que sus salidas coincidan con las de los autores originales. Las arquitecturas incluyen metodos basados en CNN y en transformers como NAFNet (ECCV 2022), BSSTNet (CVPR 2024), DSTNet+ L (TPAMI 2025), Turtle (NeurIPS 2024), Concertormer (ICCV 2025), AdaIR (ICLR 2025), AdaRevD (CVPR 2024), ALGNet (ACM MM 2024), BaryIR (TPAMI 2026) y BasicVSR++ (CVPR 2022).

Los datos de entrenamiento corresponden a los de cada paper original y se indican en la tabla del repositorio: la mayoria se entrenaron en GoPro (motion blur), algunos en RealBlur (blur real), DVD (video deblurring) y mixes all-in-one (denoise, dehaze, derain, deblur, low light). No se documenta en la informacion disponible el numero de tokens, composicion detallada de datasets ni si hubo RLHF/DPO (no aplica a este tipo de tarea). La innovacion tecnica destacable es la verificacion de integridad (sha256 por fichero) y la trazabilidad al checkpoint de origen con su md5.

## Capacidades

- Eliminacion de desenfoque por movimiento en imagen (motion deblurring), con variantes especializadas en blur sintetico (GoPro) y blur real (RealBlur).
- Restauracion de video (deblurring temporal) mediante arquitecturas como BasicVSR++ y variantes de video.
- Restauracion all-in-one en modelos como AdaIR y BaryIR: denoise, dehaze, derain, deblur y low light.
- Inferencia image-to-image en PyTorch, con carga directa de un unico fichero de pesos.
- Verificacion de integridad de pesos (sha256) y trazabilidad al checkpoint original (md5).
- No dispone de capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural; es un modelo de vision pura.

## Casos de uso

- Restauracion de fotografia de aficionado y archivo: aplicar `dbis-NAFNet-64` o `dbis-Turtle` sobre imagenes con blur de movimiento para recuperar detalle, con la ventaja de poder verificar el sha256 de los pesos antes de desplegarlos en produccion.
- Postprocesado de video en pipelines de edicion: usar `dbis-BasicVSRPlusPlus` o `dbis-BasicVSRPlusPlus-DVD` para deblurring temporal de fotogramas consecutivos, aprovechando su entrenamiento especifico en video.
- Reproduccion de resultados de investigacion: cargar el checkpoint exacto de un paper (por ejemplo `dbis-BSSTNet`, 35,97 dB PSNR en GoPro) para replicar cifras publicadas sin reentrenar, gracias a la correspondencia uno a uno con el checkpoint original.
- Restauracion multi-tarea en un solo modelo: emplear `dbis-AdaIR` (entrenado en mix all-in-one) para denoise, dehaze, derain y deblur en un unico pipeline cuando no se quiere gestionar varios modelos.
- Evaluacion comparativa de metodos de deblurring: usar el benchmark site (deblurring.io) y los pesos del repo para medir PSNR de distintos metodos sobre el mismo conjunto GoPro y elegir el mejor compromiso tamano/calidad.
- Prototipado en investigacion academica: los modelos con licencia no comercial (AdaRevD, RevD-S) son adecuados para experimentos de laboratorio y evaluacion comparativa sin uso comercial, siempre leyendo el `LICENSE.md` de cada carpeta.
- Integracion en aplicaciones de camara o vision industrial: `dbis-DSTNetPlus-L` ocupa solo 56 MB con 35,71 dB PSNR en GoPro, un tamano bajo para desplegar en dispositivos con memoria limitada.

## Benchmarks y rendimiento

Resultados PSNR en GoPro declarados en la model card para los modelos con dato disponible:

| Modelo | Metodo | Entrenado en | Tamano | GoPro PSNR (dB) | Terminos |
|---|---|---|---|---|---|
| dbis-BSSTNet | BSSTNet (CVPR 2024) | GoPro | 175 MB | 35,9662 | MIT; BSD-3-Clause |
| dbis-DSTNetPlus-L | DSTNet+ L (TPAMI 2025) | GoPro | 56 MB | 35,7078 | Apache-2.0 |
| dbis-Turtle | Turtle (NeurIPS 2024) | GoPro | 236 MB | 34,5598 | MIT |
| dbis-AdaRevD-Btiled | AdaRevD (CVPR 2024) | GoPro | 610 MB | 34,5014 | No comercial |
| dbis-BasicVSRPlusPlus | BasicVSR++ (CVPR 2022) | GoPro | 39 MB | 34,0376 | Apache-2.0 |
| dbis-NAFNet-64 | NAFNet (ECCV 2022) | GoPro | 271 MB | 33,7103 | MIT |
| dbis-ALGNetTLC | ALGNet (ACM MM 2024) | GoPro | 133 MB | 33,4942 | Apache-2.0 |
| dbis-AdaRevD-B | AdaRevD (CVPR 2024) | GoPro | 610 MB | 33,4447 | No comercial |
| dbis-RevD-S | AdaRevD (CVPR 2024) | GoPro | 433 MB | 33,3449 | No comercial |
| dbis-ALGNet | ALGNet (ACM MM 2024) | GoPro | 133 MB | 32,8873 | Apache-2.0 |
| dbis-BasicVSRPlusPlus-DVD | BasicVSR++ (CVPR 2022) | DVD | 39 MB | 31,3408 | Apache-2.0 |
| dbis-BaryIR | BaryIR (TPAMI 2026) | mix | 214 MB | 29,4847 | MIT |
| dbis-AdaIR | AdaIR (ICLR 2025) | mix | 115 MB | 28,1216 | MIT |
| dbis-ALGNetTLC-RealBlur | ALGNet (ACM MM 2024) | RealBlur | 133 MB | 25,6684 | Apache-2.0 |
| dbis-ALGNet-RealBlur | ALGNet (ACM MM 2024) | RealBlur | 133 MB | 25,2296 | Apache-2.0 |
| dbis-Concertormer | Concertormer (ICCV 2025) | GoPro | 202 MB | no disponible | MIT |
| dbis-Concertormer-lite | Concertormer-lite (ICCV 2025) | GoPro | 116 MB | no disponible | MIT |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos individuales van de 39 MB (BasicVSR++) a 610 MB (AdaRevD), por lo que caben holgadamente en cualquier GPU consumer para una imagen, con el pico de memoria dependiendo de la resolucion de entrada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para imagenes de resolucion moderada; para video o resoluciones altas se recomienda RTX 3090/4090 o superiores (A100, H100) por el coste de procesar fotogramas consecutivos.
- Cabe en GPU consumer: si, todos los modelos individuales, dado que el mayor pesa 610 MB.
- Opciones de despliegue: PyTorch con la libreria `dbis` (`pip install "deblurring-is-solved @ git+https://github.com/illaitar/deblurring-is-solved"`), descarga directa con `huggingface_hub` o `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Metodo | Tamano | GoPro PSNR (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dbis-BSSTNet | BSSTNet | 175 MB | 35,9662 | MIT / BSD-3-Clause | Hugging Face, un fichero |
| dbis-DSTNetPlus-L | DSTNet+ L | 56 MB | 35,7078 | Apache-2.0 | Hugging Face, un fichero |
| dbis-Turtle | Turtle | 236 MB | 34,5598 | MIT | Hugging Face, un fichero |
| dbis-NAFNet-64 | NAFNet | 271 MB | 33,7103 | MIT | Hugging Face, un fichero |
| dbis-BasicVSRPlusPlus | BasicVSR++ | 39 MB | 34,0376 | Apache-2.0 | Hugging Face, un fichero |

Frente a los repositorios originales de cada paper, la ventaja de `dbis` es la reimplementacion en PyTorch puro con verificacion sha256 y la disponibilidad en un unico lugar; la contrapartida es que las licencias son las de los checkpoints de origen, con 55 modelos solo no comerciales y 59 sin licencia declarada.

## Limitaciones y advertencias

- Licencias heterogeneas: los terminos difieren por carpeta. 55 de los 277 modelos son solo para uso no comercial (Academic Public License) y 59 provienen de repositorios sin licencia declarada (todos los derechos reservados, compartidos solo para investigacion y evaluacion). Es obligatorio leer el `LICENSE.md` de cada carpeta antes de usar un fichero.
- Riesgo de alucinacion en el sentido de artefactos de restauracion: como todo modelo de deblurring, puede generar detalle inexistente o artefactos en zonas muy desenfocadas; no se documentan evaluaciones de fidelidad perceptual en la informacion disponible.
- Limitaciones de dominio: los modelos entrenados en GoPro estan especializados en blur sintetico de movimiento; para blur real conviene usar las variantes RealBlur (PSNR notablemente inferior, en torno a 25 dB).
- El modelo AdaIR y BaryIR, entrenados en mix all-in-one, rinden peor en GoPro puro (28,12 y 29,48 dB) que los especializados, por lo que no son la mejor opcion si solo se necesita deblurring.
- Nota sobre ALGNet: la model card advierte que los datos de entrenamiento de los autores no son solo GoPro, por lo que su comparacion directa con el resto puede no ser homogenea.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues.
- El repositorio completo ocupa 48,9 GB; conviene descargar solo la carpeta del modelo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Illaitar/dbis
- Repositorio de codigo: https://github.com/illaitar/deblurring-is-solved
- Benchmark site: https://deblurring.io/
- Paper: https://arxiv.org/abs/2612.10878
- Version rapida y ligera: https://huggingface.co/Illaitar/dbisf
- Carpeta de ejemplo (NAFNet-64): https://huggingface.co/Illaitar/dbis/tree/main/dbis-NAFNet-64
