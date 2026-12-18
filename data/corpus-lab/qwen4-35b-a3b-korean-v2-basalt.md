# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt

## Resumen

Qwen4-35B-A3B-Korean-v2-Basalt es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos) desarrollado por Corpus-Lab, orientado a tareas de fundamentacion documental en coreano: extraccion de citas literales, respeto de etiquetas de reserva designadas y trazabilidad de historiales de revision. El modelo se distribuye empaquetado en formato propietario `.basalt` con cuantizacion nativa MXFP8 y NVFP4, pensado exclusivamente para GPU NVIDIA Blackwell (RTX 5090, DGX Spark GB10, RTX PRO 6000).

El ajuste se realizo en dos etapas sobre el modelo upstream: SFT (Stage 1) y DPO (Stage 2), mediante un adaptador LoRA de 390 modulos y 46,4 millones de parametros entrenado sobre 1.479 pares durante 93 pasos, seguido de fusion en BF16. El paquete incluye un harness de ejecucion (`basalt_ko_serve.py` v4.7) con proxy OpenAI en un solo puerto, scripts de arranque para Linux y Windows, y pruebas de seguridad y regresion. Se publica como version experimental "Pre-Blind": los conjuntos de evaluacion sellados no han sido abiertos ni medidos.

Su relevancia actual radica en que demuestra un flujo de despliegue especializado en un dominio concreto (documentos coreanos) con cuantizacion de baja precision de nueva generacion (NVFP4/MXFP8) y decodificacion especulativa integrada (DFlash 2 y MTP) en un unico archivo de pesos, alcanzando 263,62 tok/s de media en una RTX 5090 de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | 3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8, NVFP4 (formato `.basalt`); familia alternativa en GGUF Q4_K_M y MLX 8/4-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt); variantes GGUF y MLX publicadas en repositorios separados |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 96,3 GB |
| Libreria | basalt |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre ese backbone, Corpus-Lab aplico un ajuste fino supervisado (Stage 1 SFT) seguido de optimizacion por preferencias DPO (Stage 2), usando un adaptador LoRA de 390 modulos con 46,4 millones de parametros entrenables, 1.479 pares de preferencia y 93 pasos de entrenamiento. Tras el ajuste, los pesos se fusionaron en BF16 y posteriormente se convirtieron a los formatos cuantizados del paquete `.basalt`.

La innovacion tecnica principal del artefacto es la integracion en un unico archivo `.basalt` de tres componentes que normalmente se despliegan por separado: el motor de decodificacion especulativa DFlash 2 (derivado de `incoai/Qwen4-35B-A3B-DFlash2`, revision `c5a91526`), Multi-Token Prediction (MTP) y el codificador de vision. El formato soporta dos esquemas de cuantizacion de baja precision orientados a Blackwell: NVFP4 (32,02 GiB) para GPUs de 32 GB o mas, y MXFP8 (57,62 GiB) para equipos de 96 GB o mas. El repositorio incluye tambien el harness `basalt_ko_serve.py` v4.7, con proxy OpenAI compatible, perfil `document` con `temperature=0` fija y perfil `writing` con eliminacion automatica de caracteres hanja entre parentesis, ademas de endurecimiento de seguridad y 16 grupos de pruebas de regresion.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline `image-text-to-text`, con Vision empaquetada en el archivo `.basalt`).
- Extraccion de citas literales de documentos con alta fidelidad: 99,44% de coincidencia verbatim en la evaluacion interna H1 (180 slots).
- Cumplimiento de etiquetas de reserva designadas (por ejemplo, respuestas de "no verificable"): 100% de adherencia estricta en la evaluacion H2 interna (40/40).
- Trazabilidad de historiales de revision y rollback: 100% de exactitud en la evaluacion H5 interna (40/40), sin valores obsoletos residuales.
- Generacion de JSON a nivel de documento para extraccion estructurada: 78,33% de aprobacion completa en H1 Full (47/60).
- Comprension lectora en coreano: 80,94 EM / 93,23 F1 en un subconjunto interno de KorQuAD (278 preguntas); 89,0% / 87,5% en un subconjunto de Belebele (200 preguntas, modo libre/forzado).
- Razonamiento sobre documentos largos y grounding numerico: 32,41% de reproduccion de hechos y 91,67% de fundamentacion de cifras en LongSum (36 preguntas, hasta 5,5K de contexto).
- Servidor OpenAI API integrado en un solo puerto (`http://127.0.0.1:18480/v1`) con perfiles de ejecucion (`document` y `writing`).
- Decodificacion especulativa DFlash 2 y MTP integrados para acelerar la inferencia.
- Soporte bilingue coreano-ingles.

## Casos de uso

- Extraccion de citas verificables en contratos y expedientes coreanos: el modelo devuelve fragmentos literales del documento con 99,44% de coincidencia verbatim, lo que permite auditar respuestas legales o administrativas sin riesgo de parafraseo inventado.
- Generacion de resumenes con trazabilidad de revisiones: en flujos donde un documento tiene multiples versiones, el modelo distingue la version vigente de las obsoletas (100% en H5 interno) y evita arrastrar cifras antiguas.
- Atencion al cliente sobre base documental: con la etiqueta de reserva obligatoria activada, el asistente responde "no verificable" en lugar de especular cuando la respuesta no aparece en el corpus, reduciendo alucinaciones en produccion.
- Extraccion estructurada a JSON para pipelines de ingestion: el modelo produce salidas JSON por documento con 78,33% de aprobacion completa en H1 Full, util para alimentar bases de datos o indices de busqueda.
- Procesamiento multimodal de documentos escaneados: al incluir Vision en el mismo `.basalt`, se pueden enviar imagenes de paginas o formularios y obtener extraccion textual en una sola llamada.
- Despliegue local de baja latencia en estaciones de trabajo Blackwell: con 263,62 tok/s de media y TTFT de 93 ms en RTX 5090, es viable para asistentes interactivos sobre documentos internos sin salida a la nube.
- Evaluacion de calidad documental en pipelines de QA: el perfil `document` con `temperature=0` fija permite reproducibilidad en pruebas de regresion sobre corpus coreanos.
- Redaccion asistida en coreano con el perfil `writing`: eliminacion automatica de hanja entre parentesis y modo guard ON para generar borradores controlados.

## Benchmarks y rendimiento

Los datos siguientes corresponden a evaluaciones internas del autor sobre los mismos pesos BF16 `Step D-93` convertidos a GGUF Q4_K_M, y se presentan como referencia de linaje, no como medicion directa del artefacto `.basalt`. El conjunto de evaluacion sellado (`Blind-v2.0`, `Blind-Hard-v2.1`) no ha sido abierto ni medido.

| Metrica (Hard/Dev v2.12 interno, guard OFF) | Qwen4-35B-A3B original (Q4) | Temporada 1 (imatrix) | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| H1 Verbatim (coincidencia literal) | 95,56% | 96,11% | 99,44% (179/180) |
| H1 Full (JSON por documento) | 61,67% | 71,67% | 78,33% (47/60) |
| H5 Revision (trazabilidad de revisiones) | 92,5% | 95,0% | 100,0% (40/40) |
| H2 strict (etiqueta de reserva estricta) | 17,5% | 100,0% | 100,0% (40/40) |
| H3 (restriccion relacional / union de entidades) | 100,0% / 92,5% | 95,0% / 93,75% | 100,0% / 85,0% |
| KorQuAD (subconjunto 278 preguntas, EM/F1) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele (subconjunto 200, libre/forzado) | 87,0% / 77,5% | 87,5% / 86,5% | 89,0% / 87,5% |
| LongSum (36 preguntas, <=5,5K): hechos / cifras | 24,07% / 83,33% | 25,00% / 80,56% | 32,41% / 91,67% |

Rendimiento de inferencia medido por el autor:

| Entorno | Cuantizacion | Velocidad media | Pico | Notas |
|---|---|---:|---:|---|
| Windows 11 + RTX 5090 32 GB | NVFP4 | 263,62 tok/s | 896,4 tok/s (H5) | TTFT 0,093 s; carga 11,2 s; VRAM 23,3/32,6 GB |
| DGX Spark GB10 | NVFP4 | 66,98 tok/s | no disponible | Medicion con `eval/live_qa_eval.py` |
| DGX Spark GB10 | MXFP8 | 57,02 tok/s | no disponible | Medicion con `eval/live_qa_eval.py` |
| Hardware Blackwell 96 GB | MXFP8 | no disponible | no disponible | Estimacion no medida |

## Requisitos de hardware

- VRAM para NVFP4: 32,02 GiB de pesos; en RTX 5090 32 GB el autor reporta 23,3/32,6 GB en uso con 8,9 GB libres.
- VRAM para MXFP8: 57,62 GiB de pesos; requiere equipos de 96 GB o mas (DGX Spark, RTX PRO 6000).
- GPU compatibles: exclusivamente NVIDIA Blackwell (RTX 5090 32 GB, DGX Spark GB10, RTX PRO 6000). No hay soporte documentado para Ampere, Ada ni GPUs de consumo anteriores.
- No cabe en GPUs consumer previas a Blackwell; para equipos no Blackwell el autor recomienda la variante GGUF Q4_K_M (30,64 GiB) o las variantes MLX para Apple Silicon.
- Opciones de despliegue: Basalt v0.7.3+ (servidor upstream con Python 3.12+), harness `basalt_ko_serve.py` v4.7 (Python 3.9+, solo libreria estandar), scripts `run.sh` (Linux/Spark) y `run.bat` (Windows). El repositorio expone OpenAI API en `http://127.0.0.1:18480/v1`.
- Throughput medido: 263,62 tok/s medios en RTX 5090 con NVFP4; 66,98 tok/s en DGX Spark con NVFP4; 57,02 tok/s en DGX Spark con MXFP8.
- Latencia: TTFT de 0,093 s en RTX 5090; tiempo de carga de 11,2 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2-Basalt (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` (Blackwell), GGUF, MLX | Ajuste coreano documental + DFlash 2 + MTP + Vision integrados |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Base sin ajuste coreano; en H1 Verbatim 95,56% vs 99,44% |
| Qwen4-35B-A3B-Korean-v2-GGUF (misma familia) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M (30,64 GiB) | Mismos pesos Step D-93; compatible con llama.cpp b12977+ en Mac/Linux/Windows |
| Qwen4-35B-A3B-Korean-v2-Splash-8bit / 4-bit (misma familia) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX (54,16 GiB / 28,31 GiB) | Variantes para Apple Silicon; 89,71 y 122,81 tok/s en M4 Max |

## Limitaciones y advertencias

- Version experimental "Pre-Blind": los conjuntos de evaluacion sellados (`Blind-v2.0`, `Blind-Hard-v2.1`) no han sido abiertos ni medidos, por lo que las cifras publicadas provienen de evaluaciones internas del autor.
- Solo funciona en hardware NVIDIA Blackwell; el despliegue en otras GPUs requiere cambiar de repositorio (GGUF o MLX).
- La cuantizacion MXFP8 en hardware de 96 GB no ha sido medida, solo estimada.
- El modelo esta especializado en coreano e ingles; no hay soporte documentado para otros idiomas.
- El autor recomienda usar la Temporada 1 para ensayos libres y el modelo original sin ajuste para programacion; este artefacto esta orientado a extraccion documental, no a generacion creativa ni codigo.
- En la evaluacion H3 interna, la union de entidades cae de 92,5% a 85,0% respecto al modelo original (-8,75 puntos), con un 40% en la politica de subnivel.
- Las pruebas de seguridad y regresion (16 grupos) son internas del autor; no hay auditoria externa publicada.
- Licencia Apache 2.0 permite uso comercial, pero el formato `.basalt` y el harness dependen de la herramienta Basalt v0.7.3+ cuyo termino de licencia no se detalla en la informacion disponible.
- El repositorio ocupa 96,3 GB; descargar el paquete completo sin excluir la variante no deseada puede consumir el doble de espacio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante GGUF Q4_K_M: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DFlash 2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Herramienta Basalt: https://github.com/jesdga95/basalt
