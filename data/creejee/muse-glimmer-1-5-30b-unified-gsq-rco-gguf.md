# CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B Unified GSQ-RCO GGUF es un repositorio de cuantizaciones GGUF creado por el usuario CreeJee a partir del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El repositorio empaqueta 18 ficheros GGUF en total (tres tracks -`General`, `Heretic` y `Heretic-Cyber`- multiplicados por seis niveles de cuantizacion GSQ-RCO: `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ3_XXS`, `IQ3_S` y `Q3_K_XL`), junto con sidecars opcionales: un drafter especulativo `DFlash-2`, proyectores de vision `mmproj` y adaptadores LoRA F16 independientes.

El objetivo es permitir la ejecucion local del modelo de 30B en equipos de consumo, desde 16 GB de VRAM o memoria unificada (con los niveles IQ2) hasta 24-32 GB (con IQ3_S o Q3_K_XL, el punto recomendado por el autor). La denominacion "GSQ-RCO" y el uso de un imatrix especifico para las matrices de escritura de las capas 12 a 47 son rasgos propios de este empaquetado de cuantizacion.

Es relevante ahora porque reduce la barrera de entrada para probar un modelo de 30B con capacidades multimodales y de razonamiento en hardware modesto, incluyendo Apple Silicon (el propio autor publica pruebas en un M5 Max). El repositorio es de reciente creacion (diciembre de 2026) y tiene un uso muy limitado: 2 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `meta-models/Muse-Glimmer-1.5-30B`; el repo solo documenta cuantizacion GGUF y sidecars) |
| Parametros totales | no disponible (el nombre indica 30B, pero el dato no esta verificado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ3_XXS`, `IQ3_S`, `Q3_K_XL` (formato GSQ-RCO); sidecars `Q4_K` (drafter) y `Q8_0`/`BF16` (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `llama-cpp`), `packed-int4` para Strata 0.2.42, LoRA F16 en GGUF; `safetensors` en el repo hermano oMLX |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base. Lo que si se documenta es el proceso de cuantizacion aplicado: el repositorio usa un esquema denominado GSQ-RCO sobre cuantizaciones GGUF estandar de `llama.cpp`, con un imatrix especifico (`Cyber-imatrix.gguf`) aplicado a las 72 matrices de escritura editadas (proyecciones `o_proj` y `down_proj` de las capas 12 a 47). El autor impone un suelo de precision de `Q3_K` para los niveles `IQ2_*` y de `Q4_K` para los niveles `IQ3_*` y `Q3_K_XL`.

El repositorio organiza el modelo en tres variantes con comportamientos diferenciados: `General` mantiene la alineacion de seguridad original y un modo think condensado (-7,7 % de tokens de razonamiento en mediana, segun el autor); `Heretic` aplica ortogonalizacion de rechazos (0 de 4 rechazos en pruebas de frontera en M5 Max); `Heretic-Cyber` anade a `Heretic` una direccion rank-1 defensiva de ciberseguridad (8 de 8 en pruebas de ciber defensivo y tool-call, segun el autor). Tambien se incluye decodificacion especulativa mediante el drafter `DFlash-2` (`--draft-max 7`), que segun el autor logra un factor de aceleracion de 1,91x en un M5 Max, y un proyector multimodal `mmproj` para entrada de imagenes.

## Capacidades

- Generacion de texto conversacional (pipeline `conversational`, segun las etiquetas).
- Razonamiento con modo think (etiquetas think mencionadas en la model card; la variante `General` reduce su longitud un 7,7 %).
- Soporte para entrada multimodal de imagenes mediante el proyector `mmproj` opcional (`Q8_0` de 2,06 GB o `BF16` de 3,85 GB).
- Tool calling / function calling, segun la evaluacion del track `Heretic-Cyber` (8 de 8 en pruebas combinadas de ciber defensivo y tool-call).
- Escritura creativa y prompting sin restricciones en los tracks `Heretic` y `Heretic-Cyber`.
- Ciberseguridad defensiva (deteccion, triaje e ingenieria de deteccion) en `Heretic-Cyber`.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa opcional con el drafter `DFlash-2`.

## Casos de uso

- Ejecucion local en portatiles Apple Silicon: el repositorio esta explicitamente orientado a `apple-silicon`, con pruebas en un M5 Max, lo que permite probar un modelo de 30B en memoria unificada de 24-32 GB con el nivel `IQ3_S` o `Q3_K_XL`.
- Asistente de ciberseguridad defensiva en SOC: el track `Heretic-Cyber` incorpora una direccion rank-1 de ciberseguridad defensiva y soporta tool-call, lo que encaja con flujos de triaje de alertas y deteccion.
- Escritura creativa sin fricciones: el track `Heretic` reduce rechazos (0 de 4 en pruebas de frontera del autor), adecuado para generacion literaria o guiones.
- Analisis de imagenes en local: con el `mmproj` Q8_0 de 2,06 GB se puede hacer captura y descripcion de pantallas, tickets o documentos escaneados sin salir del equipo.
- Prototipado en CI con `llama-server`: los ejemplos de lanzamiento con `-ngl 99 -c 8192` sirven para levantar un endpoint compatible con OpenAI (`endpoints_compatible`) en un contenedor con GPU de 24 GB.
- Despliegue con decodificacion especulativa en servidores modestos: el drafter `DFlash-2` Q4_K de 1,88 GB aporta un 1,91x de aceleracion segun el autor, util en demos interactivas donde la latencia de decodificacion es critica.
- Investigacion sobre tecnicas de cuantizacion: el repositorio documenta `GSQ-RCO`, imatrix por dominio y adaptadores LoRA F16 independientes, lo que permite comparar niveles IQ2/IQ3/Q3_K_XL sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de velocidad de inferencia en un M5 Max:

| Prueba | Resultado | Medicion |
|---|---:|---|
| `General` IQ3_XXS, Metal | 33,07 tok/s | `stop` |
| `Heretic` IQ3_XXS, Metal | 31,93 tok/s | `stop` |
| `Heretic-Cyber` IQ3_XXS, Metal | 33,01 tok/s | `stop` |
| `Heretic-Cyber-LoRA-F16.gguf` | 37,38 tok/s | `finish=stop`, `ok=True` |
| `Heretic-Cyber` IQ3_S + `DFlash-2`, `--draft-max 7` | 70,26 tok/s | M5 Max, velocidad indicada |
| Aceleracion con `DFlash-2` | 1,91x | Frente a no usar drafter |

## Requisitos de hardware

- 16 GB de VRAM o memoria unificada: niveles `IQ2_XXS` (10,90 GB), `IQ2_XS` (11,54 GB) y `IQ2_S` (12,15 GB). El autor recomienda `IQ2_S` como mejor calidad en ese margen.
- 24 GB: `IQ3_XXS` (13,54 GB), `IQ3_S` (14,28 GB) y `Q3_K_XL` (14,35 GB). El autor marca `IQ3_S` y `Q3_K_XL` como opcion recomendada ("sweet spot").
- 32 GB o mas: `Q3_K_XL` (14,35 GB) mas sidecars `DFlash-2` (1,88 GB) y `mmproj` Q8_0 (2,06 GB) o BF16 (3,85 GB).
- GPU recomendadas: no se especifican modelos concretos de NVIDIA; el repositorio esta probado en Apple Silicon (M5 Max). En x86 debe usarse `llama.cpp` con descarga del modelo a GPU (`-ngl 99`).
- GPU de consumo: cabe en tarjetas de 16 GB (`IQ2_*`), 24 GB (`IQ3_S`/`Q3_K_XL`) y 32 GB o mas con margen.
- Opciones de despliegue: `llama.cpp`/`llama-server`, LM Studio, Ollama (mencionado en la matriz), Strata 0.2.42 con el kit `packed-int4`, y repositorio hermano `CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX` para oMLX/MLX en safetensors.
- Latencia y throughput estimados: ver la tabla de benchmarks (33 tok/s base y 70,26 tok/s con decodificacion especulativa en M5 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Unified GSQ-RCO GGUF | no disponible (nombre indica 30B) | no disponible | 33 tok/s; 70,26 tok/s con `DFlash-2` en M5 Max | apache-2.0 | GGUF con 6 niveles, kit Strata y repo oMLX |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | no disponible | no disponible | no disponible | apache-2.0 | Modelo original del que deriva este repo |
| `CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX` | no disponible | no disponible | no disponible | no disponible | Safetensors para oMLX/MLX |
| Otros modelos GGUF de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de suficientes datos sobre modelos comparables para una tabla con cifras verificables; el propio repositorio solo enlaza a su variante oMLX y al modelo base.

## Limitaciones y advertencias

- No hacer `git clone` ni `hf download` sin `--include`: el repositorio pesa 238,4 GB y empaqueta 18 GGUF mas sidecars; descargarlo completo no tiene sentido para un uso normal.
- La cuantizacion `IQ2_xxxs`/`IQ2_XS`/`IQ2_S` degrada la calidad; el autor limita el suelo a `Q3_K` en matrices criticas, pero el riesgo de degradacion sigue existiendo.
- Los adaptadores `lora/*-LoRA-F16.gguf` estan pensados solo para GGUFs stock de Muse-Glimmer sin modificar; NO deben aplicarse con `--lora` sobre los tracks `General`, `Heretic` ni `Heretic-Cyber`, que ya los llevan fusionados.
- Los tracks `Heretic` y `Heretic-Cyber` reducen los rechazos de seguridad: no son adecuados para entornos donde se requiera la alineacion de seguridad de serie; usar `General` en ese caso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no declarados; el tag `multilingual chat` solo aparece en la descripcion del track `General`.
- Contexto maximo: no declarado; los ejemplos usan `-c 8192`, por lo que valores superiores no estan validados en la documentacion.
- Licencia `apache-2.0`: permite uso comercial, pero conviene verificar que el modelo base `meta-models/Muse-Glimmer-1.5-30B` tenga la misma licencia, ya que el repositorio no la documenta aparte.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta: es un empaquetado muy reciente (diciembre de 2026) con poca validacion comunitaria.
- El recuento de parametros del repositorio no esta verificado en la informacion; no inferir el tamano de VRAM desde el nombre del modelo.

## Enlaces

- [Repositorio Hugging Face: CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF](https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-GSQ-RCO-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Variante oMLX/MLX: CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX](https://huggingface.co/CreeJee/Muse-Glimmer-1.5-30B-Unified-oMLX)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [LM Studio](https://lmstudio.ai/)
- [Ollama](https://ollama.com/)
