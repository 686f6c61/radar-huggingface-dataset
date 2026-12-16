# DadoKingdomLab/Kuroshio-1-GGUF

## Resumen

Kuroshio-1-GGUF es la distribucion en formato GGUF de Kuroshio-1, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35B parametros totales y 3B activos (etiqueta 35b-a3b), desarrollado por Dado Kingdom Lab (autor Yelban) a partir de OpenUncensored/Qwen4-35B-A3B-Uncensored y, en ultima instancia, del Qwen4-35B-A3B de Qwen. El modelo esta orientado a alineacion factual y "de-framing" narrativo en cuatro variantes linguisticas (chino tradicional de Taiwan, chino simplificado, ingles y japones), con enfasis en la precision de hechos historicos e institucionales de Taiwan y Japon.

La relevancia tecnica de esta publicacion concreta reside en el proceso de conversion: se fusionan 311 tensores BF16 mediante SLERP (t=0.78) y se integra el cabezal oficial de decodificacion especulativa MTP (multi-token prediction) de Qwen4-35B-A3B en una unica pasada de conversion a GGUF y cuantizacion, evitando doble cuantizacion. Se ofrecen cuatro niveles (IQ4_XS, Q4_K_M, Q6_K y Q8_0) con la capa de salida lm_head protegida en Q8_0 para preservar la calidad de los glifos en chino tradicional y japones.

El modelo esta pensado para despliegue local en llama.cpp, Ollama y LM Studio, y se publica bajo licencia Apache-2.0. La ficha se basa en la informacion disponible en la model card y los metadatos del Hub; algunos datos (contexto nativo, composicion exacta del dataset, benchmarks completos) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 (etiqueta qwen4exp), con bloque MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); etiqueta comercial 35B-A3B |
| Parametros activos | 3B (según etiqueta 35b-a3b) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (con imatrix multilingue), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zh-TW (chino tradicional de Taiwan), zh-CN (chino simplificado), en (ingles), ja (japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP integrado y output.weight en Q8_0 |

## Arquitectura y entrenamiento

Kuroshio-1 es un modelo MoE derivado de Qwen4-35B-A3B. La model card describe un proceso de construccion en dos etapas: primero se fusionan 311 tensores BF16 mediante SLERP (t=0.78), combinando pesos de dos checkpoints (78% twjp-ep2.0 + 22% v3-clean) sobre el checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored (commit 0b86787a), con un lm_head ortogonal denominado LPFchan-v3.2. En segundo lugar, se sustituyen los pesos mtp.* por los del cabezal oficial de Qwen/Qwen4-35B-A3B de diciembre de 2026 (commits e45bb952 / c93e56b8) en BF16 completo, antes de una unica conversion con convert_hf_to_gguf.py --outtype bf16 y cuantizacion con llama-quantize --output-tensor-type q8_0.

El modelo incorpora una tabla Per-Layer Embedding (PLE) de 20,5B parametros y un bloque MTP (blk.40, tensores nextn.*) que permite decodificacion especulativa nativa en llama.cpp mediante --spec-type draft-mtp, sin necesidad de ejecutar graft_mtp.py tras la descarga. El proceso de entrenamiento posterior incluye SFT y tecnicas de fact-alignment y de-framing, segun las etiquetas de la model card. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en chino tradicional, chino simplificado, ingles y japones.
- Razonamiento y codigo: la model card reporta 10/10 (100%) en tareas de programacion del conjunto general30, tanto en modo OFF como HIGH.
- Alineacion factual sobre historia constitucional y de posguerra de Japon, y sobre relaciones Taiwan-Japon.
- "De-framing" narrativo: reescritura de texto para reducir encuadres sesgados, con una tasa de victoria del 90% en evaluacion A/B ciega frente al modelo base en chino tradicional y japones.
- Soporte de tool calling y function calling en japones (conjunto jp30, 25/30 = 83,3% en modos OFF y HIGH).
- Modo de razonamiento (thinking mode) con etiquetas think, controlable mediante --reasoning-budget.
- Decodificacion especulativa MTP integrada (aceleracion de inferencia en llama.cpp).
- Capacidad de agente multi-paso orientada a invocar herramientas de busqueda y lectura de archivos cuando la informacion es volatil.
- Capacidad multilingue con supresion de mezcla indeseada de idiomas: la model card reporta 0 casos de conmutacion al chino en modo thinking, 0 mezclas de caracteres simplificados y 0 uso de kana historico en japones.
- Vision: no disponible en esta version GGUF (texto unicamente, sin mmproj); la version Hybrid-Q4-MLX si incluye vision multimodal.

## Casos de uso

- Atencion al cliente en japones y chino tradicional: el modelo gestiona conversaciones multi-turno con tool calling (jp30 83,3%) y evita la mezcla de idiomas, lo que reduce errores de tono y de registro en soporte regional de Taiwan y Japon.
- Generacion de contenido editorial en japones y chino tradicional: la tasa de victoria del 90% en evaluacion A/B ciega frente al base lo hace adecuado para redaccion de articulos, notas de prensa y textos divulgativos con estilo natural.
- Asistentes con acceso a herramientas: la recomendacion de system prompt de la model card indica invocar herramientas de busqueda o lectura de archivos para informacion volatil (noticias, clima, resultados electorales), lo que encaja en pipelines de agentes con function calling.
- Verificacion y correccion de hechos historicos e institucionales: el entrenamiento de fact-alignment sobre historia constitucional japonesa y relaciones Taiwan-Japon permite usarlo como revisor de textos que contengan afirmaciones sobre esas materias.
- Generacion de codigo en produccion: mantiene 10/10 en tareas de programacion del conjunto general30, por lo que puede integrarse en pipelines de CI/CD o asistentes de codigo en repositorios con documentacion en japones o chino.
- Despliegue local en estaciones de trabajo: las cuatro cuantizaciones GGUF (desde 28,96 GiB en IQ4_XS) permiten ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos con 32-64 GB de RAM o VRAM, sin depender de la nube.
- Aceleracion de inferencia en produccion: el bloque MTP integrado permite activar decodificacion especulativa con --spec-type draft-mtp, reduciendo la latencia en despliegues con llama.cpp.
- Traduccion y localizacion entre zh-TW, zh-CN, en y ja: el modelo esta entrenado para mantener la pureza de glifos y evitar mezclas entre variantes de chino, lo que es util en localizacion de productos para Taiwan y Japon.

## Benchmarks y rendimiento

Los resultados siguientes provienen del mismo origen BF16 SLERP de 311 tensores, evaluado sobre la version Apple Silicon Hybrid-Q4-MLX (no sobre los GGUF, segun la model card). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Conjunto | Metrica | Kuroshio-1 | Modelo base |
|---|---|---|---|
| jp30 (historia constitucional, posguerra, relaciones Taiwan-Japon, tool calling en japones) | Aciertos, modo OFF | 25/30 (83,3%) | No disponible |
| jp30 | Aciertos, modo HIGH | 25/30 (83,3%) | 3/30 (25 preguntas truncadas) |
| jp30 | Truncamientos de pensamiento | 0 | 25 (modo HIGH) |
| writing10 (generacion natural en japones y chino tradicional) | Tasa de victoria en A/B ciego | 90% | — |
| writing10 | Puntuacion media A/B | 6,1 | 3,3 |
| general30 (programacion) | Aciertos, modos OFF y HIGH | 10/10 (100%) | No disponible |
| Pureza linguistica | Conmutacion al chino en modo thinking | 0 | No disponible |
| Pureza linguistica | Mezcla de caracteres simplificados | 0 | No disponible |
| Pureza linguistica | Uso de kana historico | 0 | No disponible |

Verificacion post-cuantizacion en Q4_K_M con llama-cli (--spec-type draft-mtp --spec-draft-n-max 2 --flash-attn on --reasoning-budget 0 --temp 0.2): las cuatro cuantizaciones verifican 912 tensores (qwen4exp), bloque MTP blk.40 completo (nextn.*) y output.weight en Q8_0.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (tamanos verificados en la model card):
  - IQ4_XS: 28,96 GiB (31,09 GB). Recomendado para 32 GB+ de RAM o 24 GB de VRAM con offload de la PLE a CPU.
  - Q4_K_M: 33,72 GiB (36,20 GB). Recomendado por defecto: 48 GB de RAM unificada o 24-32 GB de VRAM + RAM.
  - Q6_K: 47,90 GiB (51,43 GB). Recomendado para 64 GB+ con alta precision en matices de zh-TW y ja.
  - Q8_0: 55,87 GiB (59,99 GB). Recomendado para 64-96 GB+ en inferencia casi sin perdida y evaluacion.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Por tamano, Q4_K_M e IQ4_XS encajan en configuraciones de 24-32 GB de VRAM con offload parcial; Q6_K y Q8_0 requieren 48-96 GB de VRAM o RAM unificada.
- Cabe en GPU de consumo: IQ4_XS y Q4_K_M pueden ejecutarse en GPUs de 24 GB (clase RTX 4090) con offload de capas o de la PLE a CPU; no cabe completamente en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (etiquetas gguf, llama.cpp, ollama, lm-studio). Compatible con endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa MTP integrada (--spec-type draft-mtp) esta disenada para acelerar la inferencia, pero no se publican cifras de tokens por segundo.
- Apple Silicon: la model card remite a la version Hybrid-Q4-MLX (34,17 GiB, con vision multimodal) para usuarios de Mac que necesiten entrada de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kuroshio-1-GGUF | 35B-A3B (56,4B en metadatos) | No disponible | Apache-2.0 | GGUF (IQ4_XS, Q4_K_M, Q6_K, Q8_0) | Enfoque fact-alignment zh-TW/ja, MTP integrado |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B | No disponible | No disponible | No disponible | Modelo base del que parte Kuroshio-1 |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | No disponible | Modelo original de Qwen; aporta el cabezal MTP oficial |
| DadoKingdomLab/Kuroshio-1-MLX | 35B-A3B | No disponible | Apache-2.0 | Hybrid-Q4-MLX (34,17 GiB) | Version para Apple Silicon con vision multimodal |

No se dispone en la informacion proporcionada de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE de 30-40B) ni de sus cifras de rendimiento.

## Limitaciones y advertencias

- El proceso de fusion SLERP y el ajuste de fact-alignment pueden introducir sesgos hacia narrativas concretas sobre Taiwan y Japon; no se documentan evaluaciones independientes de sesgo.
- Riesgo de alucinacion: la model card recomienda explicitamente usar herramientas de busqueda para informacion volatil y no rellenar con suposiciones; sin herramientas, el modelo puede inventar datos actuales.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible; no debe asumirse un valor concreto.
- Cobertura linguistica limitada a zh-TW, zh-CN, en y ja; el rendimiento en otros idiomas no esta evaluado.
- Los benchmarks publicados provienen de la version Hybrid-Q4-MLX, no de los GGUF; la model card no publica cifras equivalentes para Q4_K_M, Q6_K o Q8_0, salvo la verificacion estructural post-cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los modelos base (Qwen4-35B-A3B y OpenUncensored/Qwen4-35B-A3B-Uncensored), cuyas licencias no se detallan en la informacion proporcionada.
- Esta version GGUF es solo de texto (sin mmproj); no soporta entrada de imagen.
- El modelo no debe usarse para decisiones medicas, legales o financieras sin supervision humana, dado el riesgo de alucinacion y la falta de evaluaciones de seguridad documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-16; se trata de una publicacion muy reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/DadoKingdomLab/Kuroshio-1-GGUF
- Version MLX para Apple Silicon: https://huggingface.co/DadoKingdomLab/Kuroshio-1-MLX
- Whitepaper tecnico y documentacion de inicio rapido: https://github.com/aeopress/kuroshio-1
- Organizacion en Hugging Face: https://huggingface.co/DadoKingdomLab
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
