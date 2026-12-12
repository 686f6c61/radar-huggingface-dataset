# bravikron/regina-altamira-zimage-lora

## Resumen

Regina Altamira es una LoRA de personaje para el modelo de difusion de imagenes Z-Image (Tongyi-MAI/Z-Image), desarrollada por Bravikron Labs. No es un modelo de lenguaje ni un modelo fundacional, sino un adaptador de bajo rango que anade un personaje sintetico concreto al repertorio del modelo base: una mujer latina de 58 anos, elegante, con rasgos faciales definidos, lineas de edad naturales, pelo oscuro con mechones plateados recogido en un chignon y labios rojo profundo. El modelo resuelve un problema de nicho en generacion de imagenes: la escasez de personajes femeninos maduros y fotorrealistas con identidad consistente entre generaciones.

El adaptador forma parte de un conjunto de cinco personajes entrenados conjuntamente (Elena Cruz, Diego Reyes, Julian Altamira, Sebastian Altamira y Regina Altamira), pensados para usarse en una misma narrativa visual manteniendo rostros distintos y reconocibles. La LoRA se publica con una licencia propia del autor (bravikron-free-lora-license) que permite uso comercial de las imagenes generadas, pero prohibe revender el archivo de la LoRA o presentar el personaje como propio o como persona real.

Es relevante para creadores de contenido que necesitan un elenco coherente de personajes en flujos de trabajo de text-to-image, especialmente en roles de madre, jefa o villana, donde los personajes maduros son poco frecuentes en los datasets de entrenamiento convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion Z-Image Base |
| Parametros totales | no disponible (tamano del repo: 0.2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | bravikron-free-lora-license (uso libre de imagenes, incluido comercial; prohibida reventa del archivo LoRA) |
| Formato de pesos | safetensors (`regina_altamira_z_v1.safetensors`) |

## Arquitectura y entrenamiento

La LoRA se entrena sobre Z-Image Base (Tongyi-MAI/Z-Image), un modelo de difusion de generacion de imagenes. Al ser un adaptador de bajo rango, no modifica la arquitectura del modelo base; inyecta matrices de bajo rango en las capas del modelo para especializarlo en un concepto concreto: el rostro y la apariencia del personaje Regina Altamira. El archivo pesa aproximadamente 0.2 GB, coherente con una LoRA de difusion de tamano habitual.

Segun la model card, el personaje es completamente sintetico y disenado desde cero, sin usar imagenes de ninguna persona real. El entrenamiento se realizo conjuntamente con otros cuatro personajes para garantizar que los rostros permanezcan distintos cuando se usan en una misma historia. No se especifican el numero de imagenes de entrenamiento, el numero de pasos ni la composicion del dataset. El prompt de activacion (trigger word) es `Regina Altamira` y debe encabezar siempre el prompt.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje femenino maduro (58 anos) con identidad consistente entre generaciones.
- Control de escena, vestuario e iluminacion mediante prompt de texto (retratos, planos medios, cuerpo completo).
- Expresividad facial: la model card incluye ejemplos de expresion calmada, confrontacion airada y gala elegante.
- Integracion en un conjunto de cinco personajes para narrativa visual coherente.
- Uso safe-for-work declarado por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es exclusivamente text-to-image.

## Casos de uso

- Creacion de personajes para narrativa visual seriada: usar la trigger word junto a descripciones de escena para mantener el mismo rostro a lo largo de multiples ilustraciones de una historia, gracias a la consistencia del personaje entrenado.
- Ilustracion de roles maduros en ficcion: el personaje cubre roles de madre, jefa o villana, categorias poco representadas en modelos genericos; util para guiones y storyboards.
- Prototipado de casting visual: generar variaciones de vestuario e iluminacion para decidir la apariencia de un personaje antes de produccion.
- Contenido editorial y marketing: imagenes de una ejecutiva o matriarca elegante para campanas que requieran representacion de mujeres mayores de 50 anos.
- Elenco coherente en proyectos de equipo: combinada con las otras cuatro LoRA del conjunto, permite construir escenas con varios personajes de la misma familia narrativa sin que los rostros se confundan.
- Generacion de material para novelas visuales o juegos narrativos: retratos de personaje con expresiones y planos variados a partir de un unico adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial ni comparativas numericas).

## Requisitos de hardware

- El adaptador pesa 0.2 GB; el requisito real de VRAM lo determina el modelo base Z-Image, no la LoRA. No se dispone de cifras oficiales de VRAM para Z-Image en la informacion proporcionada.
- Ajustes recomendados por el autor: 28 pasos, CFG 4, sampler res_multistep / simple, shift 3, resolucion 1024x1024, fuerza de LoRA 0.8-1.0.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; no disponible.
- Opciones de despliegue: el autor indica uso con Z-Image Base; no se detallan runners concretos (ComfyUI, Diffusers, etc.) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regina Altamira (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible (0.2 GB) | no aplica | bravikron-free-lora-license | Hugging Face, Civitai |
| Elena Cruz (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |
| Diego Reyes (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |
| Julian Altamira (Z-Image LoRA) | LoRA de personaje sobre Z-Image | no disponible | no aplica | bravikron-free-lora-license | Hugging Face |

Las alternativas mas cercanas son las otras LoRA del mismo conjunto de personajes, entrenadas por el mismo autor sobre el mismo modelo base. No se dispone de datos de rendimiento comparativo entre ellas ni frente a LoRA de personaje de otros autores.

## Limitaciones y advertencias

- Modelo de nicho: solo genera un personaje concreto; no es un modelo generalista ni un modelo de lenguaje.
- Riesgo de deriva de identidad fuera de los ajustes recomendados: fuerza de LoRA fuera del rango 0.8-1.0 o prompts sin la trigger word pueden degradar la consistencia del rostro.
- Sesgos: el personaje esta disenado con atributos fisicos y de edad concretos; el modelo base puede arrastrar sesgos propios de su dataset de entrenamiento.
- Alucinacion visual: como todo modelo de difusion, puede generar manos deformadas, texto ilegible o artefactos; el autor recomienda un prompt negativo especifico para mitigarlo.
- Restricciones de licencia: se permite uso comercial de las imagenes, pero se prohibe revender el archivo LoRA y presentar el personaje como propio o como persona real. Aplica tambien la licencia del modelo base Z-Image (Apache 2.0).
- Uso declarado exclusivamente safe-for-work.
- Sin descargas ni likes en el momento de la consulta (0 y 0), lo que implica ausencia de validacion comunitaria.
- Idiomas soportados no documentados; los ejemplos estan en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/bravikron/regina-altamira-zimage-lora
- Civitai: https://civitai.com/models/3080993/regina-altamira-or-red-orchid-cast-or-z-image
- Modelos gratuitos del autor: https://bravikron.com/models.html
- Entrenamiento de LoRA personalizado: https://bravikron.com/labs.html
- Personaje del conjunto Elena Cruz: https://huggingface.co/bravikron/elena-cruz-zimage-lora
- Personaje del conjunto Diego Reyes: https://huggingface.co/bravikron/diego-reyes-zimage-lora
- Personaje del conjunto Julian Altamira: https://huggingface.co/bravikron/julian-altamira-zimage-lora
- Personaje del conjunto Sebastian Altamira: https://huggingface.co/bravikron/sebastian-altamira-zimage-lora
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
