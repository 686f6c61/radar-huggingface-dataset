# Mayradai/Qwen2.1_quality_lora

## Resumen

Quality LoRA and ID LoRA for Qwen-Image 2.1 es un par de adaptadores LoRA publicados por el usuario Mayradai para el modelo base Qwen/Qwen-Image-2.1 (y su variante Turbo) de Alibaba Qwen. El primero, `Q2.1_Quality_lora.safetensors` (117 MB, rango 32), mejora la generacion texto-a-imagen y las ediciones generales: iluminacion mas natural, escenas mas completas y personas integradas de forma coherente con el entorno. El segundo, `Q2.1_id_lora.safetensors` (59 MB, rango 16), esta especializado en intercambio de caras y cabezas (face swap) y debe cargarse junto al LoRA de calidad con una fuerza de 0.6.

El modelo resuelve un problema concreto de los pipelines de edicion de imagen con difusion: la perdida de identidad y de coherencia fotografica en tareas de susticion facial y edicion fina. Los LoRA se entrenaron y probaron en ComfyUI sobre el modelo Turbo cuantizado a int8 (`qwen_image_2.1_turbo_int8_convrot`), con 8 pasos, sampler euler y CFG 1, usando Qwen3-VL 8B como text encoder y un VAE alternativo (texture-fix VAE). No requieren trigger word.

Es relevante ahora porque demuestra el ecosistema de adaptadores de bajo coste sobre modelos de imagen de Qwen: con 0.4 GB de repo y sin reentrenar el modelo base, se obtienen mejoras medibles en tareas de edicion (por ejemplo, 29 de 30 aciertos en eliminacion de objetos con prompts que describen el fondo). La licencia es `qwen-research` y el autor restringe explicitamente el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen-Image-2.1 y Qwen/Qwen-Image-2.1-Turbo; el modelo base es un modelo de difusion texto-a-imagen |
| Parametros totales | No disponible (adaptadores: Quality LoRA rango 32, 117 MB; ID LoRA rango 16, 59 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base Turbo se uso en int8 (`qwen_image_2.1_turbo_int8_convrot`); el LoRA se distribuye en safetensors |
| Idiomas soportados | No disponibles (los prompts de la model card estan en ingles) |
| Licencia | `qwen-research` (licencia "other", enlazada al repositorio de Qwen-Image-2.1); uso no comercial |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

Se trata de dos adaptadores LoRA sobre el modelo de difusion Qwen-Image 2.1, no de un modelo completo. El LoRA de calidad tiene rango 32 y 117 MB; el LoRA de identidad tiene rango 16 y 59 MB. El autor indica que el ID LoRA se entreno con el Quality LoRA cargado a fuerza 1.0 y que no lo ha probado de forma aislada. No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor solo menciona "Improved using Qwen" y que las pruebas se hicieron con imagenes fuera del conjunto de entrenamiento.

La innovacion practica esta en el flujo de trabajo documentado: ajustes concretos de inferencia (8 pasos, euler, CFG 1, sigmas especificos), uso de Qwen3-VL 8B como encoder de texto y del texture-fix VAE, y una guia de prompting muy detallada con plantillas para face swap, head swap, cambio de ropa, adicion de personas, eliminacion de objetos, upscaling de rostros y ediciones fantasia. El autor reporta tasas de exito medidas en pruebas propias pequenas: por ejemplo, 29 de 30 aciertos en eliminacion cuando se nombra lo que hay detras del objeto, frente a 21 de 30 con la formulacion corta; y fallo en 16 de 16 pruebas al invertir la direccion del swap.

## Capacidades

- Generacion texto-a-imagen con prompts en lenguaje natural de 10 a 45 palabras (la mayoria de los prompts de entrenamiento rondaban las 18 palabras).
- Edicion de imagen guiada por instrucciones: sustitucion de cara, sustitucion de cabeza (cara y pelo), cambio de ropa, adicion de personas a una escena, eliminacion de objetos con reconstruccion del fondo, ampliacion de retrato a cuerpo completo, giro de cabeza y ediciones creativas (por ejemplo, convertir un iguana en dragon).
- Face swap e identidad: el ID LoRA preserva tono de piel, posicion de la cabeza e iluminacion; la fuerza recomendada es 0.6 (a 1.0 aparecen derivas de tono de piel, piel palida y brillante y pelo mas duro).
- Upscaling de rostros con detalle de piel realista (poros, lineas finas, variacion de tono), con el tamano de salida controlado por el nodo Scale del workflow, no por el texto.
- Integracion con ComfyUI mediante workflows JSON incluidos que usan solo nodos nativos (requiere una version de ComfyUI con el nodo `Text Encode Qwen Image 2.1`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio; el pipeline es exclusivamente image-to-image / text-to-image.

## Casos de uso

- Intercambio de caras en retratos y fotografia de producto: cargando Quality LoRA a 1.0 e ID LoRA a 0.6, el modelo sustituye el rostro de `<image1>` por el de `<image2>` manteniendo pelo, ropa, pose, expresion, iluminacion y fondo; util para pruebas de casting o maquetas visuales no comerciales.
- Edicion de vestuario en e-commerce: reemplazar la ropa de una modelo por un outfit de referencia con ajuste natural al cuerpo, conservando cara, pelo, pose y fondo, para previsualizar colecciones sin sesion fotografica.
- Eliminacion de objetos en fotografia de arquitectura o inmobiliaria: eliminar bicicletas, mobiliario o elementos no deseados reconstruyendo pared y pavimento; el autor documenta 29 de 30 aciertos cuando el prompt nombra el material del fondo.
- Composicion publicitaria: anadir una persona de una segunda imagen a una escena existente con tamano realista y luz coherente, manteniendo la escena original intacta.
- Restauracion y mejora de retratos: upscaling de fotos de rostro con detalle de piel realista manteniendo identidad y expresion, con salida controlada por el workflow (el autor usa 1248 x 1696).
- Edicion creativa y concept art: transformaciones de fantasia (animales en criaturas, cambios de estilo) sobre una imagen base conservando encuadre, luz y pose.
- Generacion texto-a-imagen de escenas con personas: con solo el Quality LoRA se obtienen escenas mas completas y personas integradas en el entorno, adecuado para ilustracion y moodboards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score u similares) en la informacion disponible. El autor aporta unicamente tasas de exito de pruebas propias pequenas, que el mismo califica de orientativas:

| Prueba | Resultado reportado |
|---|---|
| Eliminacion nombrando lo que hay detras del objeto | 29 de 30 |
| Eliminacion con prompt corto ("Remove X. Keep the rest...") | 21 de 30 |
| Swap con direccion invertida (`<image1>` sobre `<image2>`) | 0 de 16 (fallo en todas) |
| Barrido de fuerza del ID LoRA (0.4, 0.6, 0.8, 1.0) | 6 swaps; 0.6 mejor equilibrio |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base Qwen-Image-2.1-Turbo (int8) y del text encoder Qwen3-VL 8B; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles. El flujo documentado usa el modelo Turbo en int8, lo que sugiere GPUs de gama alta consumer o profesional, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: no confirmado; el uso de int8 y 8 pasos de muestreo apunta a que si es viable en GPUs consumer de gama alta, pero no hay datos del autor.
- Opciones de despliegue: ComfyUI (flujo principal documentado, con nodos nativos y nodo `Text Encode Qwen Image 2.1`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles. Solo se conocen los ajustes de muestreo (8 pasos, euler, CFG 1) y resoluciones de trabajo (aproximadamente 1 MP para ediciones, 2 MP para texto-a-imagen).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas del mismo ecosistema:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quality LoRA + ID LoRA (Mayradai) | LoRA sobre Qwen-Image-2.1 | Adaptadores de 117 MB y 59 MB (rango 32 y 16) | No disponible | qwen-research (no comercial) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion texto-a-imagen | No disponible | No disponible | qwen-research | Hugging Face (modelo oficial de Qwen) |
| Qwen/Qwen-Image-2.1-Turbo | Variante acelerada del base | No disponible | No disponible | qwen-research | Hugging Face (modelo oficial de Qwen) |
| texture-fix VAE for Qwen-Image-2.1 | VAE alternativo | No disponible | No aplica | No disponible | Hugging Face (madebyollin) |

No se conocen en la informacion disponible otros LoRA comparables de face swap o calidad para este modelo base.

## Limitaciones y advertencias

- Licencia `qwen-research`: el autor indica explicitamente "Non-commercial use only"; cualquier uso comercial requiere revisar la licencia de Qwen-Image-2.1 y probablemente permisos adicionales.
- El ID LoRA no se ha probado de forma aislada; se entreno con el Quality LoRA a 1.0 y su comportamiento sin el es desconocido.
- A fuerza 1.0 el ID LoRA produce pelo y piel duros, deriva clara de tono de piel y, en fotos con dos personas, puede aplicar la nueva cara a la persona equivocada; el autor recomienda 0.6.
- La direccion del swap es critica: invertir `<image1>` y `<image2>` fallo en 16 de 16 pruebas.
- El componente de expresion del ID LoRA solo se entreno con prompts que mencionan "facial expression"; omitirlo puede degradar el resultado.
- Las tasas de exito provienen de pruebas propias pequenas con imagenes fuera del conjunto de entrenamiento; no son benchmarks reproducibles ni estadisticamente robustos.
- Riesgo de alucinacion y artefactos en reconstruccion de fondos (eliminacion de objetos) y en ediciones complejas; el autor documenta que "Not better than base" en algunos casos.
- El modelo base y los LoRA estan orientados a prompts en ingles; no hay informacion sobre soporte multilingue.
- Requiere una version de ComfyUI con el nodo `Text Encode Qwen Image 2.1`; los workflows incluidos usan solo nodos nativos, pero versiones antiguas no funcionaran.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad ni mantenimiento demostrado.
- El autor no publica datos de sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mayradai/Qwen2.1_quality_lora
- Modelo base Qwen/Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- VAE alternativo (texture-fix VAE): https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- Workflow de edicion y face swap: workflows/Q2.1_edit_and_face_swap.json (dentro del repositorio)
- Workflow texto-a-imagen: workflows/Q2.1_text_to_image.json (dentro del repositorio)
