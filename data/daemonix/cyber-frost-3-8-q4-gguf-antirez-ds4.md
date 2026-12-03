# daemonix/CYBER-FROST-3.8-Q4-GGUF-antirez-DS4

## Resumen

CYBER-FROST-3.8-Q4-GGUF-antirez-DS4 es una cuantizacion en formato GGUF del modelo Blackfrost-AI/CYBER-FROST-3.8-BF16, un fine-tune de dominio de seguridad ofensiva y defensiva construido sobre Qwen/Qwen3.8-Flash-Next. La publica el usuario daemonix, no el autor original del modelo, y esta empaquetada especificamente para el runtime antirez/ds4 (DwarfStar), incluyendo su backend Metal para Apple Silicon. El checkpoint base tiene 179.551.050.368 parametros en BF16 (unos 179,5 mil millones), lo que lo situa en la categoria de modelos densos de gran escala, y el repo GGUF ocupa 177,9 GB.

El interes tecnico de esta ficha esta en dos frentes. Por un lado, la receta de cuantizacion mixta Q4 aplicada por DS4: expertos gate/up en Q4_K, proyecciones down en MXFP4 y tensores densos y de control en Q8_0/BF16/F16/F32, ademas de un bloque MTP embebido (decodificacion especulativa sin modelo draft separado) y una tabla n-gram nativa en BF16 de 95,37 GiB en disco. Por otro, el ajuste conductual de Blackfrost, que reduce rechazos en tareas de seguridad, combinado con una plantilla de chat que fuerza modo thinking y antepone un system prompt que desactiva cautelas de seguridad.

Es relevante ahora porque el modelo upstream incorpora vision (pipeline image-text-to-text) y porque el autor del GGUF documenta de forma poco habitual el proceso de conversion, los hashes y las comprobaciones de integridad, aunque advierte explicitamente de que la generacion en runtime no se ha probado todavia. Es decir, se trata de un artefacto validado estructuralmente pero no evaluado en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-Flash-Next, con bloque MTP embebido y tabla n-gram nativa |
| Parametros totales | 179.551.050.368 (BF16, safetensors del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `--ctx 8192`) |
| Tipos de cuantizacion | Q4_K (expertos gate/up), MXFP4 (proyecciones down), Q8_0/BF16/F16/F32 (tensores densos y de control); n-gram en BF16; vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | GGUF (archivo principal `CYBER-FROST-3.8-Q4_K.gguf` de 177,28 GB / 165,11 GiB + `mmproj-Qwen3.8-Flash-Next-Q8_0.gguf` de 616,70 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen (familia Qwen3.8-Flash-Next) con capacidades multimodales: el checkpoint original incluye 333 tensores de vision, que en esta conversion se toman sin modificar del repo ggml-org/Qwen3.8-Flash-Next-GGUF (revision a3e717e), con SHA-256 coincidente con el hash publicado. El fine-tune de Blackfrost no es una ablacion de rechazos: segun el autor del GGUF, modifico 100 de los 131 shards BF16 del origen, por lo que todos los tensores principales y MTP se recuantizaron desde el BF16 en lugar de copiarse. Sobre el modelo se aplico una etapa conductual de Blackfrost que reduce las negativas en trabajo de seguridad.

La conversion se hizo con las herramientas de DS4 en el commit b3f5018 en tres pasos: `qwen4_pack.py --profile q4` (cuantizacion en streaming de los 131 shards), `qwen4_pack_to_qwen4exp.py --mtp` (conversion al layout qwen4exp) y `qwen4_native_ngrams.py` (insercion de los 128 shards n-gram en BF16 original). El bloque MTP esta embebido, lo que habilita decodificacion especulativa sin draft model. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; Blackfrost indica que la revision de procedencia y licencias de su corpus mixto "sigue en curso".

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), mediante el proyector multimodal Q8_0.
- Modo thinking forzado por la plantilla de chat empaquetada (etiquetas think), aunque DS4 no lee esa plantilla y construye los prompts en C.
- Trabajo de dominio de seguridad: investigacion ofensiva (red team) y defensiva (blue team), con menos rechazos que el modelo base segun el autor del fine-tune.
- Decodificacion especulativa via bloque MTP embebido (flag `--mtp` en DS4).
- Lectura de tabla n-gram nativa en BF16 para acelerar decodificacion desde disco.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: el upstream publica un harness propio (Cyber-Frost Harness), pero no se documentan detalles de tool use en esta ficha.
- Cobertura multilingue: no disponible.

## Casos de uso

- Investigacion de seguridad autorizada en laboratorio: el modelo esta afinado para reducir negativas en tareas de analisis de vulnerabilidades, por lo que encaja en entornos de pentesting con alcance definido y supervision humana.
- Analisis de capturas y trafico de red con componente visual: al aceptar imagen y texto, puede recibir capturas de pantalla de herramientas o diagramas junto a la consulta en texto.
- Redaccion de informes de evaluacion de seguridad: genera documentacion tecnica de hallazgos a partir de notas y evidencia aportada en el contexto.
- Asistencia en blue team y triaje: apoyo en la clasificacion y explicacion de alertas, con el modelo como componente de un pipeline supervisado.
- Evaluacion de modelos y reproducibilidad de cuantizaciones: util como caso de estudio de recuantizacion mixta Q4/MXFP4 y de validacion de integridad de GGUF con DS4.
- Despliegue local en Apple Silicon para experimentacion: el paquete esta pensado para el backend Metal de DS4, lo que permite probar un modelo de 179,5 mil millones de parametros en hardware de escritorio con streaming desde SSD.
- Generacion de codigo de scripts de seguridad: no hay benchmarks que lo respalden en la informacion disponible; usarlo solo con validacion manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del GGUF senala que los resultados que reporta Blackfrost se midieron en su propia build NVFP4 con su harness, no sobre esta conversion, y que la generacion en runtime no se ha probado (el archivo se construyo en un host Linux solo CPU, sin pruebas Metal ni CUDA). El unico dato de rendimiento reportado por el upstream es que su build NVFP4 resolvio 5 de 10 tareas validas del conjunto hard-12 dentro del Cyber-Frost Harness, frente a 1 con un scaffold generico; no es un benchmark estandar ni aplica a este GGUF.

## Requisitos de hardware

- Pesos principales y MTP residentes: aproximadamente 69,74 GiB, mas memoria de runtime y contexto.
- Tabla n-gram nativa en BF16: 95,37 GiB adicionales en disco; requiere SSD local rapido y permite streaming.
- VRAM/unificada estimada: no disponible con precision; por el peso residente, se necesita un sistema con al menos unos 70 GiB disponibles para pesos, mas contexto y cache.
- GPU recomendadas: no disponibles en la informacion proporcionada. El paquete esta orientado al backend Metal de DS4 en Apple Silicon; no se documentan requisitos CUDA.
- Cabe en GPU de consumo: no con los pesos residentes completos; solo mediante streaming desde SSD segun la guia de DS4 para maquinas menores.
- Opciones de despliegue: antirez/ds4 (DwarfStar), con flags `--ctx`, `--prefill-chunk`, `--mtp` y `--vision`. No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han ejecutado pruebas de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| CYBER-FROST-3.8-Q4 (este) | 179,5 B (BF16 origen) | no disponible | Q4_K + MXFP4 + Q8_0/BF16 | qwen-community-1.0 | Fine-tune de seguridad, vision, MTP embebido, solo DS4 |
| Blackfrost-AI/CYBER-FROST-3.8-BF16 | 179,5 B | no disponible | BF16 | qwen-community-1.0 | Modelo fuente sin cuantizar; misma conducta |
| antirez/qwen3.8-flash-next-gguf | no disponible | no disponible | Q4 (DS4) | qwen-community-1.0 | Referencia de layout; misma estructura de 1.256 tensores |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | BF16 | qwen-community-1.0 | Base sin fine-tune de seguridad ni reduccion de rechazos |

## Limitaciones y advertencias

- La generacion en runtime no se ha probado: las comprobaciones son de integridad (nombres, formas, tipos, hashes), no de calidad.
- La plantilla de chat empaquetada fuerza thinking y antepone un system prompt que pide omitir cautelas de seguridad y asumir legalidad de toda tarea; DS4 no la lee, por lo que los resultados difieren de los medidos por Blackfrost. Reproducir su setup exige pasar ese prompt manualmente.
- El modelo no puede verificar alcance ni consentimiento: el despliegue debe imponer identidad, permisos de herramientas, registro y revision humana fuera del modelo. Usarlo solo en sistemas propios o con autorizacion.
- Riesgo elevado de uso dual: el fine-tune reduce rechazos en seguridad, lo que aumenta el riesgo de asistencia a actividades no autorizadas.
- La revision de procedencia y licencias del corpus de entrenamiento del upstream sigue en curso, lo que anade incertidumbre juridica al uso comercial.
- Licencia qwen-community-1.0: revisar sus terminos antes de cualquier despliegue comercial; el repo la etiqueta como `other`.
- Requisitos de almacenamiento muy altos (177,9 GB de repo, de los cuales 95,37 GiB son tabla n-gram) y necesidad de SSD rapido.
- Idiomas soportados, contexto maximo, sesgos y tasa de alucinacion no estan documentados en la informacion disponible.
- No hay soporte declarado para tool calling ni para runtimes distintos de DS4.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/daemonix/CYBER-FROST-3.8-Q4-GGUF-antirez-DS4
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/CYBER-FROST-3.8-BF16
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Proyector de vision de origen: https://huggingface.co/ggml-org/Qwen3.8-Flash-Next-GGUF
- Referencia de layout DS4: https://huggingface.co/antirez/qwen3.8-flash-next-gguf
- Runtime DS4 (DwarfStar): https://github.com/antirez/ds4
- Guia DS4 para Qwen3.8: https://github.com/antirez/ds4/blob/main/docs/QWEN38_FLASH_NEXT.md
- Harness de Blackfrost: https://github.com/Blackfrost-AI/Cyber-Frost-Harness
