# MrBubbaJ/Bubba1.7b

## Resumen

Bubba 1.7B es un repositorio publicado por el usuario MrBubbaJ que contiene, sin modificaciones, los pesos base del modelo LFM3-1.7B de Liquid AI en formato Hugging Face. No se trata de un modelo entrenado por Bubba: la propia model card indica explicitamente que no hay pesos entrenados por el autor y que estos se subiran en una publicacion separada en el futuro. Es, por tanto, un punto de partida reproducible para un proyecto de ajuste posterior, no un asistente listo para usar.

El modelo subyacente, LFM3-1.7B, es un transformer de 1.728.801.536 parametros (aproximadamente 1,73 mil millones) con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Liquid AI lo entreno con 22 billones de tokens en preentrenamiento (15T de web y datos sinteticos, 3T de codigo, matematicas y ciencia, y 3T de mid-training sobre datos agenticos), seguidos de extensiones de contexto de 500B tokens a 128K y 50B tokens a 256K, mas 1,75 billones de tokens de supervised fine-tuning y etapas de reinforcement learning.

La relevancia de esta ficha es doble: por un lado documenta el estado real del repositorio (pesos base sin entrenar), y por otro recoge las capacidades y limitaciones del modelo LFM3-1.7B que hereda, con una licencia restrictiva (LFM Open License v1.0) que no es de codigo abierto y que impone un limite de facturacion anual de 10 millones de dolares estadounidenses para uso gratuito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, codigo propio `modeling_lfm3.py`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | Pesos publicados en bfloat16; la model card sugiere float32 para CPU y "un dtype mas pequeno" para GPU, pero no se listan cuantizaciones oficiales (GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, hi |
| Licencia | LFM Open License v1.0 (no open source; limite de 10 M USD de facturacion anual) |
| Formato de pesos | safetensors (bfloat16) + codigo Python propio (`modeling_lfm3.py`, `configuration_lfm3.py`, `lfm3_conv.py`) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un transformer de la familia LFM3 de Liquid AI, con codigo de modelado propio que el `config.json` referencia y que obliga a usar `trust_remote_code=True`. No se detalla en la informacion proporcionada si incorpora atencion lineal, capas convolucionales hibridas u otras innovaciones; el unico indicio es la presencia del fichero `lfm3_conv.py` en el repositorio, que sugiere componentes convolucionales, pero no se confirma su funcion. El contexto de 262.144 tokens se alcanzo mediante dos extensiones sucesivas: una de 500B tokens hasta 128K y otra de 50B tokens hasta 256K.

El entrenamiento documentado por Liquid AI comprende 22 billones de tokens de preentrenamiento (15T de web y sintetico, 3T de codigo, matematicas y ciencia, 3T de mid-training agentico), seguido de 1,75 billones de tokens de supervised fine-tuning y etapas de reinforcement learning. El repositorio de Bubba no anade entrenamiento propio: los pesos son exactamente los descargados de LiquidAI/LFM3-1.7B y no se ha modificado ningun fichero. El autor anuncia que su propio entrenamiento, sistema de memoria y herramientas locales se publicaran por separado.

## Capacidades

- Generacion de texto autoregresiva en modo base: el modelo continua texto, no sigue instrucciones de forma fiable al no haber sido ajustado por Bubba.
- Razonamiento, codigo y matematicas: heredados del preentrenamiento de LFM3-1.7B (3T tokens de codigo, matematicas y ciencia), aunque sin garantia de rendimiento al no haber benchmarks publicados en esta ficha.
- Soporte multilingue en once idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol e hindi.
- Contexto largo: ventana de 262.144 tokens compartida entre prompt y respuesta, adecuada para documentos extensos y conversaciones multi-turno largas.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite formatear conversaciones aunque el modelo base no este optimizado para seguirlas.
- Sin vision: la model card indica explicitamente "No vision. Text only."
- Sin confirmacion de tool calling ni function calling nativo en la informacion proporcionada.
- Sin modo thinking ni etiquetas think documentadas en la informacion proporcionada.

## Casos de uso

- Punto de partida para fine-tuning: el repositorio sirve como base reproducible para un ajuste supervisado posterior del proyecto Bubba; se descarga, se entrena con el dataset propio y se publica como un modelo separado, tal como anuncia el autor.
- Investigacion sobre contexto largo: con 262.144 tokens de ventana, es util para experimentos de sumarizacion de documentos extensos, recuperacion aumentada o analisis de repositorios de codigo completos, aunque el modo base requiere prompts de continuacion bien disenados.
- Evaluacion comparativa de bases: permite medir el rendimiento del LFM3-1.7B sin ajuste en tareas de continuacion de texto y compararlo con otras bases de tamano similar antes de invertir en entrenamiento.
- Generacion de codigo experimental: los 3T tokens de codigo del preentrenamiento lo hacen adecuado para prototipos de autocompletado o continuacion de fragmentos, siempre con validacion humana y sin expectativas de instruction following.
- Procesamiento multilingue de borradores: al cubrir once idiomas, puede emplearse para generar borradores o continuaciones en arabe, hindi, japones o coreano en flujos internos donde no se exija precision de asistente.
- Reproduccion de pipelines locales: la model card documenta la ejecucion desde una carpeta local sin conexion al Hub, util para entornos aislados o con requisitos de privacidad donde los datos no pueden salir de la infraestructura.
- Base para sistemas de memoria y herramientas: el autor planea anadir un sistema de memoria y herramientas locales sobre este modelo; el repositorio actual permite validar la infraestructura de inferencia antes de que existan los pesos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se realiza ninguna afirmacion de rendimiento ni de benchmark sobre este repositorio.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 3,5 GB solo para los pesos, mas overhead de activaciones y cache KV; con contexto largo la cache KV crece de forma significativa y puede superar con creces el tamano de los pesos.
- VRAM estimada en float32: alrededor de 7 GB para los pesos, segun la recomendacion de la model card para ejecucion en CPU.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para contexto corto en bfloat16; para aprovechar los 262.144 tokens de contexto se necesita una GPU de centro de datos (A100 40/80 GB, H100) o varias GPU con `device_map="auto"`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 para contexto moderado; el contexto maximo requiere mas memoria de la disponible en consumer.
- Opciones de despliegue: `transformers` 5.12.1 o superior con `trust_remote_code=True`, `torch` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles; la model card solo advierte de que la ejecucion en CPU es lenta y recomienda `max_new_tokens=16384` como valor por defecto razonable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Bubba 1.7B (este repo) | 1,73 B | 262.144 | LFM Open License v1.0 (limite 10 M USD) | Pesos base sin entrenar por Bubba; texto solo |
| LiquidAI/LFM3-1.7B | 1,73 B | 262.144 | LFM Open License v1.0 | Modelo original de Liquid AI; misma base sin modificaciones |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada para establecer una comparativa con modelos de otros fabricantes |

La unica comparacion solida es con el modelo original de Liquid AI, del que este repositorio es una copia sin cambios. Cualquier comparacion con modelos de otros fabricantes requeriria datos de benchmarks que no se han proporcionado.

## Limitaciones y advertencias

- No es un asistente entrenado: la model card afirma que el modelo continua texto y no esta ajustado para seguir instrucciones con fiabilidad.
- Sin benchmarks: no existe ninguna afirmacion de rendimiento verificable en el repositorio.
- Solo texto: no hay soporte de vision ni de audio.
- Licencia restrictiva: la LFM Open License v1.0 no es de codigo abierto; el uso es gratuito solo si la facturacion anual de la empresa es de 10 millones de USD o menos, y por encima se requiere una licencia separada de Liquid AI, Inc.
- Riesgo de alucinacion: inherente a un modelo base de 1,7B sin ajuste; las continuaciones pueden ser plausibles pero incorrectas.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del corpus de preentrenamiento de Liquid AI.
- Contexto efectivo: aunque la ventana es de 262.144 tokens, la calidad de recuperacion en contextos muy largos no esta verificada en este repositorio.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y `transformers` 5.12.1 o superior; la model card pide no editar el codigo de modelado de Liquid AI.
- Idiomas: once idiomas declarados, pero sin evaluacion publicada de calidad por idioma; el espanol esta incluido pero sin garantias especificas.
- Produccion: no recomendado como asistente en produccion en su estado actual; solo como base para entrenamiento o investigacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MrBubbaJ/Bubba1.7b
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Documento de aviso del repositorio: NOTICE.md (en el propio repositorio)
- Declaracion de derivado: DERIVATIVE_STATEMENT.md (en el propio repositorio)
