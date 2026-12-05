# abbuibuibui/TenkaIzumo-Lora

## Resumen

TenkaIzumo-Lora es un LoRA de personaje para modelos de difusion SDXL, entrenado especificamente para reproducir a Tenka Izumo, personaje del manga y anime *Mato Seihei no Slave*. Lo desarrolla el usuario abbuibuibui y se publica bajo licencia CreativeML OpenRAIL-M. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se aplica sobre un checkpoint base para inyectar el conocimiento visual de un personaje concreto.

El repositorio contiene en realidad tres linajes de LoRA distintos, cada uno entrenado sobre una base diferente: el linaje principal sobre waiIllustriousSDXL v17 (archivos en la raiz), un segundo linaje sobre AutismMix Pony (carpeta `autism_pony/`) y un tercer linaje sobre MOSS-Image (carpeta `moss/`). Cada linaje tiene sus propios tokens de activacion y no deben mezclarse bases ni prompts entre ellos. El linaje principal se entreno durante 7 epocas con rango 64 y alpha 32, y el autor recomienda el checkpoint de la epoca 6 (E6) a fuerza 0.8 como configuracion por defecto.

El modelo resulta relevante para la comunidad de generacion de imagenes anime porque documenta de forma inusualmente detallada el proceso de evaluacion (matriz de epocas por escenas y fuerzas, hashes SHA-256 por archivo, tamanos exactos), lo que facilita la reproducibilidad. Con 170 descargas y sin likes, es un artefacto de nicho orientado a aficionados y creadores que trabajan con pipelines ComfyUI y modelos Illustrious.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious; segunda y tercera variante sobre AutismMix Pony y MOSS-Image |
| Parametros totales | no disponible (el LoRA se define por rango 64 / alpha 32, no por recuento absoluto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite cuantizaciones propias de SDXL) |
| Idiomas soportados | en, zh (prompts en ingles y chino) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (456.493.564 bytes por archivo en el linaje principal; 456.494.380 bytes en AutismMix E6) |

## Arquitectura y entrenamiento

El linaje principal es un LoRA de rango 64 con alpha 32, entrenado con AdamW en bf16 sobre waiIllustriousSDXL v17, un checkpoint SDXL afinado para estetica anime. El entrenamiento uso buckets con tope de 1536 y se extendio durante 7 epocas. El dataset consta de 69 pares de imagenes organizados en tres conjuntos de vestuario (Combat_Uniform, Purple_Turtleneck y Teal_Sleeveless_Blouse), con repeticion 2 y captions generados con `keep_tokens = 2`. El autor advierte que los colores de pelo y ojos a menudo se omitieron en los captions, por lo que conviene anadirlos explicitamente en el prompt. El entrenamiento se realizo en una NVIDIA DGX Spark con ComfyUI.

El repositorio alberga otros dos linajes entrenados sobre bases distintas. El linaje AutismMix Pony se entreno sobre AutismMix Pony y sus muestras se renderizaron con AutismMix Confetti; su aspecto verificado es pelo rubio corto, flequillo desordenado y ojos turquesa. El tercer linaje, MOSS-Image, se encuentra en la carpeta `moss/`. La innovacion tecnica destacable no esta en la arquitectura sino en la metodologia de evaluacion: el autor realizo una criba inicial de E1-E7 a fuerza 0.8 y una matriz posterior de E5, E6 y E7 por 10 escenas y 4 fuerzas (0.4, 0.6, 0.8 y 1.0), documentando la decision de E6 como checkpoint recomendado.

## Capacidades

- Generacion de imagenes de personaje: reproduce el rostro y el atuendo de Tenka Izumo con tokens de activacion dedicados (`tenka_izumo` para identidad, `tenka_izumo_combat_uniform` y `tenka_izumo_purple_turtleneck` para vestuario).
- Control de identidad mediante token de activacion, con fuerza ajustable entre 0.4 y 1.0.
- Tres conjuntos de vestuario entrenados: uniforme de combate, cuello alto morado y blusa sin mangas verde azulado.
- Compatibilidad con prompts en ingles y chino.
- Integracion con ComfyUI y con la libreria diffusers.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Ilustracion de fan art: aplicar el LoRA sobre waiIllustriousSDXL a fuerza 0.8 para generar retratos y cuerpos completos del personaje con coherencia de identidad entre imagenes.
- Creacion de paneles para doujinshi o comics amateur: el token de identidad mantiene el rostro estable a lo largo de varias escenas, y los tokens de vestuario permiten alternar entre uniforme de combate y atuendo alternativo dentro de la misma narracion.
- Prototipado de personajes para proyectos derivados: usar E6 como referencia visual consistente antes de encargar arte definitivo, gracias a la documentacion de que E6 produce rasgos estables (pelo rubio corto con mecha palida, ojos azules, charreteras doradas, ribete en V rojo).
- Generacion de assets para comunidades de rol o juegos de mesa: el LoRA permite producir retratos de ficha de personaje con encuadres controlados (retrato frontal, tres cuartos, perfil) segun la matriz de evaluacion publicada.
- Pruebas de pipelines de difusion: util como caso de estudio reproducible para comparar comportamiento entre checkpoints base (Illustrious, Pony, MOSS) con el mismo personaje y dataset, ya que el repositorio incluye hashes y tamanos exactos por archivo.
- Experimentacion con fuerza de LoRA: la matriz E5/E6/E7 por 0.4/0.6/0.8/1.0 sirve como referencia para calibrar el equilibrio entre fidelidad al personaje y libertad creativa del prompt base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, similitud facial) en la informacion disponible. El autor aporta una evaluacion cualitativa comparativa:

| Candidato | Observacion documentada | Decision |
|---|---|---|
| E5 | Pelo rubio corto y ojos azules usables | Alternativo |
| E6 | Retrato con mecha palida, ojos azules, charreteras doradas y ribete en V rojo; cuerpo completo con pantalon, botas hasta la rodilla y guantes blancos; version de cuello alto morado con pantalon negro y tacones | Recomendado a 0.8 |
| E7 | Cercano a E6 | Alternativo final |

## Requisitos de hardware

- El LoRA en si ocupa unos 456 MB por archivo safetensors, pero requiere cargar el checkpoint base SDXL completo (varios GB) para inferencia.
- VRAM estimada: el checkpoint base SDXL en fp16 requiere aproximadamente 6-8 GB de VRAM; con cuantizaciones del base puede reducirse, aunque no se documentan cifras concretas para este LoRA.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4070, RTX 4090) es suficiente para el base SDXL; el autor entreno en una NVIDIA DGX Spark.
- Cabe en GPU consumer: si, siempre que el checkpoint base quepa; el LoRA anade una sobrecarga minima.
- Opciones de despliegue: ComfyUI (configuracion usada por el autor: Euler a, 28 pasos, CFG 4.5, CLIP skip 2, resolucion 832x1216, sin hires ni ADetailer), diffusers, Automatic1111 y otras interfaces compatibles con LoRA SDXL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TenkaIzumo-Lora (este) | LoRA de personaje | waiIllustriousSDXL v17 / AutismMix Pony / MOSS-Image | 832x1216 en las muestras | creativeml-openrail-m | Hugging Face y ModelScope |
| LoRA de personaje generico en Illustrious | LoRA de personaje | waiIllustriousSDXL | variable | variable | Civitai, Hugging Face |
| LoRA de personaje en Pony | LoRA de personaje | AutismMix Pony | variable | variable | Civitai, Hugging Face |

No se dispone de datos de rendimiento comparativo con otros LoRA de personaje en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial: los derechos del personaje pertenecen a sus titulares originales, y el autor lo declara explicitamente como fan-made.
- La licencia CreativeML OpenRAIL-M impone restricciones de uso (prohibicion de usos daninos descritos en el anexo de la licencia); conviene revisarla antes de cualquier uso comercial.
- Riesgo de sobreajuste o de deriva de identidad fuera de las fuerzas recomendadas: a 1.0 el personaje puede imponerse sobre el prompt, y por debajo de 0.4 la identidad puede perderse.
- Los captions omiten con frecuencia el color de pelo y ojos, por lo que es necesario anadirlos manualmente para obtener resultados correctos.
- No se deben mezclar los tres linajes: cada uno exige su checkpoint base y sus propios tokens; usar pesos de AutismMix sobre Illustrious (o viceversa) produce resultados incorrectos.
- El modelo solo maneja prompts en ingles y chino; el castellano no esta soportado de forma nativa.
- No hay datos publicados sobre sesgos, tasas de alucinacion visual ni evaluaciones cuantitativas de fidelidad.
- El repositorio tiene 170 descargas y 0 likes, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/TenkaIzumo-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/TenkaIzumo-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/TenkaIzumo-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/TenkaIzumo-Dataset
