# Beer-Gut-Boomer/MiniCPM5-2B-Pascal-sm61-GGUF

## Resumen

MiniCPM5-2B-Pascal-sm61-GGUF es una reedición cuantizada en GGUF del modelo base `openbmb/MiniCPM5-2B`, publicada por el usuario Beer-Gut-Boomer bajo la colección "Pascal Factory". El aporte no es un nuevo modelo entrenado desde cero, sino un pipeline de requantización específicamente optimizado para GPUs NVIDIA Pascal (`sm_61`: GT 1030, GTX 1050 Ti, GTX 1060/1070/1080, GTX 1080 Ti, Tesla P40, Quadro P6000) y hosts x86 heredados con AVX1/F16C.

El modelo resultante es de 2.000 millones de parámetros (según el nombre y el modelo base), orientado a generación de texto conversacional y a servir como sub-agente ligero en entornos con 2–4 GB de VRAM. La model card declara un presupuesto de razonamiento de 8.192 tokens en modo *thinking* (etiquetas think) y una ventana de contexto total de 32.768 tokens.

Su relevancia actual reside en que permite ejecutar un modelo moderno de 2B en hardware descartado o de gama baja que no soporta `BF16` ni cuantizaciones de 5 bits, mediante formatos puros `Q4_K`/`Q4_1`/`Q6_K`/`Q8_0` con normas y routers en `F32`. Los archivos van desde 1,45 GiB (Q4_K_M) hasta 3,96 GiB (Q8_0 con DoRA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la model card; SSM mencionado en el pipeline de cuantizacion como tensores presentes) |
| Parametros totales | 2B (segun nombre del modelo y base `openbmb/MiniCPM5-2B`; sin verificar por el autor) |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | 32.768 tokens declarados; presupuesto de *thinking* de 8.192 tokens |
| Tipos de cuantizacion | `Q4_K_M`, `Q4_1`, `Q6_K`, `Q8_0`, con normas/routers/SSM en `F32`; sin `BF16`/`F16`/`IQ*`/`Q3_K`/`Q5_K`/`F64` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3), `safetensors` no disponible |

Tabla de archivos publicados:

| Archivo | Tamano | Nivel de optimizacion | Pipeline aplicado |
|---|---:|---|---|
| `minicpm5-2b-PF-FP64Master-DORA-Q4_K_M.gguf` | 3,10 GiB | Tier-3 (FP64 I-Matrix + DoRA) | I-Matrix FP64 sobre maestro F32 + DoRA BF16 completo (r=32, alpha=64, normas/SSM F32 sin congelar), merge exacto en FP64 |
| `minicpm5-2b-PF-FP64Master-DORA-Q8_0.gguf` | 3,96 GiB | Tier-3 (FP64 I-Matrix + DoRA) | Igual que el anterior en `Q8_0` |
| `minicpm5-2b-PF-Q4_K_M.gguf` | 1,45 GiB | Tier-3 (FP64 I-Matrix + LoRA) | I-Matrix FP64 + LoRA BF16 fusionada en FP64 (base v2) |
| `minicpm5-2b-PF-Q6_K.gguf` | 2,05 GiB | Tier-3 (FP64 I-Matrix + LoRA) | Igual que el anterior en `Q6_K` |
| `minicpm5-2b-PF-Q8_0.gguf` | 2,50 GiB | Tier-3 (FP64 I-Matrix + LoRA) | Igual que el anterior en `Q8_0` |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura del modelo base `openbmb/MiniCPM5-2B`; unicamente indica que la cuantizacion requiere distinguir tensores lineales, normas, routers y SSM, lo que sugiere la presencia de componentes state-space junto a la atención transformer. No se proporciona numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La model card menciona "JustRL II deep thinking" como fuente del presupuesto de razonamiento.

El trabajo técnico de este repositorio es el pipeline de requantizacion en cuatro fases: primero un *upcast* sin perdida a maestro `BF16` con escalas calculadas en `FP64` y `TF32` desactivado; segundo una adaptacion LoRA/DoRA con estimador de gradiente directo sobre `Q4_K` (QAT), fusionada shard a shard en `FP64`; tercero una calibracion `llama-imatrix` en `BF16` sobre un corpus de codigo Python y text general; y cuarto una cuantizacion lineal en una sola pasada a formatos compatibles con `sm_61`, seguida de auditoria (`.audit.json`). Existen cuatro niveles de optimizacion declarados (Tier-1 a Tier-4), siendo Tier-3 el mas alto presente en este repositorio; Tier-4, con poda REAP y recuperacion KL-DoRA, se describe pero no se aplica aquí.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Modo de razonamiento extendido con presupuesto de 8.192 tokens (etiquetas think).
- Enrutamiento de herramientas y salida JSON (la model card recomienda usarlo como worker de sub-agentes y para tool routing).
- Redaccion local rapida (borradores de codigo y texto).
- Integracion con `llama.cpp`, Ollama y Ollama Hub mediante etiquetas de cuantizacion estandar.
- Compatibilidad de ejecucion en `sm_61` con DP4A y directivas de memoria de Pascal.
- Idiomas y capacidades de vision/audio: no disponibles.

## Casos de uso

- Sub-agente de bajo VRAM: desplegado como worker en un entorno orquestado con 2–4 GB de tarjeta Turing/Pascal, encargado de subtareas acotadas (clasificar, extraer JSON, resumir) mientras un modelo mayor atiende el razonamiento principal.
- Enrutamiento de herramientas en pipelines JSON: gracias a la salida JSON declarada y al soporte de `llama.cpp`/Ollama, puede decidir a que herramienta externa invocar y devolver la llamada en formato estructurado.
- Borradores de codigo en homelab: usando `Q6_K` o `Q8_0` (2–2,5 GiB) sobre una GTX 1050 Ti o P2000, el modelo genera fragmentos de Python y scripts de automatizacion en local sin enviar datos a la nube.
- Asistente conversacional embebido en documentacion o foros: con la ventana de 32.768 tokens puede mantener hilos largos de soporte; usar `Q4_K_M` (1,45 GiB) permite incluso ejecucion en GT 1030 de 2 GB.
- Ejecucion en portatiles viejos con GPU MX150 o Quadro P600: `Q4_K_M` a 1,45 GiB deja margen de KV cache y encaja en GPUs de 2 GB, habilitando asistencia offline.
- Pipelines de agentes con razonamiento ligero: el modo de 8.192 tokens de *thinking* es suficiente para planeo de 2–3 pasos sin necesidad de hardware de gama alta.
- Servidor local de pruebas con multiples sub-agentes: al ser tan ligero en `Q8_0` (2,5 GiB), se pueden cargar varias instancias en una GPU de 24 GB (P40 o P6000) para paralelizar consumo de cola.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparativas numericas; solo describe el pipeline de optimizacion y los niveles de cuantizacion.

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` ~1,45 GiB de pesos; `Q6_K` ~2,05 GiB; `Q8_0` ~2,50 GiB; variantes `FP64Master-DORA` ~3,10 GiB (Q4_K_M) y ~3,96 GiB (Q8_0). Hay que sumar KV cache y overhead runtime; la model card indica margen de "KV headroom" y limita el conjunto in-VRAM a `<=44,5 GiB` en configuracion mono o bi-GPU tensor-split.
- GPU recomendadas: GT 1030 2 GB / MX150 / Quadro P600 para `Q4_K_M`; GTX 1050 Ti 4 GB / Quadro P1000 / P2000 (4–5 GB) para `Q6_K` y `Q8_0`; tarjetas mayores (GTX 1060, 1070, 1080, 1080 Ti, Tesla P40, Quadro P6000) para mayor contexto y concurrencia.
- Cabe en consumer GPU de gama baja: si, la certificate es precisamente para Pascal de 2–6 GB.
- Stack software obligatorio: driver 580 LTS (o `nvdriver` P2P) y CUDA 12.6–12.9 (< 13.0). Requiere GGUF v3 estándar; los kernels son `sm_61` con DP4A.
- Opciones de despliegue: `llama.cpp`, Ollama (auto-detecta las variantes por nombre), servidores GGUF compatibles; vLLM/TGI con GGUF no están mencionados en la documentacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pascal-sm61-GGUF | 2B (no verificado) | 32.768 (8.192 thinking) | No disponible | Apache-2.0 | GGUF en Hugging Face; solo relies en sm_61 |
| `openbmb/MiniCPM5-2B` (modelo base) | 2B | No disponible en la info | No disponible | Apache-2.0 | Pesos originales en Hugging Face (no se detalla formato) |
| Alternativas de 2B en GGUF para GPUs Turing+ | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa numerica con otros modelos de 2B no puede realizarse porque no hay datos de benchmark publicados en la informacion disponible.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real tras la requantizacion Tier-3 no esta medido de forma cuantitativa.
- La model card solo declara el presupuesto de contexto (32.768) sin verificar en pruebas reproducibles; la calidad mas allá de 8K de *thinking* no esta documentada.
- La familia de cuantizaciones "Q4_K_M" es una etiqueta de nombre; el archivo Q4_K_M correspondiente al DoRA pesa 3,10 GiB, es decir, mucho mas que el Q4_K_M estandar de 2B, lo que puede confundir en despliegue y ocupacion de VRAM.
- Riesgo de alucinacion no evaluado: no se aportan datos de factuality ni pruebas de despliegue en produccion.
- Restricciones de arquitectura: los kernels son exclusivos para `sm_61`; en GPUs mas nuevas el soporte no esta garantizado. Requiere CUDA 12.6–12.9 (< 13.0) y driver 580 LTS.
- Sin soporte de `BF16`/`F16` nativo en el modelo: la model card advierte explicitamente que se eliminan intermediarios `F16`, lo que puede afectar a precisión numérica en cierto hardware.
- No se declaran idiomas soportados: el comportamiento multilingue no esta verificable.
- Licencia Apache-2.0: permite uso comercial, pero el autor no aporta clausula de garantia; la responsabilidad recae en el usuario.
- Procedencia: el repositorio es un trabajo comunitario de cuantizacion ("Beer-Gut-Boomer"), no oficial de OpenBMB.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/MiniCPM5-2B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Guia visual `sm_61` / GPU Finder: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Coleccion Starter HomeLab Tier: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Coleccion completa `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Soporte al autor (enlace de donacion en la model card): https://buy.stripe.com/6oU28r4U30UCfmmd4G2Nq00
- Soporte mensual (enlace de donacion en la model card): https://buy.stripe.com/fZueVd3PZavceii9Su2Nq01
