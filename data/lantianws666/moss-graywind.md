# lantianws666/moss-graywind

## Resumen

Graywind V2 (灰风 V2) es un LoRA de personaje para la familia de modelos de generacion de imagen MOSS-Image, publicado por el usuario lantianws666 sobre el modelo base OpenMOSS-Team/MOSS-Image-Base. El adaptador permite generar de forma consistente a un personaje anime femenino concreto: complexion menuda, rostro redondeado, cabello largo ondulado de color plata-gris, ojos cian y un vestido militar negro y rojo con detalles dorados. El repositorio ocupa 0,2 GB y contiene un unico checkpoint de 141,8 MiB en formato safetensors.

El LoRA se entrena con 25 imagenes y 1500 pasos (60 epocas) a resolucion 1024, con rango 32 y alpha 32, sobre el modelo base MOSS-Image. Su relevancia practica es acotada pero clara: es un adaptador de bajo coste que anade un personaje reutilizable a un pipeline text-to-image basado en diffusers, con instrucciones detalladas de prompt y ajustes de inferencia en la model card. No es un modelo autonomo, sino un complemento que requiere cargar el modelo base y un text encoder Qwen3.5-9B en BF16.

La licencia es Apache 2.0, lo que permite uso comercial del adaptador, aunque las condiciones finales dependen tambien de la licencia del modelo base. El numero de descargas (55) y de likes (0) indica un uso muy incipiente en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion text-to-image MOSS-Image |
| Parametros totales | No disponible (adaptador de 141,8 MiB; rango 32, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | BF16 para el modelo base y el text encoder; fp32 recomendado para el VAE; no se documentan cuantizaciones del LoRA |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo `moss_graywind_v3_1500.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 entrenado sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion text-to-image de la familia MOSS-Image. El entrenamiento se realizo durante 1500 pasos (60 epocas) a resolucion 1024, con el modelo base y el text encoder (Qwen3.5-9B) en BF16, programacion de learning rate coseno de 1e-4 a 1e-6 y objetivo FlowMatch. El dataset consta de 25 imagenes: 18 del atuendo militar negro y rojo caracteristico, 4 con chaqueta corta negra y 3 con chaleco y camisa gris.

El etiquetado se genero con `wd-eva02-large-tagger-v3` y se completo manualmente con etiquetas de anclaje de identidad. La model card indica que el adaptador solo es compatible con MOSS-Image y no funciona con SDXL, SD1.5 ni FLUX. Los ajustes de inferencia recomendados incluyen un peso de LoRA de 0,85-0,90 en solitario (0,80 si se apila con un LoRA de estilo a 0,75), 30-50 pasos, CFG 3,0, sampler flowmatch con shift 5,0 o Euler Simple, y `uncond_skip_layers` (SLG) en `[22]`. El VAE recomendado es `flux2-vae` con decodificacion en fp32.

## Capacidades

- Generacion text-to-image de un personaje anime concreto mediante la palabra de activacion `moss_graywind`.
- Consistencia de identidad: rostro redondeado, complexion menuda, cabello largo ondulado plata-gris y ojos cian.
- Control de atuendo mediante bloques de prompt: vestido militar negro y rojo, chaqueta corta negra o camisa gris con chaleco.
- Composicion de escena: la model card incluye prompts de cuerpo completo, iluminacion cinematografica, hora dorada y fondos realistas 2.5D.
- Apilamiento con LoRA de estilo (por ejemplo V6-1500) ajustando el peso a 0,80.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas, al no ser un modelo de lenguaje.

## Casos de uso

- Ilustracion de personaje consistente en series: usar `moss_graywind` con el bloque de rasgos fijos para generar varias ilustraciones del mismo personaje en poses y escenas distintas, manteniendo la identidad visual.
- Diseno de variantes de vestuario: reutilizar el bloque de identidad y sustituir el bloque de atuendo para producir versiones con chaqueta corta o con chaleco, util en fichas de personaje o referencias de produccion.
- Fondos realistas 2.5D: combinar el LoRA con prompts de escenarios fotograficos (claustro, terraza, luz de hora dorada) para integrar al personaje en entornos mas cercanos a la fotografia.
- Prototipado de arte para proyectos independientes: generar conceptos rapidos de personaje antes de encargar arte final, con un coste de computo reducido al ser un adaptador ligero.
- Creacion de material para redes o merchandising: producir ilustraciones de cuerpo completo a 1216x1712 con prompts detallados de iluminacion y encuadre.
- Composicion con estilos: apilar el LoRA con un LoRA de estilo para explorar variaciones artisticas del mismo personaje sin perder los rasgos de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base MOSS-Image y del text encoder Qwen3.5-9B en BF16, que es el componente mas exigente en memoria.
- El adaptador en si ocupa 141,8 MiB, por lo que su coste adicional de memoria es minimo.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo exige BF16 completo para el text encoder y evitar int8.
- No se confirma si cabe en GPU de consumo; la resolucion recomendada (hasta 1216x1712) y el text encoder de 9B en BF16 sugieren requisitos superiores a los de un adaptador tipico.
- Opciones de despliegue: libreria diffusers (pipeline text-to-image); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lantianws666/moss-graywind | LoRA de personaje sobre MOSS-Image | Adaptador de 141,8 MiB (rango 32) | No aplica | Apache 2.0 | Hugging Face |
| lantianws666/V6-1500 | LoRA de estilo sobre MOSS-Image | No disponible | No aplica | No disponible | Hugging Face |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base text-to-image | No disponible | No aplica | No disponible | Hugging Face |

La comparativa se limita a adaptadores y al modelo base de la misma familia, ya que la model card no menciona alternativas de otros ecosistemas. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Solo es compatible con MOSS-Image; no funciona con SDXL, SD1.5 ni FLUX.
- El dataset de entrenamiento es muy pequeno (25 imagenes), lo que puede limitar la generalizacion a poses, angulos y expresiones no vistas.
- Requiere el text encoder Qwen3.5-9B en BF16 completo; la model card advierte explicitamente de evitar int8, lo que incrementa los requisitos de memoria.
- El peso del LoRA debe ajustarse con precision (0,85-0,90 en solitario); valores fuera de rango pueden degradar la identidad o la anatomia.
- La model card recomienda el checkpoint MOSS-Image-SFT para mejorar la anatomia, lo que implica una dependencia adicional no incluida en este repositorio.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni evaluaciones de calidad objetivas.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial final depende tambien de los terminos del modelo base OpenMOSS-Team/MOSS-Image-Base.
- El numero de descargas (55) y likes (0) indica que el modelo no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lantianws666/moss-graywind
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- LoRA de estilo V6-1500: https://huggingface.co/lantianws666/V6-1500
