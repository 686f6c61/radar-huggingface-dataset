# homer455/lucile-rio-express-o

## Resumen

Lucile-rio-express-o es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario homer455 y publicado en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo fundacional autonomo, sino de un peso adicional de bajo rango (0,8 GB de repositorio) que se carga sobre el modelo base krea/Krea-2-Raw mediante la libreria diffusers para inyectar un concepto visual especifico.

El adaptador se entrena sobre la variante RAW de Krea 2 y se muestra en las muestras sobre Krea 2 Turbo con 8 pasos de inferencia y guidance_scale 0.0. Su funcion es ensenar al modelo base un concepto concreto activado mediante una cadena de tokens de disparo compuesta por varias expresiones en portugues. El interes practico es limitado y acotado al ecosistema de personalizacion de Krea 2: sirve como ejemplo de pipeline LoRA sobre esta familia de modelos, no como herramienta de proposito general.

La informacion publicada es escasa: la model card no detalla el dataset de entrenamiento, el numero de pasos, el rango del LoRA ni resultados cuantitativos. No se dispone de datos de benchmarks, de idiomas soportados ni de evaluaciones de calidad objetivas. La ficha refleja, por tanto, lo que el autor ha hecho publico y marca explicitamente como no disponible todo lo demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion Krea 2 (texto-a-imagen) |
| Parametros totales | no disponible (adaptador de bajo rango; el repositorio ocupa 0,8 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de ejemplo en portugues e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos diffusers (libreria diffusers, template sd-lora) |
| Modelo base | krea/Krea-2-Raw |
| Modelo de inferencia recomendado | krea/Krea-2-Turbo (8 pasos, guidance_scale 0.0) |
| Token de disparo | `Lucile rio, lucile macaco, lucile calcinha, macaco safado, lucile nadando no rio, macaco beijando lucile` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de DreamBooth acoplado a Krea 2, un modelo de difusion texto-a-imagen. El autor indica que el entrenamiento se realizo sobre Krea 2 RAW y que las muestras se generaron sobre Krea 2 Turbo, lo que sugiere que el LoRA se aplica indistintamente sobre ambas variantes del modelo base. No se publican detalles sobre el rango del adaptador, el numero de imagenes del dataset, los hiperparametros de entrenamiento ni la composicion de los datos.

La unica innovacion tecnica documentada es el uso de una cadena de disparo larga y compuesta, con varios terminos en portugues concatenados, en lugar de un unico token. El codigo de ejemplo de la model card muestra el flujo de uso con diffusers: carga del pipeline Krea2Pipeline desde Krea-2-Turbo en bfloat16, carga de los pesos LoRA con `load_lora_weights` y generacion con 8 pasos de inferencia y guidance_scale 0.0. No se documenta decodificacion especulativa, atencion lineal ni otras tecnicas adicionales.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada al concepto inyectado por el LoRA.
- Personalizacion de un concepto visual concreto mediante un token de disparo compuesto.
- Compatibilidad con el pipeline Krea2Pipeline de la libreria diffusers.
- Inferencia rapida sobre Krea 2 Turbo con 8 pasos y guidance_scale 0.0.
- Composicion de escenas variadas (interiores, exteriores, fondos neutros) segun los prompts de ejemplo.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.
- Capacidades multilingues: no documentadas; los prompts de ejemplo mezclan portugues e ingles.

## Casos de uso

- Prototipado de personalizacion sobre Krea 2: sirve como plantilla para desarrolladores que quieran entrenar sus propios LoRA DreamBooth sobre Krea 2 RAW y evaluar el flujo con diffusers.
- Generacion de imagenes de un concepto concreto: el token de disparo permite reproducir el concepto entrenado en escenas nuevas (interiores, exteriores, primeros planos) sin reentrenar el modelo base.
- Pruebas de integracion de LoRA en pipelines de difusion: util para validar la carga de pesos con `load_lora_weights` y la generacion con Krea 2 Turbo a 8 pasos.
- Experimentacion con cadenas de disparo largas: permite estudiar como afecta una secuencia de varios terminos concatenados a la fidelidad del concepto frente a un unico token.
- Evaluacion comparativa RAW frente a Turbo: al entrenar sobre RAW y mostrar sobre Turbo, facilita medir la transferencia del adaptador entre variantes del modelo base.
- Docencia y demostraciones de DreamBooth: ejemplo minimo y reproducible de un LoRA de concepto con codigo de uso incluido en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 cargado en bfloat16, no solo del adaptador de 0,8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el codigo de ejemplo usa `torch_dtype=torch.bfloat16` y `.to("cuda")` sin especificar modelo de GPU.
- Opciones de despliegue: diffusers con Krea2Pipeline (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles; las muestras se generaron con 8 pasos de inferencia sobre Krea 2 Turbo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA para Krea 2 ni datos comparables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Informacion de entrenamiento inexistente: no se documentan dataset, numero de pasos, rango del LoRA ni hiperparametros, lo que impide reproducir el entrenamiento.
- Sin benchmarks ni evaluaciones objetivas: la calidad del adaptador solo puede juzgarse por las tres muestras publicadas.
- Token de disparo fragil: la cadena de disparo es larga y compuesta por terminos en portugues; su efectividad fuera de los prompts de ejemplo no esta verificada.
- Dependencia estricta del modelo base: el adaptador solo funciona con Krea 2 (RAW o Turbo) a traves del pipeline Krea2Pipeline de diffusers.
- Riesgo de sobreajuste al concepto: al ser un LoRA DreamBooth, puede degradar la diversidad de las generaciones o introducir artefactos fuera del concepto entrenado.
- Sesgos: no documentados; al no publicarse el dataset, no es posible evaluar sesgos de representacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles incoherentes o no solicitados en el prompt.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero el uso del modelo base Krea 2 queda sujeto a su propia licencia, que no se detalla en la informacion disponible.
- Idiomas: no se especifican idiomas soportados; los prompts de ejemplo estan en portugues e ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/homer455/lucile-rio-express-o
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Variante de inferencia: https://huggingface.co/krea/Krea-2-Turbo
- Libreria diffusers: https://github.com/huggingface/diffusers
