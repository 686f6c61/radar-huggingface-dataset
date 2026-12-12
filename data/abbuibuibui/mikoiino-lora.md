# abbuibuibui/MikoIino-Lora

## Resumen

MikoIino-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre el checkpoint comunitario waiIllustriousSDXL v17 (familia Illustrious). Lo desarrolla el usuario abbuibuibui y reproduce el aspecto de Miko Iino, personaje del manga y anime *Kaguya-sama: Love is War*. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se carga junto al modelo base para condicionar la generacion de imagenes hacia ese personaje concreto.

El repositorio publica tres linajes distintos de LoRA en subcarpetas: los archivos de la raiz corresponden al LoRA original para WAI/Illustrious, `autism_pony/` contiene una version para AutismMix Pony y `moss/` una version para MOSS-Image. Cada linaje requiere su propio modelo base y sus propios prompts, y no son intercambiables. El entrenamiento se hizo con 37 pares imagen-texto y una red de rango 32 con alpha 16 aplicada al UNet y a ambos text encoders.

La relevancia practica es acotada pero clara: para quien genere ilustracion anime con SDXL e Illustrious, este LoRA ofrece un personaje secundario poco representado en los modelos base, con pesos por epoca publicados y una evaluacion comparativa abierta entre candidatos y pesos de aplicacion (0,4 a 1,0). El checkpoint recomendado por el autor es R2E5 a fuerza 0,8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet y text encoders de SDXL |
| Parametros totales | no disponible (rango 32, alpha 16; numero exacto de parametros no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (bf16 en entrenamiento) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (formato diffusers/PEFT) |
| Modelo base | waiIllustriousSDXL-v17 (waiIllustriousSDXL_v170) |
| Tamano del repo | 6,5 GB (incluye los tres linajes) |
| Resolucion de entrenamiento | buckets de 1024 px; recomendado 832x1216 |
| Trigger words | miko_iino, miko_school_uniform, miko_casual, miko_dress |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico de Stable Diffusion XL: matrices de bajo rango insertadas en las capas de atencion del UNet y de los dos text encoders, con rango 32 y alpha 16. Se entreno en precision bf16 con atencion SDPA, batch 1, latents cacheadas y buckets de 1024 px. El optimizador fue AdamW de 8 bits; la tasa de aprendizaje no aparece en los logs y el autor declara explicitamente que no la inventa en la model card.

El dataset consta de 37 pares imagen-caption curados, publicados como abbuibuibui/MikoIino-Dataset. Las captions usaron `keep_tokens = 2` y `shuffle_caption = true`, y en la segunda sesion `num_repeats = 5`. El reparto por vestuario es muy desequilibrado: 29 pares de uniforme escolar, 6 de ropa casual y 2 de vestido. Hubo dos sesiones de entrenamiento: la primera genero los checkpoints `miko_iino-*` y la segunda reanudo desde la epoca 4, paso 639, produciendo los `miko_iino_rE4S639-*`. No se publican checkpoints intermedios por paso ni estados del optimizador.

## Capacidades

- Generacion de imagenes de un personaje concreto (Miko Iino) sobre SDXL/Illustrious, con identidad estable a fuerza 0,8.
- Control de vestuario mediante tres triggers separados: uniforme escolar con brazalete, ropa casual y vestido.
- Transferencia de estilo del modelo base: el LoRA no impone estetica propia, hereda la de waiIllustrious v17.
- Compatibilidad con el ecosistema diffusers y con interfaces que cargan LoRA SDXL (A1111, ComfyUI, Forge, entre otras).
- Variantes para otros dos modelos base: AutismMix Pony y MOSS-Image, en subcarpetas separadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un adaptador de difusion.
- Capacidad multilingue limitada a que las captions y la documentacion estan en ingles y chino; los prompts funcionan mejor en ingles, como es habitual en SDXL.

## Casos de uso

- Ilustracion de fan art: cargar el LoRA a 0,8 sobre waiIllustrious v17 y generar retratos o cuerpos completos del personaje con el trigger `miko_iino` mas el de vestuario. Es el uso principal y el que documenta la model card.
- Creacion de fichas de personaje consistentes: al fijar el trigger de identidad y una seed, el LoRA permite producir varias poses y angulos del mismo personaje para un proyecto de comic o novela visual.
- Prototipado de escenas escolares: el trigger `miko_school_uniform` esta entrenado con 29 pares, el subconjunto mas robusto, lo que lo hace adecuado para escenas de aula, pasillo o patio con el uniforme y el brazalete caracteristicos.
- Pruebas de vestuario alternativo: con `miko_casual` (6 pares) se pueden generar variaciones de ropa fuera del entorno escolar, aunque con menor fidelidad por el escaso soporte del dataset.
- Comparativa de metodos de entrenamiento de LoRA: el repositorio publica hojas de evaluacion horizontal con columnas por candidato (R1E3, R2E5, R2E6) y filas por peso (0,4 a 1,0), lo que sirve como material de estudio sobre el efecto de la fuerza del adaptador y del sobreentrenamiento.
- Integracion en pipelines de generacion por lotes: al ser un safetensors estandar de diffusers, se puede cargar mediante la API de diffusers en scripts que generen variaciones masivas de un personaje para catalogos o assets de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor aporta una evaluacion cualitativa comparativa entre tres candidatos (R1E3, R2E5 y R2E6) a cuatro fuerzas (0,4, 0,6, 0,8 y 1,0) sobre diez escenas, con imagenes sin retocar. La conclusion es que R2E5 a 0,8 equilibra mejor la limpieza del rostro con la fidelidad del uniforme y el brazalete, mientras que R2E6 se bloquea mas a fuerza 1,0.

## Requisitos de hardware

- El LoRA en si ocupa pocos cientos de MB, pero requiere cargar el modelo base SDXL completo: entre 6 y 7 GB en fp16 solo para los pesos del UNet y los text encoders.
- VRAM estimada: 8 GB es el minimo practico para generar a 832x1216 en fp16 con optimizaciones; 12 GB o mas permite trabajar comodamente con hires fix o lotes mayores.
- GPU consumer viables: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090. En GPUs de 8 GB (RTX 3060 Ti, 3070) es necesario usar fp16 con atencion eficiente o medias precisiones.
- GPU de datacenter: A100 y H100 no aportan ventaja significativa para inferencia de un solo usuario, pero aceleran la generacion por lotes.
- Despliegue: diffusers (carga nativa del safetensors), ComfyUI, Automatic1111/Forge, InvokeAI. No aplica llama.cpp, Ollama ni vLLM, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependen enteramente del hardware y del sampler; la configuracion de referencia del autor es Euler a, 28 pasos, CFG 4,5 y CLIP skip 2.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikoIino-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | 37 pares | creativeml-openrail-m | HF y ModelScope |
| LoRA de personaje generico en Illustrious | LoRA de personaje | Illustrious / WAI | variable | variable | Civitai, HF |
| LoRA de personaje en Pony | LoRA de personaje | AutismMix Pony | variable | variable | Civitai, HF |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros LoRA de personaje en la informacion proporcionada. La comparacion relevante es cualitativa: este repositorio destaca por publicar el dataset, los pesos por epoca, la evaluacion horizontal abierta y las variantes para tres modelos base distintos, algo poco habitual en LoRA de personaje comunitarios.

## Limitaciones y advertencias

- Es un derivado hecho por fans: los derechos del personaje y de la obra pertenecen a Aka Akasaka y Shueisha. No es un producto oficial.
- La licencia creativeml-openrail-m impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar el texto completo antes de usar el LoRA en un producto.
- El dataset es muy pequeno (37 imagenes) y desequilibrado: el vestido solo tiene 2 pares, por lo que `miko_dress` producira resultados poco fiables.
- Riesgo de sobreajuste y de bloqueo de la identidad a fuerzas altas; el autor recomienda no pasar de 0,8 con R2E5 y advierte que R2E6 se bloquea mas a 1,0.
- Riesgo de fuga de color: la model card incluye un negativo con guardas explicitas contra pelo rubio, verde o negro y ojos azules o morados, lo que indica confusiones frecuentes con la paleta del personaje.
- Los tres linajes del repositorio no son intercambiables: mezclar el LoRA de Pony o de MOSS con el modelo base equivocado produce resultados degradados.
- No hay garantia de consistencia entre seeds ni de calidad en angulos o poses no cubiertos por el dataset.
- El repositorio pesa 6,5 GB por incluir los tres linajes; conviene descargar solo la carpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/MikoIino-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/MikoIino-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/MikoIino-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/MikoIino-Dataset
- README en chino: https://huggingface.co/abbuibuibui/MikoIino-Lora/blob/main/README_zh.md
- Registro de evaluacion horizontal: https://huggingface.co/abbuibuibui/MikoIino-Lora/blob/main/evaluation/横向测评记录.md
