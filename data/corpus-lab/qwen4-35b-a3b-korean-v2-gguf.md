# Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF

## Resumen

Qwen4-35B-A3B-Korean-v2-GGUF es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por Corpus-Lab, especializado en tareas de fundamentacion documental en coreano: extraccion literal de citas, cumplimiento de etiquetas de reserva designadas y seguimiento de historiales de revision y rollback. Se distribuye en formato GGUF con cuantizacion Q4_K_M (30,64 GiB, mas un proyector multimodal mmproj de 586 MiB) e incluye un arnes de ejecucion propio (`qwen4_ko_serve.py` v4.6) con servidor OpenAI-compatible en un unico puerto, scripts de arranque (`run.sh`/`run.bat`) y pruebas de verificacion.

El modelo parte de una arquitectura MoE con 55.518.065.792 parametros totales en pesos completos segun los metadatos del Hub, aunque la nomenclatura "35B-A3B" del modelo base sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos; los datos exactos de parametros activos no estan disponibles en la informacion proporcionada. El ajuste se realizo en dos etapas (SFT y DPO) con LoRA sobre 390 modulos y 46,4 millones de parametros entrenables, usando 1.479 pares y 93 pasos.

Es relevante porque aborda un problema concreto de los LLM en produccion documental: la fabricacion de citas y el incumplimiento de instrucciones de "no se puede confirmar". Segun evaluaciones internas del autor, alcanza un 99,44 % de coincidencia literal en citas (179/180) y un 100 % de cumplimiento de la etiqueta de reserva estricta, frente al 17,5 % del modelo base sin ajustar. Se trata de una version experimental pre-blind: los conjuntos de evaluacion sellados aun no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (heredada de Qwen/Qwen4-35B-A3B); detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos) |
| Longitud de contexto | 64K en configuracion por defecto del arnes (slot unico) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor publica ademas variantes Basalt MXFP8/NVFP4 y Splash MLX 8-bit/4-bit en repositorios separados |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) + mmproj para vision |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen-texto a texto, segun la etiqueta de pipeline. El ajuste fino de Corpus-Lab se aplico en dos etapas: Stage 1 de SFT seguido de Stage 2 con DPO, mediante LoRA sobre 390 modulos (`core_plus_router`) con 46,4 millones de parametros entrenables, 1.479 pares de preferencia y 93 pasos de entrenamiento. El objetivo del ajuste es el razonamiento sobre documentos: citas literales, cumplimiento de etiquetas de reserva y trazabilidad de revisiones.

La model card menciona una etiqueta `pre-blind`, indicando que los conjuntos de evaluacion ciegos (Blind-v2.0 y Blind-Hard-v2.1) aun no se han abierto ni medido; todas las cifras reportadas provienen de conjuntos de desarrollo internos. El repositorio incluye un arnes de ejecucion propio (`qwen4_ko_serve.py` v4.6) con perfil `document` por defecto a temperatura 0, autenticacion mediante `QWEN4_API_KEY`/`LLAMA_API_KEY`, defensa contra Slowloris y un guard opcional de prosa coreana (`--profile writing`). No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento sobre documentos en coreano e ingles.
- Extraccion literal de citas con alta fidelidad al texto original (99,44 % de coincidencia en evaluacion interna).
- Cumplimiento de etiquetas de reserva designadas ("확인 불가") en preguntas sin respuesta en el documento.
- Seguimiento de historiales de revision y rollback en documentos con multiples versiones.
- Cumplimiento de restricciones de relaciones de alta densidad entre entidades.
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`, proyector mmproj incluido).
- Comprension lectora en coreano: KorQuAD y Belebele en subconjuntos internos.
- Resumen de documentos largos con fundamentacion numerica (evaluacion LongSum).
- Servidor OpenAI-compatible integrado para integracion con SDK y herramientas externas.
- Soporte de modo conversacional y tool calling segun los tags del Hub (no detallado en la model card).

## Casos de uso

- **Revision de contratos y politicas en coreano**: el modelo extrae clausulas literales con un 99,44 % de coincidencia exacta en evaluacion interna, lo que permite generar informes de revision con citas verificables y reducir el riesgo de citas fabricadas en entornos legales o de compliance.
- **Sistemas RAG con verificacion de fuentes**: al mantener una tasa de fabricacion de citas de 0 sobre 180 slots evaluados, es adecuado como generador final en pipelines RAG donde cada afirmacion debe estar respaldada por un fragmento del documento recuperado.
- **Deteccion de informacion ausente en documentacion**: el 100 % de cumplimiento de la etiqueta de reserva estricta (frente al 17,5 % del modelo base) lo hace util en flujos donde el modelo debe abstenerse explicitamente cuando un dato no aparece en el documento, como auditorias o analisis de polizas.
- **Trazabilidad de versiones normativas**: con un 100 % de precision en el seguimiento de revisiones y rollbacks (40/40) y un 0 % de valores obsoletos residuales, sirve para consultar normativas o procedimientos que han sufrido modificaciones sucesivas.
- **Atencion al cliente en coreano con base documental**: el arnes incluido expone un servidor OpenAI-compatible en un unico puerto con temperatura 0 por defecto, lo que facilita desplegar un asistente que responda unicamente con informacion de la base de conocimiento y marque como no confirmable lo que no figure.
- **Analisis de documentos escaneados con vision**: el pipeline image-text-to-text y el proyector mmproj permiten procesar imagenes de documentos junto con texto, util en digitalizacion de formularios o revision de documentos con tablas e imagenes.
- **Generacion de informes con fundamentacion numerica**: en la evaluacion LongSum interna alcanza un 91,67 % de fundamentacion numerica en secciones de hasta 5,5K, adecuado para resumenes de informes financieros o tecnicos donde las cifras deben citarse con precision.
- **Despliegue local en estaciones de trabajo**: el formato GGUF Q4_K_M (30,64 GiB) y los scripts `run.sh`/`run.bat` permiten ejecutar el modelo en macOS, Linux y Windows con llama.cpp sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados de evaluaciones internas del autor (guard OFF, GGUF puro), comparados con el modelo base Q4 y la temporada 1 del ajuste:

| Evaluacion | Qwen4 base Q4 | Temporada 1 | Temporada 2 (Step D-93) |
|---|---:|---:|---:|
| Coincidencia literal de citas (H1 Verbatim, 180 slots) | 95,56 % | 96,11 % | 99,44 % (179/180) |
| Aprobacion integral JSON por documento (H1 Full, 60 docs) | 61,67 % | 71,67 % | 78,33 % (47/60) |
| Seguimiento de revisiones y rollback (H5, 40 casos) | 92,5 % | 95,0 % | 100,0 % (40/40) |
| Cumplimiento de etiqueta de reserva estricta (H2, 40 casos) | 17,5 % (amplio 85 %) | 100,0 % | 100,0 % (40/40) |
| Restricciones de relaciones / combinacion de entidades (H3) | 100,0 % / 92,5 % | 95,0 % / 93,75 % | 100,0 % / 85,0 % |
| KorQuAD EM / F1 (subconjunto interno de 278 preguntas) | 76,26 / 89,39 | 78,78 / 90,78 | 80,94 / 93,23 |
| Belebele opcion multiple libre / forzada (subconjunto de 200) | 87,0 % / 77,5 % | 87,5 % / 86,5 % | 89,0 % / 87,5 % |
| LongSum reproduccion de hechos / fundamentacion numerica (36 preguntas, <=5,5K) | 24,07 % / 83,33 % | 25,00 % / 80,56 % | 32,41 % / 91,67 % |

Advertencias del autor: todas las cifras proceden de conjuntos de desarrollo internos; los conjuntos ciegos (Blind-v2.0, Blind-Hard-v2.1) no se han medido. Los subconjuntos de KorQuAD y Belebele no son comparables directamente con los benchmarks completos. La reproduccion de hechos en LongSum tiene un valor absoluto bajo (32,41 %).

Rendimiento de las variantes publicadas por el autor:

| Variante | Hardware | Velocidad medida |
|---|---|---|
| Basalt NVFP4 | DGX Spark | 66,98 tok/s |
| Basalt MXFP8 | DGX Spark | 57,02 tok/s |
| Splash MLX 8-bit | Apple M4 Max | 89,71 tok/s (pico H1 287,9) |
| Splash MLX 4-bit | Apple M4 Max | 122,81 tok/s (pico H1 362,8) |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el GGUF Q4_K_M ocupa 30,64 GiB (32,90 GB) mas 586 MiB del proyector mmproj; se necesita al menos ~32-34 GB de memoria total contando overhead de contexto.
- **GPU recomendadas**: NVIDIA Blackwell (DGX Spark, RTX 5090, PRO 6000) para las variantes Basalt NVFP4/MXFP8; Apple Silicon de 48-64 GB (M4 Max) para Splash MLX 4-bit y 96 GB o mas para Splash MLX 8-bit.
- **Cabe en consumer GPU**: si, en RTX 5090 (32 GB) con la variante NVFP4 (32,02 GiB); el GGUF Q4_K_M requiere ~33 GB, por lo que en GPUs de 24 GB no cabe completo en VRAM.
- **Opciones de despliegue**: llama.cpp b12977+ (via `llama-server`), arnes propio `qwen4_ko_serve.py` v4.6 con API OpenAI-compatible en `http://127.0.0.1:18480/v1`, scripts `run.sh` (macOS/Linux) y `run.bat` (Windows). Compatible con Open WebUI, Cursor y SDK de OpenAI.
- **Latencia y throughput**: no se han publicado cifras para el GGUF Q4_K_M; para variantes cuantizadas en hardware especifico, ver la tabla de benchmarks (57-123 tok/s segun variante y dispositivo).
- **Almacenamiento**: el repositorio completo ocupa 33,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Korean-v2 (este) | 55,5B totales (metadatos Hub) | 64K (perfil por defecto) | Fundamentacion documental en coreano, citas, revisiones | Apache 2.0 | GGUF Q4_K_M, Basalt, Splash MLX |
| Qwen/Qwen4-35B-A3B (base) | ~35B (A3B) | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| Temporada 1 del ajuste (Corpus-Lab) | mismo base | no disponible | Fundamentacion documental en coreano | Apache 2.0 | no disponible en la informacion |
| Variantes Basalt/Splash de este mismo ajuste | mismo base | 64K | Mismo ajuste, distinto formato/hardware | Apache 2.0 | Repositorios separados de Corpus-Lab |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental pre-blind: los conjuntos de evaluacion ciegos no se han medido, por lo que las cifras reportadas pueden no generalizar.
- La aprobacion integral por documento (H1 Full) es del 78,33 %, no del 99,44 %; el autor recomienda usar un arnes de verificacion contra el texto original en produccion.
- La combinacion de entidades (H3) empeoro respecto a la temporada 1: 85,0 % frente a 93,75 %, y el autor reporta un 40 % en la politica de evaluacion mas estricta.
- La reproduccion de hechos en tareas de resumen largo (LongSum) tiene un valor absoluto bajo (32,41 %).
- El autor recomienda el modelo base sin ajustar para codigo y la temporada 1 para escritura libre y ensayos, no esta version.
- Soporte de idiomas limitado a coreano e ingles; no se declara soporte de espanol.
- Riesgo de alucinacion reducido en citas pero no eliminado en tareas de sintesis abierta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas en la informacion disponible.
- Requiere llama.cpp b12977+ y Python 3.9+; los scripts de arranque no conservan permisos POSIX al descargar desde Hugging Face (usar `bash run.sh`).
- El arnes incluye autenticacion por defecto (`QWEN4_API_KEY`/`LLAMA_API_KEY`); exponer el servidor sin clave supone riesgo de acceso no autorizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-GGUF
- Variante Basalt MXFP8/NVFP4: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Basalt
- Variante Splash MLX 8-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-8bit
- Variante Splash MLX 4-bit: https://huggingface.co/Corpus-Lab/Qwen4-35B-A3B-Korean-v2-Splash-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
