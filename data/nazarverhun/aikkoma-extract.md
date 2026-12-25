# nazarverhun/aikkoma-extract

## Resumen
aikkoma-extract es un adaptador LoRA de generacion de imagenes a partir de texto publicado por el usuario nazarverhun en Hugging Face. Se entrenó como ajuste fino (finetune) sobre el modelo base krea/Krea-2-Raw, un modelo de difusion de la familia Krea-2, y se distribuye en formato diffusers con la libreria diffusers y la etiqueta LoRA.

El repositorio ocupa 25,2 GB, un tamano muy superior al habitual de un LoRA puro, lo que sugiere que incluye pesos completos o componentes adicionales del modelo base, aunque la informacion disponible no detalla que contiene exactamente ese espacio. La model card es practicamente vacia (solo la linea "aikkoma copy"), por lo que no hay documentacion tecnica, datos de entrenamiento ni ejemplos de uso.

Su relevancia es limitada en el estado actual: cuenta con 0 descargas y 0 likes, se publico el 16 de diciembre de 2026 y se actualizo el 25 de diciembre de 2026. Resulta relevante unicamente para quien quiera experimentar con adaptadores derivados de Krea-2-Raw bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (base: krea/Krea-2-Raw) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | diffusers (safetensors presumible, sin confirmar en la informacion) |

## Arquitectura y entrenamiento
La informacion disponible indica que se trata de un LoRA (Low-Rank Adaptation) ajustado sobre krea/Krea-2-Raw, un modelo de difusion para generacion de imagenes. No se especifica la arquitectura interna del modelo base (tipo de UNet o transformer de difusion, dimensiones, numero de pasos de entrenamiento) ni el rango del LoRA.

No hay datos sobre el dataset de entrenamiento, el numero de imagenes o pasos, la resolucion de entrenamiento, la tecnica de ajuste (por ejemplo, DreamBooth o fine-tuning estandar) ni si se aplicaron tecnicas como LoRA de atencion o regularizacion. El tamano del repositorio (25,2 GB) es el unico indicador material, y sugiere que puede incluir pesos del modelo base o checkpoints intermedios, pero no se confirma.

## Capacidades
- Generacion de imagenes a partir de prompts en ingles (pipeline text-to-image).
- Aplicable como adaptador LoRA sobre krea/Krea-2-Raw en flujos de diffusers.
- No se documentan capacidades de edicion, inpainting, control de estructura ni vision.
- No se documenta soporte de tool calling, agentes ni razonamiento multietapa (no aplica a un modelo de difusion).
- No se documentan modos especiales (thinking, audio, video).
- El unico idioma declarado es el ingles.

## Casos de uso
- Experimentacion con adaptadores LoRA: cargar el adaptador sobre Krea-2-Raw en diffusers para evaluar si el ajuste produce un estilo o concepto concreto, dado que la model card no lo describe.
- Pruebas de reproducibilidad de la familia Krea-2: usar el LoRA como referencia para comparar el efecto de un ajuste fino frente al modelo base en el mismo prompt.
- Generacion de imagenes de prototipado rapido en ingles: integrar el pipeline text-to-image en un script de diffusers para crear bocetos visuales con la licencia Apache 2.0.
- Investigacion sobre licencias abiertas en difusion: servir como caso de estudio de un finetune publicado bajo Apache 2.0 derivado de Krea-2-Raw.
- Benchmarking interno de LoRAs: comparar cualitativamente las salidas del adaptador con otros LoRAs de la misma familia en tareas de estilo.
- Despliegue local controlado: al ser un formato diffusers, puede cargarse en entornos con GPU para generar imagenes sin dependencia de APIs externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Dependera del modelo base Krea-2-Raw y de la precision usada; el repositorio de 25,2 GB sugiere requisitos propios de un modelo de difusion de gran tamano.
- GPU recomendadas: no disponible en la informacion.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio hace dudosa su ejecucion en GPU de gama media sin cuantizacion.
- Opciones de despliegue: diffusers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de difusion de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aikkoma-extract | LoRA text-to-image sobre Krea-2-Raw | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| krea/Krea-2-Raw | Modelo base text-to-image | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros LoRAs de la familia Krea-2 | LoRA text-to-image | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias
- La model card es practicamente vacia ("aikkoma copy"): no hay documentacion de entrenamiento, prompts recomendados, pesos de LoRA ni ejemplos, lo que impide validar su comportamiento.
- Repositorio de 25,2 GB para un LoRA: posible inclusion de pesos del modelo base o checkpoints, con implicaciones de almacenamiento y descarga; el contenido exacto no esta documentado.
- Sin descargas ni likes ni evaluaciones de la comunidad: no hay evidencia publica de calidad.
- Idioma declarado solo en ingles: los prompts en castellano no estan soportados oficialmente.
- Riesgo de alucinacion visual y sesgos del modelo base (Krea-2-Raw) no evaluados; no hay informacion sobre sesgos especificos del ajuste.
- Licencia Apache 2.0 declarada, pero el modelo base Krea-2-Raw tiene su propia licencia que no se detalla en la informacion; conviene verificar compatibilidad antes de uso comercial.
- Fecha de creacion muy reciente (16 de diciembre de 2026) y actualizacion el 25 de diciembre de 2026: el repositorio puede ser inestable o experimental.
- No apto para produccion sin evaluacion previa: sin benchmarks ni pruebas de latencia.

## Enlaces
- Hugging Face: https://huggingface.co/nazarverhun/aikkoma-extract
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
