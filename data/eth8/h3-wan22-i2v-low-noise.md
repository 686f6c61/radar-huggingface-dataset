# Eth8/H3-wan22-i2v-low-noise

## Resumen

H3-wan22-i2v-low-noise es un LoRA (adaptador de bajo rango) para el modelo base MiniMaxAI/MiniMax-H3, publicado por el usuario Eth8 bajo licencia Apache 2.0. No es un modelo de lenguaje ni un modelo fundacional: es un ajuste fino ligero que modifica el comportamiento de movimiento y renderizado del modelo base en tareas de generación de vídeo imagen-a-vídeo (i2v), sin alterar el contenido, el prompt ni el estilo de las generaciones. El autor lo describe como un "graft" (injerto) que toma el comportamiento de movimiento de Wan2.2 y lo aplica sobre H3.

El adaptador está pensado para usarse con una fuerza (strength) de entre 0,33 y 0,5, lo que produce mejoras sutiles en la fluidez del movimiento que se acumulan a lo largo de la secuencia. El repositorio ocupa 2,5 GB y se distribuye como archivo único de difusión (diffusion-single-file), con pesos en formato safetensors compatibles con el ecosistema diffusers. Su relevancia es acotada: sirve a quien ya trabaja con MiniMax-H3 y quiere refinar la calidad del movimiento sin reentrenar el modelo completo.

Conviene señalar una inconsistencia en los metadatos: la etiqueta de pipeline es text-to-image y la model card incluye un widget de text-to-image, pero el nombre del modelo, la descripción y el adaptador de referencia (Wan2.2 i2v) apuntan a generación de vídeo imagen-a-vídeo. La información disponible no permite resolver esa discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion MiniMaxAI/MiniMax-H3; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (adaptador LoRA; tamano del repo 2,5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base MiniMax-H3 para modular su comportamiento sin modificar los pesos originales. Según la model card, el adaptador se ha construido para transferir el comportamiento de movimiento de Wan2.2 (referenciado como H3_Wan2.2_i2v_motion_rank512_test1, un LoRA de rango 512 del usuario TenStrip) al modelo H3. El autor indica explícitamente que el ajuste no afecta al contenido, al prompt ni al estilo, solo al movimiento y al renderizado.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos, la composición de los datos ni si se emplearon técnicas de refuerzo o preferencias. Tampoco se detalla la configuración de rango, alpha o capas objetivo del LoRA. El valor recomendado de strength (0,33-0,5) sugiere que el adaptador está calibrado para una influencia moderada sobre el modelo base.

## Capacidades

- Modificación del comportamiento de movimiento en generaciones imagen-a-vídeo sobre MiniMax-H3.
- Mejora sutil de la fluidez del movimiento a lo largo de la secuencia, según el autor.
- No altera contenido, prompt ni estilo de la generación.
- Compatible con el ecosistema diffusers como archivo único de difusión.
- Aplicable con fuerza ajustable (0,33-0,5 recomendada).
- Capacidades de generación de texto, razonamiento, código, tool calling, agentes o multilingüismo: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Refinado de vídeo imagen-a-vídeo: aplicar el LoRA sobre MiniMax-H3 con strength 0,33-0,5 para suavizar el movimiento en secuencias generadas a partir de una imagen inicial, sin reentrenar el modelo base.
- Postproducción de animaciones cortas: usar el adaptador para corregir transiciones bruscas en clips generados, manteniendo intacto el contenido y el estilo originales.
- Iteración de pipelines de vídeo generativo: integrar el LoRA como capa opcional en un flujo diffusers existente para comparar resultados con y sin adaptador.
- Prototipado de motion transfer: emplear el adaptador como referencia para experimentar con la transferencia de comportamiento de movimiento entre modelos (Wan2.2 hacia H3).
- Investigación sobre LoRAs de movimiento: analizar el efecto de un adaptador de bajo rango sobre la dinámica temporal de un modelo de difusión de vídeo.
- Evaluación comparativa de strengths: barrido del parámetro de fuerza para estudiar el compromiso entre naturalidad del movimiento y fidelidad al contenido original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del modelo base MiniMax-H3, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (librería declarada, formato diffusion-single-file); otras opciones no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| H3-wan22-i2v-low-noise (Eth8) | LoRA de movimiento | MiniMaxAI/MiniMax-H3 | Imagen-a-vídeo (según descripción) | Apache 2.0 | Hugging Face, 308 descargas |
| H3_Wan2.2_i2v_motion_rank512_test1 (TenStrip) | LoRA de movimiento, rango 512 | MiniMaxAI/MiniMax-H3 | Imagen-a-vídeo | no disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo base de difusión | — | Generación (pipeline declarado text-to-image) | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estos artefactos.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere el modelo base MiniMaxAI/MiniMax-H3 para funcionar.
- El efecto es deliberadamente sutil; con strength fuera del rango 0,33-0,5 el comportamiento puede degradarse o resultar imperceptible.
- Existe una discrepancia entre los metadatos (pipeline text-to-image) y la descripción (imagen-a-vídeo); conviene verificar el comportamiento real antes de usarlo en producción.
- No hay información sobre sesgos, riesgo de alucinación visual, idiomas ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base puede tener condiciones propias que deben revisarse por separado.
- No se documentan el dataset de entrenamiento ni el proceso de ajuste, lo que limita la reproducibilidad.
- Repositorio con muy poca tracción (1 like, 308 descargas) y sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eth8/H3-wan22-i2v-low-noise
- Archivos del repositorio: https://huggingface.co/Eth8/H3-wan22-i2v-low-noise/tree/main
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA de referencia (TenStrip): https://huggingface.co/TenStrip/Wan2.2_H3_Motion_Lora
- Archivo de referencia: https://huggingface.co/TenStrip/Wan2.2_H3_Motion_Lora/blob/main/H3_Wan2.2_i2v_motion_rank512_test1.safetensors
