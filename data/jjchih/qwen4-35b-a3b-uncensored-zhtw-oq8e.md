# JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ8e

## Resumen

Qwen4-35B-A3B-Uncensored-zhTW-oQ8e es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba Qwen. El autor de esta ficha, JJchih, aplica el cuantizador oMLX 0.8.5 con la variante oQ8e (enhanced, nivel 8) y anade una configuracion de plantilla de chat orientada a generar respuestas en chino tradicional de Taiwan, incluso ante entradas en chino simplificado.

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 56.823.261.843 parametros totales segun los pesos safetensors del repositorio, de los cuales solo una fraccion se activa por token (la nomenclatura A3B sugiere aproximadamente 3.000 millones de parametros activos). El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto, aunque la model card no detalla la arquitectura de vision.

La relevancia de esta ficha es acotada y conviene ser explicito: se trata de una cuantizacion de un modelo derivado y no verificado de forma independiente, con cero descargas y cero likes en el momento de la consulta, y cuyo propio autor reconoce que el archivo oQ8e no ha sido sometido a pruebas de inferencia. Es util como referencia tecnica del proceso de cuantizacion MLX y de la configuracion linguistica zh-TW, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun tags qwen4_moe; detalles de capas no disponibles |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible (la model card menciona "contexto de un millon de tokens" solo como aspecto no verificado) |
| Tipos de cuantizacion | oQ8e (oq_level=8, enhanced=true), MLX affine de precision mixta, almacenamiento en BF16, ~8,74 bpw estimados |
| Idiomas soportados | no disponible; la configuracion de chat fuerza salida en chino tradicional de Taiwan |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (13 shards, 62.053.903.613 bytes), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), heredada de Qwen4-35B-A3B. La model card de esta cuantizacion no aporta detalles sobre numero de capas, dimension del modelo, numero de expertos por capa ni estrategia de enrutamiento; solo indica que el repositorio contiene 3.260 tensores, de los cuales 76 corresponden a pesos MTP (multi-token prediction), que se conservan en la cuantizacion. El modelo base fue modificado mediante "directional ablation" sobre las capas 8 a 33, alterando 78 tensores residual writer para eliminar el comportamiento de rechazo; el archivo edit.safetensors no forma parte del indice de pesos de inferencia y no se incluye en el repositorio.

El proceso de cuantizacion usa quantize_oq_streaming de oMLX 0.8.5 con calibracion sobre el dataset oqe_code_multilingual (1.024 muestras, 785 elementos de calibracion). De los 31.488 expertos, 12 no fueron activados por las muestras, por lo que el informe marca coverage_sufficient=false. Se refinaron 722 tensores con oQe y el cuantizador reporta una reduccion del 10,70 % en el error de Hessian, metrica interna que no implica mejora de capacidades ni de puntuaciones de benchmark. No se dispone de informacion sobre el volumen de tokens de entrenamiento original, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La configuracion zh-TW anade un chat_template.jinja con instrucciones de estilo taiwanes y un generation_config.json con 27.618 suppress_tokens (27.375 provenientes de una mascara de caracteres del vocabulario Qwen4 y 243 de tokens reservados no presentes en el tokenizer compatible). El repositorio incluye ademas un directorio zhTW con inventario nativo de tokens, tabla de mascaras Unicode y plantillas de integracion.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text (entrada de imagen y texto).
- Salida forzada en chino tradicional de Taiwan mediante plantilla de chat, incluso con entradas en chino simplificado.
- Comportamiento sin rechazo (abliterated) en el modelo base, segun la model card del upstream.
- Conservacion de pesos MTP, lo que en principio habilita decodificacion multi-token prediction si el runtime MLX lo soporta.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; solo se documenta el comportamiento zh-TW.
- Modo thinking: la model card del upstream menciona estados de thinking activado y desactivado, pero no se detalla su implementacion en esta cuantizacion.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion MLX: el repositorio documenta de forma detallada el pipeline oQ8e, el informe de calibracion y las metricas internas, lo que lo hace util como caso de estudio para quien investigue cuantizacion de precisión mixta en Apple Silicon.
- Prototipado de asistentes en chino tradicional de Taiwan: la plantilla de chat y la lista de suppress_tokens permiten experimentar con normalizacion de salida zh-TW en entornos de investigacion linguisticas.
- Investigacion sobre alineacion y rechazo: al ser un derivado abliterated, sirve para estudiar como la ablacion direccional afecta al comportamiento de rechazo, siempre en entornos controlados y con las cautelas eticas correspondientes.
- Pruebas de inferencia multimodal en MLX: el pipeline image-text-to-text permite validar flujos de entrada de imagen en el stack MLX de Apple, aunque el autor no ha verificado esta cuantizacion.
- Benchmarking de degradacion por cuantizacion: comparar el oQ8e con el BF16 original y con el oQ4e del mismo autor para medir la perdida de calidad a ~8,74 bpw.
- Desarrollo de filtros de contenido: la lista de 27.618 suppress_tokens y las tablas de mascaras Unicode del directorio zhTW pueden reutilizarse como referencia para construir capas de moderacion en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente cita cifras del upstream sobre rechazo en 100 prompts daninos reservados (2/100 con thinking desactivado y 1/100 con thinking activado para el modelo abliterated, frente a 97/100 y 99/100 del Qwen4 original), y advierte explicitamente que no han sido reproducidas de forma independiente ni corresponden a esta cuantizacion oQ8e.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 62,05 GB en safetensors, por lo que la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead de runtime y cache KV.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (M-series); no se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente solo en configuraciones Apple Silicon con memoria unificada de 64 GB o superior; no confirmado por el autor.
- Opciones de despliegue: MLX (libreria declarada), con formato de carga nativo oMLX 0.8.5. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que esta cuantizacion no ha sido cargada ni probada en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de validacion |
|---|---|---|---|---|
| JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ8e | 56,82B totales | no disponible | Apache-2.0 | Sin pruebas de inferencia segun el autor |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache-2.0 | Modelo base; el autor reporta pruebas de rechazo en el upstream |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Modelo original de referencia |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion oQ8e no ha sido cargada ni probada en inferencia por el autor; solo se confirma que los archivos se generaron correctamente.
- No se han verificado el comportamiento de rechazo, el contexto de un millon de tokens, la estabilidad en ejecuciones largas ni la diferencia de capacidad frente a BF16.
- La calibracion de la cuantizacion dejo 12 de 31.488 expertos sin activar y el informe marca coverage_sufficient=false, lo que puede afectar a la calidad en dominios poco representados.
- El modelo es abliterated: se ha eliminado el comportamiento de rechazo mediante ablacion direccional, lo que implica riesgos evidentes de generar contenido danino, sesgado o inapropiado sin salvaguardas.
- La lista de suppress_tokens no garantiza el bloqueo de todas las combinaciones de tokens que cruzan fronteras de tokenizacion, segun advierte el propio autor.
- No hay informacion sobre sesgos, idiomas soportados mas alla del zh-TW ni sobre el rendimiento en tareas distintas de la conversacion.
- La licencia Apache-2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- El repositorio tiene cero descargas y cero likes, sin validacion de la comunidad; la fecha de creacion es diciembre de 2026.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-Uncensored-zhTW-oQ8e
- Modelo base de la cuantizacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
