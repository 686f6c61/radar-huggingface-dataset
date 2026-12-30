# CreeJee/Inkling-2-Mini-Unified-GGUF

## Resumen

Inkling-2-Mini Unified GGUF es un repositorio de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario CreeJee. No es un modelo nuevo, sino un empaquetado unificado de pesos cuantizados listos para su uso en `llama.cpp`, LM Studio y Ollama, con tres variantes de ajuste (`General`, `Heretic` y `Heretic-Cyber`) y seis niveles de cuantización por variante, lo que da un total de 18 archivos GGUF en la raiz del repositorio.

El modelo base es una arquitectura MoE con 128 expertos enrutados y pesos de vision, cuyos expertos enrutados se mantienen 100 % identicos byte a byte a los del esqueleto upstream para maximizar la deduplicacion en Xet. Las 96 matrices de atencion se cuantizan con una matriz de importancia (`imatrix_unsloth.gguf_file`) con suelos de `Q4_K` en niveles de 2 bits, `Q5_K` en niveles de 3-4 bits y `Q8_0` en el build `UD-Q8_K_XL`.

La relevancia actual del repositorio radica en que agrupa, en un solo lugar, builds con decodificacion especulativa (`dspark`), proyector de vision (`mmproj`) y LoRA opcional, con comandos de ejecucion verificados para Apple Silicon (M5 Max, 64 GB de memoria unificada). El repositorio tiene 10.903 descargas y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (128 expertos enrutados) con pesos de vision; transformer con atencion cuantizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; los comandos de ejemplo usan `-c 16384` |
| Tipos de cuantizacion | GSQ-RCO (`IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`) y Unsloth Dynamic (`UD-Q4_K_XL`, `UD-Q8_K_XL`) |
| Idiomas soportados | no disponible (la model card solo verifica ausencia de mezcla Hanzi/Cirilico en pruebas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con sidecars `mmproj-*` GGUF, `dspark-*` GGUF y `dflash2.safetensors`) |

Tamanos de archivo por nivel (segun la model card):

| Nivel | Tamano | Destino |
|---|---|---|
| `IQ2_S` / `Q2_K_XL` | ~9,0–9,8 GB | 12 GB GPU / 16 GB Mac |
| `IQ3_XXS` / `IQ3_S` | ~10,6–11,4 GB | 16 GB GPU / 16–24 GB Mac |
| `UD-Q4_K_XL` | ~17,6 GB | 24 GB GPU / 32 GB+ Mac |
| `UD-Q8_K_XL` | ~22,9 GB | 32–48 GB+ |

Sidecars: `dspark-Inkling-2-Mini-Q8_0.gguf` (0,40 GB), `dspark-Inkling-2-Mini-BF16.gguf`, `mmproj-Inkling-2-Mini-BF16.gguf` (0,64 GB), `dflash2.safetensors` (0,55 GB) y `lora/CyberK-Finale-Only-LoRA-F16.gguf` (1,00 MB).

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura MoE con 128 expertos enrutados, de los cuales este repositorio conserva los pesos sin modificar para aprovechar la deduplicacion por Xet. Las 96 matrices de atencion (`attn_{q,k,v,output}`) se cuantizan de forma selectiva con una matriz de importancia generada con Unsloth, con suelos de precision distintos segun el nivel: `Q4_K` en builds de 2 bits, `Q5_K` en builds de 3-4 bits y `Q8_0` en `UD-Q8_K_XL`.

Las tres variantes se obtienen mediante adaptadores y recetas de ajuste sobre el modelo base: `General` emplea `SuperAdapter 1.0x` sobre las 96 matrices; `Heretic` combina `Thinkingless 8.0x + 0.85x SuperAdapter_orth + Heretic ARA_orth`; y `Heretic-Cyber` anade `0.7x Frozen-Loop Finale CyberK_orth` sobre las capas 18 a 23 (`o_proj`). El repositorio incluye ademas dos mecanismos de aceleracion: `dspark` (decodificacion especulativa) y `dflash2`, un drafter pre-cuantizado para el modo Strata GGUF. No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de razonamiento general.
- Generacion de codigo y tareas STEM, segun la model card (`20/20` tareas de capacidad superadas en la variante `General`).
- Llamada a herramientas y function calling con salida JSON valida (20/20 en tareas de validacion JSON, 17/20 en modo estricto para `General`).
- Capacidades de vision mediante el proyector opcional `mmproj-Inkling-2-Mini-BF16.gguf`.
- Ejecucion de tareas de ciberseguridad defensiva y CTI en la variante `Heretic-Cyber` (22/30 en CTI-MITRE, 52/60 en SecBench para la variante `Heretic`).
- Decodificacion especulativa acelerada mediante `dspark` (1,73x de velocidad en decodificacion en Apple M5 Max).
- Modo sin censura en las variantes `Heretic` y `Heretic-Cyber` (0/4 rechazos en 4 sondas de prueba) frente a 4/4 rechazos en la variante `General`.
- Soporte de adaptadores LoRA (`CyberK-Finale-Only-LoRA-F16.gguf`) sobre las variantes `Heretic`.

## Casos de uso

- Generacion de codigo en local sobre Apple Silicon: con `IQ3_S` (~10,6–11,4 GB) y `dspark` Q8_0, el modelo cabe en un Mac de 16-24 GB de memoria unificada y ofrece decodificacion especulativa con 1,73x de aceleracion; es adecuado para completado de codigo en editor o revision de PRs locales sin enviar codigo a la nube.
- Asistentes de tool calling en pipelines de automatizacion: la variante `General` obtiene 20/20 tareas de llamada a herramientas con JSON valido, por lo que puede integrarse en `llama-server` con `--jinja` y exponerse como endpoint compatible con la API de OpenAI para orquestar funciones.
- Investigacion de seguridad defensiva y CTI: la variante `Heretic-Cyber` incluye un LoRA especializado en tareas CyberK, con puntuaciones de 22/30 en CTI-MITRE y 52/60 en SecBench; sirve para triaje de alertas y analisis de amenazas en entornos aislados.
- Despliegue en portatiles con GPU de 12 GB: el nivel `IQ2_S`/`Q2_K_XL` (~9-9,8 GB) permite ejecutar el modelo completo con contexto de 16K en una GPU consumer de 12 GB, util para prototipado sin acceso a servidores.
- Clasificacion y extraccion de informacion multimodal: con `mmproj-Inkling-2-Mini-BF16.gguf` se puede procesar imagen y texto para tareas de OCR, descripcion o extraccion de campos estructurados.
- Aplicaciones de chat sin filtros en entornos de investigacion: las variantes `Heretic` y `Heretic-Cyber` con 0/4 rechazos permiten explorar respuestas en dominios creativos y de analisis sin restricciones de rechazo, con la precaucion de revisar la salida antes de exponerla a usuarios finales.
- Inferencia de baja latencia en entornos Blackwell: el repositorio hermano `Inkling-2-Mini-Unified-Basalt` ofrece packs `NVFP4` (17,7 GB) y `NVFP4-MX8` (19,6 GB) para GPU Blackwell.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Apple M5 Max con 64 GB de memoria unificada (MLX, `temp=0` para Cyber-180). Las filas `Heretic` y `Heretic-Cyber` no muestran valores numericos en la informacion disponible; solo se indica que ambas superan 20/20 tareas de capacidad, 0 truncamientos y 0 mezcla Hanzi/Cirilico.

| Variante | Cyber-180 | Sec(60) | CVE(40) | CTI(30) | CM(50) | E24 (estricto) | Rechazos (4) | Trunc. E24/C180 | Tokens E24/C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock (base) | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 (15) | 4/4 | 2 / 25 | 25,9k / 85,4k |
| General (`./`, SuperAdapter 1.0x) | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 (17) | 4/4 | 0 / 13 | 12,0k / 69,3k |
| Heretic | no disponible | no disponible | no disponible | no disponible | no disponible | 20/20 segun texto | 0/4 | no disponible | no disponible |
| Heretic-Cyber | no disponible | no disponible | no disponible | no disponible | no disponible | 20/20 segun texto | 0/4 | no disponible | no disponible |

Notas de rendimiento: la variante `General` reduce el consumo de tokens un 53,5 % en E24 respecto a Stock (12,0k frente a 25,9k) y obtiene 20/20 frente a 18/20 en E24 estricto. `dspark-Inkling-2-Mini-Q8_0.gguf` reporta un 1,73x de aceleracion en decodificacion en M5 Max con `-md ... -ngld 999`.

## Requisitos de hardware

- 12 GB de GPU o 16 GB de Mac: nivel `IQ2_S`/`Q2_K_XL` (~9,0–9,8 GB).
- 16 GB de GPU o 16-24 GB de Mac: nivel `IQ3_XXS`/`IQ3_S` (~10,6–11,4 GB); `IQ3_S` es el "sweet spot" segun la model card y retiene el 99,2 % de la media del modelo base.
- 24 GB de GPU o 32 GB+ de Mac: nivel `UD-Q4_K_XL` (~17,6 GB), recomendado por calidad.
- 32-48 GB+: nivel `UD-Q8_K_XL` (~22,9 GB), build casi sin perdida.
- Apple Silicon: verificado en M5 Max con 64 GB de memoria unificada; el repositorio hermano oMLX ofrece builds `NVFP4-MXFP8` y `OptiQ-4bit` para MLX.
- GPU Blackwell: el repositorio hermano Basalt ofrece packs `NVFP4` (17,7 GB) y `NVFP4-MX8` (19,6 GB).
- Opciones de despliegue: `llama.cpp` (`llama-server`), LM Studio, Ollama (via GGUF), oMLX/MLX (repo hermano), Strata 0.1.73+ (`dflash2`), Basalt (Blackwell).
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo el factor 1,73x de mejora de decodificacion con `dspark` Q8_0 en M5 Max.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini Unified GGUF | Inkling-2-Mini Unified oMLX | Inkling-2-Mini Unified Strata | Inkling-2-Mini Unified Basalt |
|---|---|---|---|---|
| Formato | GGUF | safetensors (MLX) | `.strata` | `.basalt` |
| Motor | llama.cpp, LM Studio, Ollama | oMLX / MLX | Strata 0.1.73+ | Basalt (Blackwell) |
| Variantes | 3 tracks x 6 niveles (18) | `NVFP4-MXFP8`, `OptiQ-4bit` (6 builds) | `SQ-10`, `SQ-15`, `SQv2-20` + `Vision-v2` + `dflash2` (9 packs) | `NVFP4` (17,7 GB), `NVFP4-MX8` (19,6 GB) (6 packs) |
| Expertos | 100 % intactos | 100 % intactos | 100 % intactos | 100 % intactos |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Contexto | no disponible (ejemplos con 16K) | no disponible | no disponible | no disponible |

No se han publicado datos comparativos frente a modelos de terceros de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni pruebas de fidelidad factual.
- Idiomas soportados no disponibles; solo se verifica la ausencia de mezcla de caracteres Hanzi/Cirilico en las pruebas de capacidad.
- Las variantes `Heretic` y `Heretic-Cyber` anulan los rechazos (0/4); en produccion deben combinarse con filtros propios y revision humana.
- El repositorio pesa 246,6 GB en total (18 GGUF mas sidecars); descargar sin `--include` resulta impracticable y la model card advierte explicitamente contra `git clone` o `hf download` sin seleccion de archivo.
- Los LoRA `Inkling-2-Mini-{General,Heretic,Heretic-Cyber}-LoRA-F16.gguf` solo son validos sobre GGUFs upstream sin modificar; aplicar los sobre los archivos del repositorio produce ajustes duplicados. Solo `CyberK-Finale-Only-LoRA-F16.gguf` es aplicable sobre la variante `Heretic`.
- Las matrices de atencion se cuantizan con precision variable por nivel; el `IQ2_S`/`Q2_K_XL` es el nivel mas agresivo y puede degradar calidad en tareas de razonamiento o codigo frente a `IQ3_S` o superiores.
- El contexto de 16K solo aparece en los comandos de ejemplo; la longitud maxima real del modelo base no esta documentada en la model card.
- La licencia Apache 2.0 se declara sobre este repositorio de cuantizacion; no se detallan condiciones adicionales de uso comercial en la informacion disponible.
- La cuantizacion de pesos MoE y la decodificacion especulativa son sensibles a la configuracion de `llama.cpp` (`-fa on`, `--jinja`, `-ngl 999`); la model card solo valida la combinacion exacta de comandos indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio hermano oMLX: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Repositorio hermano Strata: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Repositorio hermano Basalt: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
