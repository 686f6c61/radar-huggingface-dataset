# CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B Unified GSQ-RCO GGUF es un repositorio de cuantizaciones GGUF publicadas por el usuario CreeJee sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`. El repositorio agrupa 18 ficheros GGUF (3 variantes de comportamiento x 6 niveles de cuantizacion: IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S y Q3_K_XL), junto con un borrador especulativo DFlash-2, proyectores de vision `mmproj` y adaptadores LoRA en F16 independientes. El conjunto esta pensado para ejecucion local con llama.cpp, LM Studio y Ollama, con enfasis declarado en Apple Silicon y GPU de 16 a 32 GB.

Su relevancia practica es la disponibilidad de un modelo de 30B en tamanos de 10,90 GB a 14,35 GB, lo que lo hace viable en tarjetas consumer de 16 GB y en Macs de 24-32 GB de memoria unificada. El repositorio incorpora tres "tracks" con orientaciones distintas (General, Heretic y Heretic-Cyber), cuantizacion asistida por imatrix y decodificacion especulativa opcional mediante DFlash-2. La licencia declarada es Apache-2.0 y el tamano total del repositorio es de 238,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `meta-models/Muse-Glimmer-1.5-30B`; el autor no publica detalles) |
| Parametros totales | 30B segun el nombre del modelo (recuento de parametros no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible; los ejemplos de ejecucion usan `-c 8192` |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, Q3_K_XL; sidecars Q4_K (dflash), Q8_0 y BF16 (mmproj), F16 (LoRA) |
| Idiomas soportados | no disponibles (la guia del autor menciona "multilingual chat" sin concretar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; LoRA F16 en GGUF; kit `strata-kit/` packed-int4 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base: no se indican si es un transformer denso, MoE o hibrido, ni el regimen de atencion. El nombre del modelo apunta a 30.000 millones de parametros, dato que el propio repositorio advierte que no ha verificado.

Lo que si documenta el autor es el proceso de cuantizacion y empaquetado. Las cuantizaciones GSQ-RCO se auditaron en FP64 y las 72 matrices del "writer" modificadas (capas 12 a 47, `o_proj` y `down_proj`) se cuantizaron con un `Cyber-imatrix.gguf`, aplicando un suelo minimo de Q3_K en las variantes IQ2 y de Q4_K en las IQ3 y Q3_K_XL. El repositorio incluye ademas un borrador especulativo DFlash-2 (`--draft-max 7`, con hasta 1,91x de aceleracion sobre un Mac M5 Max), proyectores de vision `mmproj` en Q8_0 y BF16, adaptadores LoRA F16 para los GGUF originales de Muse-Glimmer sin modificar, y un kit experimental `strata-kit/` de tokenizador y empaquetado int4 que, segun el autor, la version Strata 0.2.42 no soporta de forma nativa para `muse-glimmer`.

## Capacidades

- Generacion de texto y conversacion multirriteraria (pipeline etiquetado como conversacional).
- Procesamiento de imagenes mediante proyectores de vision `mmproj` en Q8_0 o BF16 con llama.cpp (`--mmproj`).
- Modo de razonamiento con etiquetas think; el track General declara una reduccion del 7,7% en tokens de razonamiento de mediana.
- Uso de herramientas y function calling, segun el autor en el track Heretic-Cyber (8/8 pruebas de cyber defensivo y llamada a herramientas).
- Optimizacion para Apple Silicon con Metal, instrucciones de compilacion y pruebas sobre M5 Max.
- Decodificacion especulativa con DFlash-2 integrada en llama.cpp.
- Tres perfiles de comportamiento: General (alineamiento de seguridad estandar), Heretic (refusals "ortogonalizados", declarado 0/4 refusals de frontera en pruebas con M5 Max) y Heretic-Cyber (Heretic mas una direccion rank-1 defensiva de ciberseguridad).
- Idiomas concretos: no disponible.

## Casos de uso

- Asistente de programacion en portatil o estacion local: con la variante IQ3_S (14,28 GB) se puede ejecutar un modelo de 30B en una GPU de 24 GB y en Macs de 24-32 GB con memoria unificada usando llama.cpp o LM Studio, sin salida a la nube.
- Chat conversacional en equipos de 16 GB: las variantes IQ2_XXS (10,90 GB), IQ2_XS (11,54 GB) e IQ2_S (12,15 GB) permiten ejecutar el modelo en tarjetas de 16 GB, a costa de mayor perdida de calidad en las cuantizaciones mas agresivas.
- Analisis de imagenes en local: combinando el GGUF del track deseado con `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,06 GB) y `--mmproj` se obtiene un asistente multimodal sin dependencias de API externas.
- Ingenieria de deteccion y triaje defensivo: el track Heretic-Cyber, segun el autor, mantiene capacidades de ciberseguridad defensiva y de llamada a herramientas, orientado a tareas de seguridad ofensiva-defensiva controlada.
- Generacion creativa sin restricciones: el track Heretic elimina los refusals de frontera declarados, útil para escritura creativa y prompting abierto con investigacion.
- Despliegue de baja latencia en Mac: con DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf`, 1,88 GB) y `--draft-max 7` se alcanzan 70,26 tok/s en M5 Max, frente a 31,93-33,07 tok/s sin especulacion en IQ3_XXS.
- Integracion en CI/CD y pipelines de texto: al exponer el modelo mediante `llama-server` con API compatible con endpoints, puede consumirse desde scripts Python o herramientas de automatizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Unicos datos de rendimiento publicados por el autor:

| Metrica | Valor |
|---|---|
| IQ3_XXS, track General, Metal | 33,07 tok/s (finish: stop) |
| IQ3_XXS, track Heretic, Metal | 31,93 tok/s (finish: stop) |
| IQ3_XXS, track Heretic-Cyber, Metal | 33,01 tok/s (finish: stop) |
| LoRA F16 Heretic-Cyber, smoke test | 37,38 tok/s (ok=True, finish=stop) |
| DFlash-2, `--draft-max 7`, M5 Max | 70,26 tok/s (hasta 1,91x de speedup) |

## Requisitos de hardware

- VRAM estimada para inferencia segun los propios ficheros: 10,90 GB (IQ2_XXS), 11,54 GB (IQ2_XS), 12,15 GB (IQ2_S), 13,54 GB (IQ3_XXS), 14,28 GB (IQ3_S) y 14,35 GB (Q3_K_XL). A estos montos habria que anadir el overhead de contexto y del sidecar correspondiente (mmproj Q8_0: 2,06 GB; mmproj BF16: 3,85 GB; dflash Q4_K: 1,88 GB).
- GPU recomendada segun el autor: 24 GB como punto dulce (RTX 3090/4090, RTX 4090, Macs de 24-32 GB); 32 GB o mas para DFlash-2, vision y contexto largo.
- Cabe en GPU consumer: si, desde tarjetas de 16 GB con las variantes IQ2, y de forma comoda en 24 GB con IQ3_S o Q3_K_XL.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y cualquier runtime compatible con GGUF; el autor tambien documenta Strata 0.2.42 para `strata-kit/` (experimental).
- Latencia y throughput: 31,93-33,07 tok/s en IQ3_XXS sobre M5 Max; hasta 70,26 tok/s con DFlash-2 y `--draft-max 7`. No hay datos de latencia de primera token ni de throughput en GPU CUDA.
- Nota: el tamano del repositorio es de 238,4 GB porque contiene los 18 GGUF y los sidecars; descargar siempre con `--include` para evitar bajar todas las variantes.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar de forma cuantitativa con modelos similares; el modelo base `meta-models/Muse-Glimmer-1.5-30B` no ha sido caracterizado en la ficha. Se incluye una comparativa estructural de las variantes de este repositorio:

| Variante | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer 1.5 30B IQ2_S (General) | 30B (sin verificar) | no disponible | Apache-2.0 | Hugging Face (CreeJee) | 12,15 GB; mejor opcion en 16 GB |
| Muse-Glimmer 1.5 30B IQ3_S (General/Heretic) | 30B (sin verificar) | no disponible | Apache-2.0 | Hugging Face (CreeJee) | 14,28 GB; recomendado en 24 GB |
| Muse-Glimmer 1.5 30B Q3_K_XL (Heretic-Cyber) | 30B (sin verificar) | no disponible | Apache-2.0 | Hugging Face (CreeJee) | 14,35 GB; maximo tier del repo |

## Limitaciones y advertencias

- El autor advierte explicitamente que el recuento de parametros no esta verificado: no se debe inferir tamano de pesos ni VRAM real a partir del nombre del modelo.
- No hay informacion sobre arquitectura, contexto nativo, idiomas o datos de entrenamiento del modelo base; la evaluacion tecnica del base queda fuera de esta ficha.
- Las cuantizaciones IQ2 estan al limite de lo aceptable en calidad; el propio autor recomienda IQ3_S o Q3_K_XL para uso general y desaconseja IQ2 salvo restriccion de memoria fuerte.
- El track Heretic incluye "refusal-orthogonalization", que puede provocar respuestas no seguras o fuera de politicas de contenido; su uso en produccion requiere filtrado adicional.
- El track Heretic-Cyber aplica una direccion rank-1 defensiva de ciberseguridad; no se especifica su efecto sobre otras capacidades y puede degradar comportamientos no relacionados.
- No se pueden aplicar los LoRA F16 del repositorio de `lora/` sobre los GGUF publicados en la raiz del repositorio: ya estan fusionados y el autor lo marca como "NEVER".
- `strata-kit/` es experimental y la version Strata 0.2.42 no soporta nativamente `muse-glimmer`; requiere usar `strata_manifest.py` con cautela.
- El repositorio tiene 238,4 GB: es obligatorio usar `git clone` o `hf download` con `--include` si solo se necesita un track y un tier.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo cuantizado con suelo Q3_K/Q4_K en matrices clave, el riesgo puede ser superior al del modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento y licencias de terceros del modelo base no se documentan en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referencia citada en la model card; no se proporciona URL directa en la informacion disponible)
- Pagina de donaciones del autor: https://buymeacoffee.com/creejee
- Documentacion del kit Strata: `strata-kit/README_STRATA.md` (dentro del repositorio)
