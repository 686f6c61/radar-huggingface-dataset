# keptn/ling-3.0-flash-sante-exl3

## Resumen

Ling-3.0-flash-Sante KTQ-v1 es una cuantizacion de precision mixta del modelo base inclusionAI/Ling-3.0-flash-Sante, un modelo de lenguaje de arquitectura BailingMoeV3 con 42 capas (35 de atencion lineal KDA y 7 de atencion MLA con KV comprimida), 512 expertos enrutados con top-8 activos y una ventana de contexto nativa de 262.144 tokens. La cuantizacion la publica el usuario keptn bajo el formato propietario KTQ-v1 (Knapsack Trellis Quant) y el runtime Radiance, orientado especificamente a GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB) sobre ROCm.

El modelo resuelve un problema concreto: ejecutar un MoE de gran tamano con contexto muy largo en hardware AMD consumer y de estacion de trabajo, algo para lo que el ecosistema de cuantizacion mainstream (GGUF, EXL2) tiene soporte limitado en RDNA 4. La cuantizacion usa asignacion Knapsack DP con Hessianas ponderadas por router y splits de bits por capa y proyeccion (K2.75 a K6.0), con un presupuesto medio de 1/8 bits por peso en los expertos enrutados.

Es relevante ahora porque el repo incluye un drafter especulativo MTP nativo de una capa (blk.42) empaquetado en cada contenedor, alcanzando 227,3 t/s de decodificacion combinada en b=1 a 300 W sobre una R9700 (578,0 t/s con concurrencia 8, 66,2% de aceptacion MTP-3). El modelo base esta orientado al dominio clinico y medico, aunque el autor advierte explicitamente de que no es un dispositivo medico ni esta validado clinicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoeV3: 42 capas (35 KDA linear-attention + 7 MLA compressed-KV), MoE con 512 expertos enrutados y top-8 activos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 de 512 expertos enrutados) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con precision mixta; presupuestos medios de 3.50, 3.75, 4.50 y 5.00 bpw en expertos enrutados; splits por capa y proyeccion K2.75..K6.0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato nativo de Radiance), con plugin radiance-ktq (ktq-2.9.0-r0.6.10 o superior) |
| Tamano del repo | 275,4 GB (incluye todos los ficheros de la escalera de cuantizacion) |
| Modelo base | inclusionAI/Ling-3.0-flash-Sante |
| Runtime | Radiance (radiance-ktq), ROCm, AMD RDNA 4 |
| KV cache | 9,00 KiB/token en BF16 (solo 7 capas MLA) |

## Arquitectura y entrenamiento

El modelo base BailingMoeV3 combina dos mecanismos de atencion: 35 capas usan KDA (atencion lineal) y solo 7 capas usan MLA con KV cache comprimida, lo que reduce drasticamente el coste de memoria del contexto largo (9,00 KiB/token en BF16 frente a los cientos de KiB tipicos de un transformer denso). Sobre esa columna vertebral se monta un MoE con 512 expertos enrutados y top-8 activos, mas expertos compartidos (denominados K6.0 en la model card). El modelo incorpora ademas un modulo MTP (Multi-Token Prediction) nativo de una capa, empaquetado como `blk.42`, que actua como drafter especulativo.

La cuantizacion KTQ-v1 se construye con asignacion Knapsack DP sobre Hessianas `H_down` ponderadas por router, con splits de bits anclados por capa y proyeccion. Los expertos compartidos y el tronco denso se mantienen en K6.0, mientras que los expertos enrutados bajan hasta K2.75. Se aplica tambien "activation stamping" `a8g128` en las activaciones densas y se fusionan las proyecciones `attn_fg` de KDA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en el dominio medico y clinico, con especializacion declarada en el nombre del modelo (Sante).
- Razonamiento multi-paso y procesamiento de contexto muy largo (hasta 262.144 tokens nativos).
- Decodificacion especulativa nativa mediante MTP de una capa, con hasta 3 tokens especulativos y ventana adaptativa.
- Capacidad de servir con concurrencia alta (`max-num-seqs: 8` en las configuraciones recomendadas).
- No es multimodal: la model card indica explicitamente que la version 3.0 es solo texto y que debe omitirse `vision-tower-placement`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion clinica asistida por LLM: el modelo puede procesar historiales largos y notas clinicas de hasta 262.144 tokens en una sola pasada, lo que permite resumir o extraer informacion de expedientes extensos sin truncar. Adecuado por su contexto nativo y su ajuste al dominio medico, siempre con supervision humana.
- Evaluacion de cuantizaciones en hardware AMD: el repo proporciona una escalera de cuatro ficheros (m350, m375, m450, m500) con metricas KL frente a BF16, lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de la precision mixta en tareas clinicas.
- Despliegue en estaciones de trabajo con 2x Radeon AI PRO R9700: el fichero m350 cabe 100% en VRAM con 291.872 tokens de KV en BF16, permitiendo servir 2,2 sesiones completas de 131k con concurrencia 8 sin offload a host.
- Generacion aumentada por recuperacion (RAG) sobre corpus medicos: el contexto de 262k permite inyectar decenas de documentos de referencia en un solo prompt, reduciendo la necesidad de pipelines de chunking agresivo.
- Procesamiento por lotes de documentos largos: con 6.844 t/s de prefill a 2k y 3.868 t/s a 64k en 2x R9700, es viable procesar lotes de informes o articulos cientificos en un servidor pequeno.
- Desarrollo de asistentes de documentacion clinica: el drafter MTP-3 integrado ofrece 227,3 t/s en b=1, suficiente para interfaces conversacionales interactivas en una unica GPU de 32 GiB.
- Prototipado de agentes con razonamiento extendido: la combinacion de contexto largo y decodificacion especulativa permite cadenas de razonamiento largas sin penalizacion excesiva de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion (KL divergence y Top-1 frente a referencias BF16 de HF) y de rendimiento del runtime:

| Fichero | Tamano | `med_eval_v1` KL (Top-1) | `eval160` KL (Top-1) | Decodificacion (300 W) |
|---|---:|---:|---:|---:|
| m350 | 54,44 GiB | 0,01555 (94,85%) | 0,02653 (94,59%) | 227,3 t/s (TP2) |
| m375 | 57,96 GiB | 0,01200 (95,60%) | 0,02173 (95,30%) | TP2 (no medido) |
| m450 | 68,51 GiB | 0,00736 (96,51%) | 0,01421 (96,40%) | TP4 (no medido) |
| m500 | 75,55 GiB | 0,00666 (96,94%) | 0,01233 (96,88%) | TP4 (no medido) |

Rendimiento adicional declarado en 2x R9700: 6.844 t/s de prefill a 2k, 3.868 t/s a 64k, 578,0 t/s de decodificacion con concurrencia 8, 66,2% de aceptacion MTP-3 y 1,87x de aceleracion frente a MTP-0.

## Requisitos de hardware

- VRAM: 54,44 GiB (m350), 57,96 GiB (m375), 68,51 GiB (m450) y 75,55 GiB (m500) de pesos exactos en formato `.rad`.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB en configuracion TP2 (m350 y m375) o TP4 (m450 y m500). No hay soporte declarado para NVIDIA en esta publicacion.
- Cabe en consumer GPU: no en una unica GPU de 24 GB; requiere al menos 2x 32 GB para el fichero mas pequeno, o 4x 24/32 GB para m450.
- Opciones de despliegue: runtime Radiance con plugin radiance-ktq (ktq-2.9.0-r0.6.10 o superior, que aporta `bailing_ktq`, `ktqi` y `libr4d_bailing`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria de host: 384 MiB para `token_embd` mas pool de 16-24 GiB segun el fichero cuando se usa `expert_tiered` en TP2.
- Contexto puro en VRAM (TP2, 2x 32 GB): m350 admite 291.872 tokens de KV BF16; m375 admite 65.536 tokens en VRAM pura u 131k+ con `expert_tiered` y `host-pool-mib: 2048`.
- Latencia y throughput: 227,3 t/s en b=1 y 578,0 t/s con c=8 sobre 2x R9700 (m350). El resto de ficheros no tiene mediciones de decodificacion publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-Sante KTQ-v1 (este) | MoE 512 expertos top-8 (totales no disponibles) | 262.144 | `.rad` / Radiance (ROCm, RDNA 4) | MIT | Hugging Face, 872 descargas |
| inclusionAI/Ling-3.0-flash-Sante (BF16) | MoE 512 expertos top-8 | 262.144 | safetensors / transformers | no disponible en la informacion | Hugging Face |
| Cuantizaciones GGUF o EXL2 del mismo base | no disponible | no disponible | GGUF / EXL2 | no disponible | no disponible |

No se dispone de datos de rendimiento de terceros para comparar directamente; la unica comparacion cuantitativa disponible es la de los propios ficheros KTQ frente a la referencia BF16 del modelo base.

## Limitaciones y advertencias

- No es un dispositivo medico ni esta validado clinicamente. El autor prohibe explicitamente usar las salidas para diagnosticar, tratar, curar, prevenir, triagear, prescribir o guiar decisiones clinicas o de salud.
- Riesgo de alucinacion: la model card advierte de errores plausibles, citas fabricadas, dosis incorrectas y contraindicaciones omitidas; la cuantizacion anade aproximacion adicional respecto a BF16.
- Restriccion de hardware: el formato `.rad` y el plugin radiance-ktq solo funcionan en el runtime Radiance sobre ROCm y RDNA 4; no es portable a otros ecosistemas sin reconversion.
- Requiere al menos 2x 32 GB de VRAM para el fichero mas pequeno; no cabe en GPUs consumer de 24 GB individuales.
- El modelo base es solo texto; no admite torre de vision.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento fuera del ingles o el chino sin evaluacion previa.
- Licencia MIT en la cuantizacion, pero la licencia y condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Estado de investigacion y desarrollo: el autor distribuye el modelo "AS IS", sin garantia de ningun tipo y sin asumir responsabilidad por el uso.
- El repo pesa 275,4 GB porque incluye los cuatro ficheros de la escalera; la descarga debe seleccionarse por fichero concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keptn/ling-3.0-flash-sante-exl3
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash-Sante
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Plantilla de configuracion TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
