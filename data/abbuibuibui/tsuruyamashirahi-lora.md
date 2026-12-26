# abbuibuibui/TsuruyamaShirahi-Lora

## Resumen

Tsuruyama Shirahi LoRA es un adaptador de bajo rango (LoRA) para Stable Diffusion XL, entrenado sobre la linea AutismMix Pony, que representa al personaje Tsuruyama Shirahi de la serie *Tying the Knot with an Amagami Sister*. Lo publica el usuario abbuibuibui en Hugging Face como derivado no oficial y amistoso (fan-made), sin vinculo con los titulares de los derechos del personaje ni de la obra original. El repositorio ocupa 3,2 GB e incluye los pesos del adaptador junto con imagenes de muestra.

El modelo resuelve un problema muy concreto de generacion de imagenes: incorporar de forma consistente la identidad visual del personaje (pelo blanco corto con puntas lavanda y ojos morados) en prompts de SDXL de la familia Pony/AutismMix, algo que los modelos base no reproducen de forma fiable sin un adaptador especifico. La identidad del personaje se activa mediante la etiqueta textual `shirahi_tsuruyama`; la ropa se describe en lenguaje natural en el prompt, sin token de atuendo independiente.

Es relevante ahora porque el autor mantiene una linea de trabajo activa con varios checkpoints por epoca (E1 a E7) y una receta de inferencia documentada con parametros concretos (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2), lo que permite reproducir resultados sin adivinar hiperparametros. El repositorio declara soporte para ingles y chino en la metadata, aunque las etiquetas de prompt son en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL, linea AutismMix Pony |
| Parametros totales | No disponible (rank 64 / alpha 32 segun la model card; recuento de parametros no publicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | No disponible (pesos safetensors en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles y chino (segun metadata y model card); los prompts de ejemplo son en ingles |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 64 con alpha 32 aplicado sobre un modelo base SDXL de la familia AutismMix Pony. La model card indica que el archivo recomendado es `autism_pony/shirahi_tsuruyama-000006.safetensors` (E6), con un tamano de 456 540 516 bytes y SHA-256 `1b76687fc779ca447e2882570619c64df06cd4bc91aee57e282085bd2d49fed0`. El archivo sin numerar `autism_pony/shirahi_tsuruyama.safetensors` corresponde a E7 y no es el recomendado. Los archivos E1 a E6 se numeran del `-000001` al `-000006`.

El entrenamiento se realizo con 60 imagenes fijas (stills), 2 repeticiones, 7 epocas y 280 pasos de optimizador. Las leyendas (captions) son prosa en lenguaje natural, no etiquetas por atributo, y la identidad se ancla con la cadena `shirahi_tsuruyama` mas la descripcion de pelo blanco corto, puntas lavanda y ojos morados. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste por preferencias, ni el numero de tokens o el dataset completo de entrenamiento, dado que se trata de un adaptador de un modelo de difusion y no de un modelo de lenguaje.

## Capacidades

- Generacion de imagenes fijadas a un personaje concreto (Tsuruyama Shirahi) sobre checkpoints SDXL de la familia AutismMix Pony.
- Condicionamiento por prompt en ingles con etiquetas de calidad Pony (`score_9`, `score_8_up`, `score_7_up`, `source_anime`).
- Control de expresiones y poses documentadas en las muestras: sonrisa cerrada, pulgar arriba, signo de paz, guino, sujetar un papel.
- Control de atuendos mediante descripcion en lenguaje natural (cardigan azul marino con letra amarilla, camisa blanca, sudadera, uniforme marinero), sin token de ropa dedicado.
- Prompts negativos predefinidos para evitar contaminacion de otros personajes (se listan rasgos de personajes ajenos como pelo azul claro, ojos azules, lazo rojo o pelo negro largo).
- Soporte de prompt negativo especifico para eliminar estilos no deseados (`source_pony`, `source_furry`, `monochrome`, `greyscale`).
- Compatibilidad declarada con la libreria `diffusers`.
- No dispone de capacidades de texto, razonamiento, codigo, tool calling, agentes, vision ni audio: es un adaptador de difusion.

## Casos de uso

- Ilustracion de fan art del personaje: usar E6 a fuerza 1.0 con la receta documentada (832x1216, Euler a, 24 pasos, CFG 6, CLIP skip 2) para obtener retratos consistentes del personaje sin entrenar un modelo completo.
- Generacion de variantes de atuendo: describir la ropa en el prompt (por ejemplo, sudadera o uniforme marinero) para producir conjuntos de imagenes coherentes con la misma identidad facial y de pelo.
- Creacion de hojas de expresiones: combinar prompts de sonrisa cerrada, guino o signo de paz para construir una biblioteca de expresiones del personaje para proyectos de comic o novela visual.
- Prototipado de portadas y material promocional de proyectos amateur: al ser un derivado no oficial, encaja en trabajos de aficionados que necesitan una representacion reconocible del personaje sin depender de encargos.
- Integracion en pipelines de `diffusers`: cargar el safetensors como LoRA sobre el modelo base en scripts de generacion por lotes para producir conjuntos de imagenes automatizados.
- Pruebas de comparacion de checkpoints: los archivos E1 a E7 permiten evaluar el efecto del numero de epocas sobre la fidelidad al personaje y elegir el punto de control optimo para cada estilo.
- Generacion de imagenes de referencia para modelado 3D o diseno de personaje: las vistas de medio cuerpo con poses controladas sirven como material de partida para artistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score ni evaluaciones humanas); solo presenta ocho imagenes de muestra del checkpoint E6 generadas con los parametros indicados y aclara que no constituyen una matriz de evaluacion completa.

## Requisitos de hardware

- El adaptador E6 ocupa 456 540 516 bytes (aproximadamente 435 MiB), por lo que su carga en memoria es reducida en comparacion con el modelo base.
- La VRAM necesaria la determina el checkpoint SDXL base: se estima un minimo de 8 GB para inferencia en resolucion 832x1216 con precision reducida y 12-16 GB para mayor comodidad o resoluciones superiores; la model card no publica cifras de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superiores para uso en consumidor; RTX 4090, A100 o H100 para generacion por lotes y mayor velocidad.
- Cabe en GPU de consumidor si el checkpoint base SDXL se carga en semiprecision o con tecnicas de ahorro de memoria.
- Opciones de despliegue: `diffusers` (libreria declarada), Automatic1111/Forge, ComfyUI y otros frontends que carguen LoRA en formato safetensors sobre SDXL. No se documentan soporte en llama.cpp, Ollama, vLLM ni TGI, que no aplican a modelos de difusion de imagenes.
- Latencia y throughput: no disponibles; la model card solo especifica 24 pasos con muestreador Euler a, CFG 6 y CLIP skip 2 para las muestras de 832x1216.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se han encontrado LoRA alternativos del mismo personaje ni metricas de comparacion). La tabla siguiente recoge unicamente los datos verificables del propio modelo frente al modelo base declarado.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tsuruyama Shirahi LoRA (E6) | LoRA sobre SDXL AutismMix Pony | No disponible (rank 64, alpha 32) | No aplica | CreativeML OpenRAIL-M | Hugging Face, repo `abbuibuibui/TsuruyamaShirahi-Lora` |
| AutismMix Pony (modelo base) | SDXL afinado | No disponible en la informacion | No aplica | No disponible en la informacion | Modelo base externo; no se enlaza en la model card |

## Limitaciones y advertencias

- Es un derivado no oficial y de aficionado: los derechos del personaje y de la obra original pertenecen a sus titulares; no es un producto oficial.
- El repositorio contiene actualmente solo la linea AutismMix Pony. El autor advierte de que los pesos de WAI/Illustrious se publicaran mas adelante en la raiz y los de MOSS-Image en `moss/`, y que estos archivos no deben cargarse sobre Illustrious ni sobre MOSS.
- El archivo `autism_pony/shirahi_tsuruyama.safetensors` es E7 y no es el recomendado; usar E6 (`shirahi_tsuruyama-000006.safetensors`) a fuerza 1.0.
- Las leyendas de entrenamiento son prosa en lenguaje natural: la fidelidad depende de describir la ropa en el prompt, sin token de atuendo independiente.
- En prompts con ojos cerrados se debe omitir el color de ojos para evitar conflictos.
- El conjunto de entrenamiento es pequeno (60 imagenes, 280 pasos), por lo que la generalizacion a poses, angulos y escenas muy alejadas de las muestras puede degradarse.
- El modelo base es de la familia Pony/AutismMix; no es compatible con arquitecturas SDXL distintas como Illustrious o MOSS.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibicion de usos ilicitos, dano, desinformacion y discriminacion); conviene revisar sus clausulas antes de cualquier despliegue en produccion.
- Riesgo de alucinacion visual: el LoRA puede mezclar rasgos de otros personajes si no se aplica el prompt negativo documentado.
- El repositorio registra 0 descargas y 0 likes en la fecha de la ficha, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/TsuruyamaShirahi-Lora
- README en chino: ./README_zh.md (referenciado en la model card, dentro del repositorio)
- Carpeta de pesos recomendados: `autism_pony/` (archivo `shirahi_tsuruyama-000006.safetensors`)
- Carpeta de muestras: `showcase_autism_pony/` (imagenes 03_closed_smile.png, 04_upper_cardigan.png, 07_hoodie_torii.png, 08_sailor.png, 10_thumbs_up.png, 11_holding_slip.png, 12_peace_sign.png, 14_wink.png)
- Repositorio de modelos base AutismMix Pony: no disponible en la informacion proporcionada.
