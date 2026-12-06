# ersanbil/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4-DFlash2

## Resumen

Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4-DFlash2 es un contenedor de un solo fichero en formato Radiance (`.rad`) que empaqueta el modelo `j4n4/Flux-35B-A3B-CyberAgent`, un ajuste fino orientado a ciberseguridad sobre la base `OpenUncensored/Qwen4-35B-A3B-Uncensored`. Lo publica el usuario `ersanbil` como build de cuantizacion y repackaging, no como entrenamiento original. El resultado es un artefacto de 40,20 GiB pensado para inferencia en una unica GPU de 32 GB.

La relevancia tecnica esta en la combinacion de tres piezas: cuantizacion IQ4R-V4 calibrada para los expertos enrutados del MoE, un tronco de 180 pesos re-cuantizados a `i8 + fwht128` con error relativo de Frobenius en torno a `6.2e-03`, y decodificacion especulativa DFlash2 con profundidad 7. Ademas incorpora torre de vision, tablas Engram y soporte de tool calling mediante GBNF.

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token, con atencion hibrida (componentes `ssm_*` en 30 capas) y una ventana de contexto declarada de 131.072 tokens en la configuracion de referencia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen4-35B-A3B), con capas SSM y atencion; torre de vision; tablas Engram (`ple_ngram`) |
| Parametros totales | 35B (heredado de la base Qwen4-35B-A3B) |
| Parametros activos | ~3B (MoE, 256 expertos enrutados) |
| Longitud de contexto | 131.072 tokens configurados (`max-model-len`); capacidad de KV cache medida de 262.200 tokens en int8 |
| Tipos de cuantizacion | IQ4R-V4 (GPTQ calibrado) para expertos enrutados; `i8 + fwht128` (group=128, scale=bf16, clamp=sym) para el tronco; KV cache `i8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor Radiance `.rad` (RAD2, little-endian, `qwen4exp`), 21.685 pesos, 248.077 tokens de vocabulario |

## Arquitectura y entrenamiento

El contenedor no entrena desde cero: parte de `j4n4/Flux-35B-A3B-CyberAgent`, un ajuste fino mediante LoRA con `r=32, alpha=64` que afecta unicamente a 250 tensores lineales del tronco (180 pesos logicos fusionados en Radiance, capas 0 a 39), dejando intactos los 256 expertos MoE, las 128 tablas Engram, la torre de vision, embeddings, normas y el drafter DFlash2. Sobre esa base, el build re-cuantiza los 180 pesos del tronco desde BF16 a `i8 + fwht128` y reutiliza byte a byte los 21.505 pesos restantes (38,77 GiB) del contenedor `davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2`.

La innovacion tecnica principal es el uso de la transformada de Hadamard `fwht128` como base de cuantizacion del tronco, con upgrade de 5 bits GPTQ a 8 bits en `attn_qg` (10 capas) y `ssm_inz` (30 capas) a un coste de solo +0,31 GiB de VRAM. El error de cuantizacion medido es homogeneo: entre `6.049e-03` y `6.415e-03` de error relativo de Frobenius, con el peor peso (`blk.32.ssm_out.weight`) en `6.415e-03` (~0,64 %, ~44 dB SQNR). La decodificacion especulativa DFlash2 opera con profundidad 7 y verificacion de bloques de 8 tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni la composicion del dataset del ajuste original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento configurable mediante `reasoning_effort` con cinco niveles: `none`, `minimal`, `low`, `high` y `xhigh` (`max` devuelve HTTP 400).
- Tool calling y function calling con restriccion gramatical GBNF.
- Capacidades de vision mediante la torre incluida en el contenedor.
- Especializacion en ciberseguridad heredada del ajuste `CyberAgent` sobre el tronco.
- Decodificacion especulativa integrada (DFlash2) para reducir latencia.
- Soporte de prefix caching para reutilizacion de contexto en conversaciones largas.
- Modelo descensorado en su base (`Uncensored`), lo que implica menor rechazo de peticiones pero tambien mayor necesidad de filtrado externo.

## Casos de uso

- Analisis de codigo y configuraciones en busca de vulnerabilidades: el ajuste `CyberAgent` sobre el tronco permite revisar fragmentos de codigo, reglas de firewall o politicas IAM con contexto largo de hasta 131K tokens, cubriendo repositorios completos en una sola pasada.
- Asistente de operaciones de seguridad (SOC): con tool calling GBNF puede invocar APIs de enriquecimiento de IOCs, consultar SIEM o abrir tickets, manteniendo conversaciones multi-turno con prefix cache activo entre 146 y 336 tok/s.
- Generacion de informes de threat intelligence: el modo `reasoning_effort: high` produce cadenas de razonamiento de 600 tokens a 207,8 tok/s, adecuado para sintetizar campañas de ataque a partir de multiples fuentes.
- Analisis de documentos tecnicos con vision: la torre de vision permite procesar capturas de paneles de administracion, diagramas de red o trazas de error para diagnosticar incidentes.
- Despliegue en estaciones de trabajo con GPU de consumo profesional: cabe en una Radeon AI PRO R9700 de 32 GB con 23 GiB de VRAM y 8,86 GiB libres, lo que permite ejecucion local sin dependencia de la nube en entornos con datos sensibles.
- Automatizacion de respuesta a incidentes: combinando tool calling y razonamiento alto, el modelo puede encadenar pasos de contencion (aislar host, revocar credenciales, recopilar evidencia) con verificacion intermedia.
- Generacion de reglas de deteccion (Sigma, YARA, Suricata): el ajuste de ciberseguridad y el contexto largo permiten producir reglas coherentes con el entorno descrito en el prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia sobre AMD Radeon AI PRO R9700 32 GB:

| Metrica | Resultado medido |
|---|---|
| Tiempo de carga en frio | 32,3 s |
| VRAM en GPU | 23,00 GiB / 31,86 GiB (8,86 GiB libres) |
| Capacidad de KV cache | 262.200 tokens (int8) |
| RAM de host fijada | 23,13 GiB (Engram + embeddings + 2 GiB prefix cache) |
| Generacion con `reasoning_effort: none` | 298,6 tok/s (TTFT 0,17 s) |
| Generacion con `reasoning_effort: high` (600 tok) | 207,8 tok/s (TTFT 0,03 s) |
| Tool calling multi-turno (1,6K–20,8K ctx, prefix cache) | 146–336 tok/s |

## Requisitos de hardware

- VRAM estimada: 23 GiB en el build de referencia (40,20 GiB de fichero, 38,77 GiB de pesos reutilizados mas 1,33 GiB del tronco re-cuantizado).
- GPU recomendadas: AMD Radeon AI PRO R9700 32 GB (probada, gfx1201, RDNA4); cualquier GPU con 32 GB o mas de VRAM (A100 40/80 GB, H100, L40S, RTX 5090 32 GB) deberia poder alojarlo, aunque solo la R9700 esta verificada en la documentacion.
- Cabe en GPU de consumo de 32 GB; no cabe en GPUs de 24 GB o menos sin re-cuantizacion adicional.
- RAM de host: al menos 32 GB, ya que las tablas Engram y los embeddings se fijan en RAM (~23 GiB); en Docker usar `--memory 32g` y `--ulimit memlock=-1`.
- Opciones de despliegue: runtime Radiance 2.6.0 (`stilldeadcode/radiance:2.6.0`) con fichero `.rad`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es propietario de Radiance.
- Throughput: 298,6 tok/s en modo `none` y 207,8 tok/s en modo `high` con TTFT entre 0,03 y 0,17 s; `max-num-seqs: 2` en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4-DFlash2 (este) | 35B totales / ~3B activos | 131.072 | `.rad` (Radiance) | Apache 2.0 | Especializado en ciberseguridad, con vision y DFlash2 |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 | 35B totales / ~3B activos | no disponible | `.rad` | Apache 2.0 | Base directa del contenedor; sin ajuste de ciberseguridad |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Base descensorada sin cuantizacion Radiance |
| j4n4/Flux-35B-A3B-CyberAgent | 35B totales / ~3B activos | no disponible | LoRA BF16 | Apache 2.0 | Ajuste LoRA original; no cargable en runtime sobre fwht128 |

La comparativa con modelos de otros linajes (por ejemplo, variantes MoE de 30-40B con ~3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste base es descensorado (`Uncensored`), por lo que puede producir contenido que requiera filtrado o moderacion en produccion.
- El ajuste de ciberseguridad puede incrementar la probabilidad de generar contenido dual-use (explotacion, malware) si se usa sin salvaguardas.
- Riesgo de alucinacion inherente a modelos de 35B con ~3B activos; especialmente en dominios tecnicos donde el ajuste LoRA solo toca 180 pesos del tronco.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El formato `.rad` es propietario de Radiance 2.6.0; no es portable a vLLM, llama.cpp, Ollama ni TGI sin conversion, y la version exacta del runtime esta fijada por hash (`sha256:b613c282...`).
- Requiere al menos 32 GB de RAM de host ademas de la VRAM, lo que eleva el coste total del nodo.
- `reasoning_effort: max` no esta soportado (HTTP 400); usar `xhigh` como maximo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion externa de la comunidad.
- Aunque la licencia declarada es Apache 2.0, conviene verificar la licencia de los pesos base (`Qwen4-35B-A3B-Uncensored`) antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ersanbil/Flux-35B-A3B-CyberAgent-Radiance-IQ4R-V4-DFlash2
- Modelo base del ajuste: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Contenedor de origen de pesos reutilizados: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2
- Base descensorada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del runtime Radiance: https://github.com/stilldeadcode/radiance
