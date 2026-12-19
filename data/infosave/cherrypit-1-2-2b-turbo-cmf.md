# infosave/CherryPit-1.2-2B-Turbo-cmf

## Resumen

CherryPit-1.2-2B-Turbo-cmf es una cuantizacion en 4 bits del modelo base DRUPEs/CherryPit-1.2-2B, publicada por el usuario infosave en un formato propio denominado CMF (Cortiq Model File) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo resuelve el problema de ejecutar prompts muy largos (hasta 131 072 tokens) en tarjetas graficas con poca VRAM: frente al fichero estandar, a 64 000 tokens reduce el pico de memoria de 7,4 GB a 2,9 GB y mejora la decodificacion de 54 a 155 tokens por segundo en una RTX 5090.

La innovacion principal es un mecanismo de "far field" que mantiene las primeras 8192 filas del prompt en atencion exacta sobre la GPU y descarga las filas posteriores a RAM o SSD, reconstruyendo el contexto lejano mediante 32 puntos de referencia por cabeza de atencion y conservando exactas las 248 filas mas relevantes. Los prompts de menos de 8192 tokens se procesan con atencion exacta, igual que el fichero estandar. El modelo esta orientado a generacion de texto en ingles, ruso y chino, con enfasis en codigo y contexto largo.

Relevante ahora porque demuestra una via practica para servir ventanas de 128K en GPUs de consumo o incluso en tarjetas de 4 GB, con un motor de inferencia nativo que evita el stack Python habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base CherryPit-1.2-2B); fichero cuantizado CMF con atencion exacta hasta 8192 tokens y "far field" aproximado por encima |
| Parametros totales | 2B (modelo base); no disponible el desglose exacto tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131 072 tokens (por defecto limitado a 32 768; se amplia con `CMF_MAX_SEQ`) |
| Tipos de cuantizacion | 4 bits (esquema q4tp) |
| Idiomas soportados | Ingles (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (fichero unico para el motor cortiq); repo de 1,8 GB |

## Arquitectura y entrenamiento

El modelo base CherryPit-1.2-2B es un transformer de 2B parametros; esta publicacion no aporta detalles sobre su entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos se consideran no disponibles. Lo que si se documenta es la capa de cuantizacion e inferencia: los pesos se almacenan en 4 bits con el esquema q4tp dentro de un contenedor CMF que incluye una cabecera con metadatos de memoria y velocidad de decodificacion.

La innovacion tecnica es el mecanismo de atencion dividida: las primeras 8192 filas del prompt se atienden de forma exacta en la GPU; las filas posteriores se expulsan a RAM o disco a medida que se leen y, antes de las ultimas 512 filas, se construye el "far field" capa por capa, conservando las primeras 4 filas y las ultimas 1800 exactas y representando el resto mediante 32 landmarks por cabeza. Ademas, cada fila se puntua segun lo que las capas hacen con ella y las 248 mejores se mantienen exactas, de modo que hechos plantados (contrasenas, codigos) siguen siendo recuperables. El autor cita una solicitud de patente (No. 19/738,763). El "far field" funciona en Vulkan, DX12 y Metal; en CPU el fichero se comporta como el estandar.

## Capacidades

- Generacion de texto autoregresiva con modo greedy y opcion de desactivar el modo de razonamiento (`--no-think`, equivalente a omitir las etiquetas think).
- Contexto largo de hasta 131 072 tokens con memoria acotada en GPU (2,9 GB a partir de 64 000 tokens).
- Recuperacion exacta de hechos plantados en prompts largos: 8 de 8 en 100 000 caracteres (~22 000 tokens) y 3 de 4 en 300 000 caracteres (~67 000 tokens).
- Enfasis en codigo (etiqueta `code`) y en textos con contrasenas o codigos que deben preservarse literalmente.
- Multilingue en ingles, ruso y chino.
- Ejecucion en GPUs de consumo mediante Vulkan, DX12 y Metal, y en CPU (sin aceleracion del far field).
- Soporte de volcado de filas a SSD (`--o1-spill`) para equipos con poca RAM.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos en GPU de consumo: con `--prompt-file` y `CMF_MAX_SEQ=131072`, el modelo procesa informes de decenas de miles de tokens manteniendo el pico de VRAM en 2,9 GB, adecuado para portatiles con RTX o tarjetas de 4 GB.
- Extraccion de credenciales y codigos en textos largos: el mecanismo de filas exactas (248 filas retenidas) permite recuperar contrasenas, claves de acceso o numeros de habitacion plantados en prompts de hasta 67 000 tokens.
- Asistencia de codigo sobre repositorios grandes: la ventana de 128K y la etiqueta `code` permiten incluir varios ficheros fuente en el prompt; el modelo puede generar parches o explicaciones sin trocear el contexto.
- Procesamiento multilingue en ingles, ruso y chino: util para equipos que atienden documentacion o consultas en esos tres idiomas con un unico modelo.
- Despliegue en entornos sin Python: el motor cortiq (Rust) y el fichero CMF permiten integrar inferencia en servicios nativos, contenedores minimos o sistemas embebidos con Vulkan.
- Servicio de resumenes y preguntas sobre articulos largos: aunque el autor advierte de mezclas entre articulos en prompts de 100 000 caracteres, sigue siendo viable para resumenes de un solo documento o preguntas concretas.
- Prototipado en estaciones con poca RAM: con `--o1-spill` las filas del prompt se vuelcan a SSD (8,3 GB de RAM y 8,2 GB en disco a 64 000 tokens) manteniendo la misma velocidad.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5090 con Vulkan (`cortiq bench --core`, 60 tokens generados tras el prompt):

| Prompt (tokens) | Primer token, s (estandar) | Primer token, s (turbo) | Decodificacion, tok/s (estandar) | Decodificacion, tok/s (turbo) | VRAM pico, GB (estandar) | VRAM pico, GB (turbo) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 000 | 0,43 | 0,44 | 171 | 171 | 1,9 | 1,9 |
| 4 000 | 2,3 | 2,4 | 152 | 153 | 2,4 | 2,4 |
| 16 000 | 18,1 | 48,0 | 113 | 154 | 3,5 | 2,9 |
| 32 000 | 61,9 | 86,8 | 89 | 149 | 4,8 | 2,9 |
| 64 000 | 228,8 | 170,5 | 54 | 155 | 7,4 | 2,9 |

Con presupuesto de GPU de 4 GB (`CMF_GPU_VRAM_MB=3800` en la misma 5090), a 64 000 tokens: primer token en 173 s y decodificacion de 148 tok/s, con 2,9 GB de VRAM. Consumo de RAM a 64 000 tokens: 11,0 GB, o 8,3 GB de RAM mas 8,2 GB en disco con `--o1-spill`.

Calidad en recuperacion de hechos plantados: 8 de 8 en 100 000 caracteres (~22 000 tokens) y 3 de 4 en 300 000 caracteres (~67 000 tokens); la cuarta respuesta nombro el numero solo tras los 24 tokens concedidos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,9 GB para prompts de hasta 4 000 tokens; 2,9 GB desde 16 000 tokens en adelante con el fichero turbo (frente a 4,8-7,4 GB del estandar).
- GPU recomendadas: RTX 5090 (medicion oficial); funciona en cualquier GPU con Vulkan, DX12 o Metal. Con presupuesto de 3,8 GB se comporta como en una tarjeta de 4 GB.
- Cabe en GPU de consumo: si, desde tarjetas de 4 GB en adelante (2,9 GB de pico).
- RAM: 11,0 GB a 64 000 tokens, o 8,3 GB de RAM mas 8,2 GB de SSD con `--o1-spill`.
- Opciones de despliegue: motor cortiq (CLI `cortiq-cli`, version 0.8.63 o superior; binarios precompilados en GitHub Releases). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: primer token de 0,44 s a 1 000 tokens y 170,5 s a 64 000 tokens; decodificacion de ~150 tok/s estable a partir de 16 000 tokens en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM a contexto largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CherryPit-1.2-2B-Turbo-cmf | 2B (4 bits) | 131 072 | 2,9 GB a 64K | Apache 2.0 | Hugging Face, motor cortiq |
| CherryPit-1.2-2B-cmf (estandar) | 2B (4 bits) | 131 072 | 7,4 GB a 64K | Apache 2.0 | Hugging Face, motor cortiq |
| DRUPEs/CherryPit-1.2-2B (base) | 2B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de 2B en la informacion proporcionada.

## Limitaciones y advertencias

- El "far field" solo se acelera en Vulkan, DX12 y Metal; en CPU el fichero se comporta como el estandar, sin las ventajas de memoria y velocidad.
- Mas alla del sello (8192 filas por defecto), la atencion es aproximada: el texto lejano se difumina salvo las filas retenidas como exactas.
- El ajuste de filas exactas se entreno con hechos plantados; otros tipos de texto importante no se han probado. En un resumen de varios articulos de Wikipedia en 100 000 caracteres, el fichero turbo mezclo un articulo anterior, mientras el estandar se mantuvo en el ultimo.
- Las filas que llegan despues de terminar un prompt permanecen en la ventana o pasan al far field; un turno que diverge de una conversacion sellada relee todo el prompt.
- Una generacion que empieza por debajo del sello es exacta, pero su memoria crece con cada token.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el formato CMF y el motor cortiq son especificos del autor; la portabilidad a otros motores no esta documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/CherryPit-1.2-2B-Turbo-cmf
- Modelo base: https://huggingface.co/DRUPEs/CherryPit-1.2-2B
- Fichero estandar CMF: https://huggingface.co/infosave/CherryPit-1.2-2B-cmf
- Repositorio CMF: https://github.com/infosave2007/cmf
- Binarios precompilados: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
