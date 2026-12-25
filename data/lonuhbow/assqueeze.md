# Lonuhbow/assqueeze

## Resumen

`Lonuhbow/assqueeze` es un adaptador LoRA de tipo DreamBooth para generacion de imagen texto-a-imagen, entrenado sobre el modelo base Krea 2 (en concreto sobre el checkpoint RAW) y pensado para ejecutarse con el checkpoint destilado Turbo. Lo publica el usuario Lonuhbow en Hugging Face el 23 de diciembre de 2026, con licencia Apache 2.0 y un tamano de repositorio de 4,1 GB.

El modelo no es un generador autonomo: es un peso de adaptacion que se carga sobre `krea/Krea-2-Turbo` mediante la libreria `diffusers` y que modifica el comportamiento del pipeline para reproducir un concepto concreto activado por la palabra disparadora `TOK`. La relevancia practica es acotada: permite personalizar la generacion de imagenes del pipeline Krea 2 sin reentrenar el modelo completo, aprovechando la receta de inferencia en 8 pasos sin guia de clasificador del checkpoint Turbo.

Las especificaciones de arquitectura, datos de entrenamiento y benchmarks no estan documentadas en la informacion disponible, por lo que esta ficha se limita a lo que el repositorio declara de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion Krea 2; el trainer usa el pipeline Krea2 de diffusers |
| Parametros totales | no disponible (el repositorio ocupa 4,1 GB, sin desglose del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo texto-a-imagen, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el ejemplo oficial usa `torch_dtype=torch.bfloat16`) |
| Idiomas soportados | no disponibles (los prompts se pasan en texto, pero no hay listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con la tecnica DreamBooth sobre `krea/Krea-2-Raw` usando el entrenador de Krea 2 de `diffusers` (script `examples/dreambooth/README_krea2.md`). Krea 2 se distribuye en dos checkpoints: RAW, que es el base no destilado sobre el que se entrena el LoRA, y Turbo, un checkpoint destilado a 8 pasos para inferencia rapida. Segun la model card, los LoRA entrenados sobre RAW se expresan con fuerza cuando se aplican sobre Turbo.

No se documentan el numero de imagenes de entrenamiento, el numero de pasos, el rango del LoRA, la composicion del dataset ni si hubo tecnicas adicionales de alineacion. La model card conserva las secciones de limitaciones y detalles de entrenamiento en estado de plantilla sin completar ("TODO"). El uso de la palabra disparadora `TOK` indica un entrenamiento orientado a fijar un concepto a partir de un conjunto de imagenes propio.

## Capacidades

- Generacion de imagen texto-a-imagen condicionada por prompts de texto.
- Personalizacion de un concepto concreto mediante la palabra disparadora `TOK`.
- Composicion con el checkpoint base `krea/Krea-2-Turbo` usando la receta de 8 pasos y `guidance_scale=0.0` (sin classifier-free guidance).
- Carga y gestion de adaptadores mediante `diffusers`: ponderacion, fusion y combinacion de LoRA segun la documentacion oficial.
- Compatible con el ecosistema `diffusers` y con trabajos de entrenamiento gestionados (`hf_jobs` en las etiquetas del repositorio).
- No dispone de capacidades de texto, razonamiento, codigo, audio, vision por comprehension, tool calling ni agentes: es un adaptador de imagen.

## Casos de uso

- Generacion de imagenes de un producto o personaje concreto: cargando el LoRA sobre Krea-2-Turbo y usando `TOK` como activador, se obtienen imagenes del concepto aprendido sin reentrenar el modelo completo.
- Prototipado visual rapido: la receta Turbo de 8 pasos con `guidance_scale=0.0` reduce el coste frente a un base no destilado, lo que resulta util en iteraciones de diseno y variaciones de un mismo concepto.
- Integracion en un pipeline de `diffusers`: el adaptador se carga con `pipe.load_lora_weights("Lonuhbow/assqueeze")`, por lo que encaja en scripts de generacion por lotes existentes.
- Composicion de estilos: al ser un LoRA, puede combinarse y ponderarse con otros adaptadores sobre el mismo base, util para explorar mezclas de conceptos.
- Generacion de material de marca o contenido editorial para un nicho acotado, siempre que el concepto entrenado sea el que se necesita.
- Base para reentrenamiento o iteracion: el adaptador sirve como punto de partida para ajustar el concepto con nuevas imagenes siguiendo el mismo procedimiento DreamBooth sobre Krea-2-Raw.
- Evaluacion de adaptadores: util en estudios comparativos de LoRA sobre Krea 2, midiendo la fuerza de expresion de un adaptador RAW sobre el checkpoint Turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye galeria de imagenes ni comparaciones cuantitativas (FID, CLIP score, evaluaciones humanas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica. El adaptador se suma al checkpoint base Krea 2, que no tiene ficha de requisitos en la informacion proporcionada; el repositorio del LoRA ocupa 4,1 GB en disco.
- GPU recomendadas: no disponibles. El ejemplo oficial de la model card usa `.to("cuda")` con `torch.bfloat16`, lo que requiere una GPU con soporte de bfloat16.
- Cabe en GPU de consumo: no disponible; depende de los requisitos de memoria del pipeline Krea 2 base, que no se documentan.
- Opciones de despliegue: `diffusers` con `Krea2Pipeline` (unica via documentada). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. La receta declarada de 8 pasos y sin classifier-free guidance en el checkpoint Turbo reduce el coste computacional frente a un sampler no destilado, pero no se aportan medidas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA ni modelos de la familia Krea 2 con los que comparar parametros, contexto o rendimiento. Los unicos datos de referencia son los modelos base declarados (`krea/Krea-2-Raw` y `krea/Krea-2-Turbo`), de los que solo se conoce que Turbo es un checkpoint destilado a 8 pasos y RAW el base no destilado.

## Limitaciones y advertencias

- La model card conserva las secciones de "Intended uses", "How to use", "Limitations and bias" y "Training details" como plantillas sin completar; no hay guia de uso ni advertencias del autor.
- Riesgo de alucinacion visual y de deriva de estilo: el adaptador refuerza un concepto aprendido con un conjunto de imagenes no documentado, por lo que puede imponer sesgos del dataset de entrenamiento (encuadres, iluminacion, apariencia concreta).
- No hay datos sobre composicion del dataset, numero de imagenes ni filtrado de contenido, lo que impide evaluar sesgos conocidos.
- La palabra disparadora `TOK` es obligatoria segun la model card; sin ella el efecto del adaptador no se activa.
- La expresion del LoRA depende del checkpoint usado: la model card indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo; el comportamiento con otros checkpoints no esta documentado.
- No se documenta rendimiento con `guidance_scale` distinto de 0.0 ni con numero de pasos distinto de 8.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones de atribucion y aviso de cambios habituales; aun asi, el modelo base Krea 2 tiene sus propias condiciones y conviene verificarlas antes de produccion.
- En produccion, la ausencia de benchmarks y de ejemplos de salida obliga a evaluar manualmente la calidad antes de desplegar el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lonuhbow/assqueeze
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Paper de DreamBooth: https://dreambooth.github.io/
- Script de entrenamiento Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
