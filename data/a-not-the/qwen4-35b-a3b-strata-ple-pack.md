# A-not-the/Qwen4-35B-A3B-Strata-PLE-Pack

## Resumen

Qwen4-35B-A3B-Strata-PLE-Pack es un paquete modular de acompanamiento (no un modelo completo) publicado por el usuario A-not-the para ejecutar Qwen4-35B-A3B —un modelo MoE de Qwen con 35B de parametros totales y 3B activos— sobre el motor de inferencia Strata. El paquete ocupa unos 220 MB y anade tres piezas: una gestion adaptativa por idioma de la tabla de embeddings PLE (Per-Layer N-gram Embedding) de 160.003.584 filas, un filtro de scripts extranjeros a nivel de logits y un vector de control de abliteration en F16 con escala fraccionaria de 0 a 100 por ciento.

El problema que resuelve es de eficiencia de memoria: la tabla PLE de Qwen4-35B-A3B ocupa aproximadamente 11,4 GiB en IQ4_NL y 20,3 GiB en Q8_0, y mantenerla entera en RAM desperdicia gigabytes en scripts y n-gramas que la carga de trabajo no utiliza, mientras que leer filas frias desde SSD anade latencia de E/S. El pack segmenta esa tabla en niveles caliente, templado y frio directamente en memoria, con mascaras bitmap de 19,1 MiB por idioma que se combinan mediante OR a nivel de bits.

Es relevante para quienes despliegan Qwen4-35B-A3B en perfiles linguisticos concretos (por ejemplo, codigo mas ingles mas ruso) y necesitan reducir el consumo de RAM del PLE sin renunciar a la cobertura multilingue. El pack es compatible con cualquier cuantizacion base del modelo y con cualquier shard PLE en Q4_K_XL, Q8_0 o BF16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B) con tabla PLE de n-gramas por capa; el pack en si es un conjunto de artefactos auxiliares (mascaras, bundles, filtros, vector de control) |
| Parametros totales | 35B en el modelo base (79.872 en safetensors del repo, dato no coherente con el nombre); el pack no contiene pesos del modelo |
| Parametros activos | 3B (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Compatible con GSQ-RCO-IQ3_S, GSQ-RCO-IQ3_XXS, UD-Q4_K_XL, UD-Q5_K_XL; shards PLE en Q4_K_XL, Q8_0 y BF16; niveles internos del PLE: IQ4_NL, Q5_0 (caliente), Q4_0 (templado), Q2_NL 2,5 bpw Lloyd-Max (frio) |
| Idiomas soportados | Mascaras incluidas para codigo, en, ru, de, fr, es, ja, zh; combinables entre si |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (vector de control en F16 GGUF, 157,8 KB); mascaras en `.plemask` (bitmap de 19,1 MiB); bundles en `.plebundle`/`.bin`; filtros de script en `.bin` |

## Arquitectura y entrenamiento

El pack no entrena ningun modelo: opera sobre Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos, y sobre su tabla PLE de 160.003.584 filas. La aportacion tecnica del pack es un sistema de tres niveles para el PLE: filas calientes en IQ4_NL o Q5_0, templadas en Q4_0 y frias en Q2_NL de 2,5 bits por peso con cuantizacion Lloyd-Max. Cada mascara `.plemask` es un bitmap de 19,1 MiB sobre las 160M filas; el motor fusiona varias mascaras con OR a nivel de bits y genera un fichero `.aple` cacheado en unos 40 segundos.

Los bundles `.plebundle` empaquetan los 8 heads PLE de los 2-gramas y 3-gramas frecuentes de forma contigua en RAM, de modo que entre el 40 y el 50 por ciento de las consultas se resuelven en una sola rafaga secuencial de linea de cache, con una latencia total de PLE de aproximadamente 0,2 ms. El filtro de scripts extranjeros (`--script-ban-file`, `--ban-scripts on|auto|off`) actua a nivel de logits para evitar la aparicion de caracteres CJK, kana, arabe u otros en conversaciones europeas o cirilicas de contexto largo. El vector de abliteration se convirtio desde `alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF` a F16 (39 capas, delta maximo de cuantizacion 1,21e-4) y admite escala fraccionaria suave de 0,00 a 1,00 sin reconstruir los grafos CUDA, con aislamiento de cache KV por escala. No se dispone de informacion sobre datos de entrenamiento, tokens o fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Inferencia de Qwen4-35B-A3B con seleccion adaptativa de idioma en la tabla PLE, sin E/S a SSD para las filas cubiertas por las mascaras.
- Composicion ortogonal de perfiles linguisticos: cualquier subconjunto de mascaras (codigo, en, ru, de, fr, es, ja, zh) se combina con `--ple-hot` y `--ple-warm`.
- Filtrado de scripts extranjeros a nivel de logits, con perfiles predefinidos para latin, latin+cirilico, latin+CJK+kana y latin+CJK.
- Control de abliteration con escala continua de 0 a 100 por ciento, expuesta tambien via API compatible con OpenAI (`experimental_speed_projection`) y mediante un slider en la interfaz web.
- Compatibilidad con cualquier cuantizacion base del modelo y con shards PLE en Q4_K_XL, Q8_0 y BF16.
- Configuraciones de servido listas para tres perfiles (en-ru, en-de, en-ja) en el directorio `configs/`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento del modelo base.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en un perfil bilingue concreto (por ejemplo, ingles y ruso) en un servidor con RAM limitada: las mascaras caliente y templada mantienen en memoria solo las filas PLE de esos idiomas mas el codigo, y el resto se degrada a Q2_NL, reduciendo el consumo frente a cargar los 20,3 GiB del PLE en Q8_0.
- Asistente de programacion en produccion: la mascara `ple_mask_code` cubre C, C++, CUDA, Python, JS, TS, Rust, Go, Markdown y JSON, de modo que el PLE privilegia los n-gramas de codigo y reduce la latencia de generacion en IDE y pipelines de CI/CD.
- Atencion al cliente en un unico idioma europeo: con `foreign_scripts_latin.bin` y `--ban-scripts on` se evita la fuga de caracteres CJK o cirilicos en respuestas largas, un problema frecuente en conversaciones multi-turno con contexto extenso.
- Servicio multilingue con control de contenido: el vector de abliteration con escala fraccionaria permite ajustar el grado de supresion de rechazos sin recompilar el motor ni reconstruir los grafos CUDA, util para prototipado de politicas de contenido.
- Evaluacion comparativa de cuantizaciones: el pack funciona con IQ3_S, IQ3_XXS, Q4_K_XL y Q5_K_XL, lo que permite medir el impacto de la cuantizacion base sobre la calidad manteniendo fija la configuracion del PLE.
- Investigacion sobre representaciones lexicas: los bundles de 2-gramas y 3-gramas y las mascaras por idioma permiten analizar que n-gramas contribuyen a la generacion en cada lengua y script sin descargar la tabla completa en cada experimento.
- Servido local con API compatible con OpenAI: las configuraciones de `configs/` y el parametro `experimental_speed_projection` permiten integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de latencia del subsistema PLE (aproximadamente 0,2 ms de latencia total, con el 40-50 por ciento de las consultas resueltas en una sola rafaga de linea de cache) y del tiempo de construccion de la cache `.aple` (unos 40 segundos).

## Requisitos de hardware

- El pack en si ocupa unos 220 MB en disco (el repo de Hugging Face declara 0,3 GB) y no requiere VRAM propia; la VRAM la determina el modelo base.
- Modelo base en IQ3_S: el shard 1 ocupa 15,47 GiB, por lo que se necesita al menos una GPU de 24 GB (RTX 3090, RTX 4090, A10G) para mantener pesos y cache KV en VRAM.
- El shard PLE en IQ4_NL ocupa 11,4 GiB adicionales; con la gestion adaptativa del pack solo una fraccion de esas filas reside en RAM, pero conviene prever 16-32 GB de RAM de sistema ademas de la VRAM.
- Para Q5_K_XL o Q8_0 del PLE se recomienda A100 80 GB o H100 80 GB, dado el mayor tamano de la tabla.
- Opciones de despliegue: el motor Strata (fork de code-martin sobre el upstream de Niko1221) con CUDA habilitado y geometria `q4_lite`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput del modelo completo: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PLE adaptativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strata-PLE-Pack (este) | 35B totales / 3B activos (base) | no disponible | Si, por idioma y script | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Tabla PLE completa, sin segmentacion | no disponible en la informacion | Hugging Face (Qwen) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | No | no disponible en la informacion | Hugging Face |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales / 3B activos | no disponible | No; incluye vector de abliteration de origen | no disponible en la informacion | Hugging Face |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El pack no es un modelo autonomo: sin el modelo base Qwen4-35B-A3B y el motor Strata no produce inferencia.
- Depende de un fork no oficial del motor Strata (code-martin/Strata); la compatibilidad futura con el upstream no esta garantizada.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni validacion externa.
- El dato de parametros en safetensors (79.872) no es coherente con el nombre del modelo (35B) ni con la arquitectura MoE descrita; conviene tratarlo como metadato erroneo.
- El filtrado de scripts a nivel de logits puede degradar la calidad en textos que mezclan scripts de forma legitima (por ejemplo, citas o nombres propios en otro alfabeto).
- La abliteration reduce los rechazos del modelo; su uso en produccion exige revision de contenido y puede contravenir politicas de plataformas o requisitos regulatorios.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura idiomatica oficial del modelo base en la informacion disponible.
- Aunque la licencia del pack es Apache 2.0, el uso comercial del modelo base y de los pesos derivados depende de los terminos de Qwen y de los repositorios de cuantizacion de origen, no detallados aqui.
- La informacion sobre contexto maximo, tool calling y rendimiento en benchmarks del modelo base no esta disponible.

## Enlaces

- Repositorio del pack: https://huggingface.co/A-not-the/Qwen4-35B-A3B-Strata-PLE-Pack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Origen del vector de abliteration: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Fork del motor Strata: https://github.com/code-martin/Strata
- Strata upstream: https://github.com/Niko1221/Strata
