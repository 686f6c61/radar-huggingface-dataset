# hletrd/MAGI-2-Tenstorrent-Tensix

## Resumen

MAGI-2-Tenstorrent-Tensix es una modificación del modelo generativo multimodal MAGI-2 (de sand-ai) adaptada para ejecutarse en hardware Tenstorrent Blackhole, en concreto cuatro chips en anillo (configuración tipo TT-QuietBox 2). El modelo original genera vídeo y audio estéreo de forma conjunta a partir de texto o imágenes de referencia; esta variante reduce el peso de 965 GB a 281 GB mediante cuantización calibrada a BFP4 para los expertos y BFP8 para las matrices de atención y MLP, e incluye el programa de ejecución para el stack TT-NN.

No es una publicación oficial de Tenstorrent ni de sand-ai: es un proyecto comunitario independiente. Su relevancia radica en demostrar que un modelo de generación de vídeo y audio de gran escala puede ejecutarse en aceleradores no-NVIDIA con cuantización de bloques reducida, manteniendo la escena y el movimiento del modelo original en las pruebas realizadas, aunque con menor fidelidad medida (PSNR medio de 20,2 dB frente a 23,0, 22,8 y 21,1 dB de otras variantes del mismo autor).

La licencia limita el uso a fines no comerciales y prohíbe expresamente emplear el modelo o sus salidas para entrenar o mejorar otros modelos de IA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base MAGI-2; 40 capas según la model card) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP4 calibrado en expertos, BFP8 en matrices de atención y MLP |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License (solo uso no comercial) |
| Formato de pesos | Pesos propios para Tenstorrent; incluye codificador de texto en GGUF (Qwen3.5-27B-Q4_K_M) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de MAGI-2 más allá de mencionar que consta de 40 capas y que utiliza módulos de expertos y matrices de atención y MLP, lo que sugiere un diseño con componentes tipo mezcla de expertos. El pipeline declarado es text-to-video, con soporte adicional de image-to-video y text-to-audio. El repositorio contiene los pesos transformados para ejecutarse en Tensix (Blackhole) y el programa que los orquesta, junto con un codificador de texto Qwen3.5-27B cuantizado a Q4_K_M que se ejecuta en la CPU del host, al igual que los decodificadores.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La modificación realizada por el autor consiste en la cuantización calibrada de los pesos y la adaptación del grafo de ejecución a TT-NN 0.83.0, repartiendo 26 de las 40 capas hacia los chips en cada paso de inferencia.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una primera imagen o de imágenes de referencia (image-to-video).
- Generación de audio estéreo sincronizado con el vídeo (text-to-audio).
- Salida conjunta de vídeo y sonido en una misma pasada.
- Ejecución distribuida en cuatro chips Tenstorrent Blackhole conectados en anillo.
- Uso de prompts descriptivos con indicaciones de audio en el mismo texto.
- Control mediante semilla para reproducibilidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Prototipado de vídeo corto con audio para redes sociales: generar clips de 3 a 5 segundos con sonido sincronizado a partir de un prompt, útil para pruebas de concepto y maquetas sin depender de GPUs NVIDIA.
- Evaluación de hardware Tenstorrent en pipelines de IA generativa: medir latencia, throughput y fidelidad de un modelo de vídeo grande en Blackhole, con datos de referencia del propio repositorio (15,3 s por paso tras el primero en 848 × 480 y 12,5 fps).
- Investigación en cuantización de bloques: el repositorio documenta BFP4/BFP8 calibrado y compara PSNR con variantes NVFP4, W4A8 y W3A8, lo que sirve como caso de estudio reproducible.
- Generación de vídeo condicionada por imágenes de referencia: usar `--reference` para mantener personajes u objetos consistentes en clips de animación o storyboards.
- Creación de material audiovisual de demostración en entornos de investigación no comerciales, gracias a la licencia comunitaria.
- Validación de portabilidad de modelos entre ecosistemas de aceleradores: el mismo prompt y semilla permiten comparar la salida frente a las versiones para GPU del autor.
- Docencia y formación en despliegue de modelos generativos en hardware alternativo, con requisitos de infraestructura explícitos (cuatro Blackhole de 32 GB, 256 GB de RAM de host, 305 GB de SSD).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de velocidad y fidelidad:

| Métrica | Valor |
|---|---|
| Resolución de referencia | 848 × 480 |
| Tasa de fotogramas | 12,5 fps |
| Pasos de muestreo | 16 |
| Clip de 3,3 s desde texto | 15,3 s por paso tras el primero; 6 a 7,5 min totales |
| Clip de 3,3 s con dos imágenes de referencia | 22,3 s por paso tras el primero; 9 min totales |
| Clip de 5,2 s desde texto | 24,3 s por paso tras el primero; 9 min 17 s totales |
| Clip de 5,2 s, tiempo total desde el prompt | 12 min 37 s |
| PSNR medio frente al original | 20,2 dB |
| PSNR de variantes NVFP4 / W4A8 / W3A8 del mismo autor | 23,0 dB / 22,8 dB / 21,1 dB |

Cualitativamente, el autor indica que en seis clips de prueba se conservan escena y movimiento, pero se observan omisiones de detalle: falta la hélice del avión en el clip del zorro (con retraso de sonido de unos 0,5 s), aparece una segunda persona que tapa un cartel y falta una bicicleta en el clip de la cafetería, y faltan dos postes junto al embarcadero en el clip del lago.

## Requisitos de hardware

- Cuatro chips Tenstorrent Blackhole de 32 GB cada uno, conectados en anillo (el autor usó un TT-QuietBox 2).
- 256 GB de memoria de host, necesarios porque 26 de las 40 capas se copian a los chips en cada paso.
- 305 GB de espacio en SSD para los pesos.
- Sistema operativo Linux sobre x86-64 y Python 3.12.
- Software: TT-NN 0.83.0 con su compilador, instalado mediante `setup.sh`.
- No es ejecutable en GPU de consumo (RTX 4090, etc.) con este formato de pesos ni con este runtime.
- Opciones de despliegue: únicamente el script `generate.py` del repositorio sobre TT-NN; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,3 s por paso (clip de 3,3 s desde texto) y 24,3 s por paso (clip de 5,2 s), con un total de 6 a 12,6 minutos por clip según el caso.

## Comparativa con modelos similares

| Modelo | PSNR frente al original | Formato / hardware | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-Tenstorrent-Tensix | 20,2 dB | Pesos Tenstorrent, 4× Blackhole | 281 GB | MAGI Model Community License | Hugging Face (hletrd) |
| Variante NVFP4 del mismo autor | 23,0 dB | NVFP4, GPU | No disponible | No disponible | No disponible |
| Variante W4A8 del mismo autor | 22,8 dB | W4A8, GPU | No disponible | No disponible | No disponible |
| Variante W3A8 del mismo autor | 21,1 dB | W3A8, GPU | No disponible | No disponible | No disponible |
| MAGI-2 original (sand-ai/MAGI-2) | Referencia | Pesos originales | 965 GB | MAGI Model Community License | Hugging Face (sand-ai) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Licencia solo para uso no comercial; prohibido usar el modelo o sus salidas para entrenar o mejorar otros modelos de IA.
- No es una publicación oficial de Tenstorrent ni de sand-ai; las marcas mencionadas pertenecen a Tenstorrent Inc.
- Fidelidad inferior a las variantes para GPU del mismo autor (20,2 dB de PSNR frente a 21,1–23,0 dB).
- Pérdida de detalles objetos y desincronización de audio en algunos clips (hélice ausente, retraso de 0,5 s, objetos omitidos).
- Requisitos de infraestructura muy específicos y costosos: cuatro Blackhole, 256 GB de RAM de host y 305 GB de disco.
- El codificador de texto y los decodificadores se ejecutan en CPU, lo que condiciona la latencia total.
- No se documentan idiomas soportados ni evaluación de sesgos; el riesgo de alucinación visual y auditiva no está cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- Dependencia de TT-NN 0.83.0 y Python 3.12, lo que limita la portabilidad a otras versiones del stack.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Benchmarks del autor: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Lista de archivos modificados: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/blob/main/CHANGES.md
- Licencias de terceros: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/blob/main/THIRD_PARTY_LICENSES.md
- Licencia del modelo: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/blob/main/NOTICE
- Muestras de vídeo: https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/resolve/main/samples/potter.mp4, https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/resolve/main/samples/cafe.mp4, https://huggingface.co/hletrd/MAGI-2-Tenstorrent-Tensix/resolve/main/samples/harbor.mp4
