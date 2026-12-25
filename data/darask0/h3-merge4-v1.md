# darask0/H3-Merge4-v1

## Resumen

H3-Merge4-v1 es un checkpoint derivado de la familia MiniMax H3, publicado por el usuario darask0 en Hugging Face. Consiste en la fusión de cuatro variantes del modelo base: MiniMax-H3 oficial (en su variante FL2VA y H3-Image), Singularity V3 de DataifyResearch, 10Eros-Max de TenStrip y Dasiwa HybridV2. El objetivo es disponer de un único checkpoint capaz de resolver tanto trabajos de imagen (texto a imagen, edición) como de vídeo (texto a vídeo, imagen a vídeo y referencia a vídeo).

La arquitectura corresponde al modelo de difusión MiniMax H3, con un bloque refiner, capas de entrada/salida, normalizaciones y modulación adaLN. El repositorio ocupa 63,6 GB e incluye dos variantes de pesos: un máster en BF16 (40,3 GB) y una versión cuantizada INT8 ConvRot (23,0 GB) donde los bloques 0, 1, 47, 48 y 49 permanecen en BF16. Como el delta de imagen de H3-Image no se pudo integrar sin degradar los modos de vídeo, se distribuye aparte como un LoRA de rango 32.

El interés de esta publicación es experimental: documenta con detalle la receta de fusión, los pesos aplicados y los resultados de verificación del autor. No está probado en ComfyUI ni en diffusers, sólo en un motor propio C++/CUDA (`dsh-gen`), y no se han publicado benchmarks objetivos. Es, por tanto, un material orientado a quien quiera reproducir o adaptar la fusión, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión MiniMax H3 (bloques con modulación adaLN, refiner y capas de E/S) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (máster), INT8 ConvRot (bloques 0, 1, 47, 48, 49 en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (etiqueta `other`, `minimax-h3-community-license-agreement`) |
| Formato de pesos | safetensors (checkpoint principal) y safetensors para LoRA rango 32 |

Ficheros incluidos en el repositorio:

| Fichero | Descripción | Tamaño |
|---|---|---|
| `diffusion_models/H3_Merge4_v1_int8.safetensors` | INT8 ConvRot con bloques 0, 1, 47, 48, 49 en BF16. Checkpoint principal para imagen y vídeo | 23,0 GB |
| `diffusion_models/H3_Merge4_v1_bf16.safetensors` | Máster BF16 para recuantizar, refusionar o entrenar | 40,3 GB |
| `loras/p-h3/H3_Merge4_v1_image_lora_r32.safetensors` | LoRA rango 32 con el delta de H3-Image, sólo para trabajos de imagen (strength 1,0) | No disponible |
| `merge.json` | Ficheros fuente exactos y receta de la fusión | No disponible |

## Arquitectura y entrenamiento

El checkpoint no incluye entrenamiento propio, sino una fusión aritmética de pesos de cuatro modelos derivados de MiniMax H3. La receta publicada es:

```
v1 = P − 0,5·c·(ref2va − FL2VA) + 0,25·(Dasiwa V2 − FL2VA)
P  = Singularity V3 + 10Eros MLP delta (sin componentes turbo)
c  = 1 para bloques 0–24, refiner, capas E/S, normas y adaLN; 0 para bloques 25–49
trabajo de imagen = v1 + image LoRA (strength 1,0)
```

El autor indica que los pesos 0,5 y 0,25 no están optimizados: probó también una alternativa (0,75 / 0,25 / 0) con diferencias visibles pequeñas. La tabla adaLN (`adaln_t_table`) procede de FL2VA, en forma [1025, 8]; las curvas adaLN de Singularity y Dasiwa se reexpresaron sobre esa tabla antes de fusionar con un error igual o inferior al 0,005 %.

El delta aprendido de H3-Image no se pudo integrar directamente en el checkpoint: con él integrado, el detalle en imagen mejoraba, pero todos los modos de vídeo (t2v, ref e i2v) mostraban artefactos con aspecto de mosaico en zonas en movimiento. Por esa razón se extrajo como LoRA de rango 32 a partir de la diferencia de signos en INT8 frente a FL2VA. Quedan fuera los componentes por encima del rango 32; en el refiner sólo se conserva entre el 10 % y el 33 % de la energía del delta. Tampoco se incluyen el delta de atención 8step de 10Eros ni su destilación: los componentes turbo ya se habían eliminado en `P`.

Las verificaciones publicadas (25 de diciembre de 2026, motor `dsh-gen`) indican que los trabajos de imagen con INT8 se completaron con éxito en 28 de 28 casos (26 de texto a imagen y 2 de edición), que el LoRA de imagen se aplica sobre 208 módulos sin claves no leídas y que se puede combinar con otros LoRA (por ejemplo, uno de estilo con 200 módulos). En vídeo INT8 se probaron t2v, ref (ref2va) e i2v a 640×384 y 39 fotogramas con 2 semillas, y t2v a 1280×736 y 73 fotogramas; todos con pista de audio. En BF16 se probó un único t2v. El chequeo de pesos frente a la receta da un error del 0,16 % en BF16 y de entre el 0,92 % y el 1,06 % en INT8.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación de vídeo a partir de texto e imagen combinados (image-text-to-video).
- Generación de imagen a partir de texto (text-to-image) mediante el checkpoint principal más el LoRA de imagen.
- Edición de imagen, condicionada por el LoRA de imagen a strength 1,0.
- Modo de referencia a vídeo (ref2va) heredado de la base.
- Generación de pista de audio junto con el vídeo: las salidas de vídeo verificadas incluyen pista de audio, aunque el autor declara no haberla escuchado.
- Composición con LoRA adicionales de estilo o personaje (verificado con un LoRA de estilo de 200 módulos).
- Integración del delta de carácter o estilo de 10Eros a strength 1,0 en el checkpoint fusionado.

## Casos de uso

- Experimentación con fusiones de modelos de difusión: la publicación incluye `merge.json` con los ficheros fuente y la receta exacta, lo que permite reproducir o modificar los pesos (0,5 / 0,25) y evaluar el efecto sobre la calidad, algo poco habitual en este tipo de derivados.
- Investigación sobre la separación de capacidades imagen y vídeo: el heap permite estudiar cómo un delta de imagen (H3-Image) afecta a los modos de vídeo y por qué su integración produce artefactos de mosaico, un caso útil para quienes trabajan en fusión de modelos multimodales.
- Generación de vídeo corto con audio: con INT8 se han verificado salidas de 39 fotogramas a 640×384 y de 73 fotogramas a 1280×736 con pista de audio, adecuadas para prototipos de clips divulgativos o pruebas de concepto.
- Edición y generación de imágenes fijas: el LoRA de rango 32 se aplica sobre 208 módulos y admite combinación con otros LoRA, lo que permite flujos de creación de ilustración con estilo propio.
- Pipelines de referencia a vídeo (ref2va): el modelo conserva el modo de referencia heredado de la base, útil para mantener coherencia de personaje o de estilo entre distintas generaciones.
- Evaluación de cuantización: la publicación ofrece BF16 e INT8 del mismo punto de partida con errores de peso medidos (0,16 % frente a 0,92–1,06 %), lo que permite comparar la pérdida de calidad introducida por la cuantización en tareas de vídeo.
- Flujos de reentrenamiento o refusión: el máster BF16 de 40,3 GB está pensado explícitamente para recuantizar, volver a fusionar o entrenar, no sólo para inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Como referencia cualitativa, el autor indica que la calidad de vídeo está a la par con la fusión previa Singularity+10Eros (`P`), no claramente por encima, y que, para ilustración o manga no erótico, el checkpoint oficial H3-Image por sí solo resulta más brillante y reproduce mejor las tramas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros, el checkpoint INT8 (23,0 GB) requiere al menos esa cantidad de memoria más el codificador de texto y los VAE de MiniMax H3, y el máster BF16 (40,3 GB) exige bastante más que su tamaño en disco.
- GPU recomendadas: no disponibles. El tamaño de los pesos sugiere GPUs de gama profesional o de centro de datos con 24 GB o más para INT8 y 48 GB o más para BF16, pero el autor no publica esta información.
- Cabeza en GPU de consumo: no disponible; no se indica ningún modelo concreto de tarjeta.
- Opciones de despliegue: sólo verificado en el motor propio C++/CUDA del autor (`dsh-gen`), invocando con `--models`. El autor declara que no se ha probado en ComfyUI ni en diffusers. El codificador de texto y los VAE son los de Comfy-Org/MiniMax-H3, lo que puede facilitar portar el flujo, pero no está demostrado.
- Latencia y throughput: no disponibles. Se ha probado el camino completo de 50 pasos; los caminos de pocos pasos (adaptadores pi-H3, turbo) no se han verificado con esta fusión, y los adaptadores pi-H3 existentes se ajustaron a `P`, no a este merge.
- Configuración de ejecución verificada: resolución 640×384 y 39 fotogramas para t2v, ref e i2v; 1280×736 y 73 fotogramas para t2v; `vbvr: 0` en todas las pruebas.

## Comparativa con modelos similares

| Modelo | Relación con H3-Merge4-v1 | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-Org/MiniMax-H3 | Base oficial. El ski del modelo incluye codificador de texto, VAE y delta de imagen H3-Image | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (referenciado en el repo) |
| DataifyResearch/Minimax-h3_Singularity_V3 | Fuente de `P` junto con 10Eros. Da la componente `P` de la receta | No disponible | No disponible | MiniMax H3 Community License (aplicable) | Hugging Face (referenciado) |
| TenStrip/10Eros-Max | Aporta el delta MLP introducido en `P` y el delta de atención 8step (este último no incluido) | No disponible | No disponible | MiniMax H3 Community License (aplicable) | Hugging Face (referenciado) |
| darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va | Merge previo del mismo autor, denominado `P` en la receta | No disponible | No disponible | MiniMax H3 Community License | Hugging Face (referenciado en la model card) |

El resto de comparativas cuantitativas (rendimiento, calidad frente a alternativas externas del mismo tipo) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- No verificado fuera del motor del autor: las pruebas se hicieron exclusivamente en `dsh-gen` (C++/CUDA) y no consta funcionamiento en ComfyUI, diffusers, vLLM, llama.cpp ni Ollama.
- No se han ejecutado caminos de pocos pasos (adaptadores pi-H3, turbo). Los adaptadores existentes se ajustaron al merge previo `P`, no a este checkpoint, por lo que su compatibilidad es incierta.
- El LoRA de imagen no debe usarse en vídeo: el autor indica que degrada las zonas en movimiento; los trabajos de vídeo deben usar sólo el `unet`.
- Artificios conocidos: integrar el delta de H3-Image en los pesos produce artefactos de mosaico en zonas en movimiento en t2v, ref e i2v. Además, fuera de los rangos cubiertos por el LoRA rango 32 se pierde entre el 67 % y el 90 % de la energía del delta en el refiner.
- Audio no evaluado: las salidas incluyen pista de audio, pero el autor declara no haberla escuchado ni comprobado su calidad.
- No se probaron combinaciones con el LoRA de vídeo por defecto (VBVR); todas las pruebas se hicieron con `vbvr: 0`.
- Comportamiento de contenido erótico no evaluado: el delta de 10Eros está integrado a strength 1,0, pero el autor del merge no midió su efecto. Las notas de inspección visual se refieren sólo a material no erótico.
- Calidad de imagen inferior al checkpoint oficial H3-Image en ilustración y manga: en material no erótico, H3-Image es más brillante, reproduce mejor las tramas y responde mejor a su LoRA de estilo.
- Licencia restrictiva: MiniMax H3 Community License Agreement, con límites territoriales y una política de uso aceptable. Es obligatorio revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, y las cláusulas de los modelos fuente (Wan 2.2, LTX 2.3, Krea 2) pueden aplicar a porciones transferidas del delta de 10Eros.
- Sesgos y alucinación: no se dispone de análisis sobre sesgos, idiomas soportados ni tasas de alucinación en la información proporcionada.
- Ciclo de vida del repositorio: 0 descargas y 0 me gusta en el momento de la consulta; se trata de una publicación reciente y con escaso historial de uso de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/darask0/H3-Merge4-v1
- Modelo base oficial: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo fuente Singularity V3: https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo fuente 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Merge previo del autor (`P`): https://huggingface.co/darask0/MiniMax-H3-SingularityV3-10ErosRawV1-ref2va
- Licencia y avisos: `LICENSE` y `NOTICE` dentro del repositorio
- Receta de fusión: `merge.json` dentro del repositorio
