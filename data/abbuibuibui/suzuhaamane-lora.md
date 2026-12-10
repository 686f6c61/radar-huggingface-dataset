# abbuibuibui/SuzuhaAmane-Lora

## Resumen

SuzuhaAmane-Lora es un LoRA de personaje no oficial para el modelo de difusion SDXL, entrenado sobre waiIllustriousSDXL v17, que representa a Suzuha Amane (阿万音铃羽), personaje de la visual novel y anime *Steins;Gate*. Lo desarrolla el usuario abbuibuibui y se publica bajo licencia CreativeML OpenRAIL-M. El repositorio contiene en realidad tres linajes de pesos distintos: el LoRA original para WAI/Illustrious en la raiz del repositorio, un LoRA para AutismMix Pony bajo el directorio `autism_pony/` y un LoRA para MOSS-Image bajo `moss/`. Cada linaje debe usarse con su modelo base correspondiente y no son intercambiables.

El modelo resuelve el problema de la generacion consistente de un personaje concreto en pipelines de texto a imagen, permitiendo invocar la identidad del personaje y sus atuendos mediante tokens de activacion especificos. Esta orientado a ilustracion de estilo anime y se distribuye en formato safetensors con un tamano de fichero de 456.494.820 bytes por epoca.

La relevancia actual radica en su caracter de ejemplo de entrenamiento de LoRA de personaje con evaluacion comparativa publicada entre epocas (E1-E7) y fuerzas de escala (0,4 a 1,0), lo que facilita la reproducibilidad. El repositorio ocupa 7,9 GB e incluye los tres linajes, la dataset asociada y material de evaluacion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (adaptador de bajo rango para UNet, base waiIllustriousSDXL v17; variantes sobre AutismMix Pony y MOSS-Image) |
| Parametros totales | no disponible (rango LoRA 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto a imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion dependiente del runtime del modelo base) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (456.494.820 bytes por fichero de epoca) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 32 aplicado sobre el modelo base SDXL waiIllustriousSDXL v17, entrenado con AdamW en precision bf16 y buckets con limite de 1536. Se completaron 7 epocas sobre un dataset de 102 pares de imagenes con 4 atuendos y repeticiones 3. Las captions se generaron con `keep_tokens = 2`, de modo que el color de pelo y de ojos a menudo se omite en el texto de entrenamiento y debe anadirse explicitamente en la inferencia. El token de sujeto es `1girl`.

El repositorio alberga tres linajes independientes entrenados sobre bases distintas: el original sobre WAI/Illustrious (raiz), uno sobre AutismMix Pony (directorio `autism_pony/`, muestra renderizada con AutismMix Confetti) y uno sobre MOSS-Image (directorio `moss/`). Cada linaje tiene su propia tokenizacion de atuendos y sus propios prompts negativos; mezclar bases, prompts o negativos entre linajes produce resultados incorrectos. La evaluacion publicada incluye una ronda inicial sobre E1-E7 a fuerza 0,8 y una matriz sobre E5-E7 por 10 escenas y 4 fuerzas (0,4, 0,6, 0,8 y 1,0).

## Capacidades

- Generacion de imagenes de personaje consistente: identidad de Suzuha Amane mediante el token `suzuha_amane`, con rasgos por defecto de pelo largo castano y ojos azules en el linaje WAI.
- Control de atuendos mediante tokens dedicados: `suzuha_amane_black_jacket_blue_top`, `suzuha_amane_blue_tracksuit`, `suzuha_amane_future_soldier_uniform` y `suzuha_amane_green_shirt_blue_vest`.
- Soporte de multiples encuadres y composiciones: retrato frontal, tres cuartos, perfil, plano completo, sentada, fondo simple y escena nocturna compleja, segun la evaluacion publicada.
- Funcionamiento sin token de atuendo (la evaluacion incluye una prueba "no outfit token") y sin token de activacion (prueba "no trigger").
- Compatibilidad con el ecosistema diffusers y con ComfyUI; los ejemplos de la model card usan el sampler Euler a, 28 pasos, CFG 4,5 y CLIP skip 2 a 832x1216 en el linaje WAI, y Euler a, 24 pasos, CFG 6 y CLIP skip 2 en el linaje AutismMix Pony.
- Prompts en ingles y chino.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio: es un adaptador de difusion, no un modelo de lenguaje.

## Casos de uso

- Ilustracion de fan art de *Steins;Gate*: invocar `suzuha_amane` junto al token de atuendo para generar ilustraciones coherentes del personaje con su aspecto canonico, usando el linaje WAI a fuerza 0,8 como ajuste recomendado.
- Generacion de variaciones de vestuario: alternar entre los cuatro tokens de atuendo entrenados (chaqueta negra y top azul, chandal azul, uniforme de soldado del futuro y camisa verde con chaleco) para producir un conjunto de imagenes del mismo personaje en distintos registros.
- Creacion de hojas de personaje y referencias: generar retratos frontales, tres cuartos y de perfil con la misma identidad para usar como material de referencia en produccion de ilustracion o animacion.
- Composicion de escenas narrativas: la evaluacion cubre escenas nocturnas complejas y fondos simples, lo que permite integrar al personaje en entornos elaborados manteniendo la consistencia del rostro.
- Pruebas comparativas de epocas y fuerzas: el repositorio incluye material de evaluacion (E1-E7 a 0,8 y matriz E5-E7 por cuatro fuerzas) util para estudiar como afecta la fuerza del LoRA a la fidelidad del personaje y a la composicion.
- Integracion en pipelines de generacion por lotes: al ser un LoRA safetensors de 456 MB, puede cargarse y descargarse en flujos de ComfyUI o diffusers para producir lotes de imagenes con un personaje fijo.
- Adaptacion a distintos estilos de base: los linajes AutismMix Pony y MOSS-Image permiten reutilizar la misma identidad de personaje sobre bases con estilos y convenciones de prompt diferentes (por ejemplo, los prefijos `score_9, score_8_up, score_7_up` del linaje Pony).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente evaluacion cualitativa visual por rondas (E1-E7 a 0,8 y matriz E5/E6/E7 por 0,4/0,6/0,8/1,0), sin metricas numericas como FID, CLIP score o similitud facial.

## Requisitos de hardware

- El LoRA en si ocupa 456.494.820 bytes por fichero de epoca; el repositorio completo ocupa 7,9 GB por contener los tres linajes y material de evaluacion.
- El requisito real de VRAM lo determina el modelo base SDXL (waiIllustriousSDXL, AutismMix Pony o MOSS-Image), no el adaptador. No se especifican cifras de VRAM en la informacion disponible.
- No se indican GPU recomendadas en la model card; los ejemplos usan ComfyUI, que puede ejecutarse en GPU de consumo, pero no se confirma compatibilidad ni rendimiento en modelos concretos.
- Opciones de despliegue documentadas: diffusers (libreria declarada) y ComfyUI (usada en los ejemplos de la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros LoRA de personaje comparables en la informacion proporcionada (parametros, contexto, rendimiento o licencia de alternativas). La unica comparacion interna posible es entre los tres linajes del propio repositorio:

| Linaje | Modelo base | Fuerza recomendada | Token de identidad | Notas |
|---|---|---|---|---|
| WAI/Illustrious (raiz) | waiIllustriousSDXL v17 | E6 a 0,8 | `suzuha_amane` | Pelo largo castano, ojos azules; 7 epocas |
| AutismMix Pony (`autism_pony/`) | AutismMix Pony | E6 a 1,0 | `suzuha_amane` | Pelo castano claro, trenzas cortas, ojos verdes; prefijos `score_9` |
| MOSS-Image (`moss/`) | MOSS-Image | no disponible | no disponible | Tercer linaje, sin detalle de evaluacion en la informacion disponible |

## Limitaciones y advertencias

- Es un derivado hecho por fans, no oficial; los derechos del personaje y de la obra original permanecen con sus titulares.
- Los tres linajes no son intercambiables: mezclar pesos, prompts o negativos entre WAI/Illustrious, AutismMix Pony y MOSS-Image produce resultados incorrectos.
- Las captions se entrenaron con `keep_tokens = 2` y a menudo omiten color de pelo y ojos, por lo que es necesario anadir esos descriptores en el prompt para obtener el aspecto esperado.
- El ajuste recomendado (E6 a 0,8) es especifico del linaje WAI; el linaje AutismMix Pony usa E6 a 1,0 y el linaje MOSS-Image no tiene recomendacion publicada.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica el concepto de alucinacion textual, aunque si el de deriva visual respecto al personaje canonico).
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (incluidas limitaciones de uso aceptable); debe revisarse antes de cualquier uso comercial.
- No hay benchmarks numericos publicados, por lo que la evaluacion de calidad es exclusivamente cualitativa y visual.
- El repositorio tiene un volumen de 7,9 GB, lo que implica requisitos de almacenamiento y descarga considerables para un unico LoRA de personaje.

## Enlaces

- Hugging Face: https://huggingface.co/abbuibuibui/SuzuhaAmane-Lora
- Dataset: https://huggingface.co/datasets/abbuibuibui/SuzuhaAmane-Dataset
- ModelScope: https://www.modelscope.cn/models/abbuibuibui/SuzuhaAmane-Lora
- Notas de evaluacion en chino: `evaluation/横向测评记录.md` (dentro del repositorio)
- README en chino: `./README_zh.md` (dentro del repositorio)
