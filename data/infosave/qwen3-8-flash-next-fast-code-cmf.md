# infosave/Qwen3.8-Flash-Next-Fast-Code-cmf

## Resumen
`infosave/Qwen3.8-Flash-Next-Fast-Code-cmf` es una cuantización especializada para generación de código del modelo `Qwen/Qwen3.8-Flash-Next`, publicada por el usuario infosave. Se distribuye en formato CMF (un único archivo de 66,8 GB), un formato propietario de la cadena de herramientas `cmf`/`cortiq`, y está orientada a ejecución local con un motor de inferencia en Rust llamado `cortiq`.

La particularidad de esta variante es que reduce el modelo base, de arquitectura MoE con 512 expertos enrutados por capa, conservando 256 expertos por capa a 4 bits, junto con el experto compartido, la cabeza draft (MTP) y la tabla de n-gramas. El resultado es un modelo que puede ejecutarse en tarjetas NVIDIA desde 12 GB (modo CUDA con expertos en RAM del host) o en tarjetas Vulkan de 48 GB o más.

Su relevancia ahora es práctica: propone un equilibrio entre precisión y recursos para despliegues de código en local, con datos propios de velocidad (145/175/207 tok/s en CUDA con 12/16/24 GB) y de calidad (HumanEval pass@1 de 93,3 %), y con decodificación especulativa integrada mediante la cabeza MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE (herencia de Qwen3.8-Flash-Next), 512 expertos enrutados por capa en el base; 256 expertos por capa en esta cuantización, más experto compartido y cabeza draft (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el perfil configura memoria dinámica para contexto creciente, por defecto 1024 MiB reservados) |
| Tipos de cuantizacion | expertos a 4 bits (`q4tp`), atención a 8 bits; formato CMF |
| Idiomas soportados | en, ru, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other`; enlace al texto en el repo del modelo base) |
| Formato de pesos | CMF (archivo único `qwen38-flash-next-fast-code.cmf` de 66,8 GB), perfil `fast-code.profile` y suma SHA-256 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base `Qwen/Qwen3.8-Flash-Next`, un transformer de mezcla de expertos con 512 expertos enrutados por capa. Esta variante aplica poda de expertos (expert pruning): conserva 256 de los 512 expertos enrutados por capa, cuantizados a 4 bits, además del experto compartido, la cabeza draft MTP (para decodificación especulativa) y una tabla de n-gramas, todo empaquetado en un único archivo CMF de 66,8 GB. La atención se mantiene a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, porque esta publicación es una cuantización y poda de un modelo ya entrenado y no aporta datos de pretraining. Las innovaciones técnicas destacables de esta publicación son la poda de expertos específica para cargas de código, la integración de decodificación especulativa vía MTP y n-gramas, un perfil de ordenación de expertos en la tarjeta (`fast-code.profile`) y el mecanismo `CMF_QWEN_ROUTE_TAIL=0.05` que descarta los expertos con menos del 5 % del peso de enrutado de un token.

## Capacidades
- Generación de texto y código: orientada específicamente a la escritura de código a partir de especificaciones; HumanEval pass@1 de 93,3 % medido por el autor.
- Decodificación especulativa: incluye cabeza draft MTP y tabla de n-gramas para acelerar la generación.
- Razonamiento de vocabulario técnico y de programación; el autor indica pruebas con "thinking off" en su benchmark de velocidad, lo que implica soporte de modo de pensamiento en el modelo base, aunque esta ficha no detalla el control de las etiquetas think.
- Multiidioma: inglés, ruso y chino (etiquetas `en`, `ru`, `zh`).
- Servidor compatible con API estilo OpenAI: expone `/v1/models` mediante `cortiq serve`, lo que facilita su integración en clientes existentes.
- Soporte de dos backends: CUDA en tarjetas NVIDIA desde 12 GB y Vulkan en una tarjeta de 48 GB o más.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Generación de código en local con GPU de consumo: con una RTX 5090 limitada a 12 GB de memoria, el modelo genera a 145 tok/s en la tarea medida por el autor (programa escrito a partir de una especificación de 2 151 tokens), lo que lo hace viable para autocompletado y generación de funciones sin salir del equipo del desarrollador.
- Asistencia de programación integrada en el editor: mediante el servidor compatible con `/v1/models`, se puede conectar a clientes de API de chat y completado, aprovechando la decodificación especulativa (MTP y n-gramas) para reducir la latencia percibida.
- Ejecución en estaciones con tarjetas Vulkan de gama profesional: en una RTX PRO 6000 de 96 GB, con el modelo completo en tarjeta, el autor mide lectura de prompt a ~840 tok/s y generación a 136–166 tok/s con 41 GB de VRAM, útil para repositorios de contexto relativamente largo en entornos sin CUDA.
- Despliegue en servidores con mucha RAM y CPU AVX-512: el modo CUDA permite dejar los expertos que no caben en la tarjeta en la memoria del host (64 GB de RAM), funcionando como solución intermedia para centros de datos con GPUs modestas y buen procesador.
- Tareas de traducción y generación técnica en inglés, ruso y chino: el soporte trilingüe permite generar documentación, comentarios de código o mensajes de error en esos idiomas sin un modelo adicional.
- Evaluación comparativa de decodificación especulativa: la presencia documentada de MTP y tabla de n-gramas permite a investigadores probar configuraciones de `CMF_QWEN_ROUTE_TAIL` y medir el impacto en calidad y velocidad sin reentrenar nada.
- Prototipado de pipelines de generación de código en un solo archivo: al estar todo el modelo (expertos, MTP, n-gramas y perfil) en un CMF de 66,8 GB con suma SHA-256 verificable, se simplifica la distribución y el despliegue reproducible en entornos aislados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Fast Code (esta cuantizacion) | Strata Coder (2 bits, mismo base) |
|---|---|---|
| HumanEval pass@1 | 93,3 % | no disponible en el extracto |
| Perplejidad en código nuevo | 3,337 | 3,436 |
| Velocidad (RTX 5090, 12 GB) | 145,0 tok/s | no disponible en el extracto |
| Velocidad (RTX 5090, 16 GB) | 175 tok/s | no disponible en el extracto |
| Velocidad (RTX 5090, 24 GB) | 207 tok/s | no disponible en el extracto |
| Velocidad Vulkan (RTX PRO 6000 96 GB) | 136–166 tok/s | no disponible |
| Lectura de prompt Vulkan | ~840 tok/s | no disponible |

Las cifras de velocidad CUDA corresponden a una tarea de 2 151 tokens de especificación, decodificación greedy, modo de pensamiento desactivado, media de dos ejecuciones y un servidor nuevo por ejecución, con cortiq 0.8.78 y host de 2× EPYC 9554 con 31 hilos y 62 GB de RAM. El autor indica que la comparativa de velocidad solo debe hacerse dentro de cada sección (CUDA o Vulkan), no entre ambas.

## Requisitos de hardware
- VRAM en CUDA: desde 12 GB en NVIDIA. El autor mide 12/16/24 GB de memoria en RTX 5090 con 145/175/207 tok/s. El modelo reserva 1024 MiB por defecto para contexto creciente (`CMF_QWEN_CUDA_GROW_MB`) y los expertos que no caben se calculan en CPU.
- VRAM en Vulkan: 48 GB o más para mantener el modelo completo en la tarjeta. Medido en RTX PRO 6000 96 GB con 41 GB ocupados.
- GPU recomendadas: NVIDIA con driver 570 o posterior y bibliotecas CUDA 12.8+ (`libnvrtc`, `libcublas` en `LD_LIBRARY_PATH`); cualquier GPU con driver Vulkan para el otro backend.
- CPU y RAM: CUDA requiere x86-64 con AVX-512 VNNI (AMD Zen 4/5, Intel Sapphire Rapids o superior), 8 hilos o más, 64 GB de RAM y 67 GB de disco, en Linux. Vulkan requiere 32 GB de RAM y cualquier CPU. El número de hilos de CPU para expertos se ajusta con `CMF_QWEN_CPU_EXPERT_THREADS`.
- Opciones de despliegue: exclusivamente `cortiq` (Rust, 0.8.78+ con `--features cuda` para CUDA, 0.8.65+ para Vulkan), con `cortiq serve` como servidor HTTP estilo OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un formato CMF propietario no se espera compatibilidad directa.
- Latencia y throughput: primera carga del archivo de 66,8 GB tarda un minuto o más. `CMF_SERVE_SLOTS=1` atiende una petición a la vez a plena velocidad. Los valores de generación están en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `infosave/Qwen3.8-Flash-Next-Fast-Code-cmf` | no disponible (256 expertos por capa a 4 bits) | no disponible | HumanEval 93,3 %; perplejidad 3,337 | qwen-community-1.0 | CMF, motor cortiq |
| Strata Coder (ISTA-DASLab, 2 bits, mismo base) | 512 expertos a 2 bits | no disponible | Perplejidad 3,436; velocidad en el extracto parcial | no disponible | motor Strata |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible (512 expertos por capa) | no disponible | no disponible | qwen-community-1.0 | safetensors y ecosistema estándar |

No se han incluido otros modelos comparables de código del mismo tamaño porque la información proporcionada solo menciona los tres anteriores. El extracto de la model card sobre Strata Coder está truncado, por lo que sus cifras de velocidad no se pueden reproducir aquí.

## Limitaciones y advertencias
- Alcance lingüístico reducido: solo inglés, ruso y chino. El castellano no figura como idioma soportado, por lo que el rendimiento en español no está garantizado y debería validarse.
- Formato y motor propietarios: CMF solo se ejecuta con `cortiq` (Rust), lo que ata el despliegue a esta cadena de herramientas y no al ecosistema habitual de llama.cpp, vLLM u Ollama.
- Requisitos de sistema exigentes: la ruta CUDA exige Linux, CPU x86-64 con AVX-512 VNNI, 64 GB de RAM y CUDA 12.8+, lo que excluye muchos portátiles y equipos ARM. La ruta Vulkan exige una tarjeta de 48 GB o más.
- La poda de la mitad de los expertos y el descarte adicional de expertos con menos del 5 % del peso de enrutado (`CMF_QWEN_ROUTE_TAIL=0.05`) degradan la precisión frente al modelo base; los datos de calidad publicados son los propios del autor y no hay evaluación independiente.
- Riesgo de alucinación: como cualquier modelo de código, puede generar APIs, librerías o fragmentos plausibles pero incorrectos; no se documentan tasas de alucinación.
- Licencia qwen-community-1.0: es una licencia comunitaria de Qwen con condiciones propias, no una licencia estándar permisiva. Antes de uso comercial conviene revisar el texto enlazado en el repositorio del modelo base.
- El modelo tiene pocas descargas y likes (29 y 1 en el momento de la consulta) y el README está truncado en el extracto disponible; algunas configuraciones y cifras comparativas no se han podido verificar.
- No se documenta soporte de tool calling, function calling, agentes ni visión; si el caso de uso depende de esas capacidades, no están confirmadas para esta cuantización.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-Flash-Next-Fast-Code-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio del formato CMF: https://github.com/infosave2007/cmf
- Caja `cortiq-core`: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Documentación en inglés, ruso y chino en la model card (secciones enlazadas internas del README).
