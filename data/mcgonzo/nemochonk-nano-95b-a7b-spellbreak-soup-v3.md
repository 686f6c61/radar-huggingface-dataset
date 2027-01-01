# mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v3

## Resumen

NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v3 es una variante experimental de tipo "soup" (mezcla de pesos) publicada por el usuario mcgonzo sobre su modelo NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2. En concreto, esta version, denominada "Omni adapter only", aplica un adaptador Omni de la mezcla Soup-v3 (superMix) sobre la base Soup-v2, sin añadir ningun adaptador adicional de instrucciones limpias. El pipeline declarado es image-text-to-text, por lo que el modelo esta orientado a tareas multimodales de imagen y texto.

Segun la nomenclatura, el modelo tiene aproximadamente 95.000 millones de parametros totales con 7.000 millones activos (sufijo A7B), lo que sugiere una arquitectura de mezcla de expertos (MoE). El formato nativo de pesos es MXFP4 (punto flotante de 4 bits con bloques microscalados), lo que explica que el repositorio ocupe 63,4 GB pese al tamano de parametros. El modelo se distribuye en formato transformers y safetensors.

Es relevante ahora porque documenta una receta tecnica muy concreta de merge en FP64 con doble redondeo controlado (261 tensores editados, 91 qscales recalculados) y separa explicitamente las variantes "solo adaptador Omni" frente a "adaptador Omni mas instrucciones", una practica util para chercheurs que reproducen mezclas de pesos. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto muy reciente y poco validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun la nomenclatura 95B-A7B; detalles internos no disponibles |
| Parametros totales | Aproximadamente 95.000 millones (sufijo 95B del nombre) |
| Parametros activos | Aproximadamente 7.000 millones (sufijo A7B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 nativo (indicios en tags y en el formato de pesos); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la licencia y limitaciones de la base Soup-v2) |
| Formato de pesos | Safetensors (shards MXFP4 consolidados) y adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral, segun los tags de la model card (mistral, nemochonk, mxfp4). La denominacion NemoChonk-Nano-95B-A7B indica una arquitectura de mezcla de expertos de aproximadamente 95.000 millones de parametros totales con 7.000 millones activos por token. No hay informacion disponible en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de fases de RLHF, DPO u otro tipo de alineamiento.

Lo destacable es la receta de mezcla aplicada sobre la base Soup-v2: se aplican deltas de pesos de la Soup-v3 con distintos coeficientes (breadchonk_v5_delta=1.0, basalt_n1=0.75, halfwit=1.0, provider_rpg=0.75) mediante un merge en FP64 de una sola ronda de redondeo, con edited_tensors=261 y recomputed_qscales=91. El delta relativo medio resultante es de 0,00301 y el maximo, de 0,065034, lo que indica una modificacion de pesos relativamente contenida respecto a la base. El repositorio incluye un fichero MERGE_MANIFEST.json con la receta exacta y un adaptador LoRA (variant_soup_v3_supermix.safetensors) para reutilizacion.

## Capacidades

- Generacion de texto y tareas multimodales de imagen y texto, segun el pipeline image-text-to-text declarado.
- Razonamiento y capacidades conversacionales heredadas de la base Soup-v2 y del adaptador Omni de la mezcla Soup-v3.
- Razonamiento de multiples pasos y comportamiento orientado a instrucciones, segun la receta de adaptadores (Omni).
- Capacidades multilingues: no disponibles en la model card.
- Soporte de tool calling o function calling: no disponible.
- Capacidades de thinking mode, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre mezclas de pesos (model soups): el modelo y su MERGE_MANIFEST.json sirven como caso de estudio reproducible de merge en FP64 con control de redondeo (edited_tensors, recomputed_qscales y deltas relativos), util para investigadores que estudian tecnica de fusión de modelos.
- Evaluacion comparativa de adaptadores: al separar la variante "solo adaptador Omni" frente a la variante "Omni mas instrucciones", permite aislar el efecto del adaptador de instrucciones en tareas controladas.
- Prototipado multimodal de imagen-texto: el pipeline image-text-to-text permite ensayar tareas como descripcion de imagenes o dialogo sobre imagenes en entornos de laboratorio, siempre que se valide la calidad de forma empirica.
- Reutilizacion de LoRA: el fichero variant_soup_v3_supermix.safetensors permite aplicar los factores del adaptador sobre la base Soup-v2 en pipelines propios de fine-tuning.
- Analisis de cuantizacion MXFP4: el formato nativo MXFP4 y el repo de 63,4 GB pueden emplearse para estudiar despliegue de MoE de 95B/7B activos en 4 bits y requisitos de memoria asociados.
- Linea base experimental para benchmarks internos: el modelo puede actuar como referencia de partida en evaluaciones propias antes de aplicar adaptadores adicionales de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica ademas que esta variante no incluye ninguna ejecucion nueva de benchmark personalizado de instrucciones; para esas evaluaciones remite a la model card del modelo Omni-v5.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 63,4 GB en pesos MXFP4, por lo que se requiere al menos ese tamano en memoria de GPU para cargar el modelo completo sin offloading; el margen adicional para KV cache y activaciones depende de la longitud de contexto, que no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano (63,4 GB), una carga completa necesita GPUs de gran capacidad como las de la serie A100/H100 de 80 GB o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: no confirmada; con 63,4 GB de pesos en MXFP4 no cabe en una unica GPU de consumo de 24 GB sin tecnicas de offloading o cuantizacion adicional.
- Opciones de despliegue: transformers (libreria declarada), despliegue compatible con endpoints segun el tag endpoints_compatible; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v3 | 95B totales / 7B activos | No disponible | other | Repo HF de 63,4 GB, 0 descargas | Variante Omni adapter only |
| NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2 | No disponible | No disponible | other | Repo HF del autor | Base sobre la que se aplica el merge |
| Omni-v5 (mismo autor) | No disponible | No disponible | No disponible | Repo HF del autor | Aplica adaptador de instrucciones sobre la base Soup-v3 |

No se dispone de datos de rendimiento, contexto ni licencia detallada del resto de variantes en la informacion proporcionada; la comparativa se limita a las relaciones de derivacion documentadas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un artefacto derivado de bases no descritas en detalle, los sesgos de la base Soup-v2 se heredan.
- Riesgo de alucinacion: no evaluado en la informacion disponible y, al tratarse de un merge experimental sin benchmarks publicados, no puede descartarse.
- Capacidades multilingues no declaradas; no asumir soporte fino en castellano.
- Longitud de contexto no disponible, lo que impide planificar uso con conversaciones o documentos largos.
- Licencia "other": las condiciones exactas no estan especificadas en la informacion proporcionada; antes de uso comercial debe consultarse la licencia de la base Soup-v2, a la que este modelo remite explicitamente.
- Variante sin evaluacion propia: no hay benchmark nuevo de instrucciones personalizadas para esta version; la model card remite a Omni-v5 para esa metrica.
- Repositorio recien creado (2026-12-31) con 0 descargas y 0 likes, sin validacion de la comunidad ni resultados verificables.
- Requiere hardware de gran capacidad (63,4 GB de pesos) para una carga completa.

## Enlaces

- Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v3
- Modelo base Soup-v2: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Soup-v2
- Fichero MERGE_MANIFEST.json (en el repositorio del modelo)
- Adaptador LoRA variant_soup_v3_supermix.safetensors (en el repositorio del modelo)
- Otros enlaces (paper, blog, repo o demo): no disponibles en la informacion proporcionada.
