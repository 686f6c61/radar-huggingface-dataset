# laravi/Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF es una suite de cuantizaciones GGUF, publicada por el usuario laravi, del modelo base meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de 30.000 millones de parametros (27.854.794.240 pesos segun los metadatos del Hub) con capacidad de vision y soporte para tool calling. La version GGUF conserva la torre de vision intacta y aplica una ablacion quirurgica de los mecanismos de rechazo ("Tri-Projected Post-Norm Abliteration") con una divergencia KL de 0,0090 frente al base en BF16.

El paquete incluye seis niveles de cuantizacion (IQ2_M, IQ3_M, IQ4_XS, Q4_K_M, Q6_K y Q8_0) en un unico repositorio de 12,5 GB, junto con el proyector multimodal mmproj en Q4_K_M, un componente de decodificacion especulativa denominado DFlash-2 y un archivo auxiliar WSP v4. Esta orientado a inferencia local en Apple Silicon (desde 16 GB de memoria unificada) y GPUs NVIDIA/AMD, lo que lo hace relevante ahora que crece la demanda de modelos multimodales abliterados ejecutables en equipos de consumo.

Las etiquetas y la model card apuntan a arquitectura hibrida con vision, decodificacion especulativa propia y soporte de contexto de hasta 1M de tokens en configuraciones cuantizadas concretas, aunque no se detalla la arquitectura interna del transformer en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con torre de vision y decodificacion especulativa DFlash-2 (tipo de backbone no especificado) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | Hasta 256k en configuraciones f16; hasta 1M en configuraciones hibridas segun la model card (depende de cuantizacion) |
| Tipos de cuantizacion | IQ2_M, IQ3_M, IQ4_XS, Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es multimodal (pipeline image-text-to-text), con una torre de vision que se conserva sin alteraciones en este quantizado. Sobre el backbone no se detalla si es transformer puro, MoE o hibrido SSM; solo consta que el paquete incluye cinco capas "tap" de DFlash-2 protegidas y un modulo de decodificacion especulativa llamado DFlash-2 LowVRAM-L3 de 862 MiB. Se menciona tambien un componente auxiliar WSP v4 de 26 MiB y una asignacion de precision "IsoPhysics" basada en una sonda DKL sobre 418 tensores en BF16, que fija todos los 52 tensores `attn_k/v` en Q8_0 para proteger la fidelidad de la atencion.

No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO), porque esta publicacion es un requantizado de un modelo ya entrenado. La innovacion destacable aqui es el proceso de abliteracion y post-procesado: ablacion post-norm con proyeccion triple (divergencia KL de 0,0090 frente al base en BF16), un proceso de "alignment healing" con ORPO y una asignacion de cuantizacion guiada por importancia (imatrix con dkl-probe) que protege las capas criticas de atencion y los adaptadores DFlash-2. La model card menciona el uso de etiquetas think para el modo de razonamiento.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think y parametro de esfuerzo de razonamiento (`--reasoning-effort`).
- Codigo: la model card reporta 6/6 (100%) en una suite propia de programacion de sistemas y algoritmos en Python con tests ocultos.
- Vision multimodal: pipeline image-text-to-text con proyector mmproj incluido y sin pesos de vision alterados.
- Tool calling y function calling (etiquetas `tool-calling` y `agentic-coding`).
- Soporte para flujos de agentes y razonamiento multi-paso en entornos como OpenCode.
- Capacidades multilingues limitadas a ingles y chino.
- Modo "Omni" de vision y texto segun configuracion de contexto (hasta 1M en configuraciones hibridas).
- Compatible con endpoints y con `llama-server` y Ollama mediante nombre `-hf`/`hf.co`.
- Comportamiento "uncensored": ablacion de mecanismos de rechazo con impacto minimo (KLD 0,0090).

## Casos de uso

- Inferencia local en portatiles Apple: el paquete IQ2_M (9,17 GiB) permite ejecutar un modelo de 27,85B con vision en un Mac de 16 GB (M1 a M4), con 20,4 a 32,2 tokens/s segun la model card; es adecuado para desarrollo offline y prototipado sin GPU dedicada.
- Asistente de programacion en entornos locales: integrado en OpenCode o similar via `llama-server` con tool calling, puede generar codigo, ejecutar tests y resolver tareas de sistemas con contexto amplio (128k–256k) gracias al backend de atencion flash (`-fa on`) y KV en f16.
- Analisis de imagenes y documentos en empresa: el proyector mmproj Q4_K_M (1,2 GiB) mantiene la vision operativa; util para extraccion de informacion de capturas o diagramas dentro de flujos agenticos.
- Atencion al cliente multilingue ingles/chino: los dos idiomas soportados cubren mercados concretos con contexto largo que permite mantener conversaciones multi-turno extensas sin reenviar historial.
- Investigacion en seguridad de modelos y evals de abliteracion: la publicacion documenta metodo, KLD y denominados "dkl-probe"; util como punto de partida para estudios de ablacion reproducible sobre modelos abiertos.
- Ejecucion local en GPUs de consumo: las variantes IQ4_XS (16,6 GiB) y Q4_K_M (18,7 GiB) caben en RTX 3090/4090 de 24 GB y en RTX 5090 de 32 GB, lo que permite pipelines de agentes autonomos en estaciones de trabajo sin servidor.
- Decodificacion especulativa en entornos con VRAM limitada: el modulo DFlash-2 LowVRAM-L3 (862 MiB) acelera la generacion en GPUs con poca memoria, manteniendo la fidelidad de las capas tap seleccionadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Prueba | Metrica | Valor | Notas |
|---|---|---:|---|
| WikiText-2 (wikitext-2-raw-v1, test) | Perplexity | 7,1032 | 40x512 chunks, IQ2_M 9,17 GiB; mejora de -0,522 frente al IQ2_M de la comunidad |
| Suite 6 tareas de sistemas y algoritmos Python (tests ocultos) | Pass rate | 100,0% (6/6) | a 20,4 tok/s en Apple M4 16 GB |
| Fidelidad de ablacion (Tri-Projected Abliteration, BF16) | KL divergence por token | 0,0090 | respecto al modelo base |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- IQ2_M (9,17 GiB): Mac de 16 GB (M1–M4) y GPUs de 12 GB; contexto recomendado 256k hibrido de texto y 128k "Live Omni"; 20,4–32,2 tok/s en MacBook base M4 de 16 GB.
- IQ3_M (~13,5 GiB): Mac de 24 GB (M3/M4/M4 Pro) y GPU de 16 GB; vision completa en GPU y DFlash-2.
- IQ4_XS (~16,6 GiB): Mac de 24 GB, RTX 3090 y RTX 4090 (24 GB); contexto 128k–256k con modulo LowVRAM-L3.
- Q4_K_M (~18,7 GiB): Mac de 32–36 GB y RTX 5090 (32 GB); nivel 4-bit de uso diario con vision en GPU.
- Q6_K (~24,8 GiB): Mac de 36–48 GB (M3/M4 Max, M4 Pro 48 GB).
- Q8_0 (~31,8 GiB): Mac de 48–192 GB (M4 Max / Ultra); precision de referencia 8-bit.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`), Ollama >= 0.40.25 (`ollama run hf.co/...`), LM Studio y entornos compatibles con GGUF.
- Requisitos adicionales: proyector mmproj (1,2 GiB) para vision, DFlash-2 LowVRAM-L3 (862 MiB) y WSP v4 (26 MiB).
- Latencia y throughput: 20,4–32,2 tok/s en un Apple M4 de 16 GB con IQ2_M; no se publican cifras para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF (laravi) | 27,85B | Hasta 256k–1M segun config | Apache 2.0 | GGUF multi-cuantizacion | Abliterado, vision intacta, DFlash-2, WSP v4 |
| Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF (laravi) | 27,85B | No disponible | Apache 2.0 | GGUF (solo IQ2_M) | Repositorio previo v1.0/v2.0/v3.0 con solo IQ2_M; la publicacion actual amplia a seis niveles |
| meta-models/Muse-Glimmer-1.5-30B (base) | 27,85B | No disponible | Apache 2.0 | Safetensors (presumible) | Modelo original sin abliteracion, base de estos quantizados |

Alternativas de terceros con el mismo tamano (30B) y caracteristicas comparables (vision + abliteracion + GGUF) no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo; pueden emerger respuestas a peticiones sensibles que el modelo base filtraria. Validar en produccion segun politicas internas.
- La ablacion introduce degradacion parcial (KLD 0,0090 medido en BF16); aunque pequena, no es nula y puede afectar tareas de seguridad o alineacion.
- Edicion de pesos sobre un modelo base opaco: el autor de este quantizado no es el fabricante original; conviene contrastar resultados con `meta-models/Muse-Glimmer-1.5-30B`.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (campo `verified: false` en model-index).
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Los contextos de 1M de tokens dependen de configuraciones hibridas y precision reducida en KV; verificar fidelidad en casos reales.
- Algunos nombres de backends y versiones (Ollama >= 0.40.25, DFlash-2, WSP v4) pueden no existir en entornos estandar; confirmar compatibilidad antes de desplegar.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un derivado con pesos modificados (abliteracion) conviene revisar responsabilidades de redistribucion si se reempaqueta.
- El repositorio esta recien creado (2027-01-01) con 0 descargas y 0 likes; no hay evidencia comunitaria de calidad ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Uncensored-IsoPhysics-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio complementario (launchers v3.0, OpenCode config, Glimmer OS v3, benchmarks): https://github.com/lucky0612/muse-glimmer-1.5-16gb-mac
- Repositorio anterior IQ2_M (v1.0/v2.0/v3.0): https://huggingface.co/laravi/Muse-Glimmer-1.5-30B-Abliterated-IQ2_M-GGUF
- Especificaciones para agentes (llms.txt): https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms.txt
- Especificaciones completas (llms-full.txt): https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/llms-full.txt
- AGENTS.md: https://raw.githubusercontent.com/lucky0612/muse-glimmer-1.5-16gb-mac/main/AGENTS.md
