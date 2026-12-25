# hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Qwen4-35B-A3B-Multilingual-Fix-Basalt es una publicación comunitaria de cuantización e instrumentación del modelo Qwen4-35B-A3B de Qwen, distribuida por el usuario hotdogs bajo licencia Apache 2.0. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado en formato Basalt que aplica una corrección multilingüe (LoRA de rango 37 fusionada sobre la capa de salida) y cuantiza el checkpoint BF16 original a IQ4_XS preservando un mapa de tipos de alta precisión.

El paquete incluye el bloque de decodificación especulativa DFlash2, cabeceras MTP (multi-token prediction) incrustadas, visión en BF16 y una tabla n-gram PLE en Q8_0. El repo ocupa 45,9 GB y contiene un único fichero Basalt de 42,767 GiB. Por nomenclatura del modelo base, se trata de una arquitectura MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos, orientada a generación de texto y visión.

Su relevancia es de nicho: es un artefacto experimental para probar cuantización IQ4_XS y decodificación especulativa sobre Qwen4, no una versión oficial ni con validación de calidad en GPU según el propio autor. Es una alternativa de menor huella de memoria que el checkpoint BF16, con un formato de ejecución propio (Basalt) distinto de llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (inferido del nombre Qwen4-35B-A3B; sin detalle en la model card) |
| Parametros totales | 35B (por nombre del modelo base; no confirmado en la model card) |
| Parametros activos | No disponible (A3B sugiere ~3B activos; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (objetivo), con capa de precisión superior: 301 Q8_0, 31 Q4_K, 37 Q5_K, 9 Q6_K, 58 BF16 y 335 F32; salida en Q8_0; tabla n-gram PLE Q8_0 |
| Idiomas soportados | No disponibles (incluye "Multilingual Fix", sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, 42,767 GiB); etiquetado también como GGUF/quantized |
| Libreria | basalt |
| Pipeline | text-generation (con vision) |
| Tamaño del repo | 45,9 GB |
| SHA-256 del fichero | `684bbd5b6403fac3db7fc4a4fc74ed3ac8499cd5b5a107d80c0ca223375016bd` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B en BF16, una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y ~3.000 millones activos según la nomenclatura del checkpoint, aunque la model card no detalla número de capas, expertos, dimensión de atención ni longitud de contexto. No se indica ningún entrenamiento adicional sobre el modelo base.

Sobre ese checkpoint se aplica únicamente una LoRA "Multilingual Fix v3.2" de rango 37, alpha 37, escala 1.0, dirigida a `output.weight`, cuyo resultado se cuantiza a Q8_0. No se incluye LowDrift ni la LoRA Filmmaker. La cuantización IQ4_XS se realiza mediante `llama-quantize` estándar partiendo de BF16 (no de un fichero GSQ-RCO IQ3_XXS), usando la asignación de precisión antigua como piso: 140 tensores de bajo bit (IQ1/IQ2/IQ3) se cuantizan una única vez de BF16 a IQ4_XS y se conserva el mapa de alta precisión (301 Q8_0, 31 Q4_K, 37 Q5_K, 9 Q6_K, 58 BF16, 335 F32). Se añade una sección DFlash2 para decodificación especulativa, MTP incrustado, visión en BF16 y una tabla n-gram PLE en Q8_0 (~20,3 GiB). El paquete final contiene 18 secciones y 1.022 tensores verificados sin diferencias en la conversión.

## Capacidades

- Generación de texto multilingüe, con una corrección específica sobre la capa de salida para mejorar el comportamiento multilingüe respecto al base.
- Procesamiento de visión: incorpora cabeceras de visión en BF16 activables con `--vision dynamic`.
- Decodificación especulativa mediante DFlash2 (por defecto) o MTP, seleccionables en tiempo de ejecución.
- Predicción multi-token (MTP) incrustada como drafter alternativo.
- Tabla n-gram PLE en Q8_0, fijable en RAM para reducir accesos a disco.
- Cuantización K/V a int8 mediante `--kv int8`.
- No se documenta soporte explícito de tool calling, function calling ni flujos de agentes.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación experimental de cuantización IQ4_XS: permite medir en local la degradación de calidad frente a BF16 en un MoE de 35B sin disponer de 70 GB de VRAM.
- Despliegue en servidor con memoria limitada: el fichero de 42,767 GiB cabe en una A100 80 GB o H100 80 GB con margen para la caché KV y la tabla PLE.
- Pruebas de decodificación especulativa: el binario `basalt serve` permite comparar DFlash2 frente a MTP con `--drafter mtp` o desactivarla con `--spec 0`.
- Servicios multilingües en castellano y otros idiomas: la LoRA Multilingual Fix sobre la capa de salida busca corregir sesgos de idioma del checkpoint base, aunque no hay evaluación publicada.
- Pipelines con entrada de imagen: la sección de visión en BF16 permite extraer descripciones o responder preguntas sobre imágenes junto a texto.
- Investigación en cuantización selectiva: el mapa de 140 tensores IQ4_XS frente a 301 Q8_0 y 335 F32 es un caso útil para estudiar qué capas toleran baja precisión en un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se ejecutó ningún benchmark de throughput, calidad ni bucles en GPU (el host de conversión es CPU-only).

## Requisitos de hardware

- Peso del fichero: 42,767 GiB (45,9 GB en repositorio), más la caché KV en int8 y márgenes de trabajo.
- VRAM recomendada: 80 GB (A100 80 GB, H100 80 GB, H200) para cargar el peso y dejar espacio a la tabla PLE y la caché KV.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin offload a RAM/CPU.
- Con `--ple-io ram` se puede fijar la tabla n-gram Q8_0 (~20,3 GiB) en RAM del sistema, lo que reduce la necesidad de VRAM pero exige al menos ~32-64 GB de memoria del host.
- Opciones de despliegue: `bin/basalt serve <fichero>.basalt`, con flags `--kv int8`, `--vision dynamic`, `--drafter mtp`, `--spec 0` y `--ple-io ram`.
- Latencia y throughput: no disponible; el autor no publicó medidas en GPU.
- Compatibilidad: el formato Basalt no es directamente consumible por llama.cpp, vLLM, Ollama ni TGI según la información disponible; requiere el runtime `basalt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, base) | 35B totales, ~3B activos (por nombre) | No disponible | BF16 | Apache 2.0 | Safetensors / Qwen |
| Esta ficha (Multilingual Fix Basalt IQ4_XS) | 35B totales, ~3B activos | No disponible | IQ4_XS con mapa de alta precisión | Apache 2.0 | Basalt / `basalt` |
| Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt | 35B totales | No disponible | GSQ-RCO IQ3_XXS | Apache 2.0 (según etiqueta del repo hermano) | Basalt / `basalt` |

La diferencia clave frente al base es la cuantización a IQ4_XS y la LoRA multilingüe; frente a la variante GSQ-RCO IQ3_XXS, esta versión usa IQ4_XS estándar y por tanto menor compresión nominal a cambio de mayor precisión en los tensores objetivo.

## Limitaciones y advertencias

- Paquete no oficial: la model card declara "Unofficial community pack; not affiliated with or endorsed by upstream authors". No procede de Qwen ni de ISTA.
- No es una cuantización GSQ-RCO: el autor lo indica de forma explícita. No debe confundirse con el repositorio hermano IQ3_XXS.
- Sin evaluación publicada: cero benchmarks de calidad, latencia o throughput; no hay garantía de que la LoRA Multilingual Fix no degrade otros idiomas o tareas.
- Sin lista de idiomas soportados ni datos del dataset de la LoRA; la "corrección" multilingüe no está documentada en extensión ni en métricas.
- Riesgo de alucinación inherente a la generación de texto; sin datos de mitigación ni de entrenamiento de alineamiento en esta model card.
- Requiere el runtime `basalt`, poco habitual, y un fichero de 42,767 GiB, lo que limita el despliegue a entornos con al menos 80 GB de VRAM o configuración híbrida GPU/RAM.
- La cuantización IQ4_XS puede afectar a idiomas de baja representación, dado que la corrección multilingüe se aplica sobre una capa de salida ya cuantizada a Q8_0.
- No se documenta soporte de tool calling ni agentes, por lo que no es adecuado como modelo de orquestación sin validación previa.
- Licencia Apache 2.0: uso comercial permitido, con obligación de atribución y conservación del aviso de licencia; el autor del empaquetado no ofrece garantías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hotdogs/Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Repositorio hermano GSQ-RCO IQ3_XXS: https://huggingface.co/hotdogs/Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentación incluida en el repo: `IQ4_XS.md` y `DFlash2.md` (rutas relativas dentro del repositorio; no se proporciona URL directa).
- No se han encontrado en la búsqueda web papers, blogs ni demos adicionales.
