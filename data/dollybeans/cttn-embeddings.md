# dollybeans/cttn-embeddings

## Resumen

`dollybeans/cttn-embeddings` es una coleccion de cinco embeddings de inversion textual (textual inversion) para modelos de difusion basados en Stable Diffusion XL, especificamente afinados sobre la base `OnomaAIResearch/Illustrious-xl-early-release-v0`, un modelo orientado a ilustracion y estetica anime. El autor, dollybeans, los publica como sustitutos compactos de los bloques de prompts de calidad, anatomia y limpieza que habitualmente se escriben a mano en cada generacion.

El objetivo es puramente practico: reducir la longitud de los prompts positivos y negativos sustituyendo listas extensas de etiquetas (calidad, estetica, anatomia, marcas de agua, filtros de estilo) por un unico token de activacion por embedding. Cada vector se asocia a una ranura concreta (positiva o negativa) y a una funcion especifica, de modo que el usuario compone su pila de negativos de forma modular.

No se trata de un modelo generativo autonomo ni de un LLM: es un conjunto de ficheros `.safetensors` de textual inversion que se cargan junto al checkpoint base en librerias compatibles (diffusers, A1111, ComfyUI). El repositorio ocupa 0.0 GB y no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Textual inversion sobre SDXL (Illustrious XL) |
| Parametros totales | no disponible (vectores de embedding, no un modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (prompt de difusion, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (los embeddings se distribuyen en safetensors de precision original) |
| Idiomas soportados | no disponible (los prompts de difusion suelen ser en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (un fichero por embedding) |

## Arquitectura y entrenamiento

Cada fichero es un vector de textual inversion entrenado para un token de activacion propio (`alg_quality`, `alg_negative`, `alg_clean`, `alg_filter`, `alg_nofem`) sobre el modelo base Illustrious XL. La tecnica de textual inversion aprende una representacion en el espacio de embeddings del text encoder que, al insertarse en el prompt, aproxima el efecto de un conjunto amplio de etiquetas sin ocupar tokens de atencion adicionales en el prompt del usuario.

La model card no detalla el dataset de entrenamiento, el numero de pasos, la tasa de aprendizaje ni si se aplico regularizacion. Solo indica que `alg_quality` y `alg_negative` corresponden a la version v2 y no a los originales, y que el uso previsto es sustituir bloques de etiquetas de calidad y negativos. No hay informacion sobre procesos de RLHF, DPO ni innovaciones de decodificacion, que no aplican a este tipo de artefacto.

## Capacidades

- Modificacion del prompt positivo: `alg_quality` sustituye bloques de calidad y estetica (`masterpiece`, `best quality`, `absurdres`, `very aesthetic`) y funciona mejor acompanado de al menos una etiqueta de escena o fondo.
- Modificacion del prompt negativo: `alg_negative` agrupa negativos de calidad, anatomia e iluminacion (`worst quality`, `low quality`, `bad hands`, `extra digits`, `bad anatomy`).
- Limpieza de artefactos: `alg_clean` elimina superposiciones, texto, marcas de agua, firmas, censuras, artefactos de compresion y bocadillos de dialogo, util en prompts de manga o comic.
- Filtrado de estilo y encuadre: `alg_filter` descarta estilos y sujetos no deseados (`chibi`, `loli`/`shota`, `furry`/`anthro`, `3d render`, `multiple people`, `simple background`).
- Supresion de rasgos femeninos: `alg_nofem` reduce anatomia, rasgos y ropa femeninos al generar personajes masculinos o androginos (`1boy`, `male focus`, `otoko no ko`).
- Composicion modular de negativos con pesos ajustables, por ejemplo `(alg_nofem:1.2)` o `(alg_clean:1.2)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un artefacto de generacion de imagen.

## Casos de uso

- Generacion de ilustracion anime con prompts cortos: cargar `alg_quality` en el prompt positivo y `alg_negative` en el negativo permite escribir solo el sujeto y el fondo, reduciendo la longitud del prompt y el riesgo de olvidar etiquetas clave.
- Produccion de manga o comic: combinar `alg_clean` con `alg_negative` elimina bocadillos de dialogo, firmas y marcas de agua que el modelo base tiende a insertar, lo que simplifica el postprocesado.
- Generacion de personajes masculinos: usar `alg_nofem` junto a `alg_negative` evita que el modelo derive hacia rasgos femeninos en prompts con `1boy` o `male focus`.
- Control de estilo en pipelines por lotes: `alg_filter` permite descartar sistematicamente `chibi`, `3d render` o `furry` en un script de generacion masiva, manteniendo un estilo consistente sin reescribir negativos por prompt.
- Ajuste fino de fuerza de supresion: en flujos de trabajo con A1111 o ComfyUI, subir el peso de `alg_clean` o `alg_nofem` a 1.2 cuando la supresion por defecto no es suficiente.
- Integracion en ComfyUI o A1111: los ficheros `.safetensors` se cargan como embeddings de textual inversion en la carpeta correspondiente y se invocan por nombre de token, sin necesidad de reentrenar el checkpoint.
- Prototipado rapido de prompts: al sustituir bloques largos de calidad por un token, se acelera la iteracion sobre sujeto, composicion e iluminacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la del checkpoint base Illustrious XL (SDXL), tipicamente 8-12 GB en fp16 para inferencia a 1024x1024; los embeddings anaden un coste despreciable.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para lotes grandes; cualquier GPU con al menos 8 GB suele ser suficiente para SDXL en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas; con cuantizacion del checkpoint base puede reducirse el requisito.
- Opciones de despliegue: diffusers, Automatic1111 WebUI, ComfyUI, Forge; los embeddings se cargan como textual inversion en la carpeta de embeddings del frontend elegido.
- Latencia y throughput: no disponibles; dependen del checkpoint base, la GPU y los pasos de muestreo (la model card recomienda 25-35 pasos con Euler a o DPM++ 2M Karras y CFG 5-7).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dollybeans/cttn-embeddings | Textual inversion | Illustrious XL | 5 embeddings (calidad, negativo, limpieza, filtro, nofem) | no disponible | Hugging Face, 0 descargas |
| Embeddings de calidad genericos para SDXL | Textual inversion | SDXL | Bloques de calidad y negativos | variable segun autor | Amplia en Hugging Face y Civitai |
| Checkpoints Illustrious XL afinados | Checkpoint completo | Illustrious XL | Modelo generativo completo | variable | Hugging Face y Civitai |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay licencia declarada en los metadatos ni en la model card, por lo que el uso comercial queda sin cobertura legal explicita.
- Los embeddings estan entrenados para Illustrious XL y sus merges; su comportamiento en otros checkpoints SDXL no esta garantizado.
- `alg_quality` requiere al menos una etiqueta de escena o fondo para evitar fondos planos tipo marco grafico.
- Los pesos de supresion excesivos (por encima de 1.2) pueden degradar la coherencia anatomica o el estilo.
- No se documentan sesgos, dataset de entrenamiento ni evaluacion cualitativa; el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.
- No apto para tareas de texto, razonamiento, codigo ni agentes: es un artefacto exclusivo de generacion de imagen.
- La model card no especifica versiones compatibles exactas de Illustrious (v0, v0.1, v1.0) mas alla de la base declarada.

## Enlaces

- Hugging Face: https://huggingface.co/dollybeans/cttn-embeddings
- Modelo base: https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
