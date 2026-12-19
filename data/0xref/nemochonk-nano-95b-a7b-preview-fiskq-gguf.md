# 0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.192.439.439 parametros totales y aproximadamente 7B parametros activos por token. Emplea una arquitectura hibrida que combina tres flujos residuales anchos (Wide Residual), Delta-Product con compuertas Householder, atencion dispersa al estilo DeepSeek (DeepSeek Sparse Attention) y una capa MoE latente con 512 expertos enrutados. El modelo esta orientado a generacion de texto y razonamiento conversacional.

La ficha corresponde a una cuantizacion GGUF publicada por el usuario 0xref bajo el esquema FiskQ (Fisher-Knapsack Quantization), derivada del trunk MXFP4 nativo de 53,38 GB publicado por ggml-org. El objetivo de esta publicacion es ofrecer versiones GGUF de formatos estandar (K-quants e I-quants) que funcionen directamente en `llama.cpp` sin forks personalizados, reduciendo el peso del modelo hasta unos 29,6 GB en la variante IQ2_S para poder ejecutarse en GPU de consumo como una RTX 5090 de 32 GB o Macs de 36 GB.

Su relevancia actual radica en que permite desplegar un MoE de 95B con solo 7B activos en hardware de gama alta de consumo, manteniendo una fidelidad de distribucion medida frente al modelo nativo mediante divergencia KL de vocabulario completo (262k tokens) en cinco dominios, incluido razonamiento conversacional con proteccion especifica en los limites de etiquetas think y fin de turno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 3-stream Wide Residual + Householder Gated Delta-Product + DeepSeek Sparse Attention + Latent MoE de 512 expertos |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | 131.072 tokens (configuracion de ejemplo en `llama-server`); no se especifica contexto maximo nativo |
| Tipos de cuantizacion | Q4_K_XL, IQ4_XS, IQ3_S, Q3_K, IQ3_XXS, IQ2_S (formato GGUF, bloques GGML estandar: Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 95B parametros totales con ~7B activos, que integra tres componentes principales: flujos residuales anchos (Wide Residual), un mecanismo Delta-Product con compuertas Householder y atencion dispersa al estilo DeepSeek (DSA con Lightning Indexer top-2048). La capa MoE es de tipo latente y contiene 512 expertos enrutados por capa. El trunk original se distribuye en formato MXFP4 con un tamano de 53,38 GB.

La cuantizacion FiskQ aplicada por 0xref es un proceso en dos etapas. La etapa 1 realiza una asignacion global de precision mediante un problema de knapsack multiple-choice sobre 369 tensores cuantizables (incluidos los 512 expertos enrutados por capa MoE), optimizando cada tensor con descenso de coordenadas sobre el Hessiano completo (`quantize_cd_vp`), shrinkage Empirical-Bayes por experto y cacheo de activaciones H37, con perfilado sobre sondas de chat multidominio y de razonamiento libres de fuga. La etapa 2 aplica recuperacion end-to-end por divergencia KL, entrenando escalas de superbloque FP16, escalas de salida por experto, normas, hiperconexiones residuales y parametros Delta-Product sobre FineWeb-Edu, Code+Math y trazas de razonamiento de OpenThoughts, con una ponderacion 3x en los limites de etiquetas think y `</s>` para evitar bucles de razonamiento. El codigo de cuantizacion es abierto en `github.com/daboisadasd/fiskq` y se apoya en el trabajo previo de ISTA-DASLab (GSQ+RCO).

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y cierre controlado de turno.
- Codigo y matematicas, con evaluacion especifica en el dominio Code+Math de la tabla KL.
- Contexto largo: el ejemplo de despliegue usa `-c 131072` y la evaluacion incluye LongCtx 4K con DSA Lightning Indexer top-2048.
- Atencion dispersa (DeepSeek Sparse Attention) para eficiencia en contextos extensos.
- MoE latente con 512 expertos enrutados por capa.
- Compatibilidad con `llama.cpp` estandar (`llama-server`, `-ngl`, `-fa`, `--jinja`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento conversacional en produccion: el modelo mantiene coherencia en cadenas de pensamiento con KL de 0,01545 y 96,07% de acuerdo Top-1 en el dominio Reasoning Chat frente al modelo nativo, lo que lo hace adecuado para asistentes que necesitan cerrar correctamente el turno (`</s>` KL de 0,00487) sin bucles de pensamiento.
- Analisis de documentos largos: con ventana de 131.072 tokens y atencion dispersa DSA, puede procesar contratos, informes tecnicos o bases de codigo extensas en una sola pasada sin truncar.
- Generacion y revision de codigo: el dominio Code+Math alcanza KL de 0,02529 (95,13% Top-1) en la variante Q4_K_XL, adecuado para autocompletado, explicacion de codigo y resolucion de problemas matematicos en pipelines de desarrollo.
- Despliegue en estacion de trabajo con GPU de consumo: la variante IQ2_S (~29,6 GB) cabe en una RTX 5090 de 32 GB o en un Mac de 36 GB, permitiendo inferencia local de un MoE de 95B sin infraestructura de servidor.
- Servicio de inferencia con `llama-server`: el ejemplo oficial arranca con `-ngl 99 -fa on -c 131072 --jinja --host 0.0.0.0 --port 8080`, lo que permite exponer una API compatible con clientes OpenAI en una maquina de 64 GB de memoria unificada o doble GPU de 24 GB o mas.
- Fine-tuning o destilacion sobre dominio especifico: al ser un modelo base con licencia de ecosistema abierto y pesos GGUF, sirve como punto de partida para adaptaciones con LoRA o para generar datos sinteticos en dominios tecnicos.
- Evaluacion comparativa de cuantizaciones: las recetas de asignacion Fisher-Knapsack y el `kl_summary.json` permiten a investigadores reproducir y comparar tecnicas de cuantizacion MoE sobre un modelo de 95B.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de divergencia KL de vocabulario completo (262k) frente al modelo nativo MXFP4 de 53,38 GB, para la variante Q4_K_XL:

| Tier | Tamano | FineWeb KL↓ (Top-1↑) | WT2 OOD KL↓ (Top-1↑) | Code+Math KL↓ (Top-1↑) | LongCtx 4K KL↓ (Top-1↑) | Reasoning Chat KL↓ (Top-1↑) | think / `</s>` KL↓ | Media 5 dominios KL↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FiskQ-Q4_K_XL (S2) | 48,12 GB | 0,03293 (92,60%) | 0,03096 (91,58%) | 0,02529 (95,13%) | 0,02272 (93,09%) | 0,01545 (96,07%) | 0,04729 / 0,00487 | 0,02547 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las demas variantes (IQ4_XS, IQ3_S, Q3_K, IQ3_XXS, IQ2_S) estaban en construccion o en cola en el momento de la publicacion y no tienen metricas KL publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: 48,12 GB para Q4_K_XL, ~45,6 GB para IQ4_XS, ~39,6 GB para IQ3_S, ~39,0 GB para Q3_K, ~34,6 GB para IQ3_XXS y ~29,6 GB para IQ2_S (tamanos de archivo; la VRAM real anade overhead de contexto KV y buffers).
- GPU recomendadas: 64 GB de memoria unificada o doble GPU de 24 GB o mas para Q4_K_XL; GPU de 48 GB para IQ4_XS e IQ3_S; RTX 5090 de 32 GB o Mac de 36 GB para IQ2_S.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con la variante IQ2_S; en RTX 4090 de 24 GB no cabe ninguna variante completa en VRAM, aunque puede hacerse offload parcial de expertos a CPU con `-ot ".ffn_.*_exps.=CPU"`.
- Opciones de despliegue: `llama.cpp` (build reciente de `ggml-org/llama.cpp` master con soporte `nemochonk`), `llama-server` con `-ngl 99 -fa on -c 131072 --jinja`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (nativo MXFP4) | 95B totales / ~7B activos | no disponible | Referencia (teacher) | mistral-5-ecosystem-open-weight-license | GGUF en ggml-org (53,38 GB) |
| NemoChonk-Nano-95B-A7B-FiskQ Q4_K_XL (esta ficha) | 95B totales / ~7B activos | 131.072 en ejemplo | KL medio 0,02547 vs nativo; 96,07% Top-1 en razonamiento | mistral-5-ecosystem-open-weight-license | GGUF en 0xref (48,12 GB) |
| NemoChonk-Nano-95B-A7B-FiskQ IQ2_S | 95B totales / ~7B activos | no disponible | Sin metricas publicadas | mistral-5-ecosystem-open-weight-license | En cola (~29,6 GB) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la divergencia KL mide fidelidad respecto al modelo nativo, no veracidad.
- Limitaciones de contexto o idioma: los idiomas soportados no estan declarados; el contexto maximo nativo no se especifica, solo el valor de 131.072 usado en el ejemplo de despliegue.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) impone condiciones que deben revisarse antes de uso comercial; el enlace a los terminos esta en el repositorio del modelo base.
- Caveats de produccion: solo la variante Q4_K_XL esta publicada y verificada; las demas variantes estaban en construccion o en cola, por lo que no deben usarse en produccion hasta su publicacion. Requiere un build reciente de `llama.cpp` de `ggml-org/llama.cpp` master con soporte `nemochonk`; no funciona en versiones antiguas.
- El modelo es una cuantizacion de terceros (0xref) y no una publicacion oficial de Mistral AI; la fidelidad depende del esquema FiskQ y de las sondas de calibracion descritas por el autor.
- La variante Q4_K_XL presenta mayor error en los limites de etiquetas think (KL 0,04729) que en el resto de dominios, aunque el autor reporta ausencia de bucles de razonamiento.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/0xref/NemoChonk-Nano-95B-A7B-Preview-FiskQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- GGUF nativo MXFP4 de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Codigo de cuantizacion FiskQ: https://github.com/daboisadasd/fiskq
- Trabajo previo de ISTA-DASLab (GSQ+RCO): https://huggingface.co/ISTA-DASLab
