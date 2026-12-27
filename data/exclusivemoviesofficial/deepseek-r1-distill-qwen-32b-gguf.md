# ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF Q4_K_M de 4 bits por peso del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por el usuario ExclusiveMoviesOfficial bajo el identificador `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF`. No es un modelo nuevo ni un ajuste fino: es una recodificación de los pesos del modelo base (32.763.876.352 parámetros) para reducir su huella de memoria de unos 65,5 GB en safetensors a 19,85 GB en un único archivo GGUF, operación realizada con `llama-quantize` de llama.cpp en una máquina de 1 vCPU y 1.993 MB de RAM.

El interés de esta ficha es doble. Por un lado, documenta el procedimiento técnico de conversión y cuantización con mediciones de memoria detalladas. Por otro, y de forma más importante, la propia model card declara un defecto de integridad en el archivo fuente: el octavo shard del safetensors re-alojado no coincide con el hash canónico de `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, con 28.879.938 bytes divergentes dentro del tensor `model.layers.61.mlp.up_proj.weight`. El autor advierte explícitamente de que el archivo resultante no es una cuantización fiel y no debería usarse como tal hasta rederivarlo de una fuente verificada.

La relevancia práctica es, por tanto, la de un caso de estudio sobre verificación de integridad en cadena de suministro de modelos: el repositorio incluye comandos, hashes, tamaños y el análisis del modo de fallo, pero el artefacto publicado no está validado ni se ha ejecutado nunca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-32B, base del destilado DeepSeek-R1) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits por peso); la fuente se convirtio primero a F16 |
| Idiomas soportados | Ingles (etiqueta `en` en el repo) |
| Licencia | `other`, con nombre declarado `proprietary-exclusive-movies-ltd` |
| Formato de pesos | GGUF (un unico archivo de 19.851.335.680 bytes, sha256 `10cb4a4f91ed7631f248421426e0ec722a28d3b1179095832f0b795950c8db35`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni ajuste fino en este repositorio: se trata de una conversión de formato seguida de cuantización de un modelo preexistente. El pipeline documentado es convertir los ocho shards safetensors del modelo base a un único GGUF F16 (65.535.969.280 bytes, sha256 `1cfc07d08e80ebf69cfca35cb974078f360adac5a53d2615f3b02022256d1c23`) y aplicar después `llama-quantize --max-buffer-size 256 ds32b-f16.gguf ds32b-q4km.gguf Q4_K_M`, que terminó con código 0 en 1.963 s.

La conversión se ejecutó con el commit `307ffd87481d64aea413003ac9e798669f06d4ce` de llama.cpp, empleando `CHUNK_TENSORS=1` y `--use-temp-file` porque el tensor de embeddings (1.557.135.360 bytes en bfloat16) no cabía en la máquina. El parche de troceado se validó convirtiendo phi-2 a F16 y comparando byte a byte el resultado (5.563.095.936 bytes, sha256 `73bdcdb4babfd892749e597ca94c82dea33ab8f098670efb8060422884526185`, idéntico a la salida del convertidor sin parchear). En la cuantización, la memoria anónima (`smaps_rollup` `Anonymous`) se mantuvo en 227.696 kB en las 771 muestras, lo que demuestra que el cuantizador procesó el modelo en streaming; `VmHWM` alcanzó 1.728.492 kB y `VmRSS` osciló entre 282.600 y 460.792 kB, valores que incluyen páginas mmap del fichero de 65 GB y no implican materializar el tensor completo, de 3.114.270.720 bytes en float32 en el caso de `output.weight`.

## Capacidades

- Generacion de texto y conversacion multiturno (`pipeline_tag: text-generation`, `conversational` en los tags del Hub).
- Razonamiento y resolucion de problemas matematicos y logicos, heredados del destilado de DeepSeek-R1 sobre Qwen2.5-32B.
- Generacion de codigo y tareas de programacion generales.
- Uso de etiquetas think para cadenas de razonamiento, presente en el modelo original DeepSeek-R1-Distill-Qwen-32B (no verificable en esta cuantizacion, que nunca se ha ejecutado).
- Soporte de tool calling y de agentes: no disponible como dato verificado en este repositorio.
- Capacidades multilingues: la etiqueta del repositorio es solo `en`; no se declaran idiomas adicionales.
- Vision, audio y multimodalidad: no disponibles.

## Casos de uso

- Investigacion sobre integridad de artefactos de IA: el repositorio documenta un fallo real de verificación en ingesta (un shard aceptado con un `lfs.sha256` que sus bytes no cumplen), lo que permite construir procedimientos de validación de cadena de suministro que comparen contra el hash canónico ascendente y no contra el registro propio.
- Ejecución local de inferencia en equipos con 16-24 GB de VRAM o de VRAM unificada: el GGUF Q4_K_M de 19,85 GB no cabe en una RTX 3060 de 12 GB, pero encaja en una RTX 4090 de 24 GB o en un Apple Silicon con 32 GB unificados mediante llama.cpp, si se parte de una fuente rederivada y verificada.
- Auditoría de pipelines de conversión: las mediciones de memoria anónima (`Anonymous` estable en 227.696 kB) sirven como referencia para comprobar que un cuantizador trabaja en streaming y no ofrece picos falsos por páginas mmap.
- Rederivar un GGUF fiable: los comandos, hashes y versiones de `llama.cpp` documentados permiten reproducir la conversión desde `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` y obtener un archivo Q4_K_M que compare byte a byte con el publicado, aislando el efecto del shard defectuoso.
- Base para estudios forenses de corrupción en almacenamiento: los 28.879.938 bytes divergentes concentrados en `model.layers.61.mlp.up_proj.weight` con un primer byte distinto en el offset 48.000.000 (frontera de megabyte decimal, no alineada a filas) son un patrón de referencia para detectar escrituras parciales o empalmes de reanudación.
- Confirmación práctica de que un resultado de cuantización sin verificación posterior no debe desplegarse: el propio autor niega haber ejecutado el modelo (el artefacto de 19,85 GB no cabía en el equipamiento de 1.6 GB disponibles), lo que hace de la ficha un ejemplo de lo que hay que bloquear en una puerta de calidad de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Además, no existe evidencia de ejecución: la model card declara que el archivo «no ha sido ejecutado» porque el resultado de 19.851.335.680 bytes no cabía en la memoria disponible del equipo que lo produjo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 20-22 GB con el GGUF Q4_K_M de 19,85 GB, más overhead de contexto y búferes de KV cache (no disponible como medición concreta).
- GPU recomendadas: RTX 4090/5090 (24 GB y superiores) para carga completa del archivo; A100 40/80 GB y H100/H200 para servidores; configuraciones de 2x RTX 3090 o 2x RTX 4090 para repartir el modelo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más; no en 8, 12 o 16 GB sin descarga parcial a RAM del sistema o cuantizaciones de menor bits.
- Apple Silicon: no disponible como dato medido; un equipo con 32 GB unificados debería poder cargar el archivo.
- Opciones de despliegue: llama.cpp (formato nativo, generado con este toolkit), cualquier frontend compatible con GGUF (Ollama, LM Studio, llamafile) y servidores GGUF compatibles con `endpoints_compatible` según los tags del Hub. vLLM y TGI no soportan GGUF de forma generalizada para esta arquitectura y no consta compatibilidad.
- Latencia y throughput estimados: no disponibles; no se ha ejecutado el archivo.
- Requisitos de conversión documentados: la conversión a F16 se hizo con un pico controlado mediante `CHUNK_TENSORS=1` y `--use-temp-file`; la cuantización con `--max-buffer-size 256`. El autor indica que, con 16 GB de RAM o más, se puede omitir `--max-buffer-size` para acelerar el proceso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Estado del artefacto |
|---|---|---|---|---|---|---|
| `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF` (Q4_K_M) | 32,76B | no disponible | GGUF 19,85 GB | `other` (`proprietary-exclusive-movies-ltd`) | Hugging Face, 4.326 descargas | Corrupto en un tensor: no usar sin rederivar |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B` (canónico) | 32,76B | 131.072 tokens (según model card upstream; verificar) | safetensors ~65,5 GB | MIT | Hugging Face, upstream oficial | Integridad verificada: el shard `model-00008-of-000008.safetensors` coincide con el hash canónico `1a6b6f41...` |
| `ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B` (copia intermedia) | 32,76B | no disponible | safetensors 8 shards, 65.535.737.075 B | no disponible en la información tratada | Hugging Face | Defectuoso: shard 8 con hash `edd785e4...` frente al canónico `1a6b6f41...` |

La única alternativa recomendable es el repositorio canónico `deepseek-ai/DeepSeek-R1-Distill-Qwen-32B`, ya sea en safetensors o convertido localmente a GGUF con llama.cpp. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico entre versiones.

## Limitaciones y advertencias

- Defecto de integridad declarado por el propio autor: `model-00008-of-000008.safetensors` no coincide con su `lfs.sha256` registrado; 28.879.938 bytes difieren dentro de `model.layers.61.mlp.up_proj.weight` (BF16, 27.648 x 5.120) y el primer byte divergente aparece en el offset 48.000.000, no alineado a filas. La causa candidata es una escritura parcial o un empalme de reanudación en el almacenamiento, no establecida.
- El artefacto no es una cuantización fiel de DeepSeek-R1-Distill-Qwen-32B y, según la model card, no debe usarse como tal hasta rederivarlo de una fuente verificada.
- No se ha ejecutado nunca: no hay evidencia empírica ni de generación ni de rendimiento. El autor recomienda explícitamente «ejecútelo usted mismo antes de fiarse de él».
- La verificación falló en la ingesta: un archivo con un hash que no coincide con su contenido fue aceptado en el repositorio fuente; la debilidad es de proceso, no solo de bytes.
- Licencia: `other` con nombre `proprietary-exclusive-movies-ltd`, distinta de la licencia MIT del modelo canónico upstream. No hay textos de licencia ni condiciones de uso comercial en la información disponible; debe tratarse como no apta para producción comercial sin aclaración jurídica.
- Restricciones por idioma: el repositorio declara solo `en`; el uso en castellano no está verificado y puede degradar la calidad.
- Riesgo de alucinación: no evaluado en esta cuantización; los modelos de razonamiento destilados presentan además trazas de cadena de razonamiento extensas con las etiquetas think, que consumen contexto.
- Longitud de contexto no declarada en este repositorio, lo que impide garantizar el comportamiento con secuencias largas.
- Repo con 0 me gusta y escasísima señal social frente a 4.326 descargas: conviene no inferir calidad a partir de las métricas del Hub.
- Riesgo de cadena de suministro: el nombre `proprietary-exclusive-movies-ltd` y el origen del shard corrupto en una cuenta de vídeo indican que este artefacto no es trazable a un proceso auditable; para desplegar, usar siempre el repositorio canónico de DeepSeek y verificar hashes contra el LFS legítimo.

## Enlaces

- Repositorio en Hugging Face (cuantización GGUF): https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B-GGUF
- Modelo base re-alojado por el mismo autor: https://huggingface.co/ExclusiveMoviesOfficial/DeepSeek-R1-Distill-Qwen-32B
- Modelo canónico upstream: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Repositorio de llama.cpp (commit de conversión `307ffd87481d64aea413003ac9e798669f06d4ce`): https://github.com/ggml-org/llama.cpp
- Paper de DeepSeek-R1: no disponible en la información proporcionada
- Blogs, demos y repositorios adicionales: no disponible en la información proporcionada
