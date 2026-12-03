# Nbunberry/tokk

## Resumen

Nbunberry/tokk es un adaptador LoRA de tipo DreamBooth para el modelo de difusion texto-a-imagen Krea 2, desarrollado por el usuario Nbunberry y publicado bajo licencia Apache 2.0. El adaptador ensena al modelo base un concepto visual concreto que se invoca mediante el token disparador `[TOKK]`, segun los ejemplos de la model card (un objeto fotografiado sobre una mesa de madera, en exterior sobre hierba o en primer plano sobre fondo liso).

El modelo se entreno sobre Krea 2 RAW y las muestras publicadas se generaron con Krea 2 Turbo en 8 pasos de inferencia con `guidance_scale=0.0`, lo que indica que el adaptador esta pensado para usarse tanto con la variante RAW como con la variante Turbo destilada. Se distribuye en formato diffusers y ocupa aproximadamente 1,0 GB en el repositorio, un tamano coherente con un LoRA de rango moderado sobre un modelo de difusion de gran tamano.

Es relevante para quien quiera incorporar un concepto personalizado (producto, personaje, objeto) a un pipeline de generacion de imagenes basado en Krea 2 sin reentrenar el modelo completo. La ficha se limita a los datos publicados: la model card no detalla hiperparametros de entrenamiento, numero de imagenes del dataset ni resultados cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en el formato del repo, ~1,0 GB) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (compatible con `load_lora_weights`) |
| Modelo base | krea/Krea-2-Raw |
| Token disparador | `[TOKK]` |
| Libreria | diffusers |
| Descargas | 48 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con la tecnica DreamBooth sobre Krea 2 RAW, un modelo de difusion texto-a-imagen. DreamBooth permite ensenar un concepto o instancia concreta a un modelo generativo con un conjunto reducido de imagenes y un token unico, en este caso `[TOKK]`. El LoRA se inyecta sobre las capas del modelo base sin modificar sus pesos originales, lo que reduce el coste de almacenamiento y permite cargarlo y descargarlo dinamicamente en el pipeline.

La model card no especifica el numero de imagenes de entrenamiento, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni la composicion del dataset. Tampoco indica si se aplicaron tecnicas adicionales como regularizacion por clase o aumento de datos. Las muestras publicadas se generaron con Krea 2 Turbo a 8 pasos y `guidance_scale=0.0`, lo que sugiere que el adaptador funciona en el regimen de inferencia rapida de la variante Turbo.

## Capacidades

- Generacion de imagenes texto-a-imagen del concepto aprendido mediante el token `[TOKK]`.
- Composicion del concepto en distintos entornos: interior sobre mesa de madera, exterior sobre hierba y primer plano sobre fondo liso, segun los ejemplos de la model card.
- Compatibilidad con el pipeline `Krea2Pipeline` de diffusers y con el modelo base Krea 2 RAW y la variante Turbo.
- Inferencia rapida en la variante Turbo (8 pasos, `guidance_scale=0.0`).
- Carga y descarga dinamica del adaptador mediante `load_lora_weights`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento (no aplica a un modelo de imagen).

## Casos de uso

- Prototipado de producto: generar variaciones de un objeto concreto (el concepto `[TOKK]`) en distintos entornos para maquetas de catalogo o presentaciones, usando Krea 2 Turbo para iterar rapido a 8 pasos.
- Ilustracion editorial: incorporar el concepto en escenas controladas por prompt para articulos o blogs, aprovechando la coherencia que aporta el token disparador.
- Pruebas de concepto en pipelines de difusion: evaluar como se comporta un LoRA DreamBooth sobre Krea 2 antes de invertir en un entrenamiento mayor o en un dataset propio.
- Generacion de material para redes sociales: producir imagenes del concepto en fondos lisos o exteriores para publicaciones, con coste de inferencia bajo al usar la variante Turbo.
- Integracion en flujos de diseno: cargar el adaptador en un script de diffusers para generar lotes de imagenes del concepto y seleccionar las mejores variantes.
- Demostracion tecnica: servir como ejemplo reproducible de carga de un LoRA sobre Krea 2 con el codigo de la model card, util para formacion o documentacion interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Krea 2 y de la precision (el ejemplo usa `torch_dtype=torch.bfloat16`).
- GPU recomendadas: no disponibles; el ejemplo de codigo usa `cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador ocupa ~1,0 GB, pero el modelo base determina el requisito real de VRAM.
- Opciones de despliegue: diffusers con `Krea2Pipeline` y `load_lora_weights`; no se documentan otras integraciones (llama.cpp, Ollama, TGI no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; las muestras se generaron con Krea 2 Turbo a 8 pasos, lo que sugiere inferencia rapida, pero no se publican tiempos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRA o adaptadores comparables sobre Krea 2 ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un LoRA sobre un modelo de difusion, hereda los sesgos del modelo base Krea 2.
- Riesgo de alucinacion visual: el concepto `[TOKK]` puede deformarse o mezclarse con otros elementos si el prompt es ambiguo o si se usa fuera del regimen de inferencia recomendado.
- El adaptador esta entrenado para un concepto concreto; su uso fuera de ese concepto o con prompts muy distintos a los ejemplos puede degradar la calidad.
- No se especifican los idiomas soportados; los ejemplos estan en ingles, por lo que el comportamiento con prompts en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Krea 2, que puede imponer condiciones adicionales.
- No se documentan hiperparametros de entrenamiento ni tamano del dataset, lo que dificulta evaluar la robustez del adaptador en produccion.
- El repositorio tiene pocas descargas (48) y ningun like, por lo que no hay validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nbunberry/tokk
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
