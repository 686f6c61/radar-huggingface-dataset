# abbuibuibui/ChikaFujiwara-Lora

## Resumen

ChikaFujiwara-Lora es un LoRA de personaje para modelos de difusion SDXL, concretamente entrenado sobre el modelo base waiIllustriousSDXL v17 (familia Illustrious/NoobAI). Lo desarrolla el usuario abbuibuibui y reproduce a Chika Fujiwara, personaje del anime *Kaguya-sama: Love is War*. El repositorio contiene ademas una segunda variante para la familia MOSS-Image, alojada en el subdirectorio `moss/`, que no debe mezclarse con la version principal ni con sus prompts.

El objetivo es permitir la generacion fiable de imagenes del personaje con identidad estable (pelo rosa, ojos azules, coleta lateral, lazo negro) y varios conjuntos de ropa controlables mediante tokens especificos. El autor ha realizado un proceso de seleccion entre diez checkpoints unicos de cuatro rondas de entrenamiento, con 120 imagenes de evaluacion en 10 escenas fijas y 4 intensidades, y recomienda el checkpoint R4E6 a fuerza 0.8 como opcion por defecto.

Es relevante ahora porque los LoRA de personaje sobre Illustrious se han convertido en el estandar de facto para generacion de anime de alta calidad en SDXL, y este repositorio documenta de forma poco habitual el proceso de evaluacion comparativa entre epocas, algo que rara vez se publica. El tamano del repositorio es de 3.8 GB e incluye todos los ficheros de epoca unicos, no solo el recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (adaptador de bajo rango para UNet y text encoder de un modelo de difusion) |
| Parametros totales | no disponible (el LoRA es un adaptador; el modelo base waiIllustriousSDXL v17 tiene ~2.6B en UNet mas text encoders) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento recomendada 832x1216) |
| Tipos de cuantizacion | no disponible de forma explicita; los pesos se distribuyen en safetensors (fp16/bf16 habitual en LoRA SDXL) |
| Idiomas soportados | en, zh (etiquetas de la model card; los prompts se escriben en ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (ficheros LoRA individuales por epoca) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de personaje para SDXL, pensado para aplicarse sobre waiIllustriousSDXL v17 o modelos de la familia Illustrious/NoobAI. El entrenamiento se organiza en cuatro rondas con reanudaciones (resume rounds), generando diez checkpoints unicos etiquetados de R1E1 a R4E6 mas sus finales sin numerar. Las captions usaron `keep_tokens = 2`, con un token de identidad (`chika_fujiwara`) y tokens de ropa (`chika_hoodie`, `chika_school_uniform`, `chika_casual`, `chika_dress`). El dataset de imagenes y captions es publico en `abbuibuibui/ChikaFujiwara-Dataset`.

La innovacion destacable no esta en la arquitectura sino en la metodologia de seleccion: el autor descarta elegir por numero de epoca y realiza una criba en dos fases. Primero evalua los diez checkpoints a fuerza 0.8 con receta fija y semillas fijas en retrato frontal, cuerpo completo con sudadera y cuerpo completo con uniforme escolar. Solo R3E5, R4E6 y R4Final pasan a la segunda fase, donde se generan 120 imagenes (10 escenas fijas x 4 intensidades: 0.4, 0.6, 0.8 y 1.0) cubriendo color de pelo y ojos, control sudadera versus uniforme, perfil y sentado, identidad en calle nocturna, ropa por defecto sin token de outfit y aislamiento del trigger. R4E6 gana por consistencia de identidad a 0.8.

## Capacidades

- Generacion de retratos del personaje con identidad estable: pelo rosa, ojos azules, coleta lateral y lazo negro.
- Control de vestuario mediante tokens: sudadera con grafico en el pecho, uniforme marinero de Shuchiin (camisa blanca, falda negra, cinta roja, calcetines hasta la rodilla), looks casuales y un vestido.
- Composicion de cuerpo completo, planos medios, perfil y poses sentadas.
- Generacion de escenas nocturnas y exteriores manteniendo la identidad del personaje.
- Compatibilidad con ADetailer para refinado facial, con la advertencia de repetir los rasgos clave en el prompt facial para evitar deriva.
- Integracion con la familia Illustrious/NoobAI y con waiIllustriousSDXL v17; existe una variante separada para MOSS-Image en `moss/`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagen, no de texto.

## Casos de uso

- Ilustracion de fan art: aplicar el LoRA a 0.8 sobre waiIllustriousSDXL v17 con Euler a, 28 pasos, CFG 4.5, CLIP skip 2 y 832x1216 para obtener retratos consistentes del personaje sin reentrenar.
- Generacion de assets para ficcion derivada: producir variaciones de vestuario (sudadera, uniforme, casual, vestido) usando los tokens de outfit, util para webcomics o novelas visuales amateur.
- Prototipado de personajes en pipelines de difusion: usar el checkpoint R4E6 como referencia de identidad en un flujo ComfyUI o Automatic1111 con control de fuerza entre 0.6 y 0.8.
- Pruebas de robustez de LoRA: comparar los diez checkpoints publicados con semillas fijas para estudiar como evoluciona la identidad a lo largo de las rondas de reanudacion.
- Escenas narrativas: generar al personaje en calle nocturna o en entorno escolar para ilustrar escenas concretas de una historia, manteniendo coherencia facial entre tomas.
- Investigacion sobre evaluacion de LoRA: reutilizar la metodologia documentada (10 escenas x 4 fuerzas) como plantilla para evaluar otros adaptadores de personaje.
- Refinado con ADetailer en produccion: integrar el LoRA en un pipeline de retoque facial donde el prompt facial repite `chika_fujiwara`, pelo rosa, ojos azules y coleta lateral para evitar la deriva de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. El autor aporta una evaluacion cualitativa comparativa entre checkpoints:

| Candidato | Resultado observado | Decision |
|---|---|---|
| R3E5 | Retrato mas vivo; grafico de sudadera y estampado nocturno mas debiles que R4E6 | Alternativa |
| R4E6 | Identidad mas consistente en retrato, sudadera, uniforme, sentado y noche a 0.8 | Recomendado por defecto a 0.8 |
| R4Final | Casi identico a R4E6, con mas bloom a 1.0 | Alternativa archivada |

Segun la model card, a fuerza 0.4 la sudadera y el jersey escolar quedan subexpuestos en color, a 0.6 ya se identifica al personaje y a 1.0 apenas anade nitidez facial a costa de mas calcetines o pelo oscuro extra.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en si ocupa pocos cientos de MB, pero requiere cargar el modelo base SDXL completo; en fp16 son aproximadamente 6.5-7 GB solo para los pesos del UNet y text encoders, mas activaciones.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para generacion a 832x1216 con margen; RTX 3060 de 12 GB o superior para uso basico.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando fp16 y atencion eficiente; con 6 GB puede requerir precision reducida u offloading.
- Opciones de despliegue: Automatic1111 WebUI, ComfyUI, Forge, diffusers (libreria declarada en el repo), InvokeAI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChikaFujiwara-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | 832x1216 recomendado | creativeml-openrail-m | Hugging Face, 220 descargas |
| Variante MOSS-Image del mismo repo | LoRA de personaje | MOSS-Image | no disponible | creativeml-openrail-m | Incluida en `moss/` |
| Otros LoRA de personaje Illustrious | LoRA de personaje | Illustrious/NoobAI | variable | variable | no disponible |

No se dispone de datos de benchmarks ni de otros LoRA comparables concretos en la informacion proporcionada, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Es un derivado hecho por fans: los derechos del personaje y de la obra original pertenecen a sus titulares; no es un producto oficial.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y ciertas aplicaciones comerciales segun sus terminos); conviene revisarla antes de un uso comercial.
- Riesgo de deriva de identidad si se usa ADetailer sin repetir los rasgos clave en el prompt facial.
- A fuerza 1.0 aparecen artefactos como pelo oscuro extra o calcetines adicionales; el autor recomienda 0.8.
- A fuerza 0.4 el color de la sudadera y del jersey escolar queda subexpuesto.
- El repositorio mezcla dos familias de modelos (Illustrious y MOSS-Image); mezclar bases o prompts entre ellas produce resultados incorrectos.
- Los prompts y captions estan en ingles; el soporte declarado de chino se refiere a la documentacion, no a la generacion.
- No apto para tareas de texto, razonamiento, codigo ni agentes.
- No se han publicado metricas objetivas de calidad ni de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/ChikaFujiwara-Dataset
- README en chino: https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora/blob/main/README_zh.md
- Registro de evaluacion (chino): https://huggingface.co/abbuibuibui/ChikaFujiwara-Lora/blob/main/evaluation/横向测评记录.md
- Modelo base waiIllustriousSDXL v17: no disponible como enlace directo en la informacion proporcionada
