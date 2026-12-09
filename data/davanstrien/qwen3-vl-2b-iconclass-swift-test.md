# davanstrien/qwen3-vl-2b-iconclass-swift-test

## Resumen

`davanstrien/qwen3-vl-2b-iconclass-swift-test` es un adaptador LoRA (no un modelo completo) construido sobre el modelo vision-lenguaje `Qwen/Qwen3-VL-2B-Instruct` de Alibaba Qwen. Lo desarrolla el investigador y desarrollador de Hugging Face Daniel van Strien, y su proposito es acotado: especializar un VLM de 2 000 millones de parametros en la clasificacion de imagenes segun el sistema de iconografia Iconclass, usando el conjunto de datos `davanstrien/iconclass-vlm-brillfull`.

El adaptador se entrena con la libreria `ms-swift` (ModelScope) sobre 200 filas de entrenamiento en configuracion SFT, con 1 epoca, learning rate 1e-4, rango de LoRA 8 y alpha 32, torre de vision congelada y una longitud maxima de 2048 tokens con 1 003 520 pixeles por imagen. El resultado es un ajuste muy ligero: la perdida final de entrenamiento es 1,8479 y la de evaluacion 1,8682, con un tiempo de entrenamiento de 1,6 minutos sobre GPU.

Es relevante como ejemplo reproducible de flujo de trabajo de fine-tuning de VLMs en infraestructura gestionada (Hugging Face Jobs, receta `uv-scripts`), mas que como modelo de proposito general. No esta pensado para uso en produccion ni para tareas distintas de la clasificacion iconografica, y no se ha publicado informacion sobre licencia, idiomas o benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-lenguaje (modelo base Qwen3-VL-2B-Instruct); torre de vision congelada |
| Parametros totales | No disponible (el adaptador LoRA con rango 8 no publica recuento; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; el entrenamiento usa longitud maxima de 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantizacion, no documentada aqui) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango / alpha de LoRA | 8 / 32 |
| Resolucion de imagen en entrenamiento | 1 003 520 pixeles |
| Dataset de entrenamiento | `davanstrien/iconclass-vlm-brillfull`, config `sft`, 200 filas |
| Libreria de entrenamiento | ms-swift |
| Descargas | 25 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen3-VL-2B-Instruct`, un modelo vision-lenguaje de la familia Qwen3-VL con torre de vision y un transformer de lenguaje de 2B parametros. En este ajuste la torre de vision se mantiene congelada, de modo que el entrenamiento solo modifica las capas de atencion/proyeccion seleccionadas por LoRA en el modelo de lenguaje. El rango 8 y alpha 32 implican un escalado de 4 sobre las matrices de bajo rango, un ajuste de capacidad muy reducida.

El entrenamiento se realizo con `ms-swift` sobre 200 filas del dataset Iconclass, con 1 epoca, batch efectivo 16, learning rate 1e-4 y longitud maxima 2048 tokens. La perdida final de entrenamiento (1,8479) y la de evaluacion (1,8682) son practicamente identicas, lo que sugiere ausencia de sobreajuste apreciable pero tambien una capacidad de ajuste limitada con tan pocos datos. No se documenta el uso de RLHF, DPO ni ninguna innovacion de decodificacion. La receta completa es reproducible mediante `hf jobs uv run` con el script `swift-vlm-sft.py` sobre una GPU `a10g-large` y un timeout de 1 hora.

## Capacidades

- Clasificacion de imagenes en categorias Iconclass (objetivo principal del ajuste).
- Descripcion de imagenes y respuesta a preguntas visuales heredadas del modelo base Qwen3-VL-2B-Instruct.
- Generacion de texto y razonamiento multimodal, en la medida en que el modelo base lo soporta.
- Soporte de tool calling y function calling: no documentado para este adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no documentado; el modelo base es vision-lenguaje.

## Casos de uso

- Catalogacion de patrimonio cultural: clasificar imagenes de obras de arte, manuscritos o ilustraciones en las categorias de Iconclass para alimentar bases de datos de colecciones museisticas, aprovechando el ajuste especifico sobre ese vocabulario.
- Prototipado rapido de clasificadores visuales especializados: servir de plantilla para validar en menos de dos minutos de entrenamiento si un LoRA de rango 8 sobre un VLM de 2B es suficiente para una taxonomia concreta.
- Enriquecimiento de metadatos en repositorios digitales: generar etiquetas iconograficas preliminares que luego un documentalista revisa, reduciendo el trabajo manual de indizacion.
- Investigacion en humanidades digitales: usar el adaptador como linea base reproducible en experimentos de clasificacion iconografica, comparando con otros ajustes sobre el mismo dataset.
- Educacion y demostraciones de fine-tuning multimodal: ilustrar en talleres el flujo completo con `ms-swift`, Hugging Face Jobs y `uv-scripts`, dado que el coste de reproduccion es de minutos en una GPU A10G.
- Filtrado y busqueda visual en archivos fotograficos: preetiquetar lotes de imagenes por tema iconografico para habilitar busqueda por concepto antes de una revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las perdidas de entrenamiento y evaluacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 1,8479 |
| Perdida de evaluacion | 1,8682 |
| Epocas | 1,0 |
| Filas de entrenamiento | 200 |
| Tiempo de entrenamiento | 1,6 minutos |
| GPU de entrenamiento | a10g-large |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un VLM de 2B en precision completa requiere del orden de 5-6 GB solo para pesos, y en cuantizacion de 8 o 4 bits puede bajar a unos 2-3 GB, mas el coste de activaciones y de la torre de vision.
- GPU recomendadas: A10G (la usada para entrenar), A100 o H100 para lotes mayores; RTX 4090 o RTX 3090 para inferencia interactiva.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8-12 GB de VRAM o mas, aplicando cuantizacion al modelo base, aunque no hay mediciones publicadas para este adaptador.
- Opciones de despliegue: `swift infer` con `--adapters` (comando documentado por el autor); al ser un adaptador PEFT, puede cargarse con Transformers + PEFT sobre el modelo base y servirse con vLLM o TGI si estos soportan el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `davanstrien/qwen3-vl-2b-iconclass-swift-test` | Adaptador LoRA sobre base de 2B | No disponible (entrenado a 2048 tokens) | Adaptador PEFT especializado | No disponible | Hugging Face, 25 descargas |
| `Qwen/Qwen3-VL-2B-Instruct` | 2B | No disponible en esta ficha | VLM completo de proposito general | No disponible en esta ficha | Hugging Face, modelo base publico |
| Otros adaptadores Iconclass sobre VLMs | No disponible | No disponible | Adaptador PEFT | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar `Qwen/Qwen3-VL-2B-Instruct` junto con los pesos LoRA.
- Entrenado con solo 200 filas y 1 epoca: la especializacion es superficial y probablemente fragil fuera de la distribucion del dataset Iconclass.
- Las perdidas de entrenamiento y evaluacion son casi iguales y relativamente altas (en torno a 1,85), lo que indica un ajuste limitado incluso sobre los datos de entrenamiento.
- La torre de vision esta congelada, por lo que el adaptador no aprende representaciones visuales nuevas, solo reorienta la salida del modelo de lenguaje.
- Riesgo de alucinacion en las etiquetas generadas: no hay evaluacion publicada de precision o recall sobre Iconclass.
- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base y del dataset por separado.
- Idiomas no documentados; el comportamiento multilingue depende del modelo base y no ha sido evaluado tras el ajuste.
- Nombre con sufijo `test`: parece un experimento de validacion de flujo de trabajo, no un artefacto destinado a produccion.
- Sin benchmarks publicados ni evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davanstrien/qwen3-vl-2b-iconclass-swift-test
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/davanstrien/iconclass-vlm-brillfull
- Repositorio ms-swift: https://github.com/modelscope/ms-swift
- Receta de entrenamiento (script): https://huggingface.co/datasets/uv-scripts/finetune/raw/main/swift-vlm-sft.py
- Documentacion de Hugging Face Jobs: https://huggingface.co/docs/huggingface_hub/guides/jobs
- Organizacion uv-scripts: https://huggingface.co/uv-scripts
