# dduyueyang/Krea-2-Sakiko-Togawa-v2-LoRA

## Resumen

Krea-2-Sakiko-Togawa-v2-LoRA es un adaptador LoRA de personaje para el modelo de generacion de imagenes Krea 2 Raw, desarrollado por el usuario dduyueyang. Reproduce el personaje Sakiko Togawa (丰川祥子) de la franquicia BanG Dream!, concretamente de su formacion Ave Mujica. No se trata de un modelo fundacional, sino de un ajuste fino ligero que modifica el comportamiento del modelo base para especializarlo en un unico personaje de anime.

El adaptador se entrena sobre `krea/Krea-2-Raw` en precision bf16 con rango 32 y alpha 16, empleando la herramienta ai-toolkit. El conjunto de entrenamiento es reducido: 55 imagenes con leyendas (captions) desacopladas del atuendo, lo que permite al usuario especificar la vestimenta en el prompt sin que el LoRA imponga una indumentaria concreta.

Es relevante para quienes generan contenido de fan art o ilustracion de personajes de anime con la familia Krea 2, ya que ofrece un control fiable sobre la identidad del personaje con un peso de LoRA moderado (0,8-1,0) y es compatible con fine-tunes de anime del modelo base. El repositorio ocupa 0,5 GB y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 Raw |
| Parametros totales | no disponible (adaptador LoRA; rango 32, alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base se usa en bf16) |
| Idiomas soportados | no disponible (prompts en lenguaje natural; la model card esta en ingles) |
| Licencia | Krea 2 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador sigue la tecnica LoRA (Low-Rank Adaptation) aplicada sobre Krea 2 Raw, un modelo de difusion texto-a-imagen. Se entrena con rango 32 y alpha 16, lo que define la dimension del subespacio de actualizacion de pesos. El entrenamiento se realizo con ai-toolkit y el modelo base en bf16.

El dataset consta de 55 imagenes con leyendas desacopladas del atuendo (outfit-decoupled captions), una decision de diseno que separa la identidad del personaje de su vestimenta para permitir al usuario cambiar la ropa mediante el prompt. El autor publica dos checkpoints: el paso 1600 (recomendado) y el paso 2400 (alternativo). No se documentan el numero total de pasos, la tasa de aprendizaje ni otros hiperparametros del entrenamiento.

## Capacidades

- Generacion de imagenes del personaje Sakiko Togawa mediante la frase de activacion `Sakiko Togawa from BanG Dream`.
- Control de atuendo independiente de la identidad del personaje gracias a las leyendas desacopladas.
- Compatibilidad con el modelo base Krea 2 Raw y con fine-tunes de anime del mismo (probado con `krea2_anime_uwu_v2`).
- Ajuste de intensidad del efecto mediante el peso del LoRA (rango recomendado 0,8-1,0).
- Coexistencia con LoRAs de estilo, siempre que se mantengan en un peso igual o inferior a 0,15.
- Generacion texto-a-imagen de un unico personaje; no cubre otros personajes ni tareas de vision, texto o codigo.

## Casos de uso

- Ilustracion de fan art: generar imagenes de Sakiko Togawa en distintos escenarios especificando el entorno y el atuendo en el prompt, sin que el LoRA imponga una vestimenta fija.
- Series de personaje coherentes: producir un conjunto de imagenes del mismo personaje con variaciones de ropa y pose manteniendo la identidad visual estable entre generaciones.
- Integracion en flujos ComfyUI: el adaptador esta etiquetado para ComfyUI y puede cargarse como nodo LoRA dentro de un pipeline de generacion con Krea 2.
- Combinacion con estilos artisticos: aplicar LoRAs de estilo (peso <= 0,15) sobre el personaje para obtener variantes pictoricas o de render sin perder el parecido.
- Prototipado de contenido para comunidades de anime: crear material promocional o ilustraciones para foros y proyectos de fans de BanG Dream! Ave Mujica.
- Pruebas de personalizacion de modelos: servir como ejemplo de referencia para quien entrene sus propios LoRA de personaje con ai-toolkit sobre Krea 2 Raw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base Krea 2 Raw, no del adaptador (0,5 GB en disco).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; condicionada por los requisitos del modelo base.
- Opciones de despliegue: ComfyUI (etiquetado explicitamente por el autor); otros entornos de difusion no documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Sakiko-Togawa-v2-LoRA | LoRA de personaje sobre Krea 2 Raw | no disponible (r32/a16) | no aplica | Krea 2 Community License | Hugging Face |
| Krea-2-Character-LoRAs (coleccion del mismo autor) | Coleccion de LoRA de personajes | no disponible | no aplica | Krea 2 Community License | Hugging Face |
| Otros LoRA de personaje para Krea 2 | no disponible | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento ni de comparativas cuantitativas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido (55 imagenes), lo que puede limitar la variedad de poses y expresiones y favorecer el sobreajuste.
- Riesgo de que el personaje se degrade o pierda parecido si se combina con LoRAs de estilo de peso superior a 0,15.
- Recomendacion de omitir descripciones de color de pelo y ojos en el prompt para evitar conflictos con el LoRA.
- El modelo base puede introducir sesgos propios no documentados en esta ficha.
- Riesgo de alucinacion visual: el modelo puede generar detalles anatomicos o de vestuario incorrectos, habitual en modelos de difusion.
- Uso comercial restringido por la Krea 2 Community License Agreement; es necesario revisar los terminos en https://krea.ai/krea-2-licensing antes de cualquier explotacion comercial.
- Proyecto independiente de la comunidad, no afiliado ni respaldado por Krea.
- Sin descargas ni valoraciones registradas, por lo que no hay evidencia de validacion por parte de terceros.
- Idiomas soportados no documentados; la model card solo esta en ingles.

## Enlaces

- Hugging Face: https://huggingface.co/dduyueyang/Krea-2-Sakiko-Togawa-v2-LoRA
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Coleccion completa de LoRA de personajes: https://huggingface.co/dduyueyang/Krea-2-Character-LoRAs
- Licencia Krea 2: https://krea.ai/krea-2-licensing
