# abbuibuibui/MahiroOyama-Lora

## Resumen

MahiroOyama-Lora es un LoRA de personaje no oficial para SDXL, entrenado sobre el modelo base AutismMix Pony, que reproduce al personaje Mahiro Oyama de la obra *Onii-chan wa Oshimai!*. Lo publica el usuario de Hugging Face abbuibuibui bajo licencia CreativeML OpenRAIL-M y esta pensado para su uso con la libreria diffusers en pipelines de generacion de imagenes texto-a-imagen derivados de la familia Pony.

El repositorio contiene unicamente la linea de pesos AutismMix Pony, ubicada en la carpeta `autism_pony/`. El autor advierte explicitamente de que estos archivos no deben cargarse sobre modelos Illustrious ni MOSS. El archivo recomendado es `autism_pony/mahiro-000006.safetensors` (epoch E6, 456.494.588 bytes), que se aplica a fuerza 1.0 sobre AutismMix Confetti, el modelo empleado para las imagenes de muestra.

Se trata de un recurso de nicho con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado en los metadatos, por lo que su interes practico se limita a la generacion de fan art del personaje dentro de la ecosistema Pony/SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet de difusion, modelo base AutismMix Pony) |
| Parametros totales | no disponible (peso del adaptador E6: 456.494.588 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion para imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 32 acoplado a un modelo base SDXL de la linea AutismMix Pony. No es un modelo generativo autonomo: requiere cargar los pesos del checkpoint base (por ejemplo, AutismMix Confetti) junto con el archivo del adaptador para producir imagenes.

El entrenamiento se realizo con 60 imagenes fijas (stills), repeticiones 2, 7 epocas y un total de 287 pasos de optimizacion. Las leyendas (captions) son prosa en lenguaje natural y describen la identidad del personaje como "long light hair, pink hair tips, ahoge, golden eyes". No hay un token adicional de vestuario: la ropa se describe en el prompt. Los archivos `mahiro-000001` a `mahiro-000006` corresponden a las epocas E1 a E6, y el archivo sin numerar `autism_pony/mahiro.safetensors` corresponde a E7, que el autor senala como no recomendado. El E6 tiene SHA-256 `15e2b85e6a3e3d6e5691f3c328dfa2078dcddfb944553a65b0a548577caee3c0`.

## Capacidades

- Generacion de imagenes de personaje (Mahiro Oyama) mediante SDXL y un modelo base de la familia Pony.
- Control de encuadre y pose mediante prompting en lenguaje natural (por ejemplo, plano medio, sentado, mirando hacia otro lado).
- Control de indumentaria mediante descripcion textual; no usa token de outfit.
- Soporte de prompts negativos con terminos de la familia Pony (`score_9`, `source_pony`, etc.) y scribbles para excluir rasgos no deseados.
- Etiquetas de idioma declaradas: ingles y chino.
- No soporta texto, codigo, razonamiento, tool calling ni agentes: es un adaptador de difusion de imagenes.

## Casos de uso

- Generacion de fan art de Mahiro Oyama: el LoRA reproduce los rasgos de identidad capturados (pelo largo claro con puntas rosas, ahoge, ojos dorados) sobre AutismMix Pony, con prompts como el de la receta recomendada.
- Ilustracion de escenas de la obra: combinando el personaje con descripciones de pose y vestuario en el prompt se pueden obtener planos medios, plans abiertos o escenas de interior para proyectos editoriales de fans.
- Creacion de hojas de personaje (character sheets): al fijar la receta de muestreo (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) y variar encuadre y ropa se obtienen variantes consistentes del personaje.
- Prototipado de estilo para encargos de ilustracion: sirve como prueba rapida de direccion de arte dentro de flujos que ya usan checkpoints Pony.
- Integracion en pipelines de diffusers: al estar publicado con `library_name: diffusers`, puede cargarse con las utilidades de LoRA de diffusers en scripts de generacion por lotes.
- Experimentos de investigacion sobre adaptadores de bajo rango para personajes concretos: sus 287 pasos y 60 imagenes permiten analizar el coste de entrenamiento minimo para fijar una identidad visual.
- Produccion de material para comunidades de la obra: banners, avatares o composiciones de redes siempre que se respete la licencia y los derechos del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas muestras facilitadas son seis imagenes de exhibicion del E6 a fuerza 1.0 (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2), que el autor indica que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa unos 456 MB en disco, pero requiere cargar el checkpoint SDXL base completo; en FP16 se estiman mas de 8-10 GB de VRAM para SDXL solo, y se puede reducir con cuantizacion del modelo base a 8 o 4 bits.
- GPU recomendadas: cualquier GPU con capacidad suficiente para SDXL (RTX 3060 12 GB o superior para cuantizacion, RTX 3090, RTX 4090, A100 o H100 para mayor resolucion y lotes).
- Cabe en GPUs de consumo (RTX 3070/3080/3090, 4060 Ti 16 GB, 4090) sufriendo limitaciones de resolucion y batch si no se cuantiza el modelo base.
- Opciones de despliegue: libreria diffusers (el metadato del repo), ComfyUI o Automatic1111 con soporte SDXL y LoRA, y pipelines de la familia Pony/Stable Diffusion XL; el autor no proporciona recetas de servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MahiroOyama-Lora (E6) | LoRA de personaje | SDXL / AutismMix Pony | 832x1216 en las muestras | CreativeML OpenRAIL-M | 456 MB, carpeta `autism_pony/` |
| AutismMix Pony / Confetti | Checkpoint SDXL | SDXL | resolucion SDXL | no disponible en esta ficha | modelo base necesario |
| Otros LoRA de personaje SDXL | LoRA de personaje | SDXL | depende del base | variable | no disponible como comparativa concreta en la informacion proporcionada |

La informacion disponible no incluye resultados comparativos de rendimiento con otros LoRA, por lo que no es posible establecer una comparativa cuantitativa de calidad.

## Limitaciones y advertencias

- Producto derivado hecho por fans, no oficial: los derechos del personaje y de la obra pertenecen a sus titulares.
- Los pesos actuales solo funcionan con la linea AutismMix Pony; el autor advierte de que no deben cargarse sobre Illustrious ni MOSS.
- El archivo sin numerar (E7) es desaconsejado; solo E6 a fuerza 1.0 esta recomendado como resultado por el autor.
- El LoRA solo cubre un personaje y no es un modelo general: cualquier tarea fuera de la generacion de imagenes de Mahiro requerira otros recursos.
- Riesgo de deriva de identidad si se cambia el checkpoint base, el scheduler o la escala de CFG respecto a la receta de muestreo probada.
- Licencia CreativeML OpenRAIL-M: contiene restricciones de uso de la licencia OpenRAIL (prohibicion de usos dañinos); el uso comercial debe revisarse detenidamente.
- Las etiquetas de idioma declaradas (en, zh) se refieren a prompts, no a capacidades linguisticas del modelo; los prompts con descripciones muy detalladas pueden ser mas sensibles que en ingles.
- Sesgo derivado de las 60 imagenes de entrenamiento: la generalizacion de poses, expresiones y vestuario es limitada.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni soporte.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/abbuibuibui/MahiroOyama-Lora
- README en chino (referenciado en la model card): https://huggingface.co/abbuibuibui/MahiroOyama-Lora/blob/main/README_zh.md
- Carpeta de pesos AutismMix Pony (referenciada): https://huggingface.co/abbuibuibui/MahiroOyama-Lora/tree/main/autism_pony
