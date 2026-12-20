# ccrok/StrataQ-Qwen4-35B-A3B

## Resumen

StrataQ-Qwen4-35B-A3B es un adaptador de memoria a largo plazo de tipo puro tensor, denominado QSA (Stratified QSA Evolving Tensor Memory), desarrollado por el usuario ccrok y publicado bajo licencia MIT. No es un modelo completo, sino un adaptador de calibración de 38,77 MiB (20,3 millones de parámetros) que se acopla a los backbones congelados Qwen/Qwen4-35B-A3B y Qwen/Qwen4-35B-A3B-FP8, sin mutar ningún parámetro del modelo base.

El adaptador resuelve el problema de la memoria persistente en conversaciones y documentos de muy largo alcance sin recurrir a bases de datos RAG externas ni almacenar texto crudo en las páginas de memoria: todo el estado es numérico y se organiza en dos niveles (L1 en VRAM de GPU y L2 en RAM del host). Con un presupuesto activo de L1 de 54.784 tokens (313,59 MiB, por debajo de 320 MiB), declara un 94,0 % en LoCoMo y un 70,0 % en BEAM-10M (11,43 millones de tokens), con una regresión nula y bit-exacta cuando la memoria está desactivada.

Su relevancia actual radica en que propone una alternativa ligera y de código limpio a los sistemas de memoria basados en recuperación externa, compatible hacia atrás con los formatos de cable de memt_qwen4, y con un coste de adaptador de menos de 40 MiB frente a los cientos de gigabytes de un backbone de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QSA (Stratified QSA Evolving Tensor Memory) sobre backbone transformer Qwen4-35B-A3B congelado; memoria de dos niveles L1 (GPU) / L2 (RAM host) |
| Parametros totales | 20.321.460 parametros en el adaptador (38,77 MiB en BF16); backbone no incluido |
| Parametros activos | No disponible (el backbone base es A3B, pero el adaptador no detalla su reparto de expertos) |
| Longitud de contexto | Ventana de contexto configurable de 64K a 1M tokens; L1 activo por defecto de 54.784 tokens; ventana L2 de 131K a 2,1M tokens segun perfil |
| Tipos de cuantizacion | FP8 y BF16 en el backbone; Asym-INT4 en el nucleo de L1 y KIVI INT2 en segundo plano; adaptador en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (best_strataq_adapter.safetensors) y JSON de configuracion (best_adapter_config.json) |

## Arquitectura y entrenamiento

StrataQ es un adaptador de memoria parametrica que se inserta en diez capas QSA del backbone Qwen4-35B-A3B (capas 3, 7, 11, 15, 19, 23, 27, 31, 35 y 39). El estado de memoria se divide en un nivel L1 en VRAM de GPU, con un presupuesto activo por defecto de 54.784 tokens comprimidos en Asym-INT4 con fondo KIVI INT2 (313,59 MiB), y un nivel L2 en RAM del host que almacena paginas puramente numericas, sin texto ni token_ids. La consolidacion es de horizonte movil y se denomina evolving: combina una cabecera HEAD, una etapa A de adelgazamiento de anclas con coste inferior a 2 ms y una etapa B de fusion de deltas en reposo mediante Changelog.

El perfilado automatico se desacopla en dos ejes: el eje 1 asigna la RAM del host a L2 (desde compact de 131K hasta max_1m de 2,1M de ventana reciente) y el eje 2 asigna VRAM y ventana de contexto a L1 (con el perfil canonical_320mib por defecto para ventanas de 64K a 1M). El proyecto se presenta como una implementacion clean-room de la especificacion matematica de MemT-1.0 (arXiv:2610.26825v3), sin copiar codigo PolyForm y sin ser un fork. La model card advierte explicitamente de que casi toda la arquitectura, implementacion, entrenamiento y evaluacion fueron generados de forma autonoma por IA (Gemini 4 / Antigravity), sin garantia de ausencia total de errores en cifras o logica interna. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Memoria a largo plazo persistente en conversaciones y documentos de hasta 11,43 millones de tokens (BEAM-10M) sin base de datos RAG externa.
- Almacenamiento puramente numerico en paginas de memoria, sin texto crudo ni token_ids, lo que reduce la exposicion de datos sensibles en memoria.
- Consolidacion evolutiva de memoria con ventana movil (HEAD, adelgazamiento de anclas y fusion de deltas).
- Compatibilidad hacia atras con los formatos de cable memt_qwen4, memt-qwen4 y memt-*.
- Regresion nula bit-exacta cuando la memoria esta desactivada (memory_read=False = 0,0 %).
- Perfilado automatico desacoplado de RAM del host y VRAM/ventana de contexto.
- Capacidades heredadas del backbone Qwen4-35B-A3B (generacion de texto, razonamiento, codigo), no detalladas en la informacion disponible.
- Soporte multilingue limitado a ingles y chino.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional de largo plazo: el modelo mantiene el hilo de conversaciones de hasta 11,43 millones de tokens gracias a la memoria L1/L2 y a la consolidacion evolutiva, sin necesidad de un RAG externo ni de reenviar el historial completo.
- Atencion al cliente multi-turno: con un L1 activo de 54.784 tokens y una ventana L2 de hasta 2,1M, puede recordar preferencias, incidencias previas y datos de cuenta a lo largo de sesiones extensas.
- Analisis de documentos extensos: para corpus de 100K a 1M de tokens (informes, expedientes, contratos) el perfil canonical_320mib mantiene un equilibrio entre precision y coste de VRAM (48,38 GiB en BEAM-10M con batch=5).
- Agentes de memoria persistente en produccion: al ser un adaptador de 38,77 MiB sobre un backbone congelado, se puede desplegar y versionar de forma independiente sin redistribuir el modelo base.
- Auditoria y cumplimiento: al no almacenar texto crudo en las paginas de memoria, el estado persistente es numerico y facilita controles de privacidad y retencion de datos.
- Investigacion sobre memoria parametrica: sirve como implementacion de referencia MIT de la especificacion MemT-1.0 para reproducir y comparar con sistemas de recuperacion externa.
- Evaluacion de presupuestos de memoria: los perfiles de barrido (ctx_32k_l1_28k, ctx_128k_canonical_320mib, ctx_256k_l1_128k, ctx_512k_l1_256k) permiten ajustar el coste de VRAM segun el caso de uso.

## Benchmarks y rendimiento

Resultados verificados en NVIDIA RTX PRO 6000 Blackwell 96GB con DeepSeekJudge y memory_read=False = 0,0 %:

| Benchmark | Escala de contexto | StrataQ (FP8) | StrataQ (BF16) | Líneas base publicadas |
|---|---:|---:|---:|---|
| LoCoMo | ~25K tok | 94,0 % | 94,0 % | Hindsight 92,0 % · Honcho 89,9 % · MemOS 88,83 % · OpenViking 82,86 % |
| PersonaMem-v2 | ~34K tok | 72,0 % | 68,0 % | MemOS 40,58 % |
| HaluMem | ~195K tok | 94,0 % | 90,0 % | MemOS 80,91 % |
| LongMemEval-S | ~115K tok | 84,0 % | 90,0 % (2 % alucinacion) | Hindsight-20B 83,6 % · Hindsight-120B 89,0 % · MemOS 89,2 % |
| BEAM (100K / 500K) | 100K–500K tok | 60,0 % | 66,0 % (100K: 75,0 %) | MemOS 56,75 % · Hindsight-500K 71,1 % · Hindsight-100K 75,0 % |
| BEAM-1M | 1,02M tok | 46,0 % | 60,0 % | MemOS 56,75 % · Hindsight-1M 73,9 % |
| BEAM-10M | 11,43M tok | 70,0 % (247,56 ms TTFT) | 70,0 % (349,03 ms TTFT) | Hindsight 64,1 % (+5,9 %) · MemOS 56,75 % (+13,25 %) |

Barrido de presupuesto L1 frente a ventana de contexto (Sweep A, BEAM-10M, FP8, batch=5):

| Perfil | Ventana de contexto | Presupuesto L1 activo | Presupuesto del indexador | VRAM pico (+Δ / por slot) | TTFT medio | Tiempo total | BEAM-10M Judge |
|---|---:|---:|---:|---:|---:|---:|---:|
| ctx_32k_l1_28k | 32K | 28.672 tok (171,75 MiB) | 32K | 42,92 GiB (+7,58 GiB / 1,52 GiB por slot) | 177,21 ms | 316,6 s | 65,0 % |
| ctx_128k_canonical_320mib (por defecto 64K–1M) | 128K | 54.784 tok (313,59 MiB <= 320 MiB) | 65K | 48,38 GiB (+13,05 GiB / 2,61 GiB por slot) | 241,47 ms | 398,8 s | 65,0 % |
| ctx_256k_l1_128k | 256K | 131.072 tok (728,00 MiB) | 65K | 64,36 GiB (+29,02 GiB / 5,80 GiB por slot) | 392,32 ms | 807,3 s | 55,0 % |
| ctx_512k_l1_256k | 512K | 262.144 tok (1.440,00 MiB) | 131K | 91,84 GiB (+56,50 GiB / 11,30 GiB por slot) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en BEAM-10M con FP8 y batch=5, el perfil por defecto ctx_128k_canonical_320mib consume 48,38 GiB de VRAM pico (+13,05 GiB sobre el backbone, 2,61 GiB por slot). El perfil ctx_32k_l1_28k baja a 42,92 GiB y el ctx_256k_l1_128k sube a 64,36 GiB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (entorno de los benchmarks verificados); por los picos de VRAM, se necesitan GPUs con al menos 48 GiB para el perfil por defecto en batch=5, como A100 80GB, H100 80GB o H200.
- Cabe en GPU de consumo: no disponible; los picos de 42,92–48,38 GiB en batch=5 superan la VRAM de las GPU de consumo actuales (RTX 4090 con 24 GiB).
- Opciones de despliegue: la libreria declarada es strataq, con compatibilidad con las interfaces publicas Apache-2.0 de Qwen4, transformers y SGLang; no se detallan opciones de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: TTFT medio de 177,21 ms (perfil 32K), 241,47 ms (perfil por defecto 128K), 392,32 ms (perfil 256K) y 247,56 ms en BEAM-10M con FP8 (349,03 ms con BF16); tiempo total de 316,6 s, 398,8 s y 807,3 s en los perfiles 32K, 128K y 256K respectivamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento BEAM-10M | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| StrataQ-Qwen4-35B-A3B | Adaptador de memoria QSA sobre Qwen4-35B-A3B | 20,3M en adaptador (38,77 MiB) + backbone | Hasta 1M (ventana L2 hasta 2,1M) | 70,0 % | MIT | Hugging Face y GitHub |
| Hindsight | Sistema de memoria de referencia | Hasta 120B segun variante | Hasta 1M | 64,1 % | no disponible | no disponible |
| MemOS | Sistema de memoria de referencia | no disponible | 100K–500K | 56,75 % | no disponible | no disponible |
| Honcho | Sistema de memoria de referencia | no disponible | ~25K (LoCoMo) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que casi toda la arquitectura, implementacion, entrenamiento y evaluacion fueron generados de forma autonoma por IA (Gemini 4 / Antigravity), sin garantia de que cada cifra o pieza de logica interna este libre de errores.
- Riesgo de alucinacion: en LongMemEval-S con BF16 se reporta un 2 % de alucinacion; el resto de benchmarks no detalla tasas de alucinacion.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- La licencia MIT del adaptador no cubre necesariamente el backbone Qwen4-35B-A3B, cuyos terminos deben revisarse por separado antes de uso comercial.
- El adaptador no incluye los pesos del backbone: el despliegue requiere descargar Qwen/Qwen4-35B-A3B o Qwen/Qwen4-35B-A3B-FP8 por separado.
- Los picos de VRAM de 42,92–48,38 GiB en batch=5 impiden el despliegue en GPU de consumo.
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta, lo que sugiere un proyecto muy reciente o sin validacion comunitaria amplia.
- El perfil ctx_256k_l1_128k muestra una caida de precision del 10,0 % respecto al perfil por defecto por un L1 demasiado amplio; ampliar el presupuesto de memoria no garantiza mejores resultados.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no deben asumirse en produccion sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/ccrok/StrataQ-Qwen4-35B-A3B
- Repositorio GitHub: https://github.com/CHEN-CR-JS/StrataQ
- Licencia en GitHub: https://github.com/CHEN-CR-JS/StrataQ/blob/main/LICENSE
- Issues y PRs: https://github.com/CHEN-CR-JS/StrataQ/issues
- Paper MemT-1.0: https://arxiv.org/abs/2610.26825
- Repositorio MemT-1.0: https://github.com/MemTensor/MemT-1.0
