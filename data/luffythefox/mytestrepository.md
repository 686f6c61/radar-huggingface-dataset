# LuffyTheFox/MyTestRepository

## Resumen

Qwen4-35B-A3B-Genesis-BF16-GGUF es una reconstruccion del modelo base unsloth/Qwen4-35B-A3B-GGUF publicada por el usuario LuffyTheFox. No se trata de un modelo entrenado desde cero, sino de una intervencion numerica sobre los pesos originales aplicada mediante un algoritmo propio denominado Genesis, que el autor describe como una tecnica de reconstruccion de bloques de tensores en formato GGUF y safetensors basada en estadistica matematica. Segun la model card, el objetivo es corregir saturacion de pesos, desajustes de escala, deriva de medias y bloques cero no dispersos, preservando el conocimiento aprendido dentro de un presupuesto estricto del 1 por ciento de la norma de Frobenius.

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen-texto a texto, etiquetas de vision y un pipeline image-text-to-text. El repositorio declara 56.376.690.560 parametros totales en safetensors y un tamano de 118,4 GB, lo que es coherente con un modelo MoE de gran tamano con pesos en BF16. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y multilingue.

La relevancia de esta publicacion es doble: por un lado, ofrece una variante del Qwen4-35B-A3B con un supuesto ajuste de estabilidad de inferencia; por otro, el metodo Genesis no cuenta con validacion independiente en la informacion disponible, por lo que debe evaluarse con cautela. El autor recomienda una cuantizacion NVFP4 externa y proporciona ajustes especificos para GPU de consumo como la RTX 3060 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hereda de Qwen4-35B-A3B; se observan tensores ssm_conv1d y hc_attn_up en el registro de reparacion) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre A3B sugiere aproximadamente 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales), F32 (algunos tensores), GGUF; se recomienda una cuantizacion NVFP4 externa |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen4-35B-A3B-GGUF, un modelo Qwen4 de mezcla de expertos con capacidades multimodales. La model card menciona tensores propios de atencion (hc_attn_up), de feed-forward (hc_ffn_up) y convoluciones de estado (ssm_conv1d), lo que sugiere una arquitectura hibrida que combina atencion con componentes de espacio de estados, aunque no se detalla la composicion exacta de capas ni el numero de expertos. No se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion declarada es el algoritmo Genesis: una intervencion sobre los bytes de los pesos que aplica multiplicadores de escala (alfa) y desplazamientos aditivos (delta) a tensores concretos, con el objetivo de reducir la saturacion sigmoidea y la deriva de la funcion de distribucion acumulada (medida con la distancia de Wasserstein de orden 1) respecto a sus pares. El autor afirma que las operaciones matriciales se estabilizan en una base tensorial normalizada de Sylvester-Walsh-Hadamard y que el conocimiento se preserva dentro de un 1 por ciento de la norma de Frobenius. No se aportan resultados de validacion independientes ni comparaciones controladas frente al modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantillas de system prompt y uso en roleplay segun la model card.
- Razonamiento con modo de pensamiento controlable mediante reasoning_effort (xhigh, high, low, off) y preserve_thinking; el modo por defecto es high.
- Procesamiento multimodal de imagen-texto a texto (pipeline image-text-to-text, etiqueta vision).
- Capacidades multilingues en ingles, chino y otros idiomas.
- Soporte de parametros de muestreo diferenciados para modo pensamiento y modo no pensamiento.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se confirma en la informacion disponible soporte explicito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Asistente conversacional multi-turno: el modelo puede mantener dialogos con contexto largo y aplicar instrucciones de system prompt de forma mas fiable segun el autor, lo que encaja en aplicaciones de atencion al cliente o asistentes personales.
- Roleplay y generacion creativa: la model card indica que las instrucciones naturales en lenguaje humano funcionan bien para roleplay, con plantillas de system prompt especificas para este uso.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede emplearse para extraer informacion de capturas, formularios o graficos combinando vision y generacion de texto.
- Razonamiento controlado por coste: el parametro reasoning_effort permite ajustar la profundidad de razonamiento, de modo que tareas simples usan el modo low u off y tareas complejas el modo xhigh, optimizando latencia y consumo.
- Despliegue en estaciones de trabajo con GPU de consumo: con los ajustes recomendados (offload de expertos MoE a CPU, cache de expertos de 4096, semilla 42) puede ejecutarse en una RTX 3060 de 12 GB, lo que facilita prototipado local.
- Evaluacion de tecnicas de reparacion de pesos: investigadores interesados en metodos de intervencion numerica sobre modelos pueden usar este repositorio como caso de estudio comparativo frente al modelo base.
- Generacion multilingue en ingles y chino: util para aplicaciones de traduccion o atencion bilingue, aunque sin garantias documentadas de calidad fuera de esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio completo ocupa 118,4 GB, por lo que la inferencia en BF16 requiere un entorno multi-GPU o offload a CPU.
- El autor documenta ajustes para una RTX 3060 de 12 GB: forzar el maximo de capas MoE en CPU, maximo offload a GPU, semilla 42 y cache de expertos MoE de 4096.
- GPU recomendadas: no se especifican modelos de datacenter; para cuantizaciones reducidas se sugiere una NVFP4 publicada por un tercero.
- Cabe en GPU de consumo solo con cuantizacion agresiva y offload de expertos a CPU.
- Opciones de despliegue: formato GGUF compatible con llama.cpp y derivados; la libreria declarada es hermes; no se confirma soporte de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis (este) | 56,4B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (base) | no disponible en la informacion | no disponible | Si | Apache 2.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B-Genesis-Hadamard-NVFP4 (cuantizacion de terceros) | no disponible | no disponible | Si | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo Genesis no cuenta con validacion independiente ni resultados de benchmarks publicados en la informacion disponible; las afirmaciones de mejora de estabilidad y de seguimiento de instrucciones provienen unicamente del autor.
- La intervencion sobre pesos puede alterar comportamiento no documentado; no hay garantia de que el conocimiento se preserve exactamente dentro del 1 por ciento declarado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin evaluacion especifica publicada para esta variante.
- Idiomas documentados limitados a ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- No se confirma soporte de tool calling, function calling ni flujos de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repositorio tiene un unico autor y un numero bajo de likes (11), lo que reduce la trazabilidad y el soporte comunitario.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones de terceros deben verificarse por separado.
- El autor no planea publicar cuantizaciones adicionales, por lo que la disponibilidad de formatos ligeros depende de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/MyTestRepository
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizacion NVFP4 recomendada: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
