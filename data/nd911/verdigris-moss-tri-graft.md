# ND911/Verdigris-Moss-Tri-Graft

## Resumen

Verdigris Moss Tri-Graft es un checkpoint de generacion de imagenes text-to-image construido mediante una fusion quirurgica por bloques (surgical block merge) de tres modelos de la familia MOSS-Image: OpenMOSS-Team/MOSS-Image-Base, OpenMOSS-Team/MOSS-Image-SFT y lodestones/Kromoss. Lo desarrolla el usuario ND911 y no implica ningun entrenamiento: el archivo se ensambla tensor a tensor a partir de sus progenitores, de modo que la composicion es exacta y verificable por hash.

El modelo hereda la pila temprana y toda la ruta de condicionamiento de MOSS-Image-Base (que aporta adherencia al prompt) y toma los bloques medios y tardios de una mezcla ponderada de los tres checkpoints (que aporta el caracter estilistico de los finetunes). Esta pensado para ejecutarse en 8 pasos con CFG 1 y un LoRA DMD de 8 pasos, lo que reduce drasticamente el coste de inferencia frente a muestreos largos.

Se distribuye en dos variantes: bf16 de referencia y una cuantizacion int8 ConvRot que reduce el peso a 5,41 GB. Requiere ComfyUI con soporte nativo de MOSS-Image, el text encoder Qwen3.5-9B y el VAE completo de FLUX.2. Su relevancia actual radica en que demuestra una receta de merge reproducible y auditable sobre una arquitectura de difusion con modulacion compartida, un caso poco frecuente en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion MOSS-Image, 42 bloques, 8 tensores por bloque (379 tensores en bf16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image; condicionado por el text encoder Qwen3.5-9B) |
| Tipos de cuantizacion | bf16 (referencia) e int8 ConvRot (168 lineales cuantizadas, resto bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16 e int8); workflow en JSON para ComfyUI |

## Arquitectura y entrenamiento

MOSS-Image es un transformer de difusion con 42 bloques y 379 tensores almacenados en bf16. Una particularidad estructural relevante es que emplea una unica red de modulacion compartida en lugar de adaLN por bloque, lo que implica que la herencia del condicionamiento es todo o nada: no es posible heredar parcialmente la ruta de condicionamiento de un progenitor. El merge explota esta propiedad asignando la totalidad del condicionamiento a MOSS-Image-Base.

La composicion por regiones es la siguiente: los bloques 0 a 13 se copian sin modificar de MOSS-Image-Base; los bloques 14 a 40 son una mezcla ponderada de 0,34 Base / 0,33 Kromoss / 0,33 MOSS-Image-SFT; el bloque 41 se toma sin modificar de Kromoss. Los modulos `shared_block_modulation`, `video_head_modulation`, `text_embedder`, `video_embedder`, `time_embedding`, `rope.bands`, `final_linear_video` y `final_norm_video` provienen todos de Base. No hubo entrenamiento ni RLHF/DPO: el modelo es exclusivamente el resultado del ensamblado de pesos.

La mezcla intermedia se acumula en float32 y se redondea una sola vez a bf16, sin cuantizacion en el proceso de merge. Las regiones copiadas son byte-identicas a sus progenitores, verificable por hash. La cuantizacion int8 ConvRot aplica una rotacion de Hadamard regular por grupo de entrada de 256 elementos y escalas por fila sobre las 168 lineales de bloque (`proj.{qkv,o,ffn_up_gate,ffn_down}`), manteniendo el resto en bf16; el peor coseno por capa reportado es 0,999952 en `layers.41.proj.o`.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en ingles.
- Inferencia en 8 pasos con CFG 1 y LoRA DMD de 8 pasos, sin rama negativa.
- Control de color y profundidad mediante el adaptador `moss_image_color_depth_control` (rango 64, declara `hayate_control`), que actua sobre las 42 capas y sobre `text_embedder.blocks.*` y espera una imagen de color y un mapa de profundidad preprocesados por VAE.
- Composicion estilistica hibrida: adherencia al prompt de Base combinada con el caracter de los finetunes Kromoss y SFT.
- Soporte de resoluciones en torno a 1024x1024 y renders por encima y por debajo de 2 MP (solo validados los tamanos indicados por el autor).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Generacion de arte conceptual estilizado: el modelo combina la adherencia al prompt de Base con el caracter de Kromoss y SFT, lo que resulta util para explorar direcciones visuales con una estetica definida sin reentrenar.
- Iteracion rapida en produccion creativa: al ejecutarse en 8 pasos con CFG 1, permite generar borradores en segundos dentro de ComfyUI y reservar muestreos largos (50 pasos, CFG 3) para refinamiento.
- Control compositional con color y profundidad: el adaptador incluido permite guiar la generacion con una imagen de referencia de color y un mapa de profundidad, adecuado para previsualizacion de escenarios o integracion de elementos en una paleta concreta.
- Prototipado de assets para videojuegos: la variante int8 de 5,41 GB reduce el consumo de VRAM y disco, lo que facilita desplegar el modelo en estaciones de trabajo con GPU de consumo para generar variaciones de personajes y entornos.
- Investigacion sobre merges de modelos: al ser una composicion verificable por hash y reproducible con los scripts `merge3.py` y `merge.py`, sirve como caso de estudio para estudiar el efecto de mezclas ponderadas por bloques en modelos de difusion.
- Generacion de material grafico para documentacion tecnica: prompts en ingles con resoluciones cercanas a 1024x1024 para ilustraciones de portada, diagramas estilizados o imagenes de cabecera.
- Evaluacion comparativa de cuantizaciones: la pareja bf16/int8 con coseno por capa documentado permite medir la perdida visual de la cuantizacion ConvRot en un pipeline real de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la variante int8 ocupa 5,41 GB en disco y el autor indica que reduce aproximadamente a la mitad la VRAM y el disco respecto a bf16. El repo completo pesa 15,9 GB.
- Componentes adicionales necesarios: text encoder Qwen3.5-9B (variante `qwen3.5_9b_int8_convrot` en el workflow) y VAE completo de FLUX.2 (`flux2_moss_vae.safetensors`), que suman requisitos de memoria no detallados.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: probable con la variante int8, pero no confirmado por el autor; no se indica hardware de referencia.
- Opciones de despliegue: exclusivamente ComfyUI con soporte nativo de MOSS-Image (rama master/nightly). No validado en diffusers ni en otros runtimes.
- Latencia y throughput: no disponibles. Se documenta el regimen de 8 pasos / CFG 1 con sampler `exp_heun_2_x0_sde` y scheduler `simple`, pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Verdigris Moss Tri-Graft | Merge de difusion MOSS-Image | 1024x1024, 8 pasos CFG 1 | apache-2.0 | Hugging Face, ComfyUI |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base de difusion | no disponible | no disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | Finetune de MOSS-Image | no disponible | no disponible | Hugging Face |
| lodestones/Kromoss | Finetune de MOSS-Image | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. Las alternativas de la misma categoria serian otros checkpoints de la familia MOSS-Image, pero no se han publicado metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ambito de validacion restringido: solo se ha probado dentro de ComfyUI con el workflow incluido, a 8 pasos / CFG 1 y a 50 pasos / CFG 3. No validado en diffusers ni en runtimes alternativos.
- No validados los adaptadores de edicion y control de MOSS, ni LoRAs de terceros distintos de los nombrados, ni cadenas de img2img, inpainting o upscale-refine.
- Debilidades conocidas declaradas por el autor: manos en oclusion y escorzo (palmas abiertas, dedos entrelazados).
- Riesgo de alucinacion visual y de desviacion del prompt inherente a los modelos de difusion; no se documentan sesgos especificos.
- Idioma limitado al ingles; los prompts en otros idiomas no estan soportados oficialmente.
- Dependencia estricta de un stack concreto: ComfyUI nightly, text encoder Qwen3.5-9B y VAE FLUX.2 completo. Sin ellos el modelo no es utilizable.
- El adaptador de color y profundidad requiere nodos Hayate control y entradas preprocesadas por VAE; sin ellos actua como un adaptador neutro y su efecto es minimo.
- Licencia apache-2.0 permite uso comercial, pero las licencias de los modelos progenitores (MOSS-Image-Base, MOSS-Image-SFT, Kromoss) no se detallan en la informacion disponible y conviene verificarlas antes de un despliegue comercial.
- Modelo con muy poca traccion: 38 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ND911/Verdigris-Moss-Tri-Graft
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo Kromoss: https://huggingface.co/lodestones/Kromoss
