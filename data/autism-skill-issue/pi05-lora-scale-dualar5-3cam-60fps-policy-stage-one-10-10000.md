# Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-10000

## Resumen

Checkpoint de entrenamiento de OpenPI (paso 10000) publicado por el usuario Autism-Skill-Issue bajo el identificador `pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-10000`. Se trata de una política robótica basada en pi0.5, el modelo de visión-lenguaje-acción de Physical Intelligence, ajustada mediante LoRA sobre un conjunto de datos de tres cámaras a 60 fps (según se deduce del nombre del repositorio). El problema que resuelve es la generación de acciones motoras a partir de observaciones visuales y de instrucciones en lenguaje natural, el núcleo de las políticas de manipulación robótica de propósito general.

El repositorio contiene únicamente los pesos (`params/`) y las estadísticas de normalización (`assets/`), con un tamaño total de 6,3 GB. No incluye model card descriptiva más allá de las instrucciones de descarga y servicio, ni datos sobre licencia, idiomas o benchmarks. Es relevante porque muestra el patrón de publicación de checkpoints de ajuste fino con LoRA sobre pi0.5 dentro del ecosistema openpi, lo que permite reproducir la inferencia si se dispone de la configuración de entrenamiento correspondiente en un checkout local de openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica visión-lenguaje-acción (VLA) basada en pi0.5; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Directorio `params/` en formato openpi (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia pi0.5 de Physical Intelligence, una arquitectura de visión-lenguaje-acción diseñada para convertir observaciones multimodales (imágenes de cámaras e instrucciones textuales) en secuencias de acciones para robots. El nombre del checkpoint indica un ajuste fino con LoRA (`lora`), sobre tres cámaras (`3cam`) a 60 fps (`60fps`), dentro de una política denominada `scale-dualar5` y en una primera etapa (`stage-one`). El checkpoint corresponde al paso de entrenamiento 10000.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas de esta variante. Tampoco se indica el rango de LoRA ni qué módulos se adaptaron. La configuración de entrenamiento necesaria para servir el checkpoint (`pi05-lora-scale-dualar5-3cam-60fps-policy`) no está incluida en el repositorio y debe existir en un checkout local de openpi.

## Capacidades

- Generación de acciones robóticas a partir de observaciones de tres cámaras y entradas de lenguaje natural.
- Control de políticas de manipulación en tiempo real, con datos capturados a 60 fps.
- Ajuste fino eficiente mediante LoRA sobre el modelo base pi0.5.
- Inferencia mediante el script `scripts/serve_policy.py` del ecosistema openpi.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo.

## Casos de uso

- Manipulación robótica con múltiples cámaras: el checkpoint está entrenado con tres flujos de cámara a 60 fps, por lo que es adecuado para tareas que requieren estimación de pose y seguimiento de objetos desde varios puntos de vista.
- Investigación en ajuste fino con LoRA: sirve como referencia reproducible para comparar el efecto del ajuste LoRA sobre pi0.5 en tareas concretas.
- Evaluación de políticas en simulación o laboratorio: puede cargarse con `serve_policy.py` para medir el rendimiento en el paso 10000 frente a otros checkpoints de la misma serie.
- Desarrollo de pipelines de robótica en openpi: permite integrar una política entrenada en un flujo de control existente sin reentrenar desde cero.
- Reproducción de experimentos: el nombre del checkpoint y la configuración asociada permiten replicar el entrenamiento si se dispone del dataset original.
- Prototipado de control a 60 fps: la frecuencia de captura sugiere aplicaciones que requieren control de alta frecuencia, como seguimiento visual o manipulación dinámica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 6,3 GB, lo que da una cota inferior del espacio en disco necesario para los pesos.
- VRAM estimada para inferencia: no disponible; depende del tamaño real de pi0.5 y del rango de LoRA, no especificados.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica `scripts/serve_policy.py` del ecosistema openpi y la descarga mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-10000 | no disponible | no disponible | no disponible | no disponible | Hugging Face (openpi) |
| pi0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros checkpoints openpi | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no incluye licencia, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor.
- No se especifican idiomas soportados ni capacidades multilingües.
- No hay información sobre sesgos, alucinación o robustez fuera del dominio de entrenamiento.
- El checkpoint depende de una configuración de entrenamiento (`pi05-lora-scale-dualar5-3cam-60fps-policy`) que no está incluida en el repositorio; sin ella, la inferencia no es reproducible.
- El nombre sugiere un ajuste LoRA sobre pi0.5, pero no se detalla el rango ni los módulos adaptados, lo que limita la interpretación de los resultados.
- No se han publicado benchmarks ni métricas de éxito en tareas, por lo que no hay evidencia cuantitativa de rendimiento.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Autism-Skill-Issue/pi05-lora-scale-dualar5-3cam-60fps-policy-stage-one-10-10000
- Repositorio openpi (referenciado en la model card): no se proporciona URL directa en la información disponible.
