# HankNight/MiniMax-H3-experimental

## Resumen

MiniMax-H3-experimental es un repositorio publicado por el usuario HankNight en Hugging Face que recopila una serie de artefactos experimentales (cuantizaciones, VAEs destilados y LoRAs convertidos o extraídos) asociados a los modelos de la familia MiniMax H3. No se trata de un modelo base entrenado desde cero, sino de una colección de ficheros derivados: cuantizaciones w4a8 y w6a8, una VAE light cuantizada en int8-convrot, LoRAs PDMD y DMAD convertidos, una extracción LoRA de un finetune llamado Singularity y un refiner de regeneración 2k.

El repositorio ocupa 115,9 GB y no incluye model card convencional con parámetros, contexto ni licencia; toda la documentación disponible consiste en notas técnicas sobre formatos de cuantización y enlaces a los modelos origen. Su relevancia es puramente práctica para quienes trabajan con pipelines de imagen/vídeo en ComfyUI: documenta requisitos de versión (ComfyUI 0.31.0 y 0.36.0), ganancias de velocidad (hasta ~2x en decodificación VAE con int8-convrot) y avisos explícitos del autor sobre el carácter experimental de varias piezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefactos derivados de la familia MiniMax H3; presumiblemente difusion, sin confirmar en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica segun la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit pesos + int8-convrot activaciones (w4a8); 6-bit pesos + int8-convrot activaciones (w6a8, en desarrollo); int8 (nombrado en ficheros de VAE y extracciones LoRA) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (todos los ficheros nombrados en la model card) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base MiniMax H3 ni de los artefactos del repositorio. Por los nombres de ficheros y las referencias a VAE, refiner y LoRAs de destilacion (PDMD con 2NFE y 4NFE), el repositorio parece albergar componentes de un modelo de generacion de imagenes, pero esto no se confirma de forma explicita en la model card.

El autor documenta detalles operativos de los derivados: w4a8 usa pesos de 4 bits con activaciones int8-convrot; w6a8 es un formato en progreso con pesos de 6 bits y activaciones int8-convrot; la VAE light cuantizada en int8-convrot es aproximadamente 1,3x mas rapida decodificando frente a la VAE original, y con ComfyUI 0.36.0 la decodificacion VAE puede acelerarse hasta ~2x. Respecto a las LoRAs, las PDMD se convirtieron y redujeron de rango desde modelos 2NFE y 4NFE; la LoRA Singularity se extrajo a rango 351 en bf16, y el autor advierte que apenas captura el 40-50 % de un finetune completo. La VAE MT (H3-VAE-MT) se describe como potencialmente de mayor calidad, algo mas borrosa pero mas limpia.

## Capacidades

- Soporte de inferencia cuantizada en ComfyUI: w4a8 y w6a8 con activaciones int8-convrot.
- Aceleracion de decodificacion VAE mediante int8-convrot (hasta ~2x con ComfyUI 0.36.0; ~1,3x con la VAE light cuantizada).
- LoRAs de destilacion PDMD (2NFE y 4NFE) convertidas y con rango reducido.
- LoRA DMAD procedente de ZhengmingYu/DMAD.
- Extraccion LoRA del finetune Singularity ref2va v2 a rango 351 en bf16.
- Refiner de regeneracion 2k (solo la parte refiner, sin LMS ni lightx2v turbo).
- VAE alternativa MT (mayor calidad percibida, algo mas borrosa).
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multilingüismo.

## Casos de uso

- Despliegue de MiniMax H3 en ComfyUI con huella de memoria reducida: usar los ficheros w4a8 permite ejecutar la generacion en GPU consumer donde el modelo en precision completa no cabería, a cambio de la perdida de calidad asociada a 4 bits.
- Aceleracion de pipelines de video/imagen con VAE int8-convrot: sustituir la VAE por la version int8 reduce el tiempo de decodificacion hasta ~2x en ComfyUI 0.36.0, útil en bucle de iteracion creativa.
- Destilacion few-step con LoRAs PDMD: aplicar las LoRAs 2NFE o 4NFE reduce el numero de pasos de muestreo, útil en generacion acelerada con calidad controlada.
- Ajuste de estilo o dirección mediante LoRA Singularity: para quienes quieran aproximar el comportamiento del finetune Singularity sin aplicar el finetune completo, aunque el autor advierte que solo captura el 40-50 % del efecto.
- Refiner de regeneracion 2k: aplicar la parte refiner sobre muestras existentes para recomponer detalles a resolucion 2k sin cargar el pipeline completo con LMS y lightx2v turbo.
- Sustitucion de VAE por MT para escenas que requieran menor ruido perceptivo: util en tareas donde interesa una imagen mas limpia aunque algo mas borrosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados por el autor son tiempos relativos de decodificacion VAE:

| Metrica | Valor reportado |
|---|---|
| Aceleracion VAE int8-convrot | ~2x (requiere ComfyUI 0.36.0) |
| Aceleracion VAE light cuantizada int8-convrot | ~1,3x |
| Cobertura de la extraccion LoRA Singularity | 40-50 % del finetune completo |

## Requisitos de hardware

- Tamano del repositorio: 115,9 GB en total, repartido entre cuantizaciones, LoRAs y VAEs.
- VRAM estimada para inferencia: no disponible. Dependera del fichero elegido; las cuantizaciones w4a8 y w6a8 existen precisamente para reducir memoria frente a precision completa.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion; el proposito de los formatos w4a8/w6a8 sugiere GPU de gama alta consumer o profesional, pero no hay datos.
- Opciones de despliegue: explicitamente ComfyUI 0.31.0 (para w4a8) y ComfyUI 0.36.0 (para maximo beneficio de int8-convrot VAE). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo las aceleraciones relativas de decodificacion VAE mencionadas.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables directamente, ya que el repositorio agrupa piezas derivadas de MiniMax H3 y no declara su modelo base con suficiente detalle.

Como referencia de origen de las LoRAs incluidas, la model card enlaza a:

| Origen | Tipo | Enlace |
|---|---|---|
| MiniMax H3 (base) | Modelo origen | no disponible en la model card |
| pdmd_2NFE_lora | LoRA destilacion | https://huggingface.co/pdmd2026/pdmd_2NFE_lora |
| pdmd_4NFE_lora | LoRA destilacion | https://huggingface.co/pdmd2026/pdmd_4NFE_lora |
| DMAD | LoRA | https://huggingface.co/ZhengmingYu/DMAD |
| Singularity ref2va v2 int8 | Finetune origen | https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity |
| H3-VAE-MT | VAE | https://huggingface.co/lovartai/H3-VAE-MT |
| LynnReal-Onmi-light-vae | VAE light | https://huggingface.co/stdstu123/LynnReal-Onmi-light-vae |

## Limitaciones y advertencias

- El autor describe explicitamente las piezas como experimentales; la LoRA ref (diferencia entre fl2va y ref2va) se define como "completely experimental" y su utilidad practica esta en duda.
- La extraccion LoRA de Singularity a rango 351 solo captura aproximadamente el 40-50 % del efecto del finetune completo.
- w6a8 esta en desarrollo (work in progress) y puede no ser estable.
- Requiere versiones concretas de ComfyUI: 0.31.0 para w4a8 y 0.36.0 para maximizar la aceleracion del VAE int8-convrot; en versiones inferiores el rendimiento puede degradarse.
- La cuantizacion w4a8/w6a8 introduce perdida de calidad frente a precision completa, aunque el autor no cuantifica la caida.
- La VAE MT es descrita como potencialmente de mayor calidad pero mas borrosa, lo que implica un compromiso subjetivo no medido.
- La licencia no esta declarada: no puede asumirse uso comercial sin verificacion previa con el autor y con los autores de los artefactos origen.
- No hay informacion sobre sesgos, idiomas, riesgo de alucinacion ni rendimiento en tareas de texto.
- El refiner de regeneracion 2k no incluye LMS ni lightx2v turbo, lo que exige combinar piezas si se quiere el pipeline completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HankNight/MiniMax-H3-experimental
- Comfy Kitchen PR 191: https://github.com/Comfy-Org/comfy-kitchen/pull/191
- VAE light de LynnReal: https://huggingface.co/stdstu123/LynnReal-Onmi-light-vae
- LoRA PDMD 2NFE: https://huggingface.co/pdmd2026/pdmd_2NFE_lora
- LoRA PDMD 4NFE: https://huggingface.co/pdmd2026/pdmd_4NFE_lora
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- Finetune Singularity (origen de la extraccion LoRA): https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity/blob/main/Minimax-h3_Singularity_ref2va_v2_int8.safetensors
- VAE MT: https://huggingface.co/lovartai/H3-VAE-MT
