# abbuibuibui/RukaSarashina-Lora

## Resumen

Ruka Sarashina (Rent-a-Girlfriend) es un LoRA de personaje no oficial para modelos de difusion de la familia SDXL, entrenado especificamente sobre el modelo base AutismMix Pony. Lo publica el usuario abbuibuibui en Hugging Face y su objetivo es reproducir de forma consistente el personaje de Ruka Sarashina del manga y anime *Rent-a-Girlfriend* en generacion de imagenes. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango (rank 64, alpha 32) que se carga sobre un checkpoint SDXL compatible con la linea Pony y anade el concepto del personaje mediante la etiqueta de activacion `ruka`.

El repositorio, de 3,2 GB, contiene actualmente solo los pesos de la linea AutismMix Pony en el subdirectorio `autism_pony/`. El autor indica que los archivos para WAI/Illustrious se publicaran mas adelante en la raiz y los de MOSS-Image en `moss/`, y advierte de que no deben cargarse estos pesos sobre Illustrious ni MOSS. La version recomendada es E6 (`autism_pony/ruka-000006.safetensors`, 456 496 124 bytes), entrenada con 51 imagenes fijas, 3 repeticiones, 7 epocas y 343 pasos de optimizador. El LoRA se publica con licencia CreativeML OpenRAIL-M y solo dispone de documentacion en ingles y chino; no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linea Pony / AutismMix Pony |
| Parametros totales | No disponible (adaptador LoRA de rango 64 y alpha 32; se indica el tamano del archivo E6: 456 496 124 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes GGUF ni fp8) |
| Idiomas soportados | Ingles y chino (prompts y documentacion) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors |
| Libreria | diffusers |
| Directorio de pesos | `autism_pony/` (raiz reservada para WAI/Illustrious; `moss/` para MOSS-Image) |
| Tag de activacion | `ruka` (identidad: pelo corto negro, ojos azules, cinta azul en el pelo) |
| Version recomendada | E6, `autism_pony/ruka-000006.safetensors`, peso 1.0 |
| Resolucion y ajustes de ejemplo | 832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 32 aplicado sobre un checkpoint SDXL de la familia Pony, concretamente AutismMix Pony. El autor indica que las imagenes de muestra se generaron con AutismMix Confetti. Los pesos se distribuyen en safetensors bajo `autism_pony/`, con los archivos numerados `ruka-000001` a `ruka-000006` correspondientes a las epocas E1-E6; el archivo sin numerar `ruka.safetensors` corresponde a E7 y no es el recomendado. SHA-256 de E6: `4b8fe0646e3edd0c242decd03946104e0ea63a922c540d7ce957da5399dfbc89`.

El entrenamiento se realizo con 51 imagenes fijas, 3 repeticiones por imagen, 7 epocas y 343 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural, sin token especifico para la ropa: la vestimenta se describe directamente en el prompt. La identidad del personaje se ancla mediante la combinacion de pelo negro corto, ojos azules y cinta azul en el pelo. En los prompts con ojos cerrados se omite el color de ojos. No se documentan en la informacion disponible detalles sobre el dataset de origenes, tecnicas de regularizacion ni el uso de RLHF/DPO, que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de imagenes de un unico personaje concreto (Ruka Sarashina) sobre checkpoints SDXL de la linea Pony.
- Consistencia de identidad mediante la etiqueta `ruka` junto con la descripcion de pelo negro corto, ojos azules y cinta azul.
- Control de vestuario mediante descripcion en texto (uniforme escolar, jersey morado, jersey amarillo, escenas en exterior, etc.).
- Soporte de composicion de escena y encuadre (por ejemplo, plano cerrado, mirando al espectador, interior o exterior) usando el sistema de etiquetas de Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- Prompts negativos predefinidos para excluir estilos no deseados (`source_pony`, `source_furry`, `monochrome`) y evitar confusion con otros personajes (pelo largo marron, ojos marrones, pelo rosa, etc.).
- No tiene capacidades de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un adaptador de generacion de imagenes.

## Casos de uso

- Ilustracion de fan art: generar imagenes consistentes del personaje con la etiqueta `ruka` y variaciones de vestuario descritas en el prompt, usando AutismMix Pony como base.
- Creacion de portadas y banners para contenido de fans: con resolucion 832x1216 y ajustes recomendados (Euler a, 24 pasos, CFG 6, CLIP skip 2) se obtienen composiciones verticales listas para publicacion.
- Series tematicas de imagenes: mantener la misma identidad en varias escenas (uniforme, jersey morado, exterior) cambiando solo la parte de vestuario y entorno del prompt.
- Prototipado de personajes para proyectos de manga amateur: usar el LoRA como referencia visual para disenos de pose y vestuario antes de encargar ilustracion final.
- Integracion en flujos de trabajo con diffusers: cargar el adaptador junto al checkpoint base dentro de un pipeline de generacion por lotes o con control de semilla para producir variaciones reproducibles.
- Experimentos de investigacion sobre personalizacion de modelos de difusion: comparar el efecto de distintas epocas (E1-E6) y pesos del LoRA (recomendado 1.0) sobre fidelidad de identidad y sobreajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye cinco imagenes de muestra generadas con E6 a peso 1.0, pero indica explicitamente que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- El adaptador E6 pesa unos 456 MB en safetensors; el repositorio completo ocupa 3,2 GB, principalmente por las imagenes de muestra y el resto de archivos.
- Para inferencia se necesita ademas un checkpoint base SDXL de la linea Pony (AutismMix Pony o AutismMix Confetti), que no forma parte de este repositorio y cuya VRAM no se cuantifica en la informacion disponible.
- GPU de consumo como RTX 3090 o RTX 4090 (24 GB de VRAM) permiten cargar un checkpoint SDXL con el LoRA en fp16; en GPU de 8-12 GB sera necesario usar optimizaciones de memoria o cuantizacion del modelo base, dato no documentado por el autor.
- GPU profesionales como A100 o H100 son adecuadas para generacion por lotes de alto rendimiento, aunque el autor no publica medidas de latencia ni throughput.
- Opciones de despliegue: libreria `diffusers` (indicada en el repo) y cualquier frontend compatible con safetensors SDXL (por ejemplo Stable Diffusion WebUI o ComfyUI, segun la compatibilidad de la linea Pony), siempre cargando el LoRA sobre un checkpoint Pony y no sobre Illustrious ni MOSS.
- No se proporcionan datos de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Base | Parametros del adaptador | Contexto / uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ruka Sarashina LoRA (este) | AutismMix Pony (SDXL) | LoRA rango 64, alpha 32; E6 de 456 MB | Generacion de imagenes (832x1216 recomendado) | CreativeML OpenRAIL-M | Hugging Face, repo publico, 0 descargas / 0 likes |
| LoRA de personaje Pony generico | Checkpoints Pony SDXL | No disponible | Generacion de imagenes | Habitualmente CreativeML OpenRAIL-M | Civitai / Hugging Face, no disponible en esta busqueda |
| LoRA de personaje Illustrious / WAI | NOOB / Illustrious (SDXL) | No disponible | Generacion de imagenes | Variable | No disponible en esta busqueda |
| MOSS-Image LoRA | MOSS-Image | No disponible | Generacion de imagenes | No disponible | El autor indica que se publicara en `moss/` en el futuro |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas por el autor frente a alternativas, de modo que la comparativa se limita a categoria, base y licencia.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos actuales solo funcionan con la linea AutismMix Pony. El autor advierte expresamente de no cargarlos en Illustrious ni en MOSS.
- Version recomendada: usar E6 (`ruka-000006.safetensors`) a peso 1.0; el archivo `ruka.safetensors` (E7) no es el recomendado y puede presentar sobreajuste.
- Entrenamiento con solo 51 imagenes fijas: existe riesgo de sobreajuste a poses, ropa o fondos concretos del dataset de entrenamiento, y cobertura limitada de expresiones y angulos.
- No hay token de ropa: la vestimenta debe describirse en el prompt, por lo que prompts imprecisos produciran resultados inconsistentes.
- Prompts negativos largos y especificos son parte de la receta recomendada; omitirlos puede degradar la fidelidad del personaje o introducir rasgos de otros personajes.
- Solo documentacion en ingles y chino; no hay guia en castellano.
- Riesgo de alucinacion de rasgos: como cualquier LoRA de difusion, puede mezclar rasgos del personaje con los de otros conceptos presentes en el checkpoint base.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso (prohibiciones de usos daninos y obligaciones de redistribucion con la misma licencia); conviene revisar el texto completo antes de uso comercial.
- Naturaleza de fan-made: es una obra derivada no oficial; los derechos del personaje y de la obra original pertenecen a sus titulares, lo que anade incertidumbre juridica para usos comerciales.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta, y sin evaluacion de la comunidad que respalde la calidad fuera de las cinco imagenes de muestra.
- No se documentan metadatos como resolucion de entrenamiento, bucketing, scheduler de entrenamiento ni composicion del dataset.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/RukaSarashina-Lora
- Documentacion en chino referenciada en la model card: `./README_zh.md` (relativa al repositorio)
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
