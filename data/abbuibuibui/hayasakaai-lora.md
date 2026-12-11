# abbuibuibui/HayasakaAi-Lora

## Resumen

HayasakaAi-Lora es un LoRA de personaje no oficial para Ai Hayasaka, personaje de la serie *Kaguya-sama: Love is War*, desarrollado por el usuario abbuibuibui. Se trata de un adaptador de bajo rango entrenado sobre el modelo base waiIllustriousSDXL v17, una variante de SDXL orientada a la generacion de ilustraciones anime dentro de la familia Illustrious. El modelo resuelve el problema de reproducir de forma consistente la identidad visual de un personaje concreto (cabello rubio, ojos azules, coleta lateral y lunar bajo el ojo) junto con sus atuendos caracteristicos, algo que los modelos base generalistas no garantizan sin un adaptador especifico.

El repositorio incluye tres linajes distintos: el LoRA original para WAI/Illustrious en la raiz, un LoRA para AutismMix Pony en el subdirectorio `autism_pony/` y un LoRA para MOSS-Image en `moss/`. Cada linaje requiere su propio modelo base y sus propios prompts, y no deben mezclarse entre si. El autor publica los pesos completos de las siete epocas (E1-E7) del linaje principal y recomienda E5 con una fuerza de 0.8 como configuracion por defecto, tras una evaluacion comparativa de 120 imagenes generadas en 10 escenas fijas y 4 intensidades.

La relevancia de esta ficha es doble: por un lado documenta un adaptador de personaje con un proceso de seleccion de checkpoint poco habitual en LoRAs comunitarios (cribado en dos rondas con semillas fijas y aislamiento de trigger); por otro, sirve como ejemplo de las practicas de publicacion en el ecosistema de difusion: pesos safetensors, dataset y captions publicos, licencia CreativeML OpenRAIL-M y una model card bilingue en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL; modelo base waiIllustriousSDXL v17 |
| Parametros totales | no disponible (depende del rango y modulos adaptados; no se publica el numero) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp16 presumiblemente; no se documenta) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (un archivo por epoca: E1-E7) |

## Arquitectura y entrenamiento

El modelo es un LoRA de personaje, es decir, un conjunto de matrices de bajo rango inyectadas en las capas de atencion y proyeccion del modelo base waiIllustriousSDXL v17, que a su vez es una variante afinada de SDXL (Stable Diffusion XL) orientada a ilustracion anime. No se trata de un transformer autoregresivo ni de un modelo de lenguaje: es un modelo de difusion condicionado por texto que genera imagenes. El autor no detalla en la informacion disponible el rango del LoRA, los modulos exactos adaptados ni el numero de pasos de entrenamiento.

El entrenamiento se realizo sobre el dataset publico `abbuibuibui/HayasakaAi-Dataset`, con captions que emplean `keep_tokens = 2` y un esquema de tokens separado por rol: un trigger de identidad (`ai_hayasaka`) y tres tokens de atuendo (`hayasaka_maid`, `hayasaka_school_uniform`, `hayasaka_casual`). Se conservan las siete epocas para permitir comparaciones. La innovacion metodologica destacable no esta en la arquitectura sino en el proceso de seleccion: cribado inicial de los siete checkpoints a fuerza 0.8 con semillas fijas sobre un retrato frontal y un cuerpo entero con uniforme escolar (14 imagenes), seguido de una segunda ronda con una imagen por candidato en 10 escenas fijas a cuatro intensidades (0.4, 0.6, 0.8 y 1.0), totalizando 120 salidas directas sin retoque. Se evaluaron rasgos de identidad, control de atuendo, perfil y sentado, identidad en escena nocturna, fuga del atuendo por defecto sin palabras de ropa y aislamiento del trigger sin `ai_hayasaka`.

## Capacidades

- Generacion de imagenes de personaje con identidad consistente de Ai Hayasaka: cabello rubio, ojos azules, coleta lateral y lunar bajo el ojo.
- Control de atuendo mediante tokens dedicados: uniforme de maid, uniforme escolar (camisa blanca, falda negra, jersey atado a la cintura, calcetines hasta la rodilla) y ropa casual.
- Composicion de escenas variadas: retrato frontal, cuerpo entero, perfil, personaje sentado y escena nocturna en calle.
- Integracion con el ecosistema diffusers y con interfaces de generacion que cargan LoRAs en formato safetensors.
- Soporte de prompts en ingles y chino.
- Compatibilidad con tecnicas de postprocesado como ADetailer para el rostro, con la precaucion de repetir los rasgos de identidad en el prompt facial.
- Ajuste fino de la intensidad del adaptador (0.4-1.0) para modular la fuerza del personaje frente al estilo del modelo base.

## Casos de uso

- Ilustracion de fan art de personaje: un ilustrador puede generar bocetos y variaciones de Ai Hayasaka en distintos atuendos usando los tokens `hayasaka_maid`, `hayasaka_school_uniform` o `hayasaka_casual`, con E5 a 0.8 como punto de partida estable.
- Creacion de assets para proyectos de doujin o ficcion amateur: el LoRA permite producir un conjunto coherente de imagenes del personaje para portadas, ilustraciones interiores o material promocional no oficial, siempre respetando la licencia y los derechos del personaje.
- Prototipado de personajes para narrativa visual: guionistas y disenadores pueden explorar como se comporta el personaje en escenas nocturnas, sentado o de perfil, aprovechando que la evaluacion del autor cubre esas diez escenas fijas.
- Generacion de referencias para modelado o cosplay: las salidas a 832x1216 con composicion de cuerpo entero sirven como referencia de proporciones y detalles de vestuario (jersey a la cintura, delantal con volantes).
- Experimentacion con tecnicas de difusion: investigadores pueden usar el repositorio como caso de estudio de seleccion de epocas y de evaluacion controlada de LoRAs, comparando E3, E5 y E7 bajo las mismas semillas y recetas.
- Integracion en pipelines de generacion por lotes: al ser un safetensors compatible con diffusers, puede cargarse en scripts automatizados que generen variaciones de un mismo personaje para catalogos, avatares o pruebas A/B de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. El autor aporta una evaluacion cualitativa estructurada en dos rondas con 14 y 120 imagenes respectivamente, cuyos resultados se resumen a continuacion:

| Checkpoint | Resultado observado | Decision |
|---|---|---|
| E1 | El cuerpo entero escolar no reproduce el jersey a la cintura | Descartado en ronda 1 |
| E2 | Identidad temprana, detalles escolares incompletos | Descartado en ronda 1 |
| E3 | Identidad usable; detalle de atuendo mas suave que E5/E7 | Alternativa |
| E4 | Detalle de retrato intermedio | Descartado en ronda 1 |
| E5 | Identidad mas consistente en retrato, maid, escolar, casual, sentado y noche a 0.6-0.8 | Recomendado por defecto a 0.8 |
| E6 | Casi identico a E7; no paso a la matriz de pesos | Alternativa |
| E7 | Casi igual a E5, con mas bloom e intercambio de calcetines a 1.0 | Alternativa archivada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA; al ejecutarse sobre SDXL, el requisito practico es el del modelo base (tipicamente 8-12 GB en fp16 con optimizaciones, mas si se usa Hires o ADetailer).
- GPU recomendadas: cualquier GPU capaz de ejecutar SDXL, como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100; el LoRA anade una sobrecarga minima de memoria.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM segun la configuracion y las optimizaciones aplicadas al modelo base.
- Opciones de despliegue: diffusers (libreria declarada), Automatic1111/Forge, ComfyUI y otras interfaces que carguen LoRAs safetensors sobre SDXL.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del modelo base, la GPU y los pasos de muestreo (el autor usa 28 pasos con Euler a y CFG 4.5).

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Contexto/uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HayasakaAi-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 | Generacion de imagenes de Ai Hayasaka | creativeml-openrail-m | Hugging Face, 327 descargas |
| AutismMix Pony (linaje incluido) | LoRA de personaje | AutismMix Pony | Mismo personaje, ecosistema Pony | creativeml-openrail-m | Incluido en `autism_pony/` |
| MOSS-Image (linaje incluido) | LoRA de personaje | MOSS-Image | Mismo personaje, ecosistema MOSS | creativeml-openrail-m | Incluido en `moss/` |
| LoRAs de personaje genericos en Illustrious | LoRA de personaje | Illustrious/NoobAI | Otros personajes de anime | variable | Civitai y Hugging Face |

No se dispone de datos de rendimiento comparativo con LoRAs de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje y de la obra original pertenecen a sus titulares; el autor lo declara explicitamente como fan-made.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos y ciertas aplicaciones comerciales segun los terminos de la licencia); conviene revisarla antes de cualquier uso comercial.
- Riesgo de deriva facial: si se activa ADetailer en el rostro sin repetir `ai_hayasaka` junto con cabello rubio, ojos azules y coleta lateral en el prompt facial, la cara puede desviarse del personaje.
- A fuerza 1.0 el checkpoint E7 tiende a producir bloom e intercambios de calcetines; el autor recomienda no superar 0.8 en uso general.
- Los tres linajes del repositorio no son intercambiables: mezclar pesos, modelos base o prompts entre WAI/Illustrious, AutismMix Pony y MOSS-Image produce resultados incorrectos.
- El modelo solo genera imagenes condicionadas por texto; no soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No se documentan sesgos especificos ni tasas de alucinacion visual; como todo modelo de difusion, puede generar anatomia incorrecta (manos, dedos) y requiere prompts negativos.
- El soporte linguistico se limita a ingles y chino segun la model card; el rendimiento con prompts en castellano no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/HayasakaAi-Lora
- Dataset de entrenamiento: https://huggingface.co/datasets/abbuibuibui/HayasakaAi-Dataset
- README en chino: https://huggingface.co/abbuibuibui/HayasakaAi-Lora/blob/main/README_zh.md
- Registro de evaluacion (chino): https://huggingface.co/abbuibuibui/HayasakaAi-Lora/blob/main/evaluation/%E6%A8%AA%E5%90%91%E6%B5%8B%E8%AF%84%E8%AE%B0%E5%BD%95.md
- LoRA para AutismMix Pony: https://huggingface.co/abbuibuibui/HayasakaAi-Lora/tree/main/autism_pony
- LoRA para MOSS-Image: https://huggingface.co/abbuibuibui/HayasakaAi-Lora/tree/main/moss
