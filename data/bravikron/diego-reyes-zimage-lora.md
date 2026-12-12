# bravikron/diego-reyes-zimage-lora

## Resumen

Diego Reyes es un LoRA de texto a imagen para el modelo base Z-Image de Tongyi-MAI, desarrollado por Bravikron Labs. Se trata de un adaptador de personaje que permite generar de forma consistente a un personaje ficticio concreto: un hombre latino de 30 anos, sintetico y disenado desde cero, sin correspondencia con ninguna persona real. El LoRA resuelve el problema de la consistencia de identidad en la generacion de imagenes: fija rasgos faciales y corporales para que el personaje mantenga su apariencia a traves de multiples escenas, planos y condiciones de iluminacion.

El adaptador forma parte de un conjunto de cinco personajes (Elena Cruz, Julian Altamira, Regina Altamira y Sebastian Altamira, ademas de Diego Reyes) entrenados conjuntamente para que sus rostros permanezcan distinguibles cuando se usan en una misma narracion. Esta orientado a la generacion fotorrealista de escenas de accion, romance y personajes de caracter fuerte, con un enfoque de uso seguro para el trabajo (safe-for-work).

El repositorio es de pequeno tamano (0,2 GB) y contiene un unico fichero de pesos en formato safetensors. La licencia es propia del autor (bravikron-free-lora-license), que permite el uso comercial de las imagenes generadas pero prohibe la reventa del fichero LoRA. El modelo base Z-Image se distribuye bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen; no aplica contexto textual de LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | bravikron-free-lora-license (uso libre, incluido comercial de imagenes; prohibida la reventa del LoRA) |
| Formato de pesos | safetensors (diego_reyes_z_v1.safetensors) |

## Arquitectura y entrenamiento

El modelo es un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del modelo base Z-Image, un modelo de difusion texto a imagen desarrollado por Tongyi-MAI. El LoRA no redefine la arquitectura del modelo base, sino que ajusta sus pesos para especializarlo en la identidad del personaje. El fichero entregado corresponde a la version v1.0 y es identico (mismo SHA-256) al publicado en Civitai.

Segun la model card, el LoRA se entreno junto con otros cuatro personajes como un conjunto coherente, de modo que los rostros se mantienen distintos al combinarlos en una misma historia. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, el numero de pasos, la composicion del dataset ni si se emplearon tecnicas de regularizacion o RLHF. El personaje se describe como completamente sintetico y disenado desde cero, sin uso de ninguna persona real.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto (Diego Reyes) a partir de texto.
- Consistencia de identidad facial y corporal a traves de distintos planos: primer plano, plano medio y cuerpo completo.
- Control de escena, vestuario e iluminacion mediante prompts descriptivos.
- Soporte de escenas de accion, confrontacion, romance y personajes de caracter fuerte.
- Capacidad de combinarse con otros LoRA del mismo conjunto de personajes para narrativas multi-personaje.
- Funciona con el flujo de muestreo recomendado por el autor (res_multistep / simple, 28 pasos, CFG 4, shift 3, 1024x1024).
- No dispone de tool calling, agentes ni capacidades multimodales de entrada; es exclusivamente texto a imagen.

## Casos de uso

- Ilustracion de narrativa seriada: generar escenas consistentes de un mismo personaje a lo largo de capitulos o episodios, manteniendo el rostro reconocible gracias al trigger word y a los ajustes recomendados.
- Storyboards y previsualizacion audiovisual: producir planos (primer plano, plano medio, cuerpo completo) de un personaje concreto para previsualizar secuencias antes de rodar o animar.
- Creacion de contenido para ficcion interactiva: generar retratos y escenas de un personaje para novelas visuales, juegos de rol o ficcion interactiva, usando el conjunto de cinco personajes para tramas con varios protagonistas.
- Prototipado de personajes para campanas creativas: explorar vestuario, iluminacion y localizaciones con un personaje fijo, agilizando la direccion de arte.
- Generacion de imagenes para publicaciones y redes: producir imagenes fotorrealistas de un personaje sintetico para contenido editorial o promocional, con uso comercial permitido por la licencia.
- Pruebas de concepto de identidad visual: validar la coherencia de un personaje antes de invertir en un entrenamiento propio o en produccion a mayor escala.
- Composicion de escenas multi-personaje: emplear Diego Reyes junto con los otros LoRA del conjunto para generar escenas donde varios personajes interactuan manteniendo identidades diferenciadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el LoRA ocupa 0,2 GB, pero requiere cargar el modelo base Z-Image, cuyo consumo depende de su tamano y de la precision empleada (no especificado).
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo de difusion de imagen a 1024x1024, se requiere una GPU con VRAM suficiente para el modelo base.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende de los requisitos del modelo base Z-Image.
- Opciones de despliegue: no especificadas; el autor recomienda el flujo de muestreo res_multistep / simple con 28 pasos, CFG 4 y shift 3 a 1024x1024, propio de la interfaz de difusion compatible con Z-Image.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diego Reyes (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face y Civitai |
| Elena Cruz (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |
| Julian Altamira (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |
| Regina Altamira (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo genera imagenes del personaje para el que fue entrenado; no es un modelo generalista de texto a imagen.
- Requiere el modelo base Z-Image (Tongyi-MAI/Z-Image); su funcionamiento y calidad dependen de este.
- La licencia prohibe revender el fichero LoRA y presentar el personaje como propio o como persona real; el uso comercial de las imagenes generadas si esta permitido.
- Se aplica tambien la licencia del modelo base (Apache 2.0), segun indica el autor.
- El personaje es sintetico y no corresponde a ninguna persona real; debe presentarse como tal.
- Uso limitado a contenido seguro para el trabajo (safe-for-work) segun la model card.
- En escenas muy oscuras el autor recomienda anadir una fuente de luz cerca del rostro y mantener los letreros de neon desenfocados para evitar texto ilegible.
- Riesgo de artefactos propios de la difusion: manos deformadas, piel plastica o aspecto de render 3D, que el autor mitiga con un prompt negativo especifico.
- No se dispone de informacion sobre sesgos, idiomas de prompt soportados ni limites de contexto.
- No se han publicado benchmarks ni metricas de calidad objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/bravikron/diego-reyes-zimage-lora
- Civitai: https://civitai.com/models/3075938/diego-reyes-or-red-orchid-cast-or-z-image
- Modelos gratuitos del autor: https://bravikron.com/models.html
- Entrenamiento de LoRA personalizado: https://bravikron.com/labs.html
- Personaje del conjunto, Elena Cruz: https://huggingface.co/bravikron/elena-cruz-zimage-lora
- Personaje del conjunto, Julian Altamira: https://huggingface.co/bravikron/julian-altamira-zimage-lora
- Personaje del conjunto, Regina Altamira: https://huggingface.co/bravikron/regina-altamira-zimage-lora
- Personaje del conjunto, Sebastian Altamira: https://huggingface.co/bravikron/sebastian-altamira-zimage-lora
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
