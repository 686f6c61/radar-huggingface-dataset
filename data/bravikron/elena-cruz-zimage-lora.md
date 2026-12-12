# bravikron/elena-cruz-zimage-lora

## Resumen

Elena Cruz es un LoRA de generación de imágenes de texto a imagen que define un personaje fotorrealista original, una mujer latina de 25 años, sobre el modelo base Z-Image de Tongyi-MAI. Lo desarrolla Bravikron Labs y se distribuye gratuitamente en Hugging Face. El adaptador no es un modelo autónomo: requiere cargar el modelo base Z-Image y aplicarle el LoRA con la palabra de activación "Elena Cruz" al inicio del prompt.

El objetivo es la consistencia de personaje en ilustración y fotografía sintética: permite generar el mismo rostro en distintas escenas, expresiones e iluminaciones, algo relevante para narrativa visual, cómics, storyboards o campañas con personajes recurrentes. Forma parte de un conjunto de cinco personajes (Diego Reyes, Julian Altamira, Regina Altamira, Sebastian Altamira y la propia Elena Cruz) entrenados de forma conjunta para que los rostros se mantengan distinguibles al usarlos en una misma historia.

El repositorio pesa 0,2 GB y contiene un único archivo de pesos en formato safetensors. La licencia es propia del autor ("bravikron-free-lora-license"), que permite uso comercial de las imágenes generadas pero prohíbe revender el archivo del LoRA o presentar el personaje como propio o como persona real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Z-Image Base |
| Parametros totales | no disponible (adaptador LoRA; no se indica rango ni numero de parametros) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen; no se especifica resolucion de entrenamiento mas alla de 1024x1024 recomendada) |
| Tipos de cuantizacion | no disponible (pesos safetensors del LoRA; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos; no se declaran idiomas) |
| Licencia | bravikron-free-lora-license (uso libre, incluido comercial de las imagenes; prohibida la reventa del LoRA) |
| Formato de pesos | safetensors (archivo `elena_cruz_z_v1.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se entrena sobre Z-Image Base de Tongyi-MAI, un modelo de difusion de texto a imagen. El adaptador modifica las capas del modelo base mediante matrices de bajo rango para aprender la identidad del personaje sin reentrenar el modelo completo. La model card no detalla el rango del LoRA, el numero de pasos de entrenamiento, el dataset ni la composicion de las imagenes de referencia.

El personaje es completamente sintetico: según el autor, el rostro se diseñó desde cero y no se usó ninguna persona real. El LoRA se entrenó junto con otros cuatro personajes como un conjunto coherente, con el objetivo de mantener rostros diferenciados en una misma narración. No se documentan técnicas de RLHF, DPO ni decodificacion especulativa, ya que no aplican a este tipo de adaptador.

## Capacidades

- Generacion de retratos fotorrealistas de un personaje femenino consistente con la palabra de activación "Elena Cruz".
- Control de expresiones emocionales: retratos calmados, llanto con lagrimas transparentes, confrontacion airada, escenas nocturnas.
- Control de escena e iluminacion mediante prompt: luz natural de ventana, luz dramatica lateral, neon urbano nocturno, interiores de lujo.
- Control de vestuario (camiseta blanca, blusa negra, chaqueta de cuero) y de encuadre (primer plano, plano medio).
- Integracion en un conjunto de cinco personajes para narrativa visual multi-personaje.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagen, no un modelo de lenguaje.
- No se declaran capacidades multilingues; los prompts de ejemplo estan en ingles.

## Casos de uso

- Narrativa visual seriada: generar el mismo personaje en multiples escenas de una historia (comic, novela ilustrada, storyboard) manteniendo la identidad facial gracias a la palabra de activación y a la fuerza de LoRA recomendada de 0,8 a 1,0.
- Storyboards y previsualizacion audiovisual: producir planos de personaje con expresiones y encuadres controlados (primer plano, plano medio) para presentar una secuencia antes de rodar.
- Contenido editorial y campañas: crear imagenes de personaje coherentes para portadas, articulos o piezas de marketing, con uso comercial permitido por la licencia.
- Ilustracion de personajes para juegos o ficcion interactiva: generar retratos y poses del personaje con iluminacion y vestuario variables dentro de un mismo universo.
- Prototipado de identidad visual: explorar rapidamente variaciones de un personaje sintetico antes de fijar un diseño definitivo.
- Escenas emocionales y dramaticas: el LoRA esta pensado para primeros planos emocionales, romance y confrontacion, con indicaciones especificas como escribir "clear transparent tears" para evitar lagrimas rojizas.
- Combinacion multi-personaje: usar los cinco LoRA del conjunto Bravikron en una misma historia para mantener rostros distintos entre protagonistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base Z-Image y de su cuantizacion. El LoRA en si ocupa 0,2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de los requisitos del modelo base Z-Image.
- Opciones de despliegue: no se detallan en la model card; el adaptador se carga sobre Z-Image Base en un pipeline de texto a imagen compatible con safetensors y LoRA.
- Latencia y throughput: no disponibles.
- Ajustes recomendados de inferencia: 28 pasos, CFG 4, sampler res_multistep / simple, shift 3, resolucion 1024x1024, fuerza de LoRA 0,8-1,0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elena Cruz (este LoRA) | LoRA de personaje sobre Z-Image Base | no disponible | no aplica | bravikron-free-lora-license (uso comercial de imagenes) | Hugging Face y Civitai |
| Diego Reyes, Julian Altamira, Regina Altamira, Sebastian Altamira | LoRA de personaje del mismo conjunto, sobre Z-Image Base | no disponible | no aplica | misma licencia Bravikron | Hugging Face |
| Z-Image Base (Tongyi-MAI) | Modelo base de difusion texto a imagen | no disponible | no aplica | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros adaptadores de personaje comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin el modelo base Z-Image no funciona.
- La licencia del modelo base (Apache 2.0) tambien se aplica ademas de la licencia propia del LoRA.
- Prohibido revender el archivo del LoRA y presentar el personaje como propio o como persona real.
- Riesgo de artefactos en manos y rostro: la lista de prompts negativos recomendada incluye "deformed hands", "plastic skin" y "airbrushed".
- Las lagrimas pueden salir rojizas si no se especifica "clear transparent tears".
- El personaje es sintetico y de uso apto para todo publico (safe-for-work); no se declaran capacidades para otro tipo de contenido.
- No se documentan sesgos, idiomas soportados ni limites de contexto; al ser un LoRA de imagen, estos conceptos no aplican igual que en modelos de lenguaje.
- Sin descargas ni likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bravikron/elena-cruz-zimage-lora
- Pagina de Civitai: https://civitai.com/models/3075084/elena-cruz-or-red-orchid-cast-or-z-image
- Modelos gratuitos de Bravikron: https://bravikron.com/models.html
- Entrenamiento de LoRA personalizado: https://bravikron.com/labs.html
- Personaje Diego Reyes: https://huggingface.co/bravikron/diego-reyes-zimage-lora
- Personaje Julian Altamira: https://huggingface.co/bravikron/julian-altamira-zimage-lora
- Personaje Regina Altamira: https://huggingface.co/bravikron/regina-altamira-zimage-lora
- Personaje Sebastian Altamira: https://huggingface.co/bravikron/sebastian-altamira-zimage-lora
- Modelo base Z-Image: https://huggingface.co/Tongyi-MAI/Z-Image
