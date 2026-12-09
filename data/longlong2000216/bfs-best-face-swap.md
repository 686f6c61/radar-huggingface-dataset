# longlong2000216/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una coleccion de adaptadores LoRA para modelos de difusion orientados a la edicion de imagenes, especializada en el reemplazo de cara, cabeza y cuerpo (face swap, head swap y body swap). No se trata de un modelo generativo autonomo, sino de un conjunto de pesos que se acoplan sobre modelos base de tercera generacion como Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein (4B y 9B), Krea 2 y, de forma experimental, LTX-2. Lo publica el usuario longlong2000216 bajo licencia MIT.

El problema que aborda es la transferencia de identidad facial y corporal entre imagenes de referencia y escenas objetivo, una tarea que los modelos de edicion generalistas resuelven de forma inconsistente. BFS empaqueta contratos de uso especificos por version: cada release define su modelo base, el orden de las imagenes de entrada (varios releases de head swap usan primero el cuerpo y despues la cara de referencia), el prompt y el flujo de trabajo en ComfyUI. Incluye tambien una variante de body swap selectivo que sustituye unicamente a la persona marcada en magenta, pensada para fotos de grupo.

El repositorio ocupa 13,3 GB e incluye pesos en formato safetensors, workflows JSON de ComfyUI y guias en Markdown por familia de modelo base. Es relevante para desarrolladores que construyen pipelines de edicion de imagen con identidad controlada, aunque su naturaleza de LoRA implica que hereda las capacidades y limitaciones del modelo base sobre el que se aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusion de imagen; no es un modelo autonomo |
| Parametros totales | no disponible (depende del rango del LoRA y del modelo base; se mencionan variantes rank 16, 32, 64 y 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a difusion de imagen) |
| Tipos de cuantizacion | pesos en safetensors; se referencian variantes fp16 y fp32 del modelo base (FLUX.2 Klein fp8 como base) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BFS no entrena un transformer de difusion desde cero: son adaptadores LoRA que se inyectan en las capas de atencion y proyeccion de los modelos base. El repositorio cubre varias familias simultaneamente, lo que implica que cada LoRA esta ajustado a la arquitectura concreta de su base: Qwen Image 2.1 y Qwen Image Edit para el flujo principal, FLUX.2 Klein en sus variantes 4B y 9B (incluidas versiones fp8), Krea 2 Raw y LTX-2 en fase experimental. Los pesos se distribuyen en distintos rangos (se observan ficheros con rank 16 fp16, rank 32 fp32, rank 64 y rank 128), lo que sugiere un compromiso entre fidelidad de identidad y tamano del adaptador.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma estandar a LoRA de difusion). La innovacion practica del proyecto es el contrato de uso por version: orden de entrada fijo, fuerza de LoRA recomendada de 1.0 como punto de partida y workflows de ComfyUI listos para cargar. La variante de body swap selectivo con marcado magenta es una tecnica de enmascaramiento por color para aislar al sujeto objetivo en escenas con varias personas.

## Capacidades

- Face swap: transferencia de identidad facial desde una imagen de referencia a una escena objetivo.
- Head swap: reemplazo completo de la cabeza, con versiones V1, V1.1 y alternativas para distintos modelos base.
- Body swap: sustitucion del cuerpo completo sobre Qwen Image 2.1 y Krea 2.
- Body swap selectivo: reemplazo limitado a la persona marcada en magenta, util en fotos de grupo y escenas concurridas.
- Edicion de imagen guiada por prompt en ingles a traves del modelo base (Qwen Image Edit 2509/2511).
- Integracion con ComfyUI mediante workflows JSON incluidos en el repositorio.
- Compatibilidad multi-modelo: Qwen Image 2.1, Qwen Image Edit, FLUX.2 Klein 4B/9B, Krea 2 y LTX-2 experimental.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion/edicion de imagen.

## Casos de uso

- Produccion audiovisual y previsualizacion de casting: aplicar un head swap sobre un actor de referencia para evaluar como encaja un rostro en una escena antes de rodar, usando el workflow de Qwen Image 2.1 con fuerza de LoRA 1.0.
- Postproduccion de fotografia de retrato: corregir o sustituir una cara en una sesion fotografica manteniendo iluminacion y encuadre, apoyandose en el LoRA de face swap sobre Qwen Image Edit 2509.
- Fotos de grupo con sustitucion controlada: usar la variante selectiva magenta para reemplazar solo a una persona concreta sin alterar al resto, gracias al enmascaramiento por color.
- Creacion de contenido para videojuegos y avatares: generar variantes de un personaje con distintos cuerpos o cabezas sobre Krea 2, manteniendo coherencia de estilo.
- Pruebas de vestuario y prototipado de personajes: combinar body swap con el modelo base para previsualizar un cuerpo o complexion distinta sobre una pose existente.
- Flujos de edicion por lotes en ComfyUI: encadenar el LoRA en un pipeline automatizado que procese varias imagenes con el mismo contrato de entrada, aprovechando los workflows JSON incluidos.
- Experimentacion con video generativo: probar el head swap sobre LTX-2 (pesos experimentales) para secuencias cortas, asumiendo menor estabilidad que en imagen fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende enteramente del modelo base. Qwen Image 2.1 y FLUX.2 Klein 9B requieren GPUs de gama alta; las variantes 4B y fp8 reducen el requisito.
- GPU recomendadas: no disponible en la documentacion; por el tamano de los modelos base, se orienta a A100, H100 o RTX 4090 para las variantes de 9B, y a GPUs consumer de 16-24 GB para las variantes 4B y fp8.
- Cabe en GPU consumer: probable en las variantes FLUX.2 Klein 4B y fp8, y en Qwen Image Edit con cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI (soporte principal, con workflows JSON incluidos) y diffusers (libreria declarada en el repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS (Best Face Swap) | Coleccion de LoRA sobre Qwen/FLUX/Krea/LTX | no disponible (adaptadores) | no aplica | MIT | Hugging Face, 0 descargas |
| Qwen Image Edit 2511 | Modelo base de edicion de imagen | no disponible en la info | no aplica | no disponible en la info | Hugging Face (Qwen) |
| FLUX.2 Klein 4B/9B | Modelo base de difusion | 4B / 9B | no aplica | no disponible en la info | Hugging Face (Black Forest Labs) |
| Krea 2 Raw | Modelo base de difusion | no disponible | no aplica | no disponible en la info | Hugging Face (Krea) |

BFS se diferencia de sus modelos base en que no genera desde cero, sino que anade la capacidad especifica de transferencia de identidad; la comparacion directa de rendimiento no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Riesgo etico y legal alto: la model card advierte explicitamente de no usar ni compartir resultados con figuras publicas o personas sin consentimiento. El face swap sin consentimiento puede infringir derechos de imagen y normativa de proteccion de datos.
- La licencia MIT cubre los pesos del repositorio, pero el uso comercial esta condicionado por las licencias de los modelos base (Qwen, FLUX.2 Klein, Krea 2, LTX-2), que no se detallan en la informacion disponible.
- Los resultados de los ejemplos son demostraciones, no una garantia de resultados identicos en otras imagenes.
- Dependencia estricta del contrato de version: usar el LoRA con el modelo base equivocado, el orden de entrada incorrecto o un workflow desactualizado produce resultados defectuosos.
- Requiere prompts en ingles; no hay soporte multilingue declarado.
- Riesgo de artefactos y perdida de coherencia en escenas complejas, oclusiones o iluminacion inconsistente, inherente a los LoRA de difusion.
- Los pesos de LTX-2 son experimentales y no aptos para produccion.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria ni evidencia de robustez en produccion.
- No es un modelo de lenguaje: no soporta razonamiento, codigo ni tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/longlong2000216/BFS-Best-Face-Swap
- Guia Qwen Image 2.1 (head): docs/qwen-image-2.1.md
- Guia Qwen Image 2.1 (body): docs/qwen-image-2.1-body.md
- Guia body swap selectivo: docs/qwen-image-2.1-body-selective.md
- Guia Qwen Image Edit: docs/qwen-image-edit.md
- Guia FLUX 2 Klein: docs/flux-2-klein.md
- Guia Krea 2: docs/krea-2.md
- Guia LTX-2 experimental: docs/ltx-2.md
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen Edit: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base FLUX.2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
