# Essid/Qwen4-35B-A3B-RP-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-RP-Uncensored-Basalt es un paquete de cuantizacion en formato Basalt del fine-tune roleplay `master-is-six/Qwen4-35B-A3B-RP-Uncensored` (version `v2.4-Perfection` en BF16), que a su vez deriva del modelo base `Qwen/Qwen4-35B-A3B` del equipo Qwen. No se trata de un modelo entrenado, sino de los mismos pesos re-codificados en el formato de fichero unico de Basalt, con los expertos enrutados a 4 u 8 bits y las proyecciones densas a int8/Q8_0, pensado para ejecutar los 35B parametros de un MoE en tarjetas de 8-16 GB de VRAM.

La arquitectura subyacente es Qwen4-MoE (`qwen4exp`): 40 capas (30 de delta-net con compuerta y 10 de atencion dispersa QSA), 256 expertos enrutados con top-8, 2.048 dimensiones ocultas, contexto nativo de 1M tokens, torre de vision y capa borrador MTP. El fine-tune aplica una abliteracion de baja distorsion y un post-entrenamiento multi-etapa orientado a roleplay y escritura creativa, con filtrado de contenido declarado por el autor upstream.

El interes practico del paquete es el despliegue: el pack mas pequeno permite cargar el modelo completo en un portatil con 8 GB de VRAM y 32 GB de RAM mediante streaming de la tabla de n-gramas desde SSD, sobre GPUs Blackwell `sm_120`. La licencia es Apache-2.0, heredada del modelo base, y el modelo esta marcado como `not-for-all-audiences` por su naturaleza sin moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE multimodal (Qwen4-MoE, `qwen4exp`): 40 capas (30 delta-net con compuerta + 10 atencion dispersa QSA), 256 expertos enrutados top-8, 2.048 hidden, torre de vision, capa borrador MTP |
| Parametros totales | 35B (designacion 35B-A3B) |
| Parametros activos | aproximadamente 3B por token (top-8 de 256 expertos) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | NVFP4 y MXFP8 en expertos enrutados; Q8_0 en proyecciones densas; int8 en cabeza de salida; IQ4_NL o Q8_0 en tabla de n-gramas |
| Idiomas soportados | Ingles y chino declarados; coreano funcional en la practica segun el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico del motor Basalt); no compatible con `transformers` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso decoder-only con 40 capas que combina 30 capas de delta-net con compuerta y 10 capas de atencion dispersa QSA, 256 expertos enrutados con enrutamiento top-8 y 2.048 dimensiones ocultas, ademas de una torre de vision y una capa borrador MTP para decodificacion especulativa. El contexto nativo es de 1M tokens. El fine-tune upstream aplica una abliteracion de baja distorsion y un post-entrenamiento multi-etapa de roleplay y anti-slop (`v2.4-Perfection`), publicado en BF16 safetensors.

Este repositorio no entrena nada: re-codifica el checkpoint BF16 en formato Basalt mediante cuantizacion round-to-nearest en una sola pasada, por secciones, sin dataset de calibracion, sin destilacion y sin feedback de error tipo GPTQ. Los expertos enrutados se codifican en NVFP4 o MXFP8, las proyecciones densas en Q8_0, la cabeza de salida en int8 y la tabla de n-gramas en IQ4_NL o Q8_0. Se injerta el borrador de bloques DFlash 2 de RadixArk como cabeza de drafting: propone tokens que el modelo objetivo verifica, de modo que la salida greedy es identica bit a bit con drafting activado o desactivado. Se ofrecen tres packs intercambiables en precision y tamano, incluido uno de 34 GiB verificado en un footprint de 8 GB mediante streaming de la tabla de n-gramas desde SSD.

## Capacidades

- Generacion de texto y escritura creativa de ficcion: roleplay multi-turno, fantasia oscura, noir y escenarios de SillyTavern.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text mediante la torre de vision del modelo base.
- Contexto largo: hasta 1M tokens nativos, adecuado para conversaciones y documentos extensos.
- Capacidades multilingues en ingles, chino y coreano funcional.
- Modo thinking desactivable (se recomienda desactivado para roleplay segun el preset del autor).
- Decodificacion especulativa con borrador DFlash 2 y capa MTP, con salida greedy identica bit a bit.
- Sin capa de moderacion: el modelo es abliterated y no filtra contenido por si mismo.

## Casos de uso

- Roleplay local en SillyTavern: el pack mas pequeno permite ejecutar el modelo completo en un portatil con 8 GB de VRAM y 32 GB de RAM, con el preset de muestreo recomendado (temperatura 0,75-0,85, min-p 0,05, top-p 0,95, penalizacion de repeticion 1,05, thinking desactivado).
- Escritura creativa de ficcion larga: la ventana de 1M tokens permite mantener coherencia de personajes y tramas en novelas o sagas con mucho material previo en contexto.
- Servidor compatible con OpenAI y Anthropic: Basalt expone una API compatible que permite integrar el modelo en herramientas existentes sin adaptadores adicionales.
- Despliegue en hardware de consumo Blackwell: pensado para GPUs `sm_120` (RTX 5090 y similares) y para configuraciones de 8-16 GB de VRAM, donde otros formatos no caben.
- Prototipado de asistentes de ficcion interactiva: iteracion rapida sobre prompts y presets sin necesidad de infraestructura de datacenter.
- Analisis de imagenes con contexto conversacional: al ser image-text-to-text, admite entradas visuales junto a dialogos largos, util en narrativa asistida por imagenes de referencia.
- Experimentacion con cuantizacion: los tres packs permiten comparar precision NVFP4 frente a MXFP8 sobre los mismos pesos en una sola maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack mas pequeno esta verificado en un footprint de 8 GB de VRAM con 32 GB de RAM; el pack de 34 GiB requiere streaming de la tabla de n-gramas desde SSD para caber en 8 GB.
- Existe un pack de 32,02 GiB pensado para una unica tarjeta de 32 GB (publicado en el repo del autor upstream).
- GPUs recomendadas: Blackwell `sm_120` (RTX 5090 y gama RTX 50); el autor construyo los packs en una RTX 5090 alquilada.
- Cabe en GPU de consumo: si, en tarjetas de 8-16 GB con los packs adecuados; para 32 GB hay un pack dedicado.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con servidor compatible con OpenAI y Anthropic; no es compatible con `transformers`, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Essid/Qwen4-35B-A3B-RP-Uncensored-Basalt | 35B totales, ~3B activos | 1M | Apache-2.0 | `.basalt` | Cuantizado para 8-16 GB, tres packs de precision |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt | 35B totales, ~3B activos | 1M | Apache-2.0 | `.basalt` | 32,02 GiB, para una tarjeta de 32 GB |
| master-is-six/Qwen4-35B-A3B-RP-Uncensored | 35B totales, ~3B activos | 1M | Apache-2.0 | safetensors BF16 | Checkpoint original sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | 1M | Apache-2.0 | safetensors | Modelo base sin fine-tune de roleplay |

## Limitaciones y advertencias

- Contenido marcado `not-for-all-audiences`: es un fine-tune abliterated sin capa de moderacion; cualquier filtrado debe implementarse externamente.
- El autor upstream declara que los datos de entrenamiento excluyeron contenido de menores, violencia no consentida e instrucciones ilegales, pero ese filtrado pertenece al fine-tune y este repo no lo anade ni lo elimina.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en contextos de ficcion donde la veracidad no es el objetivo.
- La abliteracion puede degradar capacidades de razonamiento y adherencia a instrucciones respecto al modelo base.
- Compatibilidad limitada: solo funciona con el motor Basalt; no es un checkpoint de `transformers` ni de llama.cpp.
- Requiere GPU Blackwell `sm_120`; en arquitecturas anteriores el rendimiento o la compatibilidad no estan garantizados.
- Idiomas: aunque el autor verifica coreano en la practica, solo ingles y chino estan declarados oficialmente; el rendimiento en otros idiomas no esta garantizado.
- El contexto nativo de 1M tokens no implica que el modelo mantenga calidad uniforme en toda la ventana.
- Uso comercial permitido por Apache-2.0, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Essid/Qwen4-35B-A3B-RP-Uncensored-Basalt
- Fine-tune upstream: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Pack NVFP4 del autor upstream: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Fork de Basalt usado para construir los packs: https://github.com/chynggi/basalt
- Galeria de demos upstream: https://huggingface.co/spaces/master-is-six/Web-Qwen4-Live-Gallery
