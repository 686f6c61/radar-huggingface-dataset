# BobClawblaw/Ling-3.2-flash-DFlash2

## Resumen

Ling-3.2-flash-DFlash2 es un drafter de decodificación especulativa por difusión de bloques, destilado on-policy a partir de inclusionAI/Ling-3.2-flash. No es un modelo generativo autónomo: es un componente auxiliar de 1.172 millones de parámetros (2,18 GiB en BF16) que propone bloques de 7 tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia entre 2,02× y 2,14× según la cuantización del backbone.

Técnicamente implementa la receta DFlash2 con block_size=8: cinco capas transformer bidireccionales de estilo Qwen3 con GQA agrupada (32 cabezas Q, 8 KV, head_dim=128), convolución dinámica agrupada y un CandidateSelector de rango 256 con top-k=16. Se empaqueta en el contrato exacto de 81 tensores BF16 DFlash2DraftModel y es compatible tanto con TensorFold Metal 4 como con SGLang.

Su relevancia es práctica: permite servir el MoE multimodal Ling-3.2-flash (72 capas, hidden_size=4096, vocab de 157.184 tokens) en Apple Silicon con EXL3 de 4 y 5 bits por peso, manteniendo paridad greedy exacta y acelerando la generación de forma medible. La licencia MIT heredada del modelo base facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de 5 capas estilo Qwen3 (GQA) + convolucion dinamica agrupada + CandidateSelector; difusion de bloques (block_size=8) |
| Parametros totales | 1.172.260.096 (1,17 B) |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo Ling-3.2-flash si lo es, sin datos en la informacion) |
| Longitud de contexto | no disponible para el drafter; el modelo objetivo se sirve con --context 262144 en la receta de referencia |
| Tipos de cuantizacion | Pesos publicados en BF16; el drafter se ejecuta con capas Q8 en la receta verificada; el backbone objetivo usa EXL3 4bpw y 5bpw-h8 |
| Idiomas soportados | no disponible (heredados del modelo objetivo, no documentados en la informacion) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 2,18 GiB, 81 tensores BF16) + config.json + dflash.py + dflash2.py |

Geometria interna del drafter: 5 capas, 32 cabezas Q / 8 cabezas KV (head_dim=128), intermediate_size=12288, block_size=8 (7 tokens de draft por bloque), conv_kernel_size=2, conv_group_size=16, selector_rank=256, selector_top_k=16, mask_token_id=156894. Capas del objetivo muestreadas: [1, 18, 35, 52, 70] (residuales post-decoder concatenados 5 × 4096 = 20480 → fc → hidden_norm).

## Arquitectura y entrenamiento

El drafter adopta una arquitectura de difusion de bloques: en lugar de predecir token a token, genera un bloque completo de 7 tokens candidatos que el modelo objetivo verifica de forma paralela. Las cinco capas son bidireccionales (no causales) y de estilo Qwen3, con atencion GQA agrupada, una convolucion dinamica agrupada que mezcla informacion local entre posiciones del bloque y un CandidateSelector de rango 256 que reordena los candidatos con top-k=16. La entrada se construye concatenando los residuales de cinco capas del modelo objetivo (1, 18, 35, 52 y 70), proyectados de 20480 a la dimension interna mediante fc y hidden_norm.

El entrenamiento es on-policy: 876 rollouts del propio Ling-3.2-flash, 562.741 tokens en total, cubriendo dominios general, codigo, matematicas/razonamiento y estructurado/JSON, incluyendo 400 secuencias de fase 2 con logits Top-16 FP8 del profesor. La destilacion parte de AQ-MedAI/Ling-3.1-flash-DFlash2 con regularizacion L2-SP, EMA y objetivos combinados de KL suave y CandidateSelector. El checkpoint final contiene 81 tensores BF16 verificados como finitos.

## Capacidades

- Decodificacion especulativa por bloques: propone 7 tokens por bloque con aceptacion medida por slot decreciente (81,0 / 66,9 / 54,9 / 49,5 / 43,2 / 37,2 / 30,4 % en s1..s7).
- Aceleracion de generacion sobre Ling-3.2-flash: 2,02× con backbone EXL3 5bpw-h8 y 2,14× con 4bpw en Apple M5 Ultra.
- Paridad greedy exacta: 4/4 comprobaciones EXACT SHA superadas en la validacion verificada.
- Cobertura por dominio: prose, codigo, estructurado/JSON y listas, con aceptacion media de 53,4 a 84,2 tokens por paso segun dominio y cuantizacion.
- Soporte de tool calling y agentes: la validacion incluye el check agentic-hermes con resultado PASS.
- Compatibilidad multimodal: la receta verificada activa --vision y --vision-pdf sobre el modelo objetivo (6/6 checks de vision).
- Compatibilidad de despliegue dual: TensorFold Metal 4 (flag --drafter) y SGLang (clase DFlash2DraftModel).
- No es un modelo de chat ni de generacion autonoma: todas las capacidades generativas residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: desplegar Ling-3.2-flash con EXL3 5bpw-h8 o 4bpw y este drafter para duplicar el throughput (64,8 vs 32,0 tok/s y 71,9 vs 33,6 tok/s respectivamente) en un M5 Ultra, manteniendo el modelo completo en memoria unificada.
- Servicio de codigo asistido de baja latencia: la aceptacion de 63,8 a 73,8 tokens por paso en dominio code reduce el numero de pasos de verificacion, lo que se traduce en menor tiempo hasta el primer token util en autocompletado y generacion de parches.
- Generacion estructurada y JSON: con aceptacion de 76,0 a 84,2 en dominio structured, es adecuado para pipelines que producen salidas JSON validadas (extraccion, function calling, rellenado de formularios) donde la latencia por respuesta es critica.
- Agentes multi-paso con tool calling: el check agentic-hermes PASS y el soporte de contexto de 262.144 tokens en la receta permiten ejecutar bucles de razonamiento y llamadas a herramientas con menor coste por turno.
- Procesamiento de documentos con vision: la receta activa vision y vision-pdf con 6/6 checks superados, util para extraccion y resumen de PDF e imagenes en local sin GPU dedicada.
- Despliegue en SGLang sobre hardware no Apple: al implementar el contrato DFlash2DraftModel, puede integrarse en servidores SGLang existentes para acelerar el mismo modelo objetivo en entornos con GPU.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: su telemetria publica (runs enlazados) y su formato de checkpoint reproducible lo hacen util como referencia en investigacion sobre drafters por difusion.

## Benchmarks y rendimiento

Validacion held-out sobre val_0000.tfling (forward BF16 exacto, block_size=8):

| Checkpoint | tau_unary | tau_selector | General | Code | Reasoning | Structured | Aceptacion por slot s1..s7 (%) |
|---|---:|---:|---:|---:|---:|---:|---|
| Zero-shot (Ling-3.1-flash-DFlash2) | 3,9529 | 4,0061 | 2,977 | 3,730 | 4,840 | 4,587 | 80,1 / 66,6 / 54,5 / 48,2 / 41,7 / 36,5 / 29,0 |
| Ling-3.2-flash-DFlash2 (este repo) | 4,0123 | 4,1783 (+0,1722) | 3,008 | 3,863 | 5,043 | 4,942 | 81,0 / 66,9 / 54,9 / 49,5 / 43,2 / 37,2 / 30,4 |

Rendimiento end-to-end verificado en 1× Apple M5 Ultra con Metal 4 NAX (2,56–2,63 ms por bloque, 100 % PASS, 4/4 EXACT SHA greedy):

| Checkpoint objetivo | Speculative avg vs plain | prose / code / struct / list | Ruler (c=1 despues) | Prefill en frio (4K → 32K) | Logic (off/on) | Vision | RAM libre |
|---|---:|---:|---:|---:|---|---:|---:|
| EXL3 5bpw-h8 | 64,8 vs 32,0 (2,02×) | 53,4 / 63,8 / 76,0 / 65,9 | 48,5 / 65,5 / 66,2 / 72,8 | 1.037 → 989 tok/s | 10/10 · 10/10 | 6/6 (34,2) | 18 % |
| EXL3 4bpw | 71,9 vs 33,6 (2,14×) | 53,9 / 73,8 / 84,2 / 75,6 | 55,3 / 78,6 / 75,0 / 73,9 | 1.071 → 1.005 tok/s | 10/10 · 10/10 | 6/6 (40,8) | 36 % |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden exclusivamente la calidad y el rendimiento del drafter.

## Requisitos de hardware

- VRAM/RAM para el drafter: 2,18 GiB en BF16; en la receta verificada las capas del drafter se ejecutan en Q8, reduciendo el footprint respecto a BF16.
- Memoria conjunta: el drafter se suma al backbone EXL3 (4bpw o 5bpw-h8); en M5 Ultra la receta deja 18 % de RAM libre con 5bpw-h8 y 36 % con 4bpw.
- GPU recomendadas: Apple Silicon (M-series) con Metal 4 para TensorFold; para SGLang, GPU de datacenter tipo A100/H100 segun el backbone objetivo (no especificado en la informacion).
- Cabe en GPU de consumo: si, el drafter por si solo (2,18 GiB) cabe en cualquier GPU consumer moderna; el conjunto depende del backbone Ling-3.2-flash cuantizado en EXL3, que la informacion no cuantifica en VRAM.
- Opciones de despliegue: TensorFold Metal 4 (tensorfold-native serve --drafter) y SGLang (DFlash2DraftModel); receta llave en mano ling-32-flash-exl3-m5-ultra (python3 -m mac up). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,56–2,63 ms por bloque de draft; 64,8–71,9 tok/s de generacion especulativa frente a 32,0–33,6 tok/s en modo plano; prefill en frio de 1.037–1.071 tok/s a 4K y 989–1.005 tok/s a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ling-3.2-flash-DFlash2 (este repo) | 1,17 B | no disponible (objetivo a 262.144) | Drafter por difusion de bloques | tau_selector 4,1783; 2,02–2,14× de speedup | MIT | Hugging Face, TensorFold, SGLang |
| Ling-3.1-flash-DFlash2 (zero-shot) | no disponible | no disponible | Drafter por difusion de bloques | tau_selector 4,0061; sin speedup medido en la informacion | no disponible | Hugging Face |
| Drafters EAGLE/Medusa tipicos | no disponible | no disponible | Decodificacion especulativa autoregresiva | no disponible | no disponible | no disponible |

La informacion disponible no incluye datos de otros drafters comparables (EAGLE, Medusa, Lookahead) ni de modelos generativos de tamano similar, por lo que la comparativa se limita al predecesor directo.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Ling-3.2-flash no genera nada; no debe desplegarse como endpoint de chat por si solo.
- Acoplamiento estricto al objetivo: solo es valido para Ling-3.2-flash y sus cuantizaciones EXL3 5bpw-h8 y 4bpw; otros modelos o cuantizaciones rompen la paridad.
- Aceptacion decreciente por slot: el septimo token del bloque solo se acepta el 30,4 % de las veces, por lo que el beneficio real depende del dominio.
- Cobertura de validacion limitada: las metricas provienen de un unico conjunto held-out (val_0000.tfling) y de una sola maquina (M5 Ultra); no hay datos de otras GPU ni de cargas de produccion diversas.
- Sin datos de sesgos ni de alucinacion: la informacion no documenta evaluaciones de seguridad, sesgo o tasas de alucinacion, que en cualquier caso heredaria del modelo objetivo.
- Idiomas no documentados: la model card no especifica cobertura linguistica del drafter ni del objetivo.
- Madurez temprana: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo dia (11 de diciembre de 2026); el ecosistema TensorFold es de un unico autor y no hay validacion independiente.
- Dependencia de toolchain: requiere TensorFold en un commit concreto (03d01957) o SGLang con soporte DFlash2DraftModel; versiones distintas pueden no cargar el checkpoint.
- Licencia MIT heredada: permite uso comercial, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.2-flash por si impone restricciones adicionales no reflejadas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Ling-3.2-flash-DFlash2
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Cuantizacion EXL3 5bpw-h8: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-5bpw-h8
- Cuantizacion EXL3 4bpw: https://huggingface.co/BobClawblaw/Ling-3.2-flash-EXL3-4bpw
- Receta llave en mano para Apple Silicon: https://github.com/BobClawblaw/ling-32-flash-exl3-m5-ultra
- TensorFold (commit de referencia): https://github.com/BobClawblaw/TensorFold/commit/03d019575724f1d0c109747e8b9f6c78fe576acc
- Telemetria 5bpw-h8 + DFlash2: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-5bpw-h8-m5/20261211-044309-quick/
- Telemetria 4bpw + DFlash2: https://bobclawblaw.github.io/recipe-harness/target/ling-32-flash-exl3-m5/20261211-045616-quick/
- Predecesor citado: AQ-MedAI/Ling-3.1-flash-DFlash2 (sin URL directa en la informacion)
