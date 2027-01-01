# d0p3/Agnes-3.1-Pro-NVFP4-Basalt

## Resumen
Agnes-3.1-Pro-NVFP4-Basalt es una conversion comunitaria del modelo Agnes-3.1-Pro (desarrollado por Agnes AI, con raices en Qwen3.8-Flash-Next) empaquetado en un unico archivo `.basalt` de 110 GiB para el motor de inferencia Basalt, con el backend `qwen4exp`. El modelo original es un MoE de 56 capas con 512 expertos por capa, top-10 enrutados mas un experto compartido, hidden size 2560 y vocabulario de 248.320 tokens. La conversion cuantiza los expertos en NVFP4, las proyecciones densas en Q6_K/Q8_0 y la tabla n-gram (PLE) en IQ4_NL, e incorpora la torre de vision estilo Qwen3-VL y el drafter DFlash2 para decodificacion especulativa.

El valor principal del paquete es hacer operable un modelo multimodal de clase Flash en una unica GPU RTX 4090 de 24 GB: el motor lee aproximadamente 31 GiB de los expertos desde un SSD NVMe y gestiona el resto en memoria del sistema. Incluye un perfil de expertos aprendido (`qwen4exp-56x512.prof`) que es obligatorio para servirlo en Basalt. La ventana de contexto esta configurada a 1.000.000 de tokens mediante YaRN 4.0x sobre un entrenamiento de 262.144, aunque el autor solo lo ha probado a 262.144.

La ficha es relevante para quien evalue despliegues locales de modelos MoE multimodales con contexto muy largo. Conviene senalar que es una conversion de comunidad sin afiliacion con Agnes AI, Qwen ni incoai, que la cuantizacion altera la salida respecto al BF16 original y que el perfil de ruteo (`route-prior`) puede modificar la salida de forma documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), 56 capas, 512 expertos por capa, top-10 enrutados + 1 compartido, hidden 2560 |
| Parametros totales | No disponible (peso del pack: 110.00 GiB; BF16 original: 396 GB en 139 shards) |
| Parametros activos | Top-10 de 512 expertos + 1 compartido por capa (cifra exacta no disponible) |
| Longitud de contexto | 1.000.000 configurado (YaRN 4.0x sobre 262.144 entrenados); solo probado a 262.144 |
| Tipos de cuantizacion | Expertos NVFP4; proyecciones densas Q6_K y Q8_0 (algunas tensores en BF16/F32); tabla n-gram PLE en IQ4_NL; drafter parcialmente NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.basalt` (pack version 2 con 15 secciones verificadas por SHA-256; tensores con layout GGUF internos) |

Detalle del contenido del pack `Agnes-3.1-Pro-NVFP4.basalt` (118.113.458.800 bytes):

| Seccion | Contenido | GiB |
|---|---|---:|
| `gguf` | Tensores con layout GGUF, incluida la tabla n-gram | 32.355 |
| `experts` | Expertos enrutados en NVFP4 | 73.829 |
| `dense` | Proyecciones densas | 1.659 |
| `vision/mmproj` | Torre de vision | 0.845 |
| `hc8` | Copias de hyper-connection a 8 bits | 0.750 |
| `dflash2` | Drafter DFlash2 | 0.509 |
| `vision/text_vocab` | Vocabulario de texto de vision | 0.010 |
| `meta` | Metadatos, tabla de tensores, licencia | 0.008 |
| `tokenizer/*` | Vocabulario, merges, chat template | < 0.01 |

## Arquitectura y entrenamiento
El modelo base es un MoE de clase Flash con 56 capas, 512 expertos por capa (top-10 enrutados mas un experto compartido) y dimension oculta 2560, con vocabulario de 248.320 tokens. El pack mantiene 56 capas en el archivo, pero el autor documento un hallazgo relevante: las capas 24-27 y 28-31 son copias byte a byte de las capas 20-23 (SHA-256 identico en todos los tensores, expertos incluidos). Se trata de la representacion del "looped depth" del modelo original: 48 capas distintas desplegadas a 56. Segun comparaciones muestreadas de pesos, el modelo se comporta como un fine-tune de `Qwen3.8-Flash-Next` (48 capas) con ese bloque repetido, lo que anade unos 10,5 GiB de pesos de expertos duplicados.

El pack integra la torre de vision completa estilo Qwen3-VL (0,845 GiB) y el drafter DFlash2 (0,509 GiB), entrenado sobre el modelo Qwen de 48 capas, con lecturas de estados ocultos tras las capas `[5, 15, 25, 35, 45]`. Al insertarse ocho capas despues de la capa 23, los taps se renumeraron a `[5, 15, 33, 43, 53]`; las matrices de proyeccion del drafter se cuantizaron parcialmente (36 tensores a NVFP4, 45 mantenidos en BF16). El drafter no se reentreno para Agnes y solo propone tokens que el modelo objetivo verifica. El chat template procede del modelo original e inyecta un system prompt fijo de identidad y comportamiento. No hay informacion disponible sobre datos de entrenamiento (numero de tokens, composicion del dataset) ni sobre fases de RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva con contexto muy largo (1.000.000 configurado, probado a 262.144 mediante YaRN).
- Comprension de imagenes y texto (pipeline `image-text-to-text`) gracias a la torre de vision incluida en el pack.
- Razonamiento y codigo en tareas agente de varios pasos: el autor reporta una sesion agente de 229 peticiones y 133.043 tokens generados en 97 minutos.
- Decodificacion especulativa con DFlash2 y prompt lookup, con tasas de aceptacion del 67-74 % y salida identica al decodificado plano.
- Enrutamiento de expertos influenciable mediante `route-prior` (0.25 y 0.50), que acelera la decodificacion a costa de alterar la salida.
- Gestion de la tabla n-gram PLE leida por la capa 1 y transmitida desde SSD con `ple-io: direct`.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso
- Desarrollo agente en local sobre hardware de consumo: el pack esta disenado para ejecutar un MoE multimodal en una RTX 4090 de 24 GB leiendo parte de los expertos desde SSD; el autor lo valido con una tarea de codigo agente de 229 peticiones con 98,8 % de prompt cacheado.
- Analisis de imagenes en pipelines internos: la torre de vision Qwen3-VL integrada permite describir, clasificar o extraer datos de capturas e imagenes sin depender de APIs externas, con el texto y la vision en un mismo archivo.
- Procesamiento de documentos extensos: la ventana de 262.144 tokens probados permite ingerir contratos, expedientes o bases de codigo completas y hacer preguntas sobre ellos en una sola pasada.
- Asistente de programacion con contexto de repositorio: junto con el drafter DFlash2 (aceptacion del 69-74 %) el modelo mantiene velocidades de 34-36 tok/s con salida exacta, adecuadas para iteraciones interactivas sobre codigo.
- Evaluacion comparativa de cuantizacion NVFP4 en MoE: el pack expone por separado el drafter, la tabla PLE y los perfiles de ruteo, lo que permite medir el impacto de cada componente en latencia y calidad de salida.
- Servicio de chat de baja concurrencia en estacion de trabajo: el residente del motor ronda los 79 GiB, de modo que con 128 GB de RAM se puede mantener el modelo completo en memoria y evitar la lectura desde SSD.
- Investigacion sobre decodificacion especulativa con drafter reciclado: el cambio de taps de `[5, 15, 25, 35, 45]` a `[5, 15, 33, 43, 53]` por la repeticion de capas es un caso de estudio reproducible sobre adaptacion de drafters entre arquitecturas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de velocidad y un test anecdotal de codigo agente.

Rendimiento medido en RTX 4090 24 GB + 64 GB DDR5 + NVMe QLC (~2,4 GB/s), Windows, build basado en Basalt v0.11.0, `--kv nvfp4`, contexto 262.144 (unos 31 GiB de expertos se leen desde SSD):

| Configuracion | Decode tok/s | Rango por peticion | Aceptacion del drafter | Salida |
|---|---:|---:|---:|---|
| Sin drafter | 19-23 | 15-34 | n/a | exacta |
| DFlash2 + prompt lookup | 34-36 | 24-48 | 69-74 % | exacta |
| + `route-prior 0.25` | 53 | 40-88 | 68 % | modificada |
| + `route-prior 0.50` | 76 | 52-99 | 67 % | modificada |
| Sesion agente completa, `route-prior 0.25` | 33,6 | 18-57 | 67 % | modificada |

El autor advierte que las cuatro primeras filas son pruebas cortas (6 peticiones por configuracion), ejecutadas una sola vez y en secuencia, por lo que no constituyen una comparacion controlada; el trabajo agente largo se aproxima mas a la ultima fila. "Exacta" significa que la decodificacion especulativa no altera la salida del modelo, aunque la cuantizacion si difiere del BF16 original. La sesion agente fue de 229 peticiones en 97 minutos, 133.043 tokens generados, con el 98,8 % de tokens de prompt reutilizados de cache.

Test de codigo agente (ProcDeck): un explorador nativo de procesos y GPU para Windows (Blood 0.0.28, FFI de Win32 en C, NVML), una ejecucion por modelo y puntuado por un unico revisor de IA con rubrica propia. Es una anecdota, no un benchmark:

| Modelo | Ejecucion | Puntuacion |
|---|---|---:|
| Claude Opus 5.6 | nube | 9,8 / 10 |
| Agnes 3.1 Pro (este pack) | local | 9,1 / 10 |
| Mistral 5 Nano 95B (MXFP4) | local | 8,9 / 10 |
| DeepSeek-V4.1-Flash (IQ1_M) | local | 8,2 / 10 |

Agnes genero unas 1.420 lineas de Blood y 513 lineas de C, un binario de release de 1,67 MB y 6 de 6 tests superados.

## Requisitos de hardware
- VRAM: el motor situa el modelo residente en unos 79 GiB; en una RTX 4090 de 24 GB el pack funciona leyendo aproximadamente 31 GiB de expertos desde SSD NVMe.
- RAM del sistema: 64 GB DDR5 fueron suficientes para las mediciones del autor; con 128 GB o mas se espera mantener todos los expertos en memoria y una velocidad notablemente superior (no medido).
- Almacenamiento: archivo `.basalt` de 110.00 GiB; se recomienda SSD NVMe rapido porque marca gran parte de la velocidad en el caso de 24 GB de VRAM (el autor uso un NVMe QLC de unos 2,4 GB/s).
- GPU: RTX 4090 24 GB (configuracion validada). Otras GPU (A100, H100) no se mencionan en la informacion disponible.
- Opciones de despliegue: motor Basalt con backend `qwen4exp`, kv cache `--kv nvfp4`, perfil `qwen4exp-56x512.prof` obligatorio, `ple-io: direct` y, opcionalmente, `route-prior`. No se reporta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 19-23 tok/s sin drafter; 34-36 tok/s con DFlash2 y prompt lookup con salida exacta; hasta 76 tok/s con `route-prior 0.50` a costa de alterar la salida; 33,6 tok/s en sesion agente real con `route-prior 0.25`.

## Comparativa con modelos similares

| Modelo | Tipo | Capas / expertos | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agnes-3.1-Pro-NVFP4-Basalt (este pack) | MoE multimodal NVFP4 | 56 capas / 512 expertos, top-10 + 1 | 1.000.000 configurado, 262.144 probado | 19-23 tok/s base; 33,6 tok/s en sesion agente; 9,1/10 en test ProcDeck | qwen-community-license-1.0 | Pack unico de 110 GiB para Basalt |
| Mistral 5 Nano 95B (MXFP4) | MoE cuantizado | no disponible | no disponible | 8,9/10 en el mismo test ProcDeck | no disponible | local |
| DeepSeek-V4.1-Flash (IQ1_M) | MoE cuantizado | no disponible | no disponible | 8,2/10 en el mismo test ProcDeck | no disponible | local |
| Claude Opus 5.6 | Modelo propietario en nube | no disponible | no disponible | 9,8/10 en el mismo test ProcDeck | propietaria | solo nube |

Los datos de contexto y de parametros de los modelos comparados no estan disponibles en la informacion proporcionada; la unica base de comparacion publicada es el test anecdotal ProcDeck, con una sola ejecucion por modelo y un unico revisor.

## Limitaciones y advertencias
- Es una conversion comunitaria sin afiliacion ni respaldo de Agnes AI, Qwen o incoai; no debe presentarse como version oficial.
- La cuantizacion (NVFP4 en expertos, Q6_K/Q8_0 en densas, IQ4_NL en la tabla PLE) produce salidas distintas del BF16 original, aunque la decodificacion especulativa no las altere.
- Usar `route-prior` (0.25 o 0.50) acelera de forma notable pero cambia la salida del modelo de forma documentada; no es apto para produccion donde se exija fidelidad al modelo original.
- La ventana de 1.000.000 de tokens esta configurada por YaRN 4.0x pero solo se ha probado a 262.144; el comportamiento por encima de ese umbral no esta verificado.
- El drafter DFlash2 se entreno sobre un modelo Qwen de 48 capas y solo se renumeraron sus taps; no se reentreno para Agnes, por lo que su tasa de aceptacion puede no ser optima.
- Unos 10,5 GiB del pack corresponden a expertos duplicados por la repeticion de capas (24-27 y 28-31 iguales a 20-23), un sobrecoste de almacenamiento y memoria inherente al empaquetado.
- El chat template inyecta un system prompt fijo de identidad y comportamiento; puede interferir con prompts de sistema propios si no se revisa.
- Los idiomas soportados no estan declarados, por lo que el rendimiento multilingue es desconocido.
- La licencia qwen-community-license-1.0 impone condiciones adicionales; revisar el texto en LICENSE antes de uso comercial.
- Las metricas de velocidad son pruebas cortas, no controladas y con cache caliente; no extrapolables a produccion con concurrencia.
- Obligatorio cargar `qwen4exp-56x512.prof`: sin ese perfil de expertos el motor Basalt no puede servir el modelo.
- Riesgo de alucinacion y sesgos: no se proporciona informacion especifica; aplican los riesgos habituales de modelos generativos sin documentacion de evaluacion.

## Enlaces
- Hugging Face: https://huggingface.co/d0p3/Agnes-3.1-Pro-NVFP4-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Modelo base relacionado: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Aviso de licencia del drafter: NOTICE-DFlash2-Apache-2.0.txt (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
