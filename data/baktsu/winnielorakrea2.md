# Baktsu/winnielorakrea2

## Resumen

winnielorakrea2 es un adaptador LoRA de tipo DreamBooth para generacion de imagen a partir de texto, entrenado por el usuario Baktsu sobre el modelo base Krea 2 en su variante RAW (krea/Krea-2-Raw) y pensado para ejecutarse sobre la variante Turbo (krea/Krea-2-Turbo). El adaptador introduce un concepto personalizado que se activa mediante la palabra clave (trigger word) `TOK`, siguiendo el flujo de entrenamiento del trainer oficial de Krea 2 en la libreria diffusers.

El modelo se publica como pesos LoRA en formato safetensors bajo licencia Apache 2.0, con un tamano de repositorio de aproximadamente 0,8 GB. Su relevancia es limitada y muy especifica: no es un modelo fundacional, sino un ajuste ligero que demuestra el flujo de trabajo de personalizacion sobre la familia Krea 2, donde los LoRA entrenados sobre RAW se transfieren con buena fidelidad a Turbo para inferencia rapida en 8 pasos.

La model card es practicamente una plantilla autogenerada: no documenta el dataset de entrenamiento, los hiperparametros, la resolucion de entrenamiento ni ejemplos visuales, y contiene secciones marcadas como TODO. Cualquier evaluacion seria de su calidad requiere probar el adaptador directamente sobre el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (pesos LoRA; el modelo base no se distribuye en este repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible; los pesos se publican en safetensors y el ejemplo usa bfloat16 |
| Idiomas soportados | No disponible (prompts de texto; el modelo base determina el soporte linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth entrenado con el script de entrenamiento de Krea 2 incluido en diffusers (examples/dreambooth/README_krea2.md). El modelo base Krea 2 se distribuye en dos checkpoints: RAW, que es la base no destilada sobre la que se entrena, y Turbo, un checkpoint destilado de 8 pasos para inferencia rapida. Segun la model card, los LoRA entrenados sobre RAW se expresan con fuerza sobre Turbo, de modo que el flujo recomendado es entrenar en RAW e inferir en Turbo.

No se dispone de informacion sobre el numero de imagenes del dataset, la resolucion, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas de regularizacion o prior preservation. La unica palabra clave documentada es `TOK`, que debe incluirse en el prompt para activar el concepto aprendido. Tampoco se documenta ninguna innovacion tecnica adicional en el adaptador.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el pipeline Krea2Pipeline de diffusers.
- Personalizacion de un concepto concreto mediante la palabra clave `TOK` (DreamBooth LoRA).
- Inferencia rapida en 8 pasos sin classifier-free guidance (guidance_scale=0.0) cuando se carga sobre Krea-2-Turbo.
- Compatibilidad con las utilidades de diffusers para cargar, ponderar, fusionar y combinar LoRA (load_lora_weights, fusion de adaptadores).
- No dispone de soporte de tool calling, agentes, vision, audio ni modos de razonamiento: es exclusivamente un adaptador de difusion para imagen.

## Casos de uso

- Personalizacion de marca o personaje: entrenar un LoRA con imagenes de un producto, personaje o estilo concreto y generar variaciones coherentes invocando `TOK` en el prompt, aprovechando que el adaptador se ejecuta sobre Turbo en solo 8 pasos.
- Generacion rapida de conceptos en prototipado: al cargarse sobre Krea-2-Turbo con guidance_scale=0.0, permite iterar bocetos en pocos pasos, adecuado para exploracion visual temprana.
- Pruebas de concepto de DreamBooth sobre Krea 2: sirve como referencia reproducible del flujo de entrenamiento RAW y despliegue en Turbo documentado por diffusers.
- Combinacion de estilos: al ser un LoRA estandar, puede fusionarse o ponderarse junto a otros adaptadores mediante las utilidades de diffusers para mezclar el concepto `TOK` con otros estilos.
- Generacion de material grafico para proyectos personales o internos: la licencia Apache 2.0 permite uso comercial del adaptador, siempre que se respeten las condiciones del modelo base Krea 2.
- Experimentacion academica con adaptadores de bajo rango: util como caso de estudio del coste (0,8 GB de repositorio) y del comportamiento de LoRA entrenados en RAW al transferirse a un checkpoint destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni galeria de ejemplos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2, no del LoRA (que anade una fraccion minima de memoria). El ejemplo oficial usa torch.bfloat16 en CUDA.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo de la model card asume una GPU CUDA con soporte de bfloat16.
- Cabe en GPU de consumo: no confirmado; al ser un LoRA sobre un modelo de difusion, la viabilidad depende del checkpoint base Krea-2-Turbo y de su cuantizacion, datos no disponibles.
- Opciones de despliegue: diffusers con Krea2Pipeline (flujo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles; la receta Turbo de 8 pasos sin CFG sugiere una inferencia muy rapida, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baktsu/winnielorakrea2 | LoRA DreamBooth sobre Krea 2 | No disponible (adaptador) | No aplica | Apache 2.0 | Hugging Face, 25 descargas |
| krea/Krea-2-Raw | Modelo base de difusion (no destilado) | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| krea/Krea-2-Turbo | Modelo base destilado (8 pasos) | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Otros LoRA DreamBooth para Krea 2 | Adaptadores de bajo rango | No disponible | No aplica | Variable | Hugging Face |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada con secciones TODO: no documenta dataset, hiperparametros, resolucion ni sesgos conocidos.
- Riesgo de alucinacion visual y de sobreajuste al concepto: sin ejemplos publicados no es posible evaluar la fidelidad ni la diversidad de las generaciones.
- El adaptador solo funciona con el modelo base Krea 2 (RAW para entrenamiento, Turbo para inferencia); no es utilizable con otras arquitecturas.
- La palabra clave `TOK` es obligatoria para activar el concepto; su ausencia produce generaciones sin el efecto del LoRA.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base Krea 2 puede estar sujeto a condiciones adicionales no detalladas en esta ficha.
- El modelo no tiene capacidades de texto, codigo, razonamiento ni multilingues; cualquier expectativa fuera de la generacion de imagen es inadecuada.
- El numero de descargas (25) y de likes (0) indica un uso muy reducido y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Baktsu/winnielorakrea2
- Modelo base RAW: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- DreamBooth (paper): https://dreambooth.github.io/
- Trainer de Krea 2 en diffusers: https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/README_krea2.md
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
- Repositorio diffusers: https://github.com/huggingface/diffusers
