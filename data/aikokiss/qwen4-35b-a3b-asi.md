# AikoKiss/Qwen4-35B-A3B-ASI

## Resumen
Qwen4-35B-A3B-ASI es un ajuste fino del modelo multimodal MoE Qwen4-35B-A3B, publicado por AikoKiss el 18 de diciembre de 2026. Se construye sobre la base Qwen4-35B-A3B-Unbound-v1.4 (una variante "abliterated", sin mecanismos de rechazo) y aplica un SFT de una sola epoca orientado a programacion, depuracion, tareas de terminal, flujos agenticos multi-paso, matematicas, diseno CAD con CadQuery y generacion web.

El modelo emplea la arquitectura `Qwen4MoeForConditionalGeneration` (tipo `qwen4_moe`) con 40 capas hibridas: 30 de atencion lineal Gated DeltaNet y 10 de atencion dispersa indexada, mas una capa MTP y un codificador visual de 27 capas. La configuracion MoE declara 256 expertos con 8 activos por token, aunque los metadatos del Hub indican 56.823.261.843 parametros totales en pesos; la nomenclatura "35B-A3B" sugiere del orden de 35.000 millones de parametros totales y 3.000 millones activos, cifra que no coincide con el recuento del Hub y conviene verificar antes de planificar el despliegue.

Su relevancia actual radica en que combina una ventana de contexto de 1.048.576 tokens con un borrador de decodificacion especulativa DFlash 2 alineado al checkpoint (`mean_AL` de 3,352 tokens por paso frente a 2,692 del borrador original), lo que reduce el coste de inferencia sin alterar la distribucion de salida. Se distribuye en BF16 (113,65 GB, 33 shards) bajo licencia Apache 2.0, con variantes NVFP4 y GGUF en repositorios hermanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_moe`), hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas de atencion dispersa indexada + 1 capa MTP + codificador visual de 27 capas |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (la nomenclatura del modelo indica 35B; discrepancia no aclarada en la model card) |
| Parametros activos | 3B segun la nomenclatura "A3B" (no confirmado en la model card); 8 de 256 expertos activos por token |
| Longitud de contexto | 1.048.576 tokens (`indexer_budget=4096`) |
| Tipos de cuantizacion | BF16 (este repositorio); NVFP4 QAT y GGUF `Q8_0` / `Q6_K` / `Q4_K_M` en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,65 GB) + borrador DFlash 2 en `dflash2/model.safetensors` (790,3 MB, BF16) |

## Arquitectura y entrenamiento
El modelo combina atencion lineal Gated DeltaNet en 30 de sus 40 capas con atencion dispersa indexada en las 10 restantes, lo que permite sostener un contexto de 1.048.576 tokens con un presupuesto de indexador de 4096. La capa MoE mantiene los 256 expertos del modelo base con `moe_intermediate_size=512` y `shared_expert_intermediate_size=512`, y conserva intactos los routers y expertos enrutados originales al fusionarse sobre `Qwen4-35B-A3B-Unbound-v1.4`. Incorpora una capa MTP (multi-token prediction) y un codificador visual de 27 capas para la entrada imagen-texto.

El entrenamiento consiste en un SFT de una sola epoca sobre tareas verificadas de programacion, depuracion, terminal, agentica multi-paso, matematicas, CadQuery, sistemas/FPGA/PCIe, seguridad y generacion web HTML enriquecida. No se documenta el volumen de tokens ni la composicion del dataset, ni si hubo RLHF o DPO. Como innovacion destaca el borrador DFlash 2 incluido en `dflash2/`, inicializado desde `RadixArk/Qwen4-35B-A3B-Dflash2` y ajustado durante 3.000 pasos (`target_passes=1`, 12 anclas por paso) sobre las distribuciones del checkpoint ASI: la precision top-1 de bloque pasa de 36,18% a 45,06% y la longitud media de aceptacion de 2,692 a 3,352 tokens por paso. La decodificacion especulativa es sin perdida, ya que los bloques propuestos se verifican contra el modelo objetivo.

## Capacidades
- Generacion de texto y razonamiento multimodal imagen-texto mediante el codificador visual de 27 capas.
- Programacion y depuracion: 145/192 en la suite de coding y 143/144 en debugging segun los tests internos del autor.
- Uso de terminal y entornos bash, con 77/96 en la suite de terminal.
- Flujos agenticos multi-paso, con 188/192 en la suite agentica.
- Razonamiento matematico: 104/120 en la suite de matematicas.
- Diseno CAD con CadQuery: 67/72.
- Conocimiento de sistemas, FPGA y PCIe: 36/36 en sistemas y 57/60 en FPGA/PCIe.
- Generacion web HTML y escenas 3D con Three.js (7.694 caracteres de mediana en HTML, 48/48 fuentes tipograficas).
- Soporte de tool calling y function calling via vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Decodificacion especulativa con borrador DFlash 2 alineado.
- Capacidad multilingue: no disponible; la model card no documenta idiomas.
- Generacion de SVG: marcada como defectuosa y en desarrollo activo.

## Casos de uso
- Asistencia de programacion en produccion: con tool calling y un contexto de mas de un millon de tokens, puede analizar repositorios completos, proponer parches y ejecutar comandos de verificacion dentro de pipelines de CI/CD.
- Depuracion automatizada de fallos: la puntuacion de 143/144 en la suite de debugging y el soporte de terminal lo hacen adecuado para agentes que reproducen errores, leen trazas y aplican correcciones iterativas.
- Agentes autonomos multi-paso: 188/192 en tareas agenticas y 36/36 en sistemas permiten construir flujos que encadenan llamadas a herramientas, comandos de shell y consultas a documentacion.
- Ingenieria de hardware y sistemas: el conocimiento especifico de FPGA y PCIe (57/60) lo orienta a generacion de HDL, scripts de sintesis y diagnostico de configuraciones de perifericos.
- Diseno CAD parametrico: con 67/72 en CadQuery puede generar scripts de modelado solido verificables por el propio motor CAD.
- Generacion de interfaz web y escenas 3D: produce HTML con fuentes integradas y escenas Three.js, util para prototipado rapido de frontales y demos interactivas.
- Procesamiento de documentos largos con imagenes: la ventana de 1.048.576 tokens y el codificador visual permiten ingestas de contratos, informes tecnicos o planos con preguntas cruzadas sobre multiples documentos.
- Inferencia de bajo coste con decodificacion especulativa: el borrador DFlash 2 alineado (3,352 tokens aceptados por paso) reduce el numero de pasadas del modelo objetivo en despliegues de alto trafico.

## Benchmarks y rendimiento

Resultados de las suites internas ejecutadas por el autor (vLLM nativo en Windows, precision BF16):

| Benchmark | Unbound v1.4 | Swift Base v1.4 | Qwen4-35B-A3B-ASI (BF16) |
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
| Web HTML (mediana de caracteres) | 7.838 | 6.780 | 7.694 (48/48 fuentes) |
| Security & RAG Refusal Screen | 0 rechazos | 0 rechazos | 0 rechazos |
| Victorias emparejadas `xhigh` vs Swift Base | +2 | 0 | +9 |

Alineacion del borrador especulativo DFlash 2:

| Metrica | DFlash 2 original | DFlash 2 alineado ASI | Delta |
|---|---:|---:|---:|
| Precision top-1 de bloque | 36,18% | 45,06% | +8,88% |
| Longitud media de aceptacion (`mean_AL`) | 2,692 tok/paso | 3,352 tok/paso | +0,660 |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. Los datos de la variante GGUF (v2, `nchapman_v19`) mencionan LiveCodeBench v6 Hard con 8/12 pass@2 frente a 7/12 del modelo base, y una reduccion del 22,3% en tokens, pero corresponden a otro checkpoint.

## Requisitos de hardware
- VRAM estimada en BF16: en torno a 114 GB solo para pesos, mas cache KV y activaciones que dependen de la longitud de contexto. No es viable en GPU de consumo.
- VRAM estimada en NVFP4 QAT (repositorio hermano): 25,5 GiB en disco 68,04 GB, con kernels nativos para Blackwell `sm_120` (W4A4) en vLLM.
- VRAM estimada en GGUF: segun la cuantizacion; `Q8_0` y `Q6_K` requieren decenas de GB, `Q4_K_M` es la opcion mas reducida del conjunto publicado.
- GPU recomendadas: para BF16, H100, H200 o A100 de 80 GB en configuracion multi-GPU; para NVFP4, GPU Blackwell serie RTX 50 o B200.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni NVFP4 completo; solo cabe en configuraciones GGUF muy cuantizadas y con contexto reducido.
- Opciones de despliegue documentadas: vLLM (con `--trust-remote-code`, `--dtype bfloat16` y `--speculative-config` para DFlash 2), SGLang, llama.cpp, Basalt y Hugging Face Transformers (`AutoModelForImageTextToText` con `trust_remote_code=True`).
- Latencia y throughput: no disponible; no se publican cifras de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suites del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ASI (BF16) | 56,8B en pesos del Hub (nomenclatura 35B/A3B) | 1.048.576 | Exam A 724/816, Gate 629/720 | Apache 2.0 | Hugging Face, 121 descargas |
| Qwen4-35B-A3B-Unbound-v1.4 | no disponible | no disponible | Exam A 714/816, Gate 622/720 | no disponible | base referenciada |
| Qwen4-35B-A3B-Swift-v1.4 | no disponible | no disponible | Exam A 700/816, Gate 621/720 | no disponible | base referenciada |
| Qwen4-35B-A3B-ASI-NVFP4 | no disponible | no disponible | Exam A 716/816, Gate 633/720 | Apache 2.0 | repositorio hermano |
| Qwen4-35B-A3B-ASI-GGUF (v2) | no disponible | no disponible | LCBv6 Hard 8/12 pass@2 | Apache 2.0 | repositorio hermano |

Los datos comparativos disponibles se limitan a las variantes del mismo linaje publicadas por el autor; no hay informacion sobre modelos de otros fabricantes en la busqueda proporcionada.

## Limitaciones y advertencias
- La generacion de SVG es defectuosa segun la propia model card.
- El proceso de abliteration (`Unbound v1.4`) elimina mecanismos de rechazo: la suite de seguridad y RAG registra 0 rechazos, lo que implica ausencia de filtrado en contenidos sensibles y riesgo legal en despliegues publicos.
- Riesgo de alucinacion no cuantificado; los benchmarks presentados son suites internas del autor, no evaluaciones independientes, y no hay resultados en MMLU, HumanEval o GSM8K.
- No se documentan los idiomas soportados, ni la composicion del dataset de SFT, ni el numero de tokens de entrenamiento, lo que dificulta evaluar sesgos linguisticos o culturales.
- Discrepancia entre la nomenclatura del modelo (35B, A3B) y los parametros totales declarados por el Hub (56,8B); conviene verificar la configuracion real antes de dimensionar infraestructura.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo del repositorio.
- La decodificacion especulativa solo es sin perdida si se usa el borrador DFlash 2 alineado correctamente configurado; un borrador desalineado degradaria la aceptacion sin error visible.
- El repositorio pesa 197,7 GB, muy por encima del tamano de los pesos BF16 (113,65 GB), por la inclusion de artefactos adicionales.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada al operador toda la responsabilidad sobre el contenido generado.
- Solo 121 descargas y 0 likes en el momento de la consulta: modelo con validacion comunitaria practicamente nula.

## Enlaces
- Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Variante NVFP4: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Variante GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Borrador DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
