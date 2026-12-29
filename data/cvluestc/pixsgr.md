# CVLUESTC/PixSGR

## Resumen

PixSGR (Advanced Pixel Diffusion Model with Guided Sparse Global Refinement) es un modelo de difusion que genera imagenes RGB directamente en el espacio de pixeles a partir de etiquetas de clase de ImageNet-1K. Lo desarrolla el grupo CVL-UESTC de la University of Electronic Science and Technology of China (autores: Weiyi You, Jinhua Zhang, Xingyu Zhou, Wei Long, Junyu Lou y Shuhang Gu) y se publica con el identificador arXiv 2609.00798.

Su propuesta tecnica es el uso de mapas de atencion gruesos para seleccionar los parches relevantes de la imagen, de modo que los tokens finos intercambian informacion entre fronteras de parche manteniendo la atencion dispersa. Se distribuyen dos checkpoints: PixSGR-H/16 a 256 x 256 (320 epocas, FID-50K de 1,51 e IS de 311,0) y PixSGR-H/32 a 512 x 512 (300 epocas, FID-50K de 1,60 e IS de 317,9).

Es relevante porque evita el VAE y el codificador de texto: la generacion parte de un indice de clase entre 0 y 999 y no requiere descargar ImageNet ni componentes externos. Los pesos se publican en FP32 EMA1 (525 tensores por fichero, entorno a 3,47-3,48 GB cada uno), lo que facilita la reproduccion de resultados de investigacion en sintesis condicional de images.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion en espacio de pixeles con atencion dispersa guiada (sparse global refinement); sin VAE ni codificador de texto |
| Parametros totales | No disponible (la model card no indica el recuento; los ficheros contienen 525 tensores en FP32 y pesan 3,47-3,48 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (condicionado por etiqueta de clase de ImageNet-1K, IDs 0-999) |
| Tipos de cuantizacion | No disponible (solo se publican pesos FP32 EMA1) |
| Idiomas soportados | No aplica (generacion de imagen; no acepta texto libre) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (FP32 EMA1); dos checkpoints: 256 x 256 y 512 x 512 |

## Arquitectura y entrenamiento

PixSGR es un modelo de difusion de tipo transformer que opera directamente sobre pixeles RGB, sin latentes de VAE. La innovacion principal es el mecanismo de refinamiento global disperso: se calculan mapas de atencion de baja resolucion (gruesos) que indican que parches son relevantes, y esos mapas guian el intercambio de informacion entre tokens finos de distintos parches. Asi se consigue conectividad global entre regiones de la imagen sin el coste cuadratico de una atencion densa sobre todos los tokens.

El entrenamiento se realiza sobre ILSVRC/imagenet-1k en regimen class-conditional. El checkpoint de 256 x 256 se entrena durante 320 epocas y el de 512 x 512 durante 300 epocas. Los ficheros publicados son pesos EMA1 de inferencia en FP32, con los componentes solo de entrenamiento y el estado del optimizador eliminados; ambos se han validado con carga estricta. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de difusion de imagenes).

## Capacidades

- Generacion de imagenes RGB condicionada por clase de ImageNet-1K (IDs de 0 a 999), a 256 x 256 y 512 x 512 segun el checkpoint.
- Generacion en espacio de pixeles sin VAE ni codificador de texto: no requiere descargar ImageNet ni modelos auxiliares.
- Atencion dispersa con intercambio de informacion entre fronteras de parche (refinamiento global guiado).
- Salida en PNG mediante el script de muestreo del repositorio.
- No acepta prompts de texto libre.
- No dispone de tool calling, modo agente, capacidades multilingues ni vision de entrada.

## Casos de uso

- Evaluacion de modelos generativos class-conditional: permite reproducir los FID-50K e IS publicados sobre ImageNet-1K con los checkpoints EMA1 y el codigo oficial, util para comparar metodos de difusion en espacio de pixeles.
- Investigacion en atencion dispersa: el modelo sirve como banco de pruebas para analizar como los mapas de atencion gruesos seleccionan parches y como afecta el intercambio entre fronteras de parche a la coherencia global de la imagen.
- Generacion de datos sinteticos etiquetados para clasificacion: al condicionar por clase de ImageNet-1K, las imagenes generadas heredan la etiqueta del ID usado, lo que permite aumentar datasets de entrenamiento con clases poco representadas.
- Estudio de sesgos en datos de imagen: al muestrear sistematicamente clases concretas (por ejemplo, IDs asociados a personas o razas de animales) se pueden inspeccionar sesgos y vacios del dataset ImageNet-1K subyacente.
- Benchmarking de infraestructura de difusion en pixeles: los dos checkpoints a 256 y 512 permiten medir latencia, memoria y throughput de un pipeline de difusion sin latentes en GPU Blackwell (RTX PRO 6000) y comparar con alternativas con VAE.
- Docencia y demostraciones de difusion: el flujo de muestreo es un unico comando con CLASS_ID y resolucion, sin dependencias de texto ni de VAE, lo que simplifica su uso en laboratorios y talleres.
- Generacion de imagenes de alta resolucion para estudios de percepcion: el checkpoint de 512 x 512 produce imagenes directamente en pixeles, evitando artefactos de decodificacion de VAE.

## Benchmarks y rendimiento

Resultados class-conditional en ImageNet-1K publicados en el paper (tabla de checkpoints de la model card):

| Modelo | Resolucion | Epocas | FID-50K (menor es mejor) | IS (mayor es mejor) |
|---|---|---|---|---|
| PixSGR-H/16 | 256 x 256 | 320 | 1,51 | 311,0 |
| PixSGR-H/32 | 512 x 512 | 300 | 1,60 | 317,9 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos FP32 de cada checkpoint ocupan 3,47-3,48 GB, por lo que se necesita al menos esa cantidad mas las activaciones del muestreo difusivo.
- GPU recomendadas: el autor indica que las pruebas se realizaron con Python 3.12, PyTorch 2.11.0+cu130, torchvision 0.26.0+cu130 y CUDA Toolkit 13.2 sobre GPU RTX PRO 6000 Blackwell.
- Cabe en GPU consumer: no disponible; la model card no confirma compatibilidad con GPUs consumer.
- Opciones de despliegue: implementacion oficial de PixSGR con `run.sh` y una extension CUDA compilada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota de entorno: el muestreo requiere la release del codigo fuente y la extension CUDA compilada, ademas de los ficheros `pixsgr-256-320ep-ema1.safetensors` o `pixsgr-512-300ep-ema1.safetensors` colocados en `../weights/`.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de modelos comparables de la misma categoria (difusion class-conditional en espacio de pixeles sobre ImageNet-1K).

## Limitaciones y advertencias

- Solo genera imagenes a partir de un indice de clase de ImageNet-1K (0-999); no acepta prompts de texto libre.
- Las imagenes generadas pueden reflejar sesgos y vacios presentes en los datos de entrenamiento (ImageNet-1K), segun advierte el propio autor.
- Licencia no disponible en la informacion proporcionada: no se puede confirmar si se permite uso comercial.
- Los checkpoints estan pensados para investigacion en sintesis condicional de imagenes y evaluacion en ImageNet-1K; no se documenta su uso en produccion.
- Solo se publican pesos FP32 EMA1; no hay versiones cuantizadas ni formatos GGUF.
- Requiere la implementacion oficial y una extension CUDA compilada, con versiones de software especificas probadas por el autor; no hay soporte documentado en otros runtimes.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que el ecosistema de terceros y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/CVLUESTC/PixSGR
- Paper (arXiv): https://arxiv.org/abs/2609.00798
- GitHub: https://github.com/CVL-UESTC/PixSGR
- Diagrama de arquitectura: https://github.com/CVL-UESTC/PixSGR/blob/main/asset/framework.png
- Ficheros del repositorio: https://huggingface.co/CVLUESTC/PixSGR/tree/main
- Checkpoint 256 x 256: https://huggingface.co/CVLUESTC/PixSGR/resolve/main/pixsgr-256-320ep-ema1.safetensors
- Checkpoint 512 x 512: https://huggingface.co/CVLUESTC/PixSGR/resolve/main/pixsgr-512-300ep-ema1.safetensors
- Checksums SHA-256: https://huggingface.co/CVLUESTC/PixSGR/blob/main/weights.sha256
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
