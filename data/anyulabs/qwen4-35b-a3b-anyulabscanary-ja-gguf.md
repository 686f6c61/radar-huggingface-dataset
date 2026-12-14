# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF es un ajuste fino experimental en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicado por AnyuLabs. Se trata de un canal "Canary" (rolling snapshot) orientado al idioma japones, en el que AnyuLabs aplica post-entrenamiento sobre el modelo base para mejorar la conversacion multi-turno, el registro literario, el keigo empresarial y la explicacion tecnica en japones, incluyendo trazas de razonamiento en dicho idioma.

El modelo hereda la arquitectura MoE del base, con aproximadamente 35.900 millones de parametros totales segun los metadatos del Hub, y anade una capa PLE (Per-Layer Embeddings) de tipo N-gram, de unos 20.000 millones de parametros, que en GGUF se distribuye como fichero separado. La cuantizacion emplea el esquema propio AnyuLabs-KLC (calibracion por divergencia KL) en dos variantes: KLC-Ultra IQ3_S e IQ2_XS. El pipeline declarado es image-text-to-text, por lo que conserva capacidad multimodal mediante un proyector mmproj.

Su relevancia es doble: por un lado, ofrece una via de ejecucion local en llama.cpp de un MoE de gran tamano con capa PLE y vision; por otro, es un checkpoint de desarrollo, no una version estable, por lo que su uso esta pensado para evaluacion y no para produccion. La licencia es Apache 2.0, aunque la model card anade advertencias de uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa PLE (Per-Layer Embeddings) de tipo N-gram; pipeline multimodal image-text-to-text |
| Parametros totales | 35.896.231.808 (core); PLE adicional de ~20B (fichero separado de 10,7 GiB en IQ4_NL) |
| Parametros activos | no disponible (el identificador A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible de forma explicita; la model card menciona pruebas con `-c 32768` |
| Tipos de cuantizacion | KLC-Ultra IQ3_S (17,2 GiB) e IQ2_XS (13,1 GiB); PLE en IQ4_NL; proyector multimodal en BF16 |
| Idiomas soportados | japones (ja); se reportan filtraciones ocasionales de chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe variante MLX de 3 bits en repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de unos 35,9B parametros en el core. La particularidad estructural es la capa PLE (Per-Layer Embeddings) de escala aproximada de 20B parametros, que en BF16 completa unos 106 GiB y que en GGUF se sirve como fichero aparte (`Qwen4-35B-A3B-PLE-IQ4_NL.gguf`, 10,7 GiB). El modelo conserva ademas un proyector multimodal BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`, 861 MiB) para entrada de imagen.

El post-entrenamiento de AnyuLabs se describe como un proceso de RL online continuo sobre el modelo base, orientado a japones: conversacion cotidiana, registro literario, keigo comercial, explicacion tecnica y generacion de trazas de razonamiento en japones. La model card indica que el checkpoint actual mejora la coherencia en dialogos de 16 turnos frente al base y que supera pruebas de humo de codigo, matematicas, retencion de contexto multi-turno y seguridad basica. La cuantizacion KLC (Kullback-Leibler Calibration) busca preservar las rutas de inferencia criticas frente a una cuantizacion uniforme de baja precision. No se detalla el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en registro natural y keigo empresarial.
- Razonamiento con trazas de pensamiento en japones (modo thinking configurable mediante `--reasoning on` y niveles `low`, `high`, `xhigh`).
- Generacion de codigo y explicacion tecnica, con soporte declarado de tool use / function calling.
- Capacidad multimodal de entrada de imagen a texto mediante el proyector mmproj (pipeline image-text-to-text).
- Razonamiento multi-turno: la model card reporta mejor retencion de contexto en cadenas de 16 turnos.
- Calculo matematico basico y retencion de contexto en dialogos largos, con errores numericos ocasionales en el tramo final de conversaciones extensas.
- Capacidad multilingue limitada: el entrenamiento se centra en japones y se detectan filtraciones esporadicas de chino e ingles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Evaluacion de calidad de post-entrenamiento en japones: el canal Canary sirve para comparar snapshots sucesivos y medir la mejora en naturalidad, coherencia multi-turno y registro antes de adoptar la version Mainline.
- Asistente conversacional en japones para atencion al cliente: el modelo mantiene contexto en dialogos de hasta 16 turnos y emplea keigo, adecuado para respuestas de soporte con tono formal.
- Generacion de documentacion tecnica en japones: puede redactar explicaciones y comentarios de codigo, aunque requiere revision por la tendencia a abusar de encabezados Markdown y a truncar respuestas largas.
- Prototipado de agentes con tool calling en llama.cpp: el soporte de function calling y su formato GGUF permiten integrarlo en pipelines locales de automatizacion sin depender de APIs externas.
- Analisis de imagenes con salida en japones: mediante `--mmproj` puede describir o interpretar imagenes y responder en japones, util para prototipos de accesibilidad o catalogacion.
- Despliegue local en hardware de consumo: las variantes IQ2_XS e IQ3_S permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM con offload de la capa PLE a CPU, lo que facilita pruebas en estaciones de trabajo sin cluster.
- Investigacion sobre cuantizacion KLC: util para estudiar la degradacion de calidad entre IQ2_XS e IQ3_S en tareas japonesas y comparar con esquemas de cuantizacion convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo cualitativas (coherencia en 16 turnos, ausencia de caracteres corruptos en las trazas de pensamiento en japones, paso de pruebas basicas de codigo, matematicas y seguridad), sin cifras numericas comparables.

## Requisitos de hardware

- VRAM estimada: 16-24 GB para la variante IQ2_XS (13,1 GiB de pesos core) y 24 GB o mas para IQ3_S (17,2 GiB).
- La capa PLE debe descargarse aparte (10,7 GiB) y, en GPUs discretas, offloadearse a CPU con `--ple Qwen4-35B-A3B-PLE-IQ4_NL.gguf -ot per_layer_token_embd.weight=CPU` para evitar OOM.
- RAM del sistema: 24 GB minimo, 32 GB recomendado para configuraciones con GPU discreta.
- Memoria unificada (Apple Silicon y similares): 32 GB o mas para IQ2_XS con contexto corto o medio; 36 GB o mas para IQ3_S, y 48 GB o mas si se usa `-c 32768` o el proyector multimodal.
- Proyector multimodal opcional: 861 MiB adicionales en BF16 al usar `--mmproj`.
- GPUs recomendadas: RTX 4090 (24 GB) para IQ3_S con offload de PLE; RTX 4080/4070 Ti Super (16 GB) para IQ2_XS; A100/H100 no son necesarias para este formato, pero permitirian contexto mas largo sin offload.
- Opciones de despliegue: llama.cpp (formato nativo), servidores compatibles con endpoints; existe variante MLX de 3 bits para Metal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AnyuLabsCanary-JA (este) | 35,9B core + ~20B PLE | no disponible (pruebas a 32k) | Apache 2.0 | GGUF, MLX | Checkpoint experimental en japones |
| Qwen/Qwen4-35B-A3B (base) | 35,9B core + ~20B PLE | no disponible | Apache 2.0 | safetensors y derivados | Sin post-entrenamiento en japones; referencia de calidad |
| AnyuLabsEdition1.0 (Mainline) | 35,9B core + ~20B PLE | no disponible | Apache 2.0 | BF16, GGUF | Version estable del mismo autor, recomendada para uso real |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre estas variantes.

## Limitaciones y advertencias

- Checkpoint experimental: la model card lo describe como build de desarrollo con validacion automatica basica; el comportamiento puede variar o retroceder entre snapshots.
- En respuestas largas de una sola vuelta (por ejemplo, explicacion tecnica en japones) se observan abuso de encabezados Markdown, truncamiento cerca del limite de salida y, ocasionalmente, cambios de estilo o bucles de repeticion.
- Errores de calculo numerico en el tramo final de conversaciones largas y repeticion de simbolos (por ejemplo, puntos suspensivos) con `presence_penalty = 0.0` en ciertas semillas.
- Filtraciones de vocabulario y simbolos de chino e ingles en dialogo libre, creatividad y respuestas de rechazo; en IQ2_XS puede aparecer la etiqueta think literal en el texto de respuesta.
- El modelo base incorpora una capa PLE de gran tamano que complica el despliegue: requiere fichero adicional y offload a CPU en GPUs discretas.
- El template de chat activa el modo thinking por defecto; es necesario pasar `--reasoning off` para respuestas normales y evitar combinaciones contradictorias como thinking activo con `reasoning_effort: "off"`.
- La model card desaconseja explicitamente el uso en produccion, en dominios medicos, legales, financieros o de seguridad critica, y en sistemas automatizados sin supervision humana.
- Aunque la licencia es Apache 2.0, la model card incluye una clausula de exencion de responsabilidad amplia sobre los outputs; conviene revisarla antes de un uso comercial.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el ajuste esta centrado en japones y puede degradar el rendimiento en otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Version Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante MLX 3 bits: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Variante Canary en coreano: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF/discussions
