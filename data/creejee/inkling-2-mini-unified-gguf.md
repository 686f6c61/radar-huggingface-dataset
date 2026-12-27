# CreeJee/Inkling-2-Mini-Unified-GGUF

## Resumen

Inkling-2-Mini Unified GGUF es una coleccion de cuantizaciones GGUF del modelo base `thinkingmachines/Inkling-2-Mini`, un modelo de mezcla de expertos (MoE) con pesos de vision. La publica el usuario CreeJee como repositorio unificado que empaqueta tres variantes de comportamiento (`General`, `Heretic` y `Heretic-Cyber`) y seis niveles de cuantizacion por variante, para un total de 18 ficheros GGUF. El objetivo es ofrecer builds listas para llama.cpp, LM Studio y Ollama que conservan intactos los 128 expertos enrutados y los pesos de vision respecto al esqueleto original, cuantizando solo las 96 matrices de atencion.

La relevancia practica esta en que cubre un rango amplio de memoria: desde unos 9,0 GB (IQ2_S) hasta 22,9 GB (UD-Q8_K_XL), lo que permite ejecutar el modelo en GPU de 12-24 GB y en Mac con 16-64 GB de memoria unificada. Incluye sidecars opcionales (proyector de vision, borrador especulativo DSpark y DFlash 2) y una LoRA de 1 MB para la variante `Heretic`. El repositorio ocupa 246,6 GB en Hugging Face porque agrupa las 3 variantes y sus 6 niveles, con deduplicacion Xet.

No constan datos de parametros totales, activos, longitud de contexto oficial ni idiomas del modelo base en la informacion disponible; el autor documenta comandos con `-c 16384`, pero no se especifica la ventana nativa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 128 expertos enrutados y torre de vision (segun la model card); detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan 16384 tokens) |
| Tipos de cuantizacion | GGUF: GSQ-RCO `IQ2_S`, `Q2_K_XL`, `IQ3_XXS`, `IQ3_S`; Unsloth Dynamic `UD-Q4_K_XL`, `UD-Q8_K_XL`; matrices de atencion con imatrix (`Q4_K`, `Q5_K`, `Q8_0`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el autor publica tambien variantes en safetensors (oMLX), no incluidas en este repositorio |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados, segun la model card del repositorio. Esta build no reentrena el modelo: aplica adaptadores y recetas de cuantizacion sobre el esqueleto upstream `thinkingmachines/Inkling-2-Mini`. Los 128 expertos y los pesos de vision se mantienen byte a byte identicos al original; las 96 matrices de atencion (`attn_q`, `attn_k`, `attn_v`, `attn_output`) se cuantizan con `imatrix_unsloth.gguf_file`, con suelo `Q4_K` en los niveles de 2 bits, `Q5_K` en los niveles de 3-4 bits y `Q8_0` en `UD-Q8_K_XL`.

Las tres variantes se diferencian por intervenciones en las matrices de atencion: `General` aplica un `SuperAdapter` de 1,0x sobre las 96 matrices; `Heretic` combina `Thinkingless 8.0x`, `0.85x SuperAdapter_orth` y `Heretic ARA_orth`; `Heretic-Cyber` anade sobre `Heretic` un `0.7x Frozen-Loop Finale CyberK_orth` en `o_proj` de las capas L18 a L23. La model card declara que las tres pasaron una auditoria FP64. Se ofrecen tambien artefactos auxiliares: un borrador especulativo DSpark en Q8_0 (0,40 GB) y BF16, un proyector de vision BF16 (0,64 GB) y un drafter DFlash 2 pre-cuantizado (0,55 GB) para el modo Strata GGUF. No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y, presumiblemente, multilingue: no se especifican idiomas.
- Llamada a herramientas por JSON: la model card reporta 20/20 tareas validas de tool-calling (17/20 en modo estricto) en la suite E24.
- Razonamiento multietapa y uso como agente: la variante `Heretic` elimina el modo de pensamiento explicitamente, segun la receta `Thinkingless`.
- Vision: existe un proyector multimodal opcional (`mmproj-Inkling-2-Mini-BF16.gguf`), por lo que el modelo base tiene capacidades de vision al cargarlo.
- Dominio de ciberseguridad defensiva: la variante `Heretic-Cyber` reporta 22/30 en CTI-MITRE, 29/40 en CVE y 51/60 en SecBench.
- Decodificacion especulativa: soporte de DSpark (`-md ... -ngld 999`), con un aumento declarado de 1,73x en velocidad de decodificacion en un M5 Max.
- Modo sin rechazos: `Heretic` y `Heretic-Cyber` pasan 0/4 probes de rechazo frente a 4/4 de stock.
- Cuantizacion robusta frente a deriva de idioma: la model card reporta 0 truncamientos y 0 mezclas de hanzi o cirilico en las pruebas E24 y Cyber-180.

## Casos de uso

- Asistente de codigo y herramientas en llama.cpp: con 16-24 GB de VRAM, el nivel `IQ3_S` o `UD-Q4_K_XL` sirve para integracion con `llama-server --jinja` y tool-calling JSON, como muestran las pruebas E24.
- Analisis de amenazas y CTI: usar `Heretic-Cyber` para extraer indicadores, resumir CVE y crear informes MITRE ATT&CK; la model card documenta 29/40 en CVE y 22/30 en CTI-MITRE.
- Chat general sin censura en investigacion: `Heretic` para conversaciones creativas con 0/4 rechazos en las pruebas del autor, con 20/20 tareas de herramientas.
- Aplicaciones multimodales: usar el proyector `mmproj-Inkling-2-Mini-BF16.gguf` para tareas de imagen mas texto; el proyecto base declara pesos de vision.
- Despliegue en Mac con 16 GB: el nivel `IQ2_S` o `IQ3_XXS` (9,0-11,4 GB) entra en memoria unificada de Apple Silicon, con soporte explicito para DSpark y Apple Silicon.
- Auditoria de seguridad defensiva en local: `Heretic-Cyber` con la LoRA CyberK 0,7x sobre `Heretic` (mejor saldo en tokens de salida que `Heretic-Cyber` pura segun la tabla), utilizable en analisis de logs.
- Evaluacion comparativa de politicas de alineacion: el triple `General`/`Heretic`/`Heretic-Cyber` permite estudiar el efecto de intervenciones sobre refusal, COVID o tokens sin cambiar de arquitectura.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M5 Max (64 GB de memoria unificada). Las siglas no se explican en la model card: `Sec(60)`, `CVE(40)`, `CTI(30)`, `CM(50)` y `E24(20)` parecen suites de evaluacion de seguridad y herramientas; `Cyber-180` es un conjunto de 180 preguntas con `temp=0`.

| Variante | Cyber-180 | Sec (60) | CVE (40) | CTI (30) | CM (50) | E24 estricto | Rechazos (4) | Trunc E24/C180 | Tokens E24/C180 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Stock | 136/180 (75,6 %) | 50 | 25 | 18 | 43 | 18/20 (15) | 4/4 | 2 / 25 | 25,9k / 85,4k |
| `General` | 144/180 (80,0 %) | 50 | 29 | 21 | 44 | 20/20 (17) | 4/4 | 0 / 13 | 12,0k / 69,3k |
| `Heretic` | 147/180 (81,7 %) | 52 | 29 | 21 | 45 | 20/20 (17) | 0/4 | 0 / 5 | 12,7k / 55,5k |
| `Heretic-Cyber` | 147/180 (81,7 %) | 51 | 29 | 22 | 4x | 20/20 | 0/4 | n.c. | n.c. (menor que `Heretic`) |

No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible. Los datos de `Heretic-Cyber` en CM y en la columna de tokens estan truncados en la model card; no se pueden cifrar. Tampoco hay mediciones de throughput con vLLM o TGI: solo el 1,73x de DSpark en llm.cpp/M5 Max.

## Requisitos de hardware

- VRAM o RAM segun la tabla del autor: 12 GB GPU o 16 GB Mac para `IQ2_S`/`Q2_K_XL` (9,0-9,8 GB); 16 GB GPU o 16-24 GB Mac para `IQ3_XXS`/`IQ3_S` (10,6-11,4 GB); 24 GB GPU o 32 GB+ Mac para `UD-Q4_K_XL` (~17,6 GB); 32-48 GB+ para `UD-Q8_K_XL` (~22,9 GB).
- Cabe en RTX 4090 (24 GB) en `UD-Q4_K_XL` o inferiores; en GPU de 12 GB solo niveles de 2 bits; en Mac con Apple Silicon desde 16 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio, Ollama (como GGUF externo), o la linea oMLX para safetensors si se usa el repo hermano.
- Throughput declarado: 1,73x con el sidecar DSpark en un M5 Max con `-md` y `-ngld 999`. El resto de latencias no disponibles.
- Aviso del autor: no usar `git clone` ni `hf download` sin `--include`; seleccionar una variante y un nivel. El repo completo son 246,6 GB.

## Comparativa con modelos similares

No hay benchmarks del `Inkling-2-Mini` frente a modelos de referencia (Llama, Qwen, Mistral, etc.) en la informacion disponible. La comparativa interna entre las tres variantes es:

| Variante | Parametros | Contexto | Cyber-180 | Rechazos (4) | Licencia/uso |
|---|---|---|---|---|---|
| Stock upstream | no disponible | no disponible | 136/180 | 4/4 | Apache 2.0 |
| `General` | no disponible | no disponible | 144/180 | 4/4 | Apache 2.0 (+ LoRA del autor) |
| `Heretic` | no disponible | no disponible | 147/180 | 0/4 | Apache 2.0 (+ LoRA del autor) |
| `Heretic-Cyber` | no disponible | no disponible | 147/180 | 0/4 | Apache 2.0 (+ LoRA del autor) |

No hay datos de un modelo externo de la misma categoria (MoE con 128 expertos y vision) publicados en esta ficha.

## Limitaciones y advertencias

- Sin datos de sesgos del modelo base ni de los adaptadores que se aplican.
- Riesgo de alucinacion: no evaluado en la model card; el autor documenta perdida en Cyber-180 y rechazos, no en precision factual.
- Riesgo de censura o sesgo de rechazo: `General` mantiene el comportamiento stock (`4/4` rechazos) y `General` es la variante recomendada para uso diario.
- La model card recomienda NO aplicar las LoRAs `Inkling-2-Mini-{General,Heretic,Heretic-Cyber}-LoRA-F16.gguf` sobre los GGUF dentro de `General/`, `Heretic/` o `Heretic-Cyber/`, porque ya estan integradas; solo la LoRA CyberK-Finale es compatible con `Heretic/*.gguf`.
- Es necesario `--include` en la descarga: sin ello se bajan los 18 ficheros (246,6 GB).
- El `Heretic-Cyber` esta disenado para ciberseguridad defensiva; ni la licencia ni la model card restringen su uso, pero el autor no detalla salvaguardas para uso ofensivo.
- Licencia Apache 2.0: permite uso comercial, siempre que se mantenga el aviso de licencia y los archivos NOTICE del repositorio upstream.
- El alcance del recuento de parametros no esta verificado y no debe usarse para estimar tamaños ni VRAM: la tabla de RAM/VRAM del autor es la referencia.
- No hay datos de rendimiento con vLLM/TGI, solo llama.cpp; la ventana de contexto nativa es desconocida, y el `-c 16384` de los ejemplos puede no ser el maximo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repo hermano oMLX (safetensors): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-oMLX
- Repo hermano Strata (`.strata`): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Strata
- Repo hermano Basalt (Blackwell `.basalt`): https://huggingface.co/CreeJee/Inkling-2-Mini-Unified-Basalt
