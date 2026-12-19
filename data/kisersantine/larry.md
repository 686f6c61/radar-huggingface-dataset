# kisersantine/larry

## Resumen

`kisersantine/larry` es un adaptador LoRA de tipo DreamBooth para generacion de imagenes texto-a-imagen, entrenado por el usuario kisersantine sobre el modelo base `krea/Krea-2-Raw` y pensado para ejecutarse sobre el checkpoint destilado `krea/Krea-2-Turbo`. Se trata, por tanto, de un fine-tuning ligero y no de un modelo fundacional: el repo pesa 0,8 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo.

El adaptador responde a la palabra de activacion `Larry`, lo que sugiere que el objetivo del entrenamiento es ensenar al modelo la identidad o el estilo de un sujeto concreto llamado Larry. Su relevancia practica es limitada: se publico con la model card generada automaticamente por el script de entrenamiento de diffusers, sin ejemplos, sin datos de entrenamiento y con 7 descargas y 0 likes en el momento de la consulta.

Al estar construido sobre la familia Krea 2, hereda la arquitectura y las capacidades del modelo base (que no se detallan en la informacion disponible), y su licencia apache-2.0 permite uso comercial del adaptador, aunque el uso efectivo depende de la licencia del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion texto-a-imagen de la familia Krea 2; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (el repo ocupa 0,8 GB en safetensors, correspondientes al adaptador) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el ejemplo de la model card usa `torch.bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA para diffusers) |

## Arquitectura y entrenamiento

El adaptador se entreno mediante DreamBooth con el trainer de Krea 2 de diffusers (`examples/dreambooth/README_krea2.md`), sobre el checkpoint `krea/Krea-2-Raw`. La familia Krea 2 se distribuye en dos variantes: RAW, que es la base no destilada sobre la que se recomienda entrenar, y Turbo, un checkpoint destilado de 8 pasos para inferencia rapida y de alta calidad. La model card indica que los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, lo que permite combinar un entrenamiento mas estable con una generacion muy rapida.

No se proporcionan datos sobre el numero de imagenes, pasos de entrenamiento, learning rate, rango del LoRA ni composicion del dataset; la model card conserva los marcadores `[TODO]` en las secciones de detalles de entrenamiento y limitaciones. La innovacion tecnica relevante no esta en el adaptador en si, sino en el flujo de trabajo: entrenar sobre RAW y desplegar sobre Turbo con 8 pasos y `guidance_scale=0.0` (sin classifier-free guidance).

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por la palabra de activacion `Larry`.
- Personalizacion de un sujeto o estilo concreto mediante DreamBooth LoRA, sin reentrenar el modelo base.
- Compatibilidad con la libreria diffusers mediante `Krea2Pipeline` y `load_lora_weights`.
- Inferencia rapida en 8 pasos sobre Krea-2-Turbo, sin classifier-free guidance.
- Composicion, ponderacion y fusion de LoRA con otros adaptadores segun la documentacion de diffusers.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni multilingueismo, por tratarse de un modelo de difusion de imagen.

## Casos de uso

- Generacion de retratos o ilustraciones de un personaje concreto llamado Larry: el adaptador fija la identidad del sujeto y permite generar variaciones de pose, iluminacion y escenario con el prompt `Larry` mas descriptores adicionales.
- Creacion de assets para videojuegos o narrativa visual: al mantener consistencia de personaje entre imagenes, resulta util para prototipar sprites, retratos de dialogo o ilustraciones de capitulos.
- Pruebas de concepto de personalizacion con DreamBooth: sirve como ejemplo reproducible del flujo RAW/Turbo de Krea 2 para equipos que quieran entrenar sus propios LoRA.
- Generacion rapida de bocetos en 8 pasos: al ejecutarse sobre Krea-2-Turbo sin CFG, es adecuado para iterar prompts en un bucle de exploracion visual.
- Composicion con otros LoRA: puede fusionarse o ponderarse junto a adaptadores de estilo para combinar identidad y estetica en un mismo pipeline.
- Demostraciones y tutoriales de diffusers: el snippet de la model card es directamente ejecutable y sirve como plantilla para cargar adaptadores LoRA en `Krea2Pipeline`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint base Krea-2-Turbo, que no se detalla. El adaptador en si ocupa 0,8 GB en disco y se carga en bfloat16.
- GPU recomendadas: no disponible. El ejemplo oficial usa `torch_dtype=torch.bfloat16` y `.to("cuda")`, lo que requiere una GPU con soporte de bfloat16 (Ampere o superior, como RTX 30/40, A100 o H100).
- Cabe en GPU consumer: previsiblemente si, en GPUs con bfloat16 y VRAM suficiente para el modelo base, aunque no se especifica la VRAM minima.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles; la model card solo indica que Turbo usa 8 pasos de inferencia sin classifier-free guidance.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, cualquier otro LoRA de DreamBooth para Krea 2 tendria un perfil equivalente (adaptador safetensors de menos de 1 GB, licencia heredada del autor, palabra de activacion propia), pero no se identifican alternativas concretas en la informacion disponible.

## Limitaciones y advertencias

- La model card esta generada automaticamente y conserva secciones `[TODO]` sin completar: no hay descripcion del dataset, ni ejemplos de salida, ni analisis de sesgos.
- Riesgo de sobreajuste al sujeto de entrenamiento y de degradacion de la calidad fuera del dominio aprendido, algo habitual en DreamBooth con pocos datos; no se documenta el tamano del dataset.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion, no evaluado por el autor.
- La palabra de activacion `Larry` puede colisionar con prompts que mencionen ese nombre de forma generica.
- El adaptador esta pensado para Krea-2-Turbo; su comportamiento sobre Krea-2-Raw u otros checkpoints no esta documentado.
- Aunque el adaptador declara licencia apache-2.0, el uso comercial efectivo depende de los terminos del modelo base Krea 2, que no se detallan en la informacion disponible.
- Repositorio con 7 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad ni de pruebas en produccion.
- No se especifican requisitos de VRAM ni latencias, por lo que el dimensionamiento de infraestructura debe hacerse a partir del checkpoint base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kisersantine/larry
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (paper): https://dreambooth.github.io/
- Trainer de Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
