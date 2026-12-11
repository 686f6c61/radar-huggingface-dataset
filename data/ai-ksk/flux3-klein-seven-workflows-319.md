# AI-KSK/flux3-klein-seven-workflows-319

## Resumen

`AI-KSK/flux3-klein-seven-workflows-319` no es un modelo de IA propiamente dicho, sino una coleccion de siete flujos de trabajo en formato JSON para ComfyUI construidos alrededor de la familia FLUX 3 Klein. El repositorio lo publica el usuario AI-KSK y contiene grafos independientes que cubren generacion texto-a-imagen con el checkpoint base y con la variante destilada (SD), edicion de imagen en ambas variantes, composicion con dos referencias, condicionamiento por cajas delimitadoras (bounding box) y una comparacion A/B entre las salidas base y destilada.

El interes del artefacto es practico: documenta como cablear los nodos, subgrafos y pesos concretos que FLUX 3 Klein requiere en ComfyUI, incluyendo nombres de ficheros de encoder y VAE como `qwen3vl_4b_int8_convrot.safetensors` y `flux2-vae.safetensors`, asi como referencias a pesos cuantizados int8 con rotacion de convolucion. No incluye pesos, imagenes de entrada ni resultados de inferencia verificados.

La model card es inusualmente honesta: corrige portadas promocionales cuyas sobreimpresiones afirmaban capacidades que los grafos no implementan (por ejemplo, "1 a 10 referencias" cuando el flujo solo conecta dos nodos `LoadImage`, o "edicion pixel-perfect" cuando la caja solo condiciona el prompt y no actua como mascara). No hay verificacion de VRAM, velocidad, calidad ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (coleccion de flujos ComfyUI para FLUX 3 Klein; el modelo subyacente es de difusion, detalles no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a pesos int8 (`*_int8_convrot.safetensors`) y `w4a8` para el upsampler de prompt |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | JSON de flujos; pesos referenciados en `.safetensors` (no incluidos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Contiene siete ficheros JSON de ComfyUI que orquestan inferencia sobre FLUX 3 Klein, un modelo de difusion texto-a-imagen (y edicion) del que la model card no aporta detalles de arquitectura, numero de parametros ni datos de entrenamiento. Los flujos hacen referencia a dos variantes del checkpoint: `flux3_image_klein_base_int8_convrot.safetensors` y `flux3_image_klein_sd_int8_convrot.safetensors` (destilada). Tambien referencian un upsampler de prompt `qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors` y un encoder `qwen3vl_4b_int8_convrot.safetensors`, lo que sugiere un pipeline con expansion de prompt asistida por un LLM/VLM y VAE `flux2-vae.safetensors`.

La estructura tecnica documentada incluye 106 nodos de nivel superior y 28 nodos anidados en dos definiciones de subgrafo. Los flujos base usan 50 pasos de muestreo (hasta 16 MP), mientras que los destilados usan 16 pasos; el grafo A/B muestrea la rama base a 25 pasos. Los grafos emplean nodos especializados como `ReferenceMultiLatent`, nodos de layout/bounding box, `TextGenerate` e `ImageCompare`. No hay innovaciones de decodificacion especulativa ni attention linear documentadas; el foco esta en el cableado de nodos y la sustitucion de valores internos por enlaces externos.

## Capacidades

- Generacion texto-a-imagen con checkpoint base (50 pasos, hasta 16 MP segun la portada corregida).
- Generacion texto-a-imagen con checkpoint destilado (16 pasos).
- Edicion de imagen guiada por prompt en variante base y destilada.
- Composicion con dos imagenes de referencia conectadas (`image0` + `image1`) mediante `ReferenceMultiLatent`.
- Condicionamiento por cajas delimitadoras: la descripcion de la caja se inyecta en el prompt de texto (no es una mascara).
- Expansion de prompt mediante upsampler Qwen 3.5 9B cuantizado w4a8.
- Comparacion A/B automatica entre salidas base y destilada con nodo `ImageCompare`.
- No se documentan capacidades de video, audio, tool calling ni agentes.

## Casos de uso

- Prototipado de pipelines texto-a-imagen en ComfyUI: importar el flujo 01 o 02 para obtener una ruta funcional con subgrafo de expansion de prompt y muestreo, sustituyendo los pesos por los disponibles localmente.
- Evaluacion de la diferencia calidad/velocidad entre checkpoint base y destilado: el flujo 07 ejecuta ambas ramas y compara salidas, util para decidir que variante desplegar en produccion.
- Edicion iterativa de imagenes con instrucciones en lenguaje natural: los flujos 03 y 04 permiten modificar una imagen de entrada mediante prompt, adecuados para retoque asistido en estudios pequenos.
- Composicion de escenas con dos referencias: el flujo 05 conecta dos `LoadImage` para fusionar elementos de dos imagenes fuente, util en diseno de producto o moodboards.
- Control de composicion por layout: el flujo 06 traduce descripciones de cajas a condicionamiento textual, permitiendo guiar la ubicacion aproximada de elementos sin mascara binaria.
- Base para auditoria de flujos de terceros: dado que la model card documenta discrepancias entre portadas y grafos reales, el repositorio sirve como caso de estudio de verificacion de workflows publicados.
- Integracion en herramientas internas de generacion de imagenes: los JSON pueden adaptarse como plantillas en un backend ComfyUI para equipos que ya usan FLUX 2/3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card indica explicitamente que no incluye verificacion de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada; depende de los pesos FLUX 3 Klein (int8) y del upsampler Qwen 3.5 9B w4a8, que por tamano probablemente exigen GPU de gama alta o profesional, pero no hay confirmacion.
- Opciones de despliegue: ComfyUI con soporte de subgrafos, `ReferenceMultiLatent`, nodos de layout/bounding box, `TextGenerate` e `ImageCompare`. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion en este contexto).
- Latencia y throughput: no disponibles. Solo se conocen los pasos de muestreo (50 base, 16 destilado, 25 en rama base del A/B), sin tiempos medidos.

## Comparativa con modelos similares

| Aspecto | flux3-klein-seven-workflows-319 | FLUX.1 [dev] (referencia) | SDXL (referencia) |
|---|---|---|---|
| Tipo de artefacto | Coleccion de flujos ComfyUI | Modelo de difusion | Modelo de difusion |
| Parametros | No disponible | ~12B (no confirmado aqui) | ~2.6B UNet + encoders |
| Contexto / resolucion | Hasta 16 MP segun portada | No disponible | 1024x1024 nativo |
| Licencia | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Disponibilidad | Repositorio publico, 0 descargas | Ampliamente disponible | Ampliamente disponible |

No se dispone de datos verificados de FLUX 3 Klein ni de los modelos comparados en la informacion proporcionada; la tabla solo situa el artefacto por categoria.

## Limitaciones y advertencias

- No es un modelo: es un conjunto de flujos JSON sin pesos, sin imagenes de entrada y sin resultados de inferencia.
- La model card admite que no se verifico compatibilidad en tiempo de ejecucion, VRAM, velocidad, calidad ni licencia.
- Cuatro portadas promocionales fueron corregidas porque afirmaban capacidades que los grafos no implementan; conviene desconfiar de materiales promocionales de terceros.
- El flujo 05 solo conecta dos referencias, no diez, pese a la cifra "1 a 10" del mecanismo del modelo.
- Las cajas delimitadoras son sugerencias de layout inyectadas en el prompt, no mascaras duras.
- Los nodos de bounding box de nivel superior en los flujos 01 y 02 alimentan solo una previsualizacion y no la generacion real.
- Se requiere verificar que la implementacion instalada de los nodos (subgrafos, `ReferenceMultiLatent`, layout, `TextGenerate`, `ImageCompare`) coincida con los puertos esperados.
- No hay lockfile de instalacion ni lista de descarga de pesos verificada independientemente.
- Licencia no disponible: no se puede confirmar uso comercial.
- Riesgo de alucinacion y sesgos: no evaluables sin pesos ni inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/flux3-klein-seven-workflows-319
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
