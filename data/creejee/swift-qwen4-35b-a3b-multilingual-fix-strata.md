# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata es un paquete de pesos en formato nativo Strata (`.strata`, version `v3`) publicado por el usuario CreeJee a partir de la fusion de cuatro modelos base: `ukisai/Swift-Qwen4-35B-A3B`, `strata-engine/Qwen4-35B-A3B-Strata`, `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4 con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (denominacion A3B), orientado a tareas de texto e imagen-texto.

La particularidad del repositorio no es el modelo base, sino el formato de empaquetado: los pesos se parchean en la seccion 1 del contenedor Strata (disposicion de 16 KiB, transformada FWHT-128) y se cuantizan en una sola pasada a `S8_K` (131 proyecciones y cabeza) y `BF16` (60 proyecciones `ssm_a`/`ssm_b`), con verificacion de fidelidad coseno minima de 0,9999836 y sumas SHA-256 completas de las seis secciones. Se ofrecen tres packs (Compact-v3 de 14,21 GiB, Balanced-v3 de 23,16 GiB y Ultra de 26,15 GiB) mas tablas de embeddings por capa (PLE) en GGUF y shards opcionales de MTP, vision y bucle de razonamiento.

Su relevancia es practica: permite ejecutar un MoE de 35B en GPU de consumo (8-12 GB de VRAM con Compact-v3) descargando los expertos por PCIe y manteniendo las tablas PLE en RAM del sistema, algo que no es posible con los pesos BF16 completos (20.480.395.008 parametros en metadatos del Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) de la familia Qwen4, con proyecciones `ssm_a`/`ssm_b` y modulo de vision opcional |
| Parametros totales | 20.480.395.008 (metadatos del Hub); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (segun la denominacion A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `S8_K` (131 proyecciones y `lm_head`), `BF16` (60 proyecciones `ssm_a`/`ssm_b`), packs Compact-v3 / Balanced-v3 / Ultra 6,21 bits, PLE en `Q4` y `Q8_0` |
| Idiomas soportados | No disponible (incluye un parche "Multilingual-Fix" y etiqueta `korean`, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo), GGUF (PLE y variantes), safetensors (add-on Loop) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4 con 35B de parametros nominales y unos 3B activos, segun la nomenclatura A3B. La model card menciona proyecciones `ssm_a` y `ssm_b` entre los pesos parcheados, lo que sugiere componentes de tipo espacio de estados (SSM) o hibridos, aunque no se documenta la arquitectura completa. El repositorio incluye un shard de torre de vision (`Qwen4-35B-A3B-Vision.strata`, 851,8 MiB) y un add-on de bucle de razonamiento en tiempo de prueba (`Qwen4-35B-A3B-Loop.safetensors`, 140,5 MiB), ademas de dos drafters MTP para decodificacion especulativa de 357,8 MiB cada uno.

No se publican datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de fusion y cuantizacion: la seccion 1 del contenedor Strata se parchea desde BF16 puro con el parche `langleak-fix` de Baguvics (`scale=1.0`, 190 pesos de tronco) y el parche `Multilingual-Fix v3.2` de LPFchan (`rank=37`, `scale=0.80`, aplicado a `lm_head`), con redondeo en una sola pasada a `S8_K` y `BF16`. La verificacion pre-escritura reporta fidelidad coseno FWHT-128 minima de 0,9999836 y `lm_head` de 0,999422, con validacion SHA-256 de las seis secciones en los tres packs.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con activacion dispersa de aproximadamente 3B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante el shard de vision opcional.
- Decodificacion especulativa con drafters MTP (dos variantes: estandar y `ptq-e45bb9529f2e`).
- Bucle de razonamiento en tiempo de prueba opcional mediante el add-on `Loop.safetensors`.
- Soporte multilingue reforzado por el parche `Multilingual-Fix` y el parche `langleak-fix`, con etiqueta `korean` explicita.
- Ejecucion con presupuesto de VRAM reducido mediante tablas de embeddings por capa (PLE) en RAM del sistema y descarga de expertos por PCIe.
- Gestion de cache KV con opciones `--kv int8` y `--kv-resident` en Strata 0.2.26+.
- Compatibilidad con GGUF en Strata 0.2.29+, incluyendo la posibilidad de cargar los expertos MoE destilados originales de UkisAI Swift (`GSQ-RCO` o `Unsloth Dynamic`).

## Casos de uso

- Inferencia local en GPU de consumo: con el pack Compact-v3 (14,21 GiB) y PLE-Q4 (10,73 GiB en RAM) se puede servir un MoE de 35B en tarjetas de 8-12 GB de VRAM, descargando expertos por PCIe y manteniendo las tablas de embeddings en memoria del sistema.
- Asistentes multimodales de escritorio: el shard de vision de 851,8 MiB permite procesar imagenes junto a texto en un flujo local sin depender de API externas, usando el pack Balanced-v3 en GPU de 16-24 GB.
- Razonamiento multi-paso con latencia reducida: los drafters MTP de 357,8 MiB habilitan decodificacion especulativa, util en tareas de codigo y analisis donde la longitud de salida es alta.
- Despliegue en servidores con 32+ GB de VRAM: el pack Ultra (26,15 GiB, 6,21 bits) junto con PLE-Q8_0 (20,27 GiB en RAM) y `--kv int8 --kv-resident` permite mantener el modelo completo y el drafter MTP en VRAM.
- Flujos multilingues con foco en coreano: el parche `Multilingual-Fix v3.2` sobre `lm_head` y el `langleak-fix` estan orientados a corregir degradaciones de idioma, adecuado para atencion al cliente o traduccion en produccion.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta fidelidad coseno FWHT-128 y SHA-256 por seccion, lo que lo convierte en un banco de pruebas reproducible para comparar `S8_K`, `BF16`, Compact-v3, Balanced-v3 y Ultra.
- Integracion en pipelines de investigacion sobre MoE dispersos: la separacion entre tronco parcheado (seccion 1) y expertos QAT con prefetch predictivo (seccion 4) permite estudiar el impacto de cada componente por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (coseno FWHT-128 minimo de 0,9999836, `lm_head` de 0,999422) y validacion de integridad SHA-256 (6/6 secciones en los tres packs), no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: 8-12 GB con Compact-v3 (14,21 GiB) y PLE-Q4 (10,73 GiB en RAM); 16-24 GB con Balanced-v3 (23,16 GiB); 24-32+ GB con Ultra (26,15 GiB) y PLE-Q8_0 (20,27 GiB en RAM).
- RAM del sistema: 16+ GB con Compact-v3 y PLE-Q4; 32+ GB con Balanced-v3; 48-64+ GB con Ultra y PLE-Q8_0.
- GPU recomendadas: RTX 4090 o similar de 24 GB para Balanced-v3 o Ultra con offload en frio de expertos; GPU de 32+ GB (A100 40 GB, H100, RTX 6000 Ada) para Ultra completo con `--kv int8 --kv-resident`; tarjetas de 8-12 GB para Compact-v3 con streaming de expertos por PCIe.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Compact-v3 y en 16-24 GB con Balanced-v3 o Ultra.
- Opciones de despliegue: motor Strata 0.2.26+ (soporte `--kv-resident`) y 0.2.29+ (soporte GGUF); los shards PLE se distribuyen en GGUF; el add-on Loop en safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que los drafters MTP aceleran la decodificacion y que los expertos se transmiten por PCIe en configuraciones de VRAM reducida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata | 20,48B (35B-A3B nominal) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, formato `.strata` v3 y GGUF (PLE) |
| ukisai/Swift-Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| strata-engine/Qwen4-35B-A3B-Strata | 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (adaptador base) |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | No disponible | Hugging Face (adaptador base) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria. Las diferencias documentadas son de formato y empaquetado: este repositorio integra los cuatro modelos base en packs `.strata` v3 con cuantizacion verificada y tablas PLE separadas.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- La longitud de contexto no esta documentada; el uso de `--kv int8` y `--kv-resident` sugiere que el contexto largo es un caso de uso previsto, pero sin cifras.
- La lista de idiomas soportados no esta disponible; las etiquetas `korean` y `multilingual-fix` indican foco en coreano y correccion multilingue, no cobertura verificada.
- El formato `.strata` v3 es propietario del motor Strata; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El repositorio ocupa 103,3 GB en total; es necesario descargar solo los ficheros necesarios mediante `--include`.
- Los shards de vision, MTP y Loop son opcionales y su ausencia degrada las capacidades multimodales y de velocidad, pero no impide la inferencia de texto.
- La licencia Apache 2.0 permite uso comercial, pero los modelos base y adaptadores fusionados pueden tener condiciones adicionales no documentadas en esta ficha.
- El proceso de cuantizacion en una sola pasada a `S8_K` introduce una perdida minima medida por coseno (0,9999836), pero no se ha evaluado su impacto en tareas generativas.
- Riesgo de alucinacion y sesgos: no documentados en la model card; al ser una fusion de adaptadores LoRA de terceros, no hay evaluacion de seguridad publicada.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Repositorio Strata: https://github.com/Niko1221/Strata
- Modelo base ukisai/Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base strata-engine/Qwen4-35B-A3B-Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Adaptador Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante MLX/Splash oQ3e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante MLX/Splash 4bit: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante MLX/Splash oQ6e-mtp: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
