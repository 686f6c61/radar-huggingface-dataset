# karwin7664/Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw

## Resumen

Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw es un checkpoint cuantizado del modelo multimodal immiq/Qwen3.8-Flash-Next-Abliterated-BF16, una variante "abliterated" (sin las direcciones de rechazo del alineamiento original) de la familia Qwen. Lo publica el usuario karwin7664 en Hugging Face mediante el pipeline FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantizacion con trellis pensado para ser portable entre distintos backends de hardware sin reconversion.

El objetivo del checkpoint es reducir el modelo original a un presupuesto de 24 GiB de VRAM con contexto de 256k y KV cache en q8, manteniendo un unico fichero .fitq valido en CUDA sm_70+ y Apple Metal. El repo ocupa 106,8 GB, lo que sugiere un modelo base de gran tamano (probablemente en el rango de cientos de miles de millones de parametros, aunque el dato exacto no se publica).

Es relevante para desarrolladores que quieran desplegar un modelo multimodal conversacional con tool calling y contexto muy largo en una sola GPU de 24 GB, pero conviene tratarlo con cautela: es un derivado de un modelo "abliterated" (sin filtros de rechazo), con licencia qwen-community-1.0 y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen multimodal image-text-to-text; detalles no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256k (objetivo de conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization, mixed-width automatico, ~3.25 bpw efectivos), KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base) |
| Formato de pesos | .fitq (FITQ 1.0), hardware-neutral |
| Tamano del repo | 106,8 GB |
| Presupuesto VRAM objetivo | 24 GiB |
| Backends soportados | CUDA sm_70 / sm_80 / sm_86 / sm_89 / sm_90 / sm_100 / sm_120 y Apple Metal |
| Verificacion de integridad | fitq verify PASS (SHA-256 en SHA256SUMS.txt) |
| Libreria | fitq |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (numero de capas, atencion, posible mezcla de expertos, etc.). El pipeline declarado es image-text-to-text, lo que indica un modelo multimodal que acepta imagenes y texto como entrada y genera texto. El modelo base immiq/Qwen3.8-Flash-Next-Abliterated-BF16 es una variante "abliterated", es decir, un ajuste que elimina las direcciones de activacion asociadas al rechazo de peticiones, lo que cambia el comportamiento en materia de seguridad respecto al modelo Qwen original.

El checkpoint que nos ocupa no ha sido reentrenado: es una conversion determinista del modelo base en BF16 al formato FITQ 1.0. La cuantizacion se realiza con asignacion automatica de anchos de bits (mixed-width) para alcanzar un presupuesto de 24 GiB de VRAM con contexto de 256k y KV cache en q8. Segun la model card, el fichero .fitq es identico y valido en todos los runtimes CUDA y Metal soportados, sin necesidad de reconversion por arquitectura. La conversion se hizo en la "EPYC2 FITQ Model Factory" usando el fork publico wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq (Apache-2.0).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Entrada multimodal image-text-to-text: acepta imagenes junto con texto.
- Contexto de hasta 256k tokens, adecuado para documentos largos y conversaciones extensas.
- Compatibilidad con tool calling / function calling: no confirmada en la informacion disponible (el modelo base Qwen suele soportarlo, pero no se documenta aqui).
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o etiquetas think: no documentado en la informacion disponible.
- Comportamiento "abliterated": no aplica rechazos por alineamiento, lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Analisis de documentos extensos con imagenes: el contexto de 256k permite procesar informes, contratos o expedientes completos junto con capturas y diagramas en una sola pasada, sin trocear el contenido.
- Asistente conversacional de larga duracion: al mantener 256k tokens de historial, puede sostener sesiones de atencion al cliente o tutorizacion sin perder el hilo de la conversacion.
- Procesamiento de imagenes tecnicas: al ser image-text-to-text, sirve para describir capturas de pantalla, diagramas de arquitectura o graficos y convertirlos en texto estructurado.
- Extraccion de informacion de PDFs escaneados y formularios: combinacion de vision y contexto largo para digitalizar y resumir lotes de documentos.
- Despliegue en una sola GPU de 24 GB: el presupuesto de VRAM declarado permite ejecutar el modelo en estaciones de trabajo con RTX 3090/4090 o A10G, sin necesidad de clústeres multi-GPU.
- Prototipado de agentes sin restricciones de rechazo: util para investigacion sobre comportamiento de modelos sin alineamiento, aunque con las advertencias de seguridad correspondientes.
- Generacion de codigo asistida por capturas: puede recibir una imagen de un editor o error y generar explicaciones o parches, siempre que el tool calling este disponible (no confirmado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB (presupuesto objetivo declarado en la model card), con KV cache en q8 y contexto de 256k.
- GPU recomendadas: A100, H100, RTX 3090, RTX 4090, RTX 5090, A10G, V100 (sm_70+), asi como Apple Silicon via Metal.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090, RTX 5090). En GPUs de 16 GB o menos no cabe segun el presupuesto declarado.
- Opciones de despliegue: runtime FITQ (libreria fitq); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI para el formato .fitq en la informacion disponible.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa 106,8 GB, por lo que se necesita espacio en disco equivalente para descargar el checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw | no disponible | 256k | FITQ 1.0 (~3.25 bpw) | qwen-community-1.0 | Hugging Face, runtime FITQ |
| immiq/Qwen3.8-Flash-Next-Abliterated-BF16 (base) | no disponible | no disponible | BF16 | qwen-community-1.0 | Hugging Face |
| Alternativas Qwen de la misma familia | no disponible | no disponible | GGUF, AWQ, GPTQ | qwen-community-1.0 | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado las direcciones de rechazo del alineamiento, por lo que puede generar contenido que el modelo Qwen original rechazaria. No es apto para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un derivado cuantizado a ~3.25 bpw, cabe esperar cierta degradacion respecto al BF16 original, aunque no se cuantifica.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue sin pruebas.
- Licencia qwen-community-1.0: impone condiciones de uso comunitario; hay que revisar el fichero LICENSE antes de un uso comercial.
- Formato propietario .fitq: requiere el runtime FITQ, con ecosistema mucho menor que GGUF o safetensors; la integracion con herramientas estandar (vLLM, llama.cpp, TGI) no esta confirmada.
- Repo de 106,8 GB: la descarga y el almacenamiento son costosos.
- Sin descargas ni likes en el momento de la consulta: modelo muy reciente y sin validacion de la comunidad.
- Contexto de 256k: el rendimiento real a esa longitud puede degradarse y el consumo de KV cache en q8 sigue siendo elevado.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-Abliterated-BF16-FITQ-3.25bpw
- Modelo base: https://huggingface.co/immiq/Qwen3.8-Flash-Next-Abliterated-BF16
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
