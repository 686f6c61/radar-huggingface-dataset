# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit

## Resumen

Qwen4-35B-A3B-Korean-v2-Splash-8bit es un ajuste fino (finetune) del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por Corpus-Lab y especializado en tareas de extraccion de evidencia documental en coreano, cumplimiento de retenciones designadas y trazabilidad de historiales de revision. Se distribuye en formato MLX cuantizado a 8 bits (MXFP8) para Apple Silicon, e incluye un arnes de ejecucion propio (`splash_ko_serve.py` v4.6) con proxy OpenAI en un unico puerto, script de arranque `run.sh` y pruebas de seguridad y regresion.

El ajuste se realizo en dos etapas (SFT y DPO) sobre el modelo base, con LoRA de 390 modulos y 46,4 millones de parametros (1.479 pares, 93 pasos), seguido de una fusion en BF16. El repositorio ocupa 58,2 GB y esta etiquetado como experimental y "pre-blind", lo que indica que los conjuntos de evaluacion sellados no se han abierto ni medido. Su relevancia radica en que combina velocidad de inferencia en Apple Silicon (hasta 89,71 tok/s en prosa coreana y picos de 287,9 tok/s en JSON H1 sobre Mac Studio M4 Max) con un enfoque muy especifico en fidelidad de citas documentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo Qwen4, formato MLX |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador A3B; sin verificar) |
| Longitud de contexto | 32.768 tokens por defecto en el arnes (`--max-context 32768`) |
| Tipos de cuantizacion | 8-bit MXFP8 (formato Splash MLX) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (shards), con `SHA256SUMS.txt` incluido |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE de 35B parametros totales con 3B activos por token. Corpus-Lab aplico un ajuste en dos etapas: Stage 1 con SFT y Stage 2 con DPO, empleando LoRA `core_plus_router` de 390 modulos (46,4 millones de parametros) sobre 1.479 pares durante 93 pasos, y posteriormente fusiono los pesos en BF16. El resultado se convirtio a formato MLX MXFP8 de 8 bits para ejecucion en Apple Silicon.

El pipeline es `image-text-to-text`, lo que indica soporte multimodal (imagen y texto). El arnes incluido integra decodificacion especulativa mediante DFlash 2 (`incoai/Qwen4-35B-A3B-DFlash2`, revision `c5a91526`), que debe descargarse por separado y referenciarse con la variable `QWEN4_DRAFT_MODEL`. El arnes aplica por defecto `temperature=0` en el perfil `document` y ofrece un perfil opcional `writing` con guardas de higiene para prosa coreana. Tambien se menciona un mecanismo MTP (multi-token prediction) en la variante Basalt.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Extraccion de evidencia documental con citas literales (verbatim) y formato JSON estructurado.
- Cumplimiento de retenciones designadas: el modelo responde con la etiqueta "확인 불가" (no verificable) cuando la informacion no esta en el documento.
- Trazabilidad de historiales de revision y rollback, con deteccion de valores obsoletos.
- Comprension lectora en coreano (evaluado con KorQuAD y Belebele en subconjuntos internos).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Servidor compatible con la API OpenAI en un unico puerto (`http://127.0.0.1:18480/v1`).
- Decodificacion especulativa con DFlash 2 para acelerar la generacion.
- Perfil opcional de higiene para prosa coreana (`--profile writing`).

## Casos de uso

- Extraccion de evidencia en documentos coreanos: el modelo genera JSON con citas literales y una tasa de coincidencia verbatim del 99,44% en la evaluacion interna (179/180), lo que lo hace adecuado para pipelines de auditoria documental donde la fidelidad de la cita es critica.
- Cumplimiento de retenciones en respuestas reguladas: cuando la informacion solicitada no aparece en el documento, el modelo emite la etiqueta "확인 불가" con un 100% de cumplimiento en la evaluacion interna (40/40), util en flujos donde inventar datos es inaceptable.
- Trazabilidad de versiones y rollback: con un 100% de precision en la evaluacion de historiales de revision (40/40) y 0% de valores obsoletos residuales, sirve para reconstruir cambios en documentacion tecnica o legal versionada.
- Procesamiento multimodal de documentos escaneados: al ser `image-text-to-text`, puede recibir imagenes de paginas o formularios junto con texto para extraer campos estructurados.
- Servicio local en Apple Silicon para prototipado: el arnes `run.sh` levanta un endpoint OpenAI en un solo comando, adecuado para equipos que desarrollan en Mac Studio o MacBook con 48-96 GB de memoria unificada.
- Evaluacion de calidad documental en coreano: los conjuntos internos (KorQuAD, Belebele, LongSum) y las pruebas de regresion incluidas permiten medir degradaciones tras cambios de prompt o de cuantizacion.
- Generacion rapida de JSON estructurado: con picos de 287,9 tok/s en H1 JSON sobre M4 Max, es viable para extraccion por lotes de campos en documentos largos.

## Benchmarks y rendimiento

Los datos siguientes provienen de la evaluacion interna del autor sobre el mismo checkpoint BF16 `Step D-93` convertido a GGUF Q4_K_M (referencia de linaje), no del artefacto MLX 8-bit directamente. Los conjuntos sellados `Blind-v2.0` y `Blind-Hard-v2.1` no se han abierto ni medido.

| Metrica (Hard/Dev v2.12, guardas OFF) | Q4 puro | Temporada 1 | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| Coincidencia verbatim H1 | 95,56% | 96,11% | 99,44% (179/180) |
| JSON por documento H1 Full | 61,67% | 71,67% | 78,33% (47/60) |
| Trazabilidad de revision H5 | 92,5% | 95,0% | 100,0% (40/40) |
| Cumplimiento de retencion H2 strict | 17,5% | 100,0% | 100,0% (40/40) |
| Restriccion de relacion H3 | 100,0% | 95,0% | 100,0% |
| Enlace de entidades H3 | 92,5% | 93,75% | 85,0% |
| KorQuAD (EM / F1, subconjunto 278) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele (libre / forzado, 200) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% |
| LongSum (hechos / cifras, 36) | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% |

Rendimiento medido sobre el artefacto MLX 8-bit en Mac Studio M4 Max con Splash 1.8.0 y DFlash 2:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 2,59 s |
| Velocidad en prosa coreana (streaming) | 89,71 tok/s |
| TTFT | 0,083 s |
| Pico en JSON H1 | 287,9 tok/s (5,8-6,8 tok/ciclo) |
| QA en vivo H1 / H2 / H5 | 4/4, 3/3, 3/3 |
| Pureza de prosa | 3/4 |

## Requisitos de hardware

- Memoria unificada: el repositorio ocupa 54,16 GiB en formato MLX 8-bit; la variante 4-bit ocupa 28,31 GiB. El autor recomienda Apple Silicon con 96 GB o mas para la version 8-bit y 48-64 GB para la 4-bit.
- GPU recomendadas: Mac Studio M4 Max (medido por el autor). Para la variante Basalt se mencionan NVIDIA Blackwell (DGX Spark, RTX 5090, PRO 6000). No hay datos de rendimiento en GPU NVIDIA para el artefacto MLX.
- GPU de consumo: no es ejecutable en GPU de consumo NVIDIA en formato MLX; requiere Apple Silicon. Existen variantes GGUF Q4_K_M (30,64 GiB) para Mac, Linux y Windows con `llama.cpp`.
- Opciones de despliegue: arnes propio `splash_ko_serve.py` v4.6 con `run.sh`, expuesto como API OpenAI en `http://127.0.0.1:18480/v1`; variante GGUF con `llama.cpp`; variante Basalt para NVIDIA Blackwell.
- Latencia y throughput: 2,59 s de carga, TTFT de 0,083 s y 89,71 tok/s en prosa coreana sobre M4 Max con DFlash 2. La variante 4-bit alcanza 122,81 tok/s (pico 362,8 tok/s en H1 JSON). En Basalt sobre DGX Spark se reportan 66,98 y 57,02 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-Splash-8bit | 35B totales / 3B activos | 32.768 | 89,71 tok/s (M4 Max); H1 verbatim 99,44% | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Korean-v2-Splash-4bit | 35B totales / 3B activos | 32.768 | 122,81 tok/s (M4 Max); pico 362,8 tok/s | Apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B-Korean-v2-GGUF (Q4_K_M) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B-Korean-v2-Basalt (NVFP4/MXFP8) | 35B totales / 3B activos | no disponible | 66,98 / 57,02 tok/s (DGX Spark) | Apache-2.0 | Hugging Face, NVIDIA Blackwell |

Las cuatro variantes comparten el mismo checkpoint BF16 `Step D-93` y difieren en formato y hardware objetivo. No se dispone de comparacion con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como experimental y "pre-blind": los conjuntos de evaluacion sellados no se han abierto ni medido, por lo que las cifras publicadas provienen de conjuntos internos del autor.
- Determinismo: con `--kv-format int8` y reutilizacion de cache de prefijo, la repetibilidad con `temp=0` se observo como FAIL en pruebas del autor.
- El drafter DFlash 2 (`incoai/Qwen4-35B-A3B-DFlash2`) es una dependencia externa que debe descargarse por separado y configurarse con `QWEN4_DRAFT_MODEL`.
- Idiomas limitados a coreano e ingles; no se declara soporte de otros idiomas.
- El rendimiento en enlace de entidades H3 cae 8,75 puntos respecto a la temporada 1 (de 93,75% a 85,0%); el autor lo califica de regresion aceptada con politica subordinada al 40%.
- El autor recomienda mantener la temporada 1 para ensayos libres y el modelo puro para programacion; la temporada 2 esta orientada a extraccion documental.
- El recuento de parametros (35B / 3B activos) proviene del identificador del modelo y no ha sido verificado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben revisarse.
- El arnes aplica `temperature=0` por defecto en el perfil `document`; el cliente puede sobrescribirlo, lo que afecta a la reproducibilidad.
- Riesgo de alucinacion no cuantificado fuera de los conjuntos internos; la etiqueta "확인 불가" mitiga pero no elimina el riesgo en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2 (revision `c5a9152602aa9af9165e518f1df3aa09688217fe`)
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt MXFP8 + NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
