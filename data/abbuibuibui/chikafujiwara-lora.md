# abbuibuibui/ChikaFujiwara-Lora

## Resumen

ChikaFujiwara-Lora es un LoRA de personaje (character LoRA) para modelos de difusion de la familia SDXL, entrenado para generar imagenes de Chika Fujiwara, personaje del manga y anime *Kaguya-sama: Love is War*. Lo desarrolla el usuario abbuibuibui y se distribuye bajo licencia CreativeML OpenRAIL-M. No es un modelo de lenguaje: es un adaptador de pesos que se aplica sobre un checkpoint base de generacion de imagenes.

El repositorio contiene en realidad tres linajes de LoRA entrenados sobre bases distintas: el original sobre waiIllustriousSDXL v17 (familia Illustrious/NoobAI), una variante para AutismMix Pony y otra para MOSS-Image. Los ficheros de la raiz corresponden al linaje Illustrious; las subcarpetas `autism_pony/` y `moss/` contienen los otros dos y no deben mezclarse con la base equivocada.

El autor publica todos los checkpoints intermedios de cuatro rondas de reanudacion de entrenamiento y recomienda como predeterminado el fichero R4E6 (`chika_fujiwara_rE6S951-000006.safetensors`) a fuerza 0.8. La relevancia practica es acotada: es un LoRA de personaje para fan art e ilustracion, no una herramienta de proposito general, y su utilidad depende de tener el checkpoint base correcto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet transformer de difusion, adaptador de bajo rango) |
| Parametros totales | no disponible (el repo ocupa 7.0 GB, incluye todos los checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite fp16/fp8 segun el runtime) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |
| Modelo base | waiIllustriousSDXL-v17 (variantes: AutismMix Pony, MOSS-Image) |
| Tamano del repo | 7.0 GB |
| Trigger de identidad | `chika_fujiwara` |
| Tokens de vestuario | `chika_hoodie`, `chika_school_uniform`, `chika_casual`, `chika_dress` |
| Fuerza recomendada | 0.8 |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas de atencion y proyeccion del UNet de un SDXL. El modelo base es waiIllustriousSDXL v17, un checkpoint de la familia Illustrious (derivada de SDXL con fine-tuning sobre datos anime). El autor ha entrenado tres linajes independientes sobre tres bases distintas: WAI/Illustrious, AutismMix Pony y MOSS-Image, cada uno con su propia carpeta y sus propios prompts.

El entrenamiento se organizo en cuatro rondas con reanudacion (resume rounds), de las que se conservan diez checkpoints unicos por SHA-256. Las captions usaron `keep_tokens = 2`, reservando los dos primeros tokens para el trigger de identidad y el de vestuario. El dataset de imagenes y captions es publico en `abbuibuibui/ChikaFujiwara-Dataset`. No se documentan en la model card el numero de imagenes, el numero de pasos, la tasa de aprendizaje ni si hubo regularizacion; esos datos figuran como no disponibles.

La innovacion metodologica destacable no esta en la arquitectura sino en la evaluacion: el autor descarta los checkpoints por nombre y los selecciona mediante una matriz de pruebas con semillas fijas. Primero cribo los diez checkpoints a fuerza 0.8 sobre retrato frontal, cuerpo entero con sudadera y cuerpo entero con uniforme escolar. Despues genero 120 imagenes directas (tres candidatos x 10 escenas fijas x 4 fuerzas: 0.4, 0.6, 0.8 y 1.0) cubriendo color de pelo, ojos, coleta lateral, control sudadera frente a uniforme, perfil, pose sentada, identidad en calle nocturna, ropa por defecto sin token de vestuario y aislamiento del trigger sin `chika_fujiwara`.

## Capacidades

- Generacion de ilustracion anime de un personaje concreto (Chika Fujiwara) sobre checkpoints SDXL de la familia Illustrious/NoobAI.
- Control de identidad mediante el trigger `chika_fujiwara`: pelo rosa, ojos azules, coleta lateral y lazo negro.
- Control de vestuario mediante tokens dedicados: sudadera, uniforme escolar Shuchiin (camisa blanca, falda negra, cinta roja, calcetines hasta la rodilla), ropa casual y vestido.
- Composicion de escenas: retrato frontal, cuerpo entero, perfil, pose sentada y exterior nocturno, segun las pruebas del autor.
- Compatibilidad con el ecosistema diffusers y con flujos de Automatic1111/Forge (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216).
- Integracion con ADetailer para el rostro, con la advertencia de repetir el trigger y los rasgos faciales en el prompt de cara para evitar deriva.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de imagen.

## Casos de uso

- Fan art de personaje: generar ilustraciones de Chika Fujiwara con identidad consistente usando el trigger y una fuerza de 0.8 sobre waiIllustriousSDXL v17; adecuado porque el autor ha verificado la consistencia en retrato, cuerpo entero y escenas nocturnas.
- Ilustracion de vestuario alternativo: producir variantes con sudadera, uniforme escolar, casual o vestido cambiando solo el token de vestuario, lo que permite series tematicas coherentes sin reentrenar.
- Creacion de sets para proyectos de doujin o fanzine: el control de pose (perfil, sentada) y de encuadre (retrato, cuerpo entero) permite cubrir las ilustraciones tipicas de una publicacion sin salir del mismo checkpoint.
- Prototipado de personajes para juegos o visual novels: usar el LoRA como referencia visual rapida de un personaje concreto antes de encargar arte definitivo, aprovechando la receta fija (Euler a, 28 pasos, CFG 4.5).
- Pruebas de pipelines de difusion: sirve como caso de estudio de seleccion de checkpoints por matriz de evaluacion, replicable para otros LoRA de personaje.
- Comparacion de linajes sobre distintas bases: el repo incluye variantes Pony y MOSS-Image, utiles para evaluar como se comporta el mismo personaje sobre arquitecturas de fine-tuning distintas.
- Generacion de imagenes de referencia para datasets: las salidas a fuerza 0.8 pueden servir como material de comparacion o aumento de datos, con las cautelas de licencia y derechos del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (FID, CLIP score, similitud de identidad) en la informacion disponible. El autor aporta una evaluacion cualitativa basada en 120 imagenes generadas con semillas fijas y cuatro fuerzas, resumida en la siguiente tabla.

| Candidato | Resultado observado | Decision |
|---|---|---|
| R3E5 | Retrato mas vivo; grafico de sudadera y estampado nocturno mas debiles que R4E6 | Alternativo |
| R4E6 | Identidad mas consistente en retrato, sudadera, uniforme, pose sentada y pruebas nocturnas a 0.8 | Predeterminado recomendado a 0.8 |
| R4Final | Casi identico a R4E6, con mas bloom a fuerza 1.0 | Alternativo archivado |

Observaciones de fuerza recogidas por el autor: a 0.4 el color de la sudadera y el jersey escolar quedan pobres; a 0.6 ya se identifica al personaje; a 1.0 apenas mejora salvo rostros mas definidos, calcetines extra o mas pelo oscuro.

## Requisitos de hardware

- VRAM estimada: un SDXL en fp16 requiere del orden de 8-10 GB de VRAM para inferencia; el LoRA anade una sobrecarga pequena (decenas de MB de pesos). Con cuantizacion fp8 o GGUF el requisito baja, pero no hay cifras publicadas para este LoRA en concreto.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para lotes grandes y alta resolucion; RTX 3060 de 12 GB o superior para uso individual a 832x1216.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB o mas, siempre que se use el checkpoint base SDXL en fp16 o cuantizado.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111/Forge, ComfyUI, y runtimes que acepten safetensors de SDXL. No se documenta soporte especifico de vLLM, llama.cpp ni Ollama, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles. La receta del autor (Euler a, 28 pasos, 832x1216) da una referencia de coste computacional, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChikaFujiwara-Lora | LoRA de personaje SDXL | waiIllustriousSDXL v17 (+ Pony, MOSS) | 832x1216 en la receta del autor | creativeml-openrail-m | Hugging Face, 304 descargas |
| LoRA de personaje generico en Illustrious/NoobAI | LoRA de personaje SDXL | Illustrious / NoobAI | tipicamente 832x1216 | variable por autor | Civitai / Hugging Face |
| Checkpoint base waiIllustriousSDXL v17 | Modelo completo SDXL | SDXL | hasta ~1024 px por lado | variable | Hugging Face / Civitai |
| LoRA de personaje en AutismMix Pony | LoRA de personaje SDXL | AutismMix Pony | tipicamente 1024x1024 | variable | Civitai / Hugging Face |

No se dispone de datos cuantitativos de rendimiento (similitud de identidad, FID) para establecer una comparacion numerica con alternativas. La comparacion es, por tanto, estructural.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el uso comercial esta sujeto a la licencia CreativeML OpenRAIL-M y a los derechos de propiedad intelectual de terceros.
- Requiere el checkpoint base correcto: mezclar los ficheros de la raiz con AutismMix Pony o MOSS-Image, o usar prompts de un linaje con otro, degrada el resultado.
- La fuerza 1.0 tiende a anadir pelo oscuro, calcetines extra y bloom; por encima de 0.8 la identidad no mejora de forma fiable.
- Con ADetailer activo en el rostro, si no se repiten el trigger y los rasgos faciales en el prompt de cara, el rostro puede derivar.
- El prompt negativo del autor excluye explicitamente colores de pelo y ojos ajenos al personaje (rubio, castano, negro, ojos verdes, morados, pelo rojo), lo que limita la variacion cromatica si se reutiliza tal cual.
- Riesgo de sobreajuste a las poses y escenas del dataset: las pruebas del autor cubren un conjunto acotado de escenas (retrato, cuerpo entero, perfil, sentada, calle nocturna) y no garantizan generalizacion fuera de ellas.
- No hay datos publicados sobre sesgos, numero de imagenes de entrenamiento ni composicion del dataset, lo que dificulta auditar su comportamiento.
- El repositorio pesa 7.0 GB al incluir todos los checkpoints; descargar solo el fichero recomendado (R4E6) reduce el coste.
- Fecha de creacion registrada en 2026-10-06 y ultima actualizacion en 2026-12-11; verificar la vigencia de los enlaces y del checkpoint base antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/ChikaFujiwara-Dataset
- README en chino: https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora/blob/main/README_zh.md
- Checkpoint recomendado (R4E6): https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora/blob/main/chika_fujiwara_rE6S951-000006.safetensors
- SHA-256 de R4E6: `8aba943186521bee0ebb98a41f13ff3ac7bd476bb6c4213c30a95a7422529ad7`
- Modelo base waiIllustriousSDXL v17: no disponible (no se enlaza en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponibles
