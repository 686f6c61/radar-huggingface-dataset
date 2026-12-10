# fastforks/sam3

## Resumen

SAM 3 (Segment Anything 3) es un modelo de segmentación de imágenes y vídeo desarrollado por Meta en 2025. A diferencia de sus predecesores, introduce la segmentación de conceptos mediante prompts, lo que permite segmentar todas las instancias de una imagen que coincidan con un prompt de texto y/o de caja de ejemplo (cajas positivas y negativas), devolviendo cajas, puntuaciones y máscaras. El modelo combina un tronco ViT con un cuello FPN, un codificador de texto CLIP, un codificador de geometría y un codificador/decodificador DETR con token de presencia y decodificador de máscaras.

Este repositorio concreto, `fastforks/sam3`, no contiene pesos: es una model card que actúa como envoltorio de la implementación de referencia de Meta. La librería `fastforks` descarga los pesos originales desde el repositorio oficial de Meta, los verifica mediante SHA-256 y ofrece backends alternativos (`portable` y `kernels`) con aceleraciones sobre CUDA y Apple MLX. El objetivo es facilitar el despliegue del modelo con kernels optimizados sin alterar los pesos ni el comportamiento del detector original.

La relevancia actual del modelo radica en su capacidad de segmentación promptable de conceptos y en su extensión a vídeo mediante un tracker estilo SAM 2 con atención de memoria y RoPE. El repositorio reporta mejoras de velocidad de hasta 2,4x frente al código original en fp32 y de 1,6x frente al backend portable, con un pico de memoria en torno a 1,8-2,0 GiB en una RTX 5060 Ti de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: tronco ViT + cuello FPN, codificador de texto CLIP, codificador de geometría, codificador/decodificador DETR con token de presencia y decodificador de máscaras; tracker de vídeo con atención de memoria estilo SAM 2 y RoPE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen redimensionada internamente a 1008x1008; admite cualquier H x W >= 1) |
| Tipos de cuantizacion | no disponible (ejecución en fp16 y fp32; backends portable y kernels) |
| Idiomas soportados | no disponible (el prompt de texto se procesa con un codificador CLIP; no se detalla cobertura lingüística) |
| Licencia | SAM License (LicenseRef-SAM-License) para los pesos; código bajo LicenseRef-SAM-License AND Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, junto con vocab.json y merges.txt); los pesos no se alojan en este repositorio |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de detección y segmentación promptable. Un tronco ViT extrae características de la imagen, un cuello FPN las combina a varias escalas, un codificador de texto CLIP procesa el prompt textual y un codificador de geometría procesa prompts de punto, caja o máscara. El codificador/decodificador DETR, con un token de presencia, genera cajas y puntuaciones, y el decodificador de máscaras produce las máscaras finales. Para vídeo, el tracker reutiliza el tronco ViT compartido con su propio cuello y añade atención de memoria estilo SAM 2 con RoPE y un codificador de memoria; las características de memoria se mantienen en bfloat16 como en el modelo original. En modo kernels, las claves y consultas de memoria espacial se rotan in situ, mientras que los punteros de objeto no se rotan.

Los datos de entrenamiento provienen del motor de datos SA-Co, con anotaciones de imagen y vídeo, además de conjuntos de datos públicos e internos según el paper; no se publican como un único dataset. La model card no detalla el número de tokens ni si hubo RLHF o DPO. La innovación principal es la segmentación de conceptos promptable (texto y/o cajas de ejemplo con polaridad positiva y negativa) y la extensión a seguimiento de objetos en vídeo desde el primer fotograma.

## Capacidades

- Segmentación promptable de conceptos en imagen: devuelve todas las instancias que coinciden con un prompt de texto y/o cajas de ejemplo (positivas y negativas), con cajas, puntuaciones y máscaras.
- Segmentación promptable con puntos, cajas o máscaras como entrada.
- Seguimiento de objetos en vídeo: sigue objetos promptados en el primer fotograma (puntos, cajas o máscaras) a lo largo del vídeo mediante el tracker.
- Salida estructurada con cajas, puntuaciones de calidad y máscaras.
- Procesamiento de texto mediante codificador CLIP para prompts de concepto.
- Ejecución en CUDA (backends portable y kernels) y en Apple MLX (detector completo y tracker en `mx`).
- Aceleración mediante torch.compile y TensorRT (solo el codificador de imagen en TensorRT).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes; es un modelo exclusivamente de visión.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar máscaras e instancias a partir de prompts de texto o cajas, reduciendo el trabajo manual en pipelines de etiquetado. Es adecuado por su segmentación de conceptos y su salida con puntuaciones de calidad.
- Segmentación interactiva en herramientas de edición de imagen: un usuario indica un concepto o dibuja una caja y el modelo devuelve todas las instancias coincidentes, lo que permite seleccionar y editar objetos de forma no destructiva.
- Seguimiento de objetos en vídeo: dado un prompt en el primer fotograma, el tracker mantiene la identidad del objeto a lo largo de la secuencia, útil en análisis de vídeo, deportes o vigilancia.
- Preprocesado para modelos de percepción: las máscaras generadas pueden alimentar etapas posteriores de clasificación, conteo o medición de objetos en imágenes aéreas o industriales.
- Investigación en segmentación promptable: el repositorio permite comparar el código original con los backends portable y kernels, facilitando la reproducibilidad y la evaluación de aceleraciones.
- Despliegue en estaciones de trabajo con GPU de consumo: con un pico de memoria en torno a 1,8-2,0 GiB en fp16, puede ejecutarse en tarjetas como la RTX 5060 Ti de 16 GB para prototipos y pruebas.
- Procesamiento en dispositivos Apple: la implementación en MLX permite ejecutar el detector y el tracker en hardware Apple, ampliando las opciones de despliegue local.

## Benchmarks y rendimiento

Los datos disponibles corresponden a tiempos y memoria, no a métricas de precisión. La tabla de precisión sobre datasets públicos aparece truncada en la información proporcionada.

Segmentación promptable sintética a 1024x1024:

| Modelo | Tiempo original fp32 (ms) | Original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Aceleración kernels vs portable | Memoria pico original (MiB, alloc/reserved) | Portable (MiB) | Kernels (MiB) |
|---|---|---|---|---|---|---|---|---|---|
| sam3 | 695 | 254 | 173 | 107 | 2,4x | 1,6x | 2052 / 2124 | 1822 / 1904 | 1900 / 2044 |

Arranque y primera llamada:

| Modelo | Carga (s): original | Portable | Kernels | Primera llamada (s): original | Portable | Kernels |
|---|---|---|---|---|---|---|
| sam3 | 1,35 | 3,85 | 4,03 | 0,26 | 0,30 | 0,20 |

torch.compile y TensorRT:

| Modelo | Entrada | Portable | Compile | TensorRT (fp16) | Kernels | Compilación (primera llamada en frío) | Construcción ONNX + engine | Memoria pico portable (MiB) | Compile (MiB) | Kernels (MiB) | TensorRT (MiB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sam3 | 1024x1024 | 173 ms | 167 ms | 89,5 ms (solo codificador de imagen) | 107 ms | 66,6 s | 54,2 s | 1822 / 1904 | 1863 / 1944 | 1900 / 2044 | 2926 / 2944 |

Velocidad y memoria pico a tamaños fijos:

| Modelo | Modo | 480x640 | 720x1280 | 1080x1920 | 12 MP 3000x4000 |
|---|---|---|---|---|---|
| sam3 | portable | 179,8 ms / 1928 / 2196 | 181,5 ms / 1935 / 2208 | 182,6 ms / 1948 / 2192 | no disponible |
| sam3 | kernels | 116,3 ms / 2052 / 2460 | 116,5 ms / 2059 / 2420 | 116,9 ms / 2072 / 2490 | no disponible |

Cada celda de tamaño fijo indica tiempo (ms) / memoria pico asignada / memoria pico reservada (MiB). Hardware de referencia: RTX 5060 Ti 16 GB, sm_120. El modelo original se ejecuta a la precisión de portable (fp16, o fp32 donde fp16 no es soportado o no es finito).

## Requisitos de hardware

- VRAM estimada: en torno a 1,8-2,0 GiB de memoria pico asignada en fp16 para inferencia a 1024x1024; hasta unos 2,5 GiB reservados en el backend kernels a tamaños mayores.
- GPU recomendadas: RTX 5060 Ti 16 GB como referencia probada; cualquier GPU CUDA con al menos 4-6 GiB de VRAM debería ser suficiente para los tamaños documentados.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o más; probado en RTX 5060 Ti 16 GB.
- Opciones de despliegue: librería `fastforks` con backends portable y kernels sobre PyTorch/CUDA; Apple MLX para detector y tracker; torch.compile y TensorRT (solo codificador de imagen) para aceleración.
- Latencia y throughput: 107-173 ms por llamada a 1024x1024 según backend; 89,5 ms con TensorRT en el codificador de imagen; 116-183 ms a resoluciones de 480x640 a 1080x1920. La primera llamada tarda 0,20-0,30 s y la carga del modelo 1,35-4,03 s según backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3 (este repositorio) | no disponible | imagen redimensionada a 1008x1008; vídeo con tracker | 107 ms (kernels) a 1024x1024 en RTX 5060 Ti | SAM License (pesos) | Pesos gated en facebook/sam3; envoltorio en fastforks/sam3 |
| SAM 2 | no disponible | imagen y vídeo | no disponible en esta información | no disponible | no disponible |
| SAM (original) | no disponible | imagen | no disponible en esta información | no disponible | no disponible |

No se dispone de datos de benchmarks de precisión ni de especificaciones de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Los pesos no se alojan en este repositorio: es solo una model card; es necesario descargar los pesos desde el repositorio oficial de Meta tras aceptar la licencia y apuntar `FASTFORKS_WEIGHTS_PATH` a la copia local.
- Los pesos están sujetos a la SAM License de Meta (19 de noviembre de 2025), no a Apache-2.0; los términos no se han reverificado en este repositorio y deben comprobarse antes de cualquier uso.
- El repositorio se describe como paquete de uso en investigación; conviene verificar la licencia antes de un uso comercial, aunque la tabla de variantes indica uso comercial permitido para `sam3@1`.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de segmentación, los errores se manifiestan como máscaras o cajas incorrectas o instancias no detectadas.
- La cobertura de idiomas del codificador de texto CLIP no se detalla; el rendimiento con prompts en idiomas distintos del inglés no está documentado.
- La entrada se redimensiona internamente a 1008x1008, lo que puede afectar a objetos muy pequeños en imágenes de alta resolución.
- TensorRT solo acelera el codificador de imagen (89,5 ms), no el pipeline completo; la compilación y construcción del engine añaden unos 54-67 s.
- La tabla de precisión sobre datasets públicos está truncada en la información disponible, por lo que no se pueden citar métricas como mAP o IoU.
- El backend portable tarda más en cargar (3,85 s) que el original (1,35 s), aunque recupera tiempo en inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/sam3
- Pesos originales (Meta): https://huggingface.co/facebook/sam3
- Licencia SAM: https://huggingface.co/facebook/sam3/blob/main/LICENSE
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernels
- Código original de SAM 3: https://github.com/facebookresearch/sam3 (commit `0570b3a`)
- Benchmarks y protocolo: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Hashes completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/promptable_segmentation/models/sam3/card.toml
