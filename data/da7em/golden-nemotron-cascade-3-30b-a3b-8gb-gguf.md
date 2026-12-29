# Da7em/Golden-Nemotron-Cascade-3-30B-A3B-8GB-GGUF

## Resumen

Golden Nemotron-Cascade-3-30B-A3B-8GB-GGUF es una cuantizacion comunitaria no oficial del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Da7em. El modelo base es un Mixture-of-Experts (MoE) de arquitectura hibrida Nemotron-H con capas Mamba-2, orientado a razonamiento, codigo agentico y uso de herramientas. La cuantizacion emplea el metodo FiskQ (V20 Stage-1 CD-VP + Stage-2 GPU-Resident KL Recovery) y preserva los 128/128 expertos enrutados en las 23 capas MoE, sin poda de expertos ni cuantizacion Q2 o MXFP4.

El repo ofrece dos niveles de cuantizacion GGUF (IQ4_NL-S2 de 19,14 GB y Q5_0-S2 de 22,33 GB) disenados para permitir la ejecucion del modelo en GPUs de consumo con 8, 12, 16 y 24 GB de VRAM mediante llama.cpp, con perfiles predefinidos para contextos de 32K a 256K tokens. El proyecto incluye scripts de descarga y ejecucion automatica con deteccion de VRAM libre, asi como verificacion de integridad mediante SHA-256.

Es relevante para desarrolladores que necesitan desplegar localmente un modelo MoE de ~31,6 mil millones de parametros totales con capacidad de razonamiento y tool calling en hardware de consumo, aunque el autor advierte explicitamente de que es una cuantizacion no oficial sin afiliacion con NVIDIA y de que el modelo es solo texto (sin codificador de vision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts hibrida (Nemotron-H) con capas Mamba-2 y 23 capas MoE |
| Parametros totales | 31.577.940.288 (~31,6 B) segun metadatos del Hub |
| Parametros activos | 3B (indicado en el nombre A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 256K tokens segun perfiles del autor (32K a 256K) |
| Tipos de cuantizacion | GGUF con IQ4_NL-S2 y Q5_0-S2 (metodo FiskQ); sin Q2 ni MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (campo license: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de arquitectura hibrida Nemotron-H que combina capas Mamba-2 con capas con mezcla de expertos (MoE). Segun la model card, dispone de 23 capas MoE con 128 expertos enrutados por capa, todos intactos tras la cuantizacion comunitaria (sin poda). El modelo base tiene un tamano de pesos BF16 de 63,18 GB segun la referencia del autor, lo que representa aproximadamente 31,6 mil millones de parametros totales.

Esta version GGUF es una cuantizacion comunitaria generada con FiskQ V20, con una primera fase (Stage-1 CD-VP) y una segunda fase de recuperacion KL residente en GPU (Stage-2 GPU-Resident KL Recovery). El autor reporta mediciones de acuerdo Top-1 de tokens y divergencia KL frente al modelo BF16 completo, verificadas en GPUs fisicas RTX 4070 8GB y RTX 5090 24GB con versiones de llama.cpp b13562 y b13736. No se dispone de informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento con modo de razonamiento configurable: el script permite `--reasoning-budget 4096` y la configuracion YAML para agentes declara `supports_reasoning: true`.
- Codigo y matematicas: el autor reporta pruebas de "Blind Math" (10/10 en ambos niveles) y codigo Python ejecutable (5/6 en IQ4_NL-S2 y 6/6 en Q5_0-S2 con `max_tokens >= 16384`).
- Tool calling y function calling: reportado 12/12 (100%) en precision funcional y de esquema en ambos niveles, con 0 fugas XML.
- Uso en agentes: el repositorio incluye AGENT_SETUP.md, SKILL.md y un snippet YAML para Hermes con `supports_tools: true`.
- Capacidad multilingue: no disponible.
- Vision: no. El autor indica explicitamente que es un modelo solo texto, sin codificador de vision ni `mmproj`.
- Contexto largo: perfiles verificados hasta 256K tokens con pruebas de recuperacion tipo NIAH (6/6 en 8GB y 24/24 a 30/30 en 24GB).

## Casos de uso

- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno y contextos de hasta 128K-256K tokens, lo que permite incorporar historial extenso e informacion de producto sin truncar el contexto.
- Generacion de codigo en produccion: con tool calling funcional y verificacion reportada del 100% en esquema, puede integrarse en pipelines que invocan herramientas (ejecutores, busca de codigo, linters) mediante function calling.
- Agentes de codificacion en local: los scripts y perfiles para 8GB-24GB permiten ejecutar agentes de programacion sin conexion, usando el modo de razonamiento con presupuesto configurable.
- Asistente de razonamiento matematico: el autor reporta resultados 10/10 en Blind Math en ambos niveles, adecuado para resolucion de problemas paso a paso en entornos locales.
- Procesamiento de documentos largos y recuperacion de informacion: las pruebas NIAH (Needle In A Haystack) verificadas hasta 253K tokens permiten aplicar el modelo a busqueda sobre repositorios o documentos de gran extension.
- Prototipado de agentes con tool use en hardware de consumo: la disponibilidad de scripts de ejecucion automatica con deteccion de VRAM y presets por GPU facilita el despliegue en estaciones de trabajo con RTX 4070 8GB o superiores.
- Evaluacion y benchmarking local de cuantizaciones: el repo incluye sumas SHA-256 y scripts reproducibles, util para investigadores que comparan cuantizaciones GGUF frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos del autor corresponden a metricas propias de fidelidad de cuantizacion y pruebas internas:

| Metrica reportada | IQ4_NL-S2 (19,14 GB) | Q5_0-S2 (22,33 GB) |
|---|---:|---:|
| Chat Top-1 (acuerdo frente a BF16) | 97,5% | 97,8% |
| Code + Math Top-1 | 96,4% | 97,0% |
| Tools Top-1 | 95,3% | 96,5% |
| KL 5 dominios | 0,02464 | 0,01567 |
| Tool-calling (funcional y esquema) | 12/12 | 12/12 |
| Blind Math | 10/10 | 10/10 |
| Codigo Python ejecutable | 5/6 | 6/6 |
| Bucles de repeticion | 0/30 | 1/30 |

Rendimiento de inferencia reportado por hardware:

| Hardware | Perfil | Decode corto | Decode contexto lleno | NIAH |
|---|---|---:|---:|---:|
| RTX 4070 8GB + i9-13900H | IQ4_NL-S2 8gb-128k (ncmoe 41/44) | 45,92-46,84 tok/s (47,85 a 32K) | 33,89 tok/s a 126K | 6/6 (126.287 tok) |
| RTX 4070 8GB + i9-13900H | IQ4_NL-S2 8gb-256k (ncmoe 46) | 44,88 tok/s | 33,39 tok/s a 253K | 6/6 (253.113 tok) |
| RTX 5090 Laptop 24GB | IQ4_NL-S2 24gb-256k (ncmoe 0) | 200,7 bench / 173,6 live | 127,34 tok/s a 257K | 24/24 (64K-256K) |
| RTX 5090 Laptop 24GB | Q5_0-S2 24gb-q5 (ncmoe 0/1) | 197,4 bench / 168,0 live | 146,4 (126K) / 124,65 (257K) | 30/30 (64K-256K) |

## Requisitos de hardware

- VRAM: el nivel IQ4_NL-S2 de 19,14 GB esta orientado a 8, 12, 16 y 24 GB con descarga de expertos a CPU (`--n-cpu-moe`); el nivel Q5_0-S2 de 22,33 GB esta orientado a 24 GB o mas.
- GPU verificadas por el autor: RTX 4070 8GB (perfiles 8gb-32k, 8gb-128k, 8gb-128k-safe, 8gb-256k, 8gb-256k-moecache) y RTX 5090 Laptop 24GB (24gb-256k, 24gb-q5, 24gb-q5-256k).
- Cabe en GPU de consumo: si, con 8 GB de VRAM usando el nivel IQ4_NL-S2 y `--n-cpu-moe`, con throughput reportado de ~45 tok/s en corto y ~33-34 tok/s en contexto lleno.
- Despliegue: llama.cpp (versiones b13562 y b13736 verificadas), con scripts `run_golden_cascade3_windows.ps1` y `run_golden_cascade3_linux.sh`; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill/TTFT no disponible en la informacion proporcionada (la model card lo anuncia pero el texto aparece cortado); decode segun tabla anterior.

## Comparativa con modelos similares

Dentro del propio repositorio, el autor compara las dos cuantizaciones frente a BF16 y frente a una cuantizacion externa (`0xref`):

| Modelo | Tamano | KL 5 dominios | Top-1 Chat | Notas |
|---|---:|---:|---:|---|
| BF16 (referencia) | 63,18 GB | 0 | 100% | Modelo completo, 128/128 expertos |
| Golden IQ4_NL-S2 | 19,14 GB | 0,02464 | 97,5% | Universal 8-24 GB |
| Golden Q5_0-S2 | 22,33 GB | 0,01567 | 97,8% | 24 GB |
| Q5_0_XL de `0xref` | 24,41 GB | 0,01675 | no disponible | Segun cifras citadas por el autor |
| IQ4_NL de `0xref` | no disponible | 0,03405 | no disponible | Segun cifras citadas por el autor |

Otras alternativas de la misma categoria (modelos MoE de ~30B) no estan presentes en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion comunitaria no oficial, no afiliada ni respaldada por NVIDIA, segun advierte el propio autor.
- Modelo solo texto: no dispone de codificador de vision ni archivo `mmproj`; no acepta imagenes.
- Idiomas soportados no declarados; no hay informacion sobre rendimiento fuera del ingles.
- No se dispone de benchmarks estandar publicados (MMLU, HumanEval, GSM8K); las metricas reportadas son pruebas internas del autor y sus KL frente a BF16, no un ranking objetivo frente a otros modelos.
- En 8GB de VRAM el prefill/TTFT puede ser lento; la model card lo advierte como autocorregible.
- En ejecucion en 8GB se requiere descarga de expertos a CPU (`--n-cpu-moe`), lo que implica perdida de throughput frente a VRAM completa; el autor reporta 0 B de swap en las pruebas.
- El nivel Q5_0-S2 registro 1/30 bucles de repeticion, frente a 0/30 en IQ4_NL-S2.
- Las tareas de codigo ejecutable necesitan `max_tokens >= 16384` para alcanzar 5/6 o 6/6; con 8.192 bajan a 4/6 y 5/6.
- Licencia OpenMDW 1.1 ("other"): deben revisarse sus terminos antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Da7em/Golden-Nemotron-Cascade-3-30B-A3B-8GB-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Archivos auxiliares citados en el repo: AGENT_SETUP.md, SKILL.md, hermes_provider_snippet.yaml, SHA256SUMS.txt, run_golden_cascade3_windows.ps1, run_golden_cascade3_linux.sh (disponibles en el propio repositorio)
