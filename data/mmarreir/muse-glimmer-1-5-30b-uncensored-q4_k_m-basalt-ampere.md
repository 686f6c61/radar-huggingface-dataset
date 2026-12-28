# mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere es un paquete auto-contenido en formato `.basalt` (22,3 GiB) publicado por el usuario mmarreir el 27 de diciembre de 2026. Contiene el modelo Muse Glimmer 1.5 30B de Meta en su variante "uncensored" producida por AtomicChat, cuantizada en Q4_K_M y reempaquetada para el motor de inferencia Basalt, con soporte para GPUs Ampere (sm_86, por ejemplo RTX 3090) y arquitecturas posteriores. El paquete integra en un unico fichero los pesos, el tokenizador, el protocolo de chat, la torre de vision (mmproj) y el borrador especulativo DFlash 2.

El paquete es relevante porque permite ejecutar un modelo multimodal de 30.000 millones de parametros con 400.000 tokens de contexto verificado en una unica GPU de consumo de 24 GB (RTX 3090), gracias a la cuantizacion Q4_K_M (15,8 GiB de pesos), la KV cache en int8 y la decodificacion especulativa con borrador Q8_0. Adicionalmente, la variante "uncensored" aplica una ablacion de la direccion de rechazo (rank-1, fuerza 1,1 sobre 105 sitios), lo que elimina mecanismos de negativa del modelo base sin reentrenamiento.

Pertenece a la categoria de modelos vision-language (pipeline `image-text-to-text`), con arquitectura denotada `museglimmer`, licencia Apache-2.0 y distribucion via el motor Basalt, no mediante librerias habituales como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` (transformer multimodal de Meta, texto/imagenes/video) |
| Parametros totales | 30B (segun nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 400.000 tokens verificados; el GGUF origen declara 1.048.576 (no probado) |
| Tipos de cuantizacion | Q4_K_M (pesos), Q8_0 (borrador DFlash 2), BF16 (torre de vision mmproj), KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propio de Basalt; origen GGUF) |
| Tamano del paquete | 22,3 GiB (~23,9 GB de repo) |
| SHA-256 | `DD0AD37BFBEC1A25A0415FE9DB95CC0E184756E35C8FAFC8936923E6409ED830` |
| Libreria | `basalt` |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B` |
| Descargas / likes | 0 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de Meta que procesa texto, imagenes y video, con arquitectura interna denominada `museglimmer`. La informacion disponible no detalla la composicion del transformer (atencion, capas, dimensiones) ni el regimen de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El paquete inclui una torre de vision en BF16 (mmproj, 3,6 GiB) que permite la entrada de imagenes y video.

El proceso de produccion tiene tres etapas documentadas: (1) AtomicChat aplica una ablacion direccional de rechazo de rango 1 con fuerza 1,1 sobre 105 sitios, generando la variante "uncensored" en formato GGUF Q4_K_M; (2) AtomicChat publica tambien un borrador especulativo DFlash 2 en Q8_0 (2,8 GiB); (3) mmarreir convierte los tres artefactos (pesos, drafter y mmproj) a un unico `.basalt` con el conversor de Basalt, sin recuantizar los bloques Q4_K_M. No se ha realizado una auditoria de los bytes GGUF ni verificada la ausencia de otras diferencias respecto al modelo base. La decodificacion especulativa se configura con `spec: 16`.

## Capacidades

- Generacion de texto y razonamiento conversacional multimodal (entrada de texto, imagenes y video).
- Inferencia sobre imagenes mediante la torre de vision incluida en el paquete (mmproj BF16).
- Procesamiento de contexto muy largo: 400.000 tokens verificados con KV cache int8.
- Decodificacion especulativa integrada con borrador DFlash 2 Q8_0, configurable (`spec: 16`).
- Servidor con API compatible OpenAI y Anthropic (`/v1/chat/completions`), con identificador de modelo `Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M`.
- Modo "uncensored": ablacion de la direccion de rechazo que reduce la tasa de negativas del modelo base (sin auditoria independiente de efectos colaterales).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal de escritorio/local en RTX 3090: el paquete cabe en 24 GB (uso en vivo reportado de 18.826 MiB) y expone una API compatible OpenAI, por lo que puede conectarse a clientes existentes sin cambios de codigo.
- Analisis de documentos e imagenes con contexto largo: con 400.000 tokens de ventana cabe un corpus extenso o un libro tecnico completo junto a figuras, permitiendo preguntas cruzadas entre texto y graficos.
- Procesado de video o fotogramas para descripcion, extraccion de eventos y resumenes: la torre de vision admite entrada de video y el contexto largo permite concatenar multiples escenas.
- Inferencia offline en entornos sin red o con requisitos de privacidad: todo el modelo reside en un archivo local servido con `basalt serve`, sin dependencias de servicios externos en la nube (salvo el stack Basalt).
- Prototipado de generacion sin filtros para investigacion en seguridad y evaluacion de alineacion: la variante uncensored permite estudiar respuestas sin negativas y comparar frente al modelo base.
- Servidor local de baja concurrencia para desarrollo: la configuracion recomendada usa `max-running: 1`, orientada a un unico usuario o flujo de trabajo por GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20 GB para 400k de contexto con KV int8 (planificador reporta pesos 19,09 GB, KV completa 2,99 GB, uso total 20,07 GB; uso en vivo 18.826 MiB en RTX 3090).
- GPU objetivo: NVIDIA Ampere (sm_86) o posterior; el autor cita explicitamente RTX 3090 y recomienda un build de Basalt con soporte Ampere (Basalt-Ampere, fork sm_86).
- Cabe en GPU de consumo de 24 GB (RTX 3090) con los ajustes de la configuracion de ejemplo; con contexto reducido el margen aumenta.
- Opciones de despliegue: motor Basalt (`basalt serve --config ...`), con el binario y el fork Ampere; en Windows es opcional `basalt-launcher`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponible; la decodificacion especulativa DFlash 2 con `spec: 16` esta habilitada en la configuracion, pero no se reportan mediciones de tokens por segundo.
- Prueba de humo reportada: health `loaded: true`, `max_context 400000`, respuesta correcta a "17 + 25" -> `42`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere | 30B | 400k verificado (1M declarado) | `.basalt` | Apache-2.0 | Variante uncensored, vision, 22,3 GiB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | no disponible | no disponible | no disponible | Modelo base sin ablacion; referencia directa |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | no disponible | GGUF (Q4_K_M) | Apache-2.0 | Fuente del paquete; requiere motor GGUF con soporte museglimmer, drafter y mmproj |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan evaluaciones especificas; la ablacion uncensored puede amplificar contenido sensible o sesgado y no se ha auditado su impacto.
- Riesgo de alucinacion: no hay datos de evaluacion de fiabilidad ni de tasas de alucinacion.
- El autor advierte que no verifico que la ablacion sea la unica diferencia respecto al modelo base ni audito los bytes originales de los GGUF frente a cargas ocultas; recomienda revisar el conversor y los ficheros y comprobar el SHA-256.
- Contexto declarado de 1.048.576 tokens en el GGUF origen no probado; solo 400.000 verificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el paquete no acompaña aviso adicional sobre la variante uncensored.
- Dependencia de un stack poco extendido (Basalt y el fork Basalt-Ampere), lo que limita portabilidad, soporte comunitario y trazabilidad.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta: sin validacion colectiva.
- Idiomas soportados no especificados; el rendimiento fuera de ingles (y, en su caso, del conjunto original del modelo base) es incierto.
- Configuracion orientada a baja concurrencia (`max-running: 1`); no se documenta escalado a multiples usuarios.

## Enlaces

- [Hugging Face del paquete](https://huggingface.co/mmarreir/Muse-Glimmer-1.5-30B-Uncensored-Q4_K_M-Basalt-Ampere)
- [Fuente GGUF de AtomicChat](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- [Motor Basalt](https://github.com/jesdga95/basalt)
- [Fork Basalt-Ampere (sm_86)](https://github.com/dunkman/Basalt-Ampere)
- [basalt-launcher (Windows)](https://github.com/MarcelodeFreitas/basalt-launcher)
