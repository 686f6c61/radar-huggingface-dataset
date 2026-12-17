# flyfront/FFF_MOSS-Alba-Loom

## Resumen

FFF_MOSS-Alba-Loom es un adaptador de estilo para generacion de imagenes de texto (text-to-image) publicado por el usuario flyfront. No es un modelo completo, sino un par de artefactos complementarios: un diccionario de MOSS Loom (un vector de 17 KB que se inyecta en la salida del codificador de texto) y un LoRA de rango 16 (149 MB) entrenado junto a ese diccionario. Ambos se aplican sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT, que no se reemplaza.

La finalidad es reproducir el estilo artistico de FFF_MOSS-Alba (ilustracion de tipo anime) activandolo simplemente escribiendo la palabra clave `@fyfnt` en el prompt. El diccionario anade un vector delante de la salida del text encoder solo donde aparece esa palabra clave, y el LoRA suma su efecto encima. Es relevante ahora porque demuestra un mecanismo de personalizacion de estilo mas ligero y modular que un fine-tuning completo, con un peso de 0,2 GB en el repositorio y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA + diccionario de prefijos (MOSS Loom) sobre MOSS-Image SFT; el modelo base usa difusion text-to-image (arquitectura exacta no disponible) |
| Parametros totales | No disponible (adaptador: LoRA de rango 16, 149 MB; diccionario de 17 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base se usa en INT8 ConvRot o bf16 (segun la model card) |
| Idiomas soportados | Ingles (en) y japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros: `FFF_MOSS-Alba-Loom_fyfnt.safetensors` y `FFF_MOSS-Alba-Loom_lora.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se compone de dos piezas. Por un lado, un diccionario de MOSS Loom que contiene un unico vector asociado a la palabra clave `@fyfnt`; cuando esa palabra aparece en el prompt, el vector se antepone a la salida del codificador de texto del modelo base. Por otro lado, un LoRA de rango 16 entrenado con el diccionario fijado, que anade su contribucion sobre el resultado de la inyeccion. El modelo base, MOSS-Image SFT, es un modelo de difusion text-to-image de OpenMOSS-Team.

No se dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base mas alla de lo descrito. La model card indica que el modelo base no se sustituye y que el efecto de estilo solo se aplica donde se escribe `@fyfnt`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con estilos de ilustracion anime.
- Activacion selectiva de estilo mediante la palabra clave `@fyfnt` en el prompt.
- Acepta prompts con etiquetas de estilo Danbooru o frases en ingles.
- Soporte de prompts negativos; la palabra clave puede aplicarse tambien en el lado negativo.
- Funciona con samplers estandar (Euler, scheduler Simple con shift 5, 30 pasos, CFG 3).
- Integracion con Forge Neo (extension `sd-forge-moss-loom`) y ComfyUI (nodo MOSS Loom · Apply Prefix).
- Capacidades multilingues limitadas a en y ja en los metadatos del modelo.

## Casos de uso

- Ilustracion de personajes anime: escribir `@fyfnt` junto a etiquetas de personaje, vestuario o expresion para generar ilustraciones con el estilo de FFF_MOSS-Alba de forma consistente entre generaciones.
- Creacion de fondos y escenas: combinar la palabra clave con etiquetas de entorno (aula, calle) para producir escenas con un estilo visual uniforme, tal como muestran las muestras de la model card.
- Generacion de portadas o arte promocional: usar el LoRA con prompts descriptivos en ingles para obtener imagenes de 896x1152 o 1152x896 listas para publicacion.
- Produccion de arte en serie: al ser un adaptador ligero (0,2 GB), permite mantener el estilo en pipelines de generacion por lotes sin duplicar el modelo base.
- Prototipado de estilo en investigacion: el par diccionario + LoRA sirve como ejemplo reproducible de personalizacion de estilo con MOSS Loom.
- Integracion en flujos ComfyUI: aplicar el nodo de prefijo en las condiciones positiva y negativa para controlar la intensidad del estilo en un grafo de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base MOSS-Image SFT (no se indica su tamano).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Forge Neo con la extension `sd-forge-moss-loom`; ComfyUI con el nodo MOSS Loom · Apply Prefix (no probado por el autor en ComfyUI).
- Latencia y throughput: no disponibles. La model card indica 30 pasos, CFG 3, sampler Euler y scheduler Simple (shift 5) como configuracion recomendada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FFF_MOSS-Alba-Loom | Adaptador LoRA + diccionario sobre MOSS-Image SFT | LoRA rango 16 (149 MB) + diccionario 17 KB | No disponible | Apache 2.0 | Hugging Face |
| FFF_MOSS-Alba | Modelo de estilo previo del mismo autor (referenciado) | No disponible | No disponible | No disponible | Hugging Face |
| MOSS-Image SFT | Modelo base text-to-image | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones.

## Limitaciones y advertencias

- La palabra clave debe escribirse como `@fyfnt`; escribir `fyfnt` sin `@` no activa el estilo.
- Con `@fyfnt` solo en el prompt positivo, CFG refuerza el estilo y produce imagenes mas brillantes con altas luces quemadas y menor fidelidad a detalles como tonos de piel oscuros o "watercolor"; aplicarlo en ambos lados equilibra colores y conserva detalles con un estilo algo mas debil.
- La integracion en ComfyUI no ha sido probada por el autor; solo se verifico que el diccionario pasa la comprobacion de MOSS Loom.
- El adaptador requiere el modelo base MOSS-Image SFT; no funciona de forma autonoma.
- No hay datos sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/flyfront/FFF_MOSS-Alba-Loom
- Modelo de estilo previo: https://huggingface.co/flyfront/FFF_MOSS-Alba
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Repositorio MOSS Loom: https://github.com/oron1208/MossLoom
- Extension Forge Neo: https://github.com/flyfront/sd-forge-moss-loom
