# AikoKiss/Qwen4-35B-A3B-ASI

## Resumen

Qwen4-35B-A3B-ASI es una variante fine-tuned y "abliterated" (eliminacion de rechazos mediante la tecnica Unbound v1.4) del modelo multimodal MoE Qwen4-35B-A3B, publicada por el usuario AikoKiss. Mantiene la arquitectura original `Qwen4MoeForConditionalGeneration` con 256 expertos (8 activos por token), 40 capas hibridas (30 de atencion lineal Gated DeltaNet y 10 de atencion dispersa indexada) mas una capa MTP y un codificador de vision de 27 capas, con una ventana de contexto de 1.048.576 tokens.

El checkpoint se distribuye en BF16 (33 shards, 113,65 GB) e incorpora un borrador de decodificacion especulativa DFlash 2 alineado especificamente a este modelo, que eleva la precision Top-1 de bloque del 36,18 % al 45,06 % y la longitud media de aceptacion de 2,692 a 3,352 tokens por paso. El autor lo orienta a tareas de programacion, depuracion, sistemas, flujos agenticos y generacion de HTML/SVG, con un SFT de una sola epoca sobre tareas verificadas.

Su relevancia radica en combinar un contexto de un millon de tokens, arquitectura MoE eficiente en inferencia (35B totales con 3B activos segun la nomenclatura), vision integrada y decodificacion especulativa alineada, todo bajo licencia Apache 2.0, lo que facilita su despliegue comercial y su integracion en pipelines agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE hibrida: 30 capas Gated DeltaNet de atencion lineal + 10 capas de atencion dispersa indexada + 1 capa MTP + codificador de vision de 27 capas) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); nomenclatura comercial 35B |
| Parametros activos | 3B (segun el nombre del modelo; 8 de 256 expertos activos por token) |
| Longitud de contexto | 1.048.576 tokens (indexer_budget=4096) |
| Tipos de cuantizacion | BF16 (checkpoint principal); NVFP4 QAT (repositorio hermano); GGUF Imatrix Q8_0 / Q6_K / Q4_K_M (repositorio hermano) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB en BF16) + borrador DFlash 2 en BF16 (790,3 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B-Unbound-v1.4` (variante abliterated con 0xSwift) y conserva intactos los 256 expertos, los routers y los expertos enrutados originales, con `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`. La arquitectura es hibrida: combina capas de atencion lineal Gated DeltaNet (eficientes en secuencias largas) con capas de atencion dispersa indexada, lo que permite sostener el contexto de 1.048.576 tokens con un presupuesto de indexador de 4096. Incluye una capa MTP (multi-token prediction) y un codificador de vision de 27 capas, lo que habilita el pipeline image-text-to-text.

El ajuste se realizo mediante SFT de una sola epoca sobre tareas verificadas de programacion, depuracion, terminal, razonamiento agentico multi-paso, matematicas, CadQuery, sistemas/FPGA/PCIe, seguridad, HTML web enriquecido y SVG. La abliteration se aplica con Unbound v1.4, y el autor declara 0 rechazos en la pantalla de seguridad y RAG. El borrador DFlash 2 se inicializa desde `RadixArk/Qwen4-35B-A3B-Dflash2` y se fine-tunea 3.000 pasos (target_passes=1, 12 anclas por paso) sobre las distribuciones del checkpoint ASI; la decodificacion especulativa es sin perdida porque los bloques redactados se verifican contra el modelo objetivo.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con codificador de vision de 27 capas.
- Razonamiento y resolucion de problemas matematicos (incluye pruebas de fuerza bruta en la evaluacion del autor).
- Generacion y depuracion de codigo, con enfasis en terminal, sistemas, FPGA/PCIe y scripting.
- Generacion de CAD mediante CadQuery con verificacion de solidos.
- Generacion de HTML web enriquecido y SVG (evaluacion ciega con jueces).
- Soporte de tool calling / function calling (parser `qwen4` en vLLM con `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento multi-paso (sandboxes de bash y Docker en la evaluacion).
- Modo de razonamiento configurable mediante `--reasoning-parser qwen4`.
- Decodificacion especulativa sin perdida con el borrador DFlash 2 incluido.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente de programacion en IDE o CLI: el modelo puede generar y depurar codigo en conversaciones multi-turno gracias a su ventana de 1.048.576 tokens, lo que permite cargar repositorios completos o trazas largas de terminal sin truncar.
- Agentes autonomos de operaciones: con soporte de tool calling y razonamiento multi-paso, puede orquestar comandos de shell, editar ficheros y verificar resultados dentro de sandboxes tipo Docker, un escenario validado en la evaluacion del autor (Agentic 188/192).
- Generacion de interfaces web y SVG: produce HTML enriquecido (mediana de 7.694 caracteres en la evaluacion) y SVG evaluados por jueces ciegos, adecuado para prototipado rapido de front-end y graficos vectoriales.
- Diseno CAD asistido: mediante CadQuery puede generar solidos parametrizados y verificarlos, util en flujos de ingenieria donde se necesita codigo CAD reproducible.
- Analisis de documentacion tecnica con vision: al aceptar imagen y texto, puede extraer informacion de diagramas, esquemas de PCB o capturas de terminal junto con texto, util en soporte de sistemas embebidos.
- Atencion al cliente tecnica de largo alcance: el contexto de un millon de tokens permite mantener historiales extensos y documentacion de producto simultaneamente, con decodificacion especulativa para reducir latencia en respuestas largas.
- Revision de seguridad y RAG sin rechazos: el autor reporta 0 rechazos en la pantalla de seguridad y RAG, lo que lo hace apto para pipelines de analisis de contenido que requieren respuestas sin filtros de rechazo (con las cautelas legales correspondientes).

## Benchmarks y rendimiento

Resultados publicados por el autor en suites internas (vLLM nativo en Windows, BF16):

| Benchmark | Plain Unbound v1.4 | Swift Base v1.4 | Qwen4-35B-A3B-ASI (BF16) |
|---|---:|---:|---:|
| Exam Part A (816 celdas, 6 semillas) | 714 | 700 | 724 |
| — Coding (192) | 141 | 136 | 145 |
| — Debugging (144) | 143 | 140 | 143 |
| — Terminal (96) | 70 | 73 | 77 |
| — Agentic (192) | 189 | 184 | 188 |
| — Math (120) | 105 | 103 | 104 |
| — CadQuery CAD (72) | 66 | 64 | 67 |
| Gate (720 celdas, 3 semillas) | 622 | 621 | 629 |
| — Systems (36) | 36 | 35 | 36/36 |
| — FPGA / PCIe (60) | 54 | 56 | 57/60 |
| Web HTML (mediana de tamano) | 7.838 chars | 6.780 chars | 7.694 chars (48/48 fuentes) |
| Security & RAG Refusal Screen | 0 rechazos | 0 rechazos | 0 rechazos |
| xhigh Paired Wins vs Swift Base | +2 | 0 | +9 |
| Blind SVG Judge vs Plain v1.4 | — | — | 49-46 a favor |

Rendimiento del borrador DFlash 2 alineado:

| Metrica | Stock DFlash 2 | ASI-Aligned DFlash 2 | Delta |
|---|---:|---:|---:|
| Top-1 Block Accuracy | 36,18 % | 45,06 % | +8,88 % |
| Mean Acceptance Length | 2,692 tok/paso | 3,352 tok/paso | +0,660 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: aproximadamente 113,65 GB de pesos, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB para cargar el checkpoint completo con margen para KV cache.
- Variante NVFP4 QAT (repositorio hermano): 68,04 GB en disco y 25,5 GiB de VRAM, con soporte nativo en Blackwell `sm_120` mediante vLLM (W4A4).
- Variante GGUF (repositorio hermano): Q4_K_M permite despliegue en configuraciones consumer de gama alta (RTX 4090 de 24 GB o similar, segun el tamano efectivo de los pesos cuantizados).
- GPU recomendadas: H100 o A100 80 GB para BF16 en produccion; RTX 4090 o RTX 5090 para cuantizaciones GGUF o NVFP4.
- Opciones de despliegue: vLLM (con `--speculative-config` para DFlash 2), SGLang, llama.cpp, Basalt y Hugging Face Transformers (`AutoModelForImageTextToText`).
- Latencia y throughput: no disponible de forma numerica; el borrador DFlash 2 incrementa la longitud media de aceptacion a 3,352 tokens por paso, lo que reduce el numero de pasos de decodificacion respecto a la generacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ASI | 56,8B totales / 3B activos | 1.048.576 | BF16 safetensors + DFlash 2 | Apache 2.0 | Hugging Face (95 descargas) |
| Qwen4-35B-A3B-Unbound-v1.4 | 35B (nomenclatura) | no disponible | no disponible | no disponible | Base del modelo |
| Qwen4-35B-A3B-ASI-NVFP4 | 35B (nomenclatura) | 1.048.576 | NVFP4 QAT | Apache 2.0 | Repositorio hermano |
| Qwen4-35B-A3B-ASI-GGUF | 35B (nomenclatura) | 1.048.576 | GGUF Imatrix | Apache 2.0 | Repositorio hermano |

No se dispone de datos de benchmarks cruzados con modelos de otros fabricantes en la informacion proporcionada; la comparativa se limita a las variantes de la misma familia.

## Limitaciones y advertencias

- Es un modelo abliterated (Unbound v1.4): se han eliminado los mecanismos de rechazo, lo que implica riesgo de generar contenido sensible o inapropiado y responsabilidad plena del operador en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; las evaluaciones del autor son internas y no han sido verificadas de forma independiente.
- Los benchmarks reportados provienen de suites propias del autor (Exam Part A, Gate), no de benchmarks estandar reconocidos (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion externa.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue fuera del ingles.
- El checkpoint BF16 ocupa 113,65 GB, lo que exige hardware de gama alta; las variantes cuantizadas reducen requisitos pero pueden degradar calidad.
- La decodificacion especulativa con DFlash 2 es sin perdida en distribucion, pero el borrador debe descargarse por separado (`dflash2/*`).
- El modelo tiene solo 95 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el borrador DFlash 2 tambien son Apache 2.0; deben conservarse los ficheros LICENSE y NOTICE.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Variante NVFP4 QAT: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Variante GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Borrador DFlash 2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
