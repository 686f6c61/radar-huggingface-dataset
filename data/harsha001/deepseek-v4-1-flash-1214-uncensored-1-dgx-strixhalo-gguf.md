# Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF es una cuantización GGUF de muy bajo bit (esquema IQ1_S_ROCMIQ) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Harsha001. Se trata de una variante orientada a ejecución local en una única máquina AMD Strix Halo con 128 GB de memoria unificada, en la que se han eliminado los rechazos del modelo ("abliteration") y se ha aplicado poda de expertos (expert pruning) para reducir el peso del modelo de Mixture-of-Experts original.

El modelo base es un transformer MoE con 646.558.342.704 parámetros totales según los metadatos del Hub. La cuantización conserva 312 de los 384 expertos por capa a 1-2 bits, con un tamaño de repositorio de 444,3 GB y un consumo de memoria de GPU de aproximadamente 94,9 GiB en el hardware objetivo. Se distribuye bajo licencia MIT e incluye soporte de visión (archivo mmproj) y un drafter MTP para decodificación especulativa, aunque el propio autor desaconseja usar el drafter en Strix Halo por degradar el rendimiento.

Su relevancia radica en demostrar que un modelo MoE de más de 600 mil millones de parámetros puede ejecutarse en un equipo de escritorio con GPU integrada AMD y memoria unificada de 128 GB, a unos 23 tokens por segundo, lo que abre la puerta a inferencia local de modelos de frontera sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expert pruning y decodificacion especulativa MTP |
| Parametros totales | 646.558.342.704 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo (`-c 65536`) |
| Tipos de cuantizacion | IQ1_S_ROCMIQ-E312 (1-2 bits por experto), Q5_K y Q6_K en capas densas y cabeza de salida, imatrix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dividido en shards, 00001-of-00002) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 384 expertos por capa en su version original. Esta cuantizacion aplica expert pruning conservando los 312 expertos mas utiles de cada capa, cuantizados a 1-2 bits mediante el esquema ROCMIQ, mientras que las capas que lee cada token se almacenan en Q5_K y la cabeza de salida en Q6_K. Incluye una tabla Engram de 103-110 GiB que el autor recomienda mantener en SSD mediante los flags `-lm dio -lzm on`, de modo que solo se leen las filas necesarias en cada paso.

El proceso de "uncensoring" se realiza mediante abliteration, una tecnica que elimina la direccion de rechazo en los pesos para suprimir las negativas del modelo. La cuantizacion se ha calibrado con imatrix y ha sido validada empíricamente contra el modelo completo por el autor y por usuarios externos (blueandhack y cstrutt) en dos máquinas Strix Halo distintas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion de codigo, con comparaciones del autor frente a otras cuantizaciones (Unsloth UD-IQ1_S y AtomicChat GSQ-RCO IQ1_M) en tool calls y codigo.
- Entrada de imagenes mediante el archivo de vision `mmproj-DeepSeek-V4.1-Flash-1214-F16.gguf`.
- Decodificacion especulativa opcional mediante drafter MTP (archivos en `MTP-DStrix/`), aunque desaconsejada en Strix Halo.
- Modo sin rechazos (abliterated), pensado para entornos donde se requiere respuesta directa sin filtros.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla Jinja (`--jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de frontera en un equipo de escritorio: con 94,9 GiB de memoria de GPU sobre una Ryzen AI Max+ 395 y 128 GB de memoria unificada, el modelo se ejecuta a unos 23 tokens por segundo, lo que permite usar un MoE de mas de 600 mil millones de parametros sin servidores remotos.
- Asistente de codigo en local: el modelo mantiene calidad comparable a otras cuantizaciones de 1 bit en tool calls y generacion de codigo con 15-17 GiB menos de memoria, adecuado para integrarse en flujos de desarrollo con privacidad total.
- Analisis de imagenes y documentos: el archivo mmproj F16 habilita entrada visual, permitiendo describir capturas, diagramas o documentos escaneados en un entorno sin conexion.
- Investigacion sobre cuantizacion extrema y poda de expertos: el repositorio documenta recetas, mediciones de velocidad y comparativas que sirven de referencia para estudiar el compromiso calidad-memoria en MoE de gran escala.
- Despliegue en entornos con requisitos de contenido permisivo: la variante abliterated evita rechazos en aplicaciones creativas o de investigacion donde los filtros del modelo base resultan limitantes.
- Servidor de inferencia local con llama-server: la configuracion de ejemplo con `-c 65536 -ub 2048 --jinja` permite exponer una API compatible con endpoints para aplicaciones conversacionales de contexto largo.
- Pruebas de decodificacion especulativa: los archivos MTP permiten experimentar con drafters de 4,0 GB y 7,9 GB, utiles en hardware distinto a Strix Halo donde la especulacion si aporte ganancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta mediciones de velocidad y comparativas cualitativas:

| Metrica | Valor |
|---|---|
| Velocidad sin drafter (Strix Halo) | 22,9 tok/s |
| Velocidad con drafter, codigo | 19,3 tok/s |
| Velocidad con drafter, prosa | 16,1 tok/s |
| Memoria de GPU | 94,9 GiB |
| Tamano de descarga | 212,5 GB |
| Comparativa vs Unsloth UD-IQ1_S y AtomicChat GSQ-RCO IQ1_M | A la par en tool calls y codigo con 15-17 GiB menos de memoria; por detras en texto de Wikipedia |

## Requisitos de hardware

- VRAM estimada: aproximadamente 94,9 GiB de memoria de GPU; el comando de ejemplo requiere una GPU capaz de usar unos 105 GiB.
- GPU objetivo: AMD Ryzen AI Max+ 395 (Strix Halo) con 128 GB de memoria unificada.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en A100/H100 de 80 GB sin reducir drasticamente contexto o calidad.
- Opciones de despliegue: fork ROCmFPX de llama.cpp con backend Vulkan (`-DGGML_VULKAN=ON`), ejecutando `llama-server`.
- Flags recomendados: `-ngl 99 -lm dio -lzm on -c 65536 -ub 2048 --jinja`; es imprescindible `-lm dio -lzm on` para mantener la tabla Engram en SSD y evitar fallos del driver de GPU.
- Almacenamiento: se recomienda NVMe rapido, ya que la tabla Engram de 103-110 GiB reside en disco.
- Latencia y throughput: unos 23 tok/s sin drafter; el drafter MTP reduce la velocidad en Strix Halo (19,3 tok/s en codigo, 16,1 en prosa) porque cada token extra en la pasada de verificacion lee sus propios 6 expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF | 646.558.342.704 (MoE, 312/384 expertos) | 65.536 | 22,9 tok/s en Strix Halo | MIT | Hugging Face, GGUF |
| Unsloth UD-IQ1_S (misma base) | no disponible | no disponible | A la par en tool calls y codigo, mejor en Wikipedia | no disponible | Hugging Face |
| AtomicChat GSQ-RCO IQ1_M (misma base) | no disponible | no disponible | A la par en tool calls y codigo, mejor en Wikipedia | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | 646.558.342.704 | no disponible | Referencia de calidad completa | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 1-2 bits y la poda de 72 expertos por capa introducen perdida de calidad; el autor reporta que el modelo queda por detras de otras cuantizaciones en texto de Wikipedia.
- El drafter MTP empeora el rendimiento en Strix Halo y no se recomienda su uso en ese hardware.
- El flag `-lm mmap` puede llenar la RAM y provocar fallos del driver de GPU; debe usarse `-lm dio -lzm on`.
- La tabla Engram de 103-110 GiB debe permanecer en SSD; sin NVMe rapido la latencia se degrada.
- La abliteration elimina los rechazos del modelo, lo que puede producir contenido sensible o inapropiado sin aviso; no es adecuado para aplicaciones con requisitos de moderacion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas para esta cuantizacion.
- Los idiomas soportados no estan documentados en la informacion disponible.
- La licencia MIT cubre esta cuantizacion, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El repositorio ha cambiado archivos sin cambiar el nombre (shard 1 actualizado el 20 de diciembre); es necesario redescargar para obtener la version rapida.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- Discusion con mediciones de blueandhack: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/2
- Discusion con pruebas de cstrutt: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-ROCmFPX-StrixHalo-GGUF/discussions/3
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los metadatos del Hub)
- Papers referenciados en los tags: arxiv:2604.18556 y arxiv:2605.00649
