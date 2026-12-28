# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp es una distribucion cuantizada en GGUF del modelo Qwen3.8-Flash-Next (125B parametros totales, 6B activos) preparada especificamente por AXERA-TECH para ejecutarse sobre el acelerador NPU AX8860 / AX8860P mediante llama.cpp con el backend ggml-axera. El modelo base es un transformer MoE hibrido de 48 capas que combina atencion lineal GDN y QSA, con 512 expertos y 10 activos por token, y acepta entradas de texto e imagen.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir en local un modelo de clase 125B con contexto de hasta 256K sobre hardware NPU dedicado, incorporando decodificacion especulativa nativa en NPU (DFlash2), prefilling empaquetado entre slots y una cache PLE en CMM de 20,25 GiB. Con 2.907 descargas registradas y un repositorio de 280,2 GB, esta pensado para despliegues autoalojados en entornos con 128 GB de memoria y primitivas de concurrencia de 1 a 8 usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido GDN/QSA, 48 capas, con vision integrada |
| Parametros totales | 179.551.100.544 (metadatos del Hub; la model card indica 125B-A6B) |
| Parametros activos | Aproximadamente 6B por token (10 de 512 expertos activos) |
| Longitud de contexto | Hasta 256K tokens (PC 32K por defecto; perfil 256K mediante CTX=262144) |
| Tipos de cuantizacion | GGUF FP8 (4 shards), NVFP4 (etiqueta), BF16 KV cache, FP32 estado GDN |
| Idiomas soportados | Chino (zh) y ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp), 4 shards, carga directa en CMM |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina atencion lineal GDN (Gated DeltaNet) con QSA en 48 capas, lo que permite sostener ventanas efectivas de 256K con coste reducido frente a atencion cuadratica. La capa MoE emplea 512 expertos con 10 activos por token. Ademas, incorpora un codificador de vision para entradas de imagen, por lo que el pipeline es image-text-to-text. El entrenamiento completo y el ajuste fino (RLHF/DPO) no se detallan en la model card; solo se indica el modelo base Qwen/Qwen3.8-Flash-Next.

La distribucion AXERA-TECH no prueba ni ajusta el modelo, pero introduce innovaciones de despliegue destacables: DFlash2, un kernel draft no causal de 5 capas residente en NPU que genera hasta 7 tokens candidatos en ~5,4 ms, verificados en paralelo por un kernel Verify8 de ~54-57,4 ms que valida 8 posiciones. Tambien implementa prefilling empaquetado entre slots (`-kvu`), una cache PLE 32-Slab de 20,25 GiB (67,1M slots) en memoria CMM, y carga directa de los 4 shards GGUF hacia CMM sin cache en disco.

## Capacidades

- Generacion de texto y conversacion multi-turno con historial controlado por KV pool.
- Razonamiento matematico extenso y con modo de cadena de pensamiento configurable (`--reasoning` con niveles `off`, `on/auto/low`).
- Generacion de codigo con soporte adecuado para agentes de programacion y MCP.
- comprension de imagenes mediante pipeline image-text-to-text (`run.sh -i bus.jpg ...`).
- Interfaz de servidor compatible con OpenAI (`/v1/chat/completions`) con plantilla Jinja.
- Funcionamiento como servicio multi-usuario (1 a 8 slots) con decodificacion especulativa adaptativa.
- Capacidad de tool calling y agentes multi-paso segun la model card (el perfil `agent-think-low` esta recomendado para Coding Agent / MCP).
- Cobertura multilingue limitada a chino e ingles.

## Casos de uso

- Atencion al cliente automatizada: el perfil `default` con 32K de contexto y la plantilla de chat permiten sostener conversaciones multi-turno con contexto amplio; para 256K se usa `long-256k`, que mantiene 1.167-1.262 t/s de prefill en ventanas de 60K-250K.
- Revision de codigo en pipelines de CI: el perfil `agent-think-low` (128K, razonamiento `low`, DFlash2 n_max=5) encaja en pasos de comentario de PR y llamadas a herramientas.
- Asistentes de programacion con MCP: la integracion de tool calling y un tiempo de generacion de 93,8-99,6 t/s en tareas de codigo hacen rentable el bucle agente-herramienta.
- Analisis de documentos extensos: perfiles `long-256k` con decodificacion a 54,5 t/s a 60K y 40,0 t/s a 250K, con 100% de recuperacion aislada ("aguja en un pajar") en 60K, 200K y 250K.
- Servicio de chat multi-usuario en dispositivo: `multi-4` y `multi-8` permiten atender a 4 u 8 clientes simultaneos con 105,0 t/s agregados (29,4 t/s por usuario) y 138,1 t/s agregados (18,6 t/s por usuario), respectivamente.
- Resumen de informes financieros o tecnicos: el modo sin especulacion ofrece 40,05 t/s estables, pero con DFlash2 los resumenes de 2K-8K alcanzan 47,9-53,9 t/s.
- Comprension de capturas o documentos escaneados: la canalizacion image-text-to-text permite describir imagenes o contestar preguntas sobre ellas; el rendimiento en SVG (60,7 t/s) indica que se han probado salidas graficas.
- Generacion asistida de codigo y renders SVG/HTML: DFlash2 acelera 1,53x el ladder de puertos para SVG con respecto a la linea base.

## Benchmarks y rendimiento

Datos publicados por AXERA-TECH para AX8860 / AX8860P (peor retencion: 4 shards, BF16 KV, FP32 GDN, commit 01e86149c):

| Escenario | Sin especulacion | DFlash2 (n_max=7) |
|---|---:|---:|
| Codigo (short) | 40,2 t/s | 93,8 t/s (99,6 t/s neto) |
| Matematica (512 tok) | 39,9 t/s | 96,1 t/s (105,2-107,2 t/s a 1.536 tok) |
| Muestreo T=0,6 | 38,9 t/s | 88,9 t/s |
| SVG / HTML | 39,8 t/s | 60,7 t/s |
| Resumen 2K / 4K / 8K | 40,5 / 40,6 / 41,0 t/s | 47,9 / 48,7 / 53,9 t/s |
| Prefill 2K / 4K / 8K | 1.086 / 1.334 / 1.505 t/s | no aplica |
| Decode 60K / 250K | 54,5 / 40,0 t/s | no especificado |

| Multi-usuario | Agregado | Por usuario |
|---|---:|---:|
| 2 concurrentes (4x8) | 90,8 t/s | 47,2 t/s |
| 4 concurrentes (4x8) | 105,0 t/s | 29,4 t/s |
| 8 concurrentes (8x4) | 138,1 t/s | 18,6 t/s |

| Contexto largo | Prefill | Decode | Recuperacion 100% |
|---|---:|---:|---|
| 60K | 1.262 t/s | 54,5 t/s | si |
| 200K | 1.186 t/s | no disponible | si |
| 250K | 1.167 t/s | 40,0 t/s | si |

Las cifras equivalen a 2,29x-2,48x aceleraciones en codigo/matematicas, 1,53x resumen 8K, 1,32x SVG (medidos como DFlash2/off de 2K-8K) calculados por el autor. No se han publicado resultados de benchmarks MMLU, HumanEval, GSM8K ni comparaciones numericas con modelos de referencia mas alla de las lineas base.

## Requisitos de hardware

- VRAM / memoria: 128 GB de RAM en AX8860 / AX8860P, configurados idealmente como 16 GiB OS + 112 GiB CMM; uso pico documentado de 98,7 / 112 GiB con `-np 8 -c 262144` -quedo margen de 13,3 GiB-.
- Acelerador: exclusivamente NPU AXERA AX8860 / AX8860P con SDK `V0.9.0+`; no se documenta soporte para GPU NVIDIA o AMD de consumo.
- Almacenamiento: SSD NVMe recomendado; el repositorio ocupa 280,2 GB y el arranque en frio tarda 54-58 s.
- Despliegue: llama.cpp con backend ggml-axera, modelo de servicio OpenAI, scripts `run.sh` y `bench.sh`, y despliegue guiado con `ax-model-manager` >= v0.8.5 mediante los perfiles `default`, `agent-think-low`, `long-256k`, `long-256k-think`, `multi-4`, `multi-8`, `multi-8-256k`.
- Latencia: paso de decodificacion nativo 24,6 ms (40,05 t/s); draft DFlash2 ~5,4 ms; verificacion en bloque ~54,0-57,4 ms.
- Cabe en NPU dedicada, no en GPU de consumo convencional; no se ofrecen variantes GGUF Q4/Q5 ni instrucciones para RTX 4090.

## Comparativa con modelos similares

Comparativa cualitativa con alternativas del mismo escalo y tarea (no se dispone de resultados de benchmarks publicados para ninguna):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| Qwen3.8-Flash-Next-AX8860-llama.cpp | 179,6B totales / ~6B activos | 256K | no disponible | AX8860 / AX8860P | GGUF FP8 + NVFP4, DFlash2 |
| Qwen3.8-Flash-Next (base) | 125B-A6B | 256K | no disponible | Hugging Face | Sin cuantificar; referencia del derivado |
| Otros MoE de clase 100B+ (p.ej. variantes Qwen3 o Mixtral) | no disponible | no disponible | no disponible | Hugging Face | Sin datos en esta ficha |

Nota: no hay datos comparativos de rendimiento ni de licencia para los modelos de referencia.

## Limitaciones y advertencias

- Licencia no disponible: no hay autorizacion explicita de uso comercial ni condiciones de redistribucion; debe consultarse el modelo base antes de produccion.
- Solo chino e ingles de acuerdo con los metadatos de la model card; no se garantiza calidad en castellano.
- Riesgo de alucinacion tipico en modelos MoE de gran tamano; conviene fijar `temperature` 0 o baja y activar validacion de salidas.
- Solo funciona en NPU AXERA AX8860/AX8860P; no hay soporte documentado para CUDA, ROCm, Metal ni CPU.
- Los requisitos de memoria son de 128 GB y el despliegue de 8 usuarios alcanza los 98,7 GiB de CMM: infraestructura limitada a un solo equipo de ese tipo.
- El modelo consume tiempo de carga alto (54-58 s) y repositorio de 280,2 GB, con dependencia de SSD NVMe para sufrir poca degradacion.
- El modo de razonamiento viene desactivado por defecto (`--reasoning off`); activar cadenas largas puede multiplicar los tokens generados y el coste.
- Las cifras de rendimiento son del fabricante y estan sujetas a configuracion concreta (commit, perfil, SDK); deben reproducirse con `bench.sh` antes de dimensionar SLO.
- El contexto de 256K no implica calidad equivalente: los datos de recuperacion son de aguja en un pajar y no de razonamiento profundo sobre documentos largos.
- La distribucion incluye scripts descargados sin permisos de ejecucion (usar `sh`), lo que exige revision de seguridad antes de ejecutar en produccion.

## Enlaces

- [Hugging Face: AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp](https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp)
- [ax-config (configuracion de memoria CMM)](https://github.com/AXERA-TECH/ax-config)
- [ax-model-manager (despliegue y perfiles)](https://github.com/AXERA-TECH/ax-model-manager)
- Modelo base: Qwen/Qwen3.8-Flash-Next (referenciado en la model card, sin URL explicita)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
