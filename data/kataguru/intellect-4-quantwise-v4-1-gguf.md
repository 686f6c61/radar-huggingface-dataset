# kataguru/INTELLECT-4-QuantWise-v4.1-GGUF

## Resumen

INTELLECT-4-QuantWise-v4.1-GGUF es una cuantización en formato GGUF del modelo PrimeIntellect/INTELLECT-4, publicada por el usuario kataguru el 29 de diciembre de 2026. El modelo base es un transformer MoE de arquitectura DeepSeek-V4 con 43 capas y 256 expertos, disenado para trabajar con longitudes de contexto de hasta 1M de tokens y un numero de parametros activos del orden de 7-8B.

La cuantizacion se ha realizado con el metodo QuantWise 4.1 a partir de los pesos oficiales en formato modelopt MXFP8 (276 GiB), aplicando una conversion en streaming MXFP8 a Q8_0 sin perdida, un imatrix multilingue de 80 bloques (finlandes, ingles, codigo y CoT) y una estrategia asimetrica en la que las capas `ffn_down_exps` mantienen mayor precision que `ffn_gate_exps` y `ffn_up_exps`. Se ofrecen tres niveles de calidad: Good (130.1 GiB), Medium (98.9 GiB) y Small (70.8 GiB).

Es relevante porque permite ejecutar un modelo MoE de gran escala, disenado para contexto de 1M, en estaciones de trabajo con 128-192 GB de RAM y GPUs de consumo mediante offload hibrido de expertos en CPU, con una licencia MIT permisiva y sin poda (0% pruning) respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE DeepSeek-V4 (43 capas, 256 expertos, hyper-connections con hc_mult=4) |
| Parametros totales | 284.334.567.511 (~284,3B) |
| Parametros activos | ~7-8B (segun la model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | IQ4_NL / IQ3_S / IQ2_S / IQ1_M / Q8_0 (segun tier: Good, Medium, Small) |
| Idiomas soportados | Finnish, ingles y codigo segun el imatrix; lista oficial no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards <40 GiB, SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura DeepSeek-V4 con 43 capas de tipo MoE, 256 expertos por capa y hyper-connections de 4 flujos (hc_mult=4), con 3 capas de routing por hash en las capas L0-L2. El contexto nativo es de 1M tokens y la activacion ronda los 7-8B parametros. Los pesos oficiales se distribuyen en formato modelopt MXFP8 (1x32 E8M0) con un tamano de 276 GiB.

La cuantizacion QuantWise 4.1 aplica cuatro pasos documentados: (1) conversion exacta en streaming MXFP8 a Q8_0 con RAM constante O(1), preservando las 1.328 tensores, los hyper-connections de 4 flujos y las capas con routing por hash; (2) imatrix multilingue de 80 bloques (finlandes, ingles, codigo y chain-of-thought) tras auditar una discrepancia de dimension en `attn_output_a` de llama.cpp; (3) asimetria estricta `DOWN > UP`, donde `ffn_down_exps` recibe mas bits que `ffn_gate_exps` y `ffn_up_exps`, protegiendo las capas frontera L0-L2 y L42; (4) bloqueo a Q8_0 de `attn_output_a` y `output.weight`. No hay poda: el 100% de los tensores originales se conservan.

El metodo QuantWise 4.1 esta descrito en un articulo depositado en Zenodo con DOI 10.5281/zenodo.25700661, que menciona el uso de rotaciones de Paley/Kronecker Hadamard, Ridge-GPTQ unificado y destilacion KL por bloques.

## Capacidades

- Generacion de texto, razonamiento y codigo (verificado con implementacion iterativa de `fib(n)` en Python en los tres tiers).
- Multilingue, con verificacion cualitativa de fluidez en finlandes (explicacion cientifica de 3 frases sobre auroras boreales en los tres tiers).
- Chain-of-thought y razonamiento de multiples pasos, alineado con el imatrix que incluye muestras de CoT.
- Routing MoE con capas de hash (L0-L2) y hyper-connections multi-flujo.
- Formato GGUF compatible con llama.cpp y LM Studio, con endpoints compatibles segun los tags.
- Capacidades conversacionales (tag `conversational`).
- No se documentan en la informacion proporcionada capacidades de vision, audio ni tool calling.

## Casos de uso

- Despliegue en estaciones de trabajo con 128-192 GB de RAM: los tiers Medium (98.9 GiB) y Small (70.8 GiB) se ejecutan en LM Studio o llama.cpp con offload de expertos a CPU (`-ngl 99 -ot "\.ffn_.*_exps\.=CPU"`), logrando 6,5-10,4 tok/s sin GPU de datacenter.
- Procesamiento de documentos largos y contextos extendidos: el contexto de 1M tokens permite analisis de corpus extensos, codigo fuente completo o historiales multi-turno en una sola pasada.
- Generacion de codigo en local: el modelo mantiene calidad de implementaciones (evaluado con `fib(n)`) en los tres tiers, incluso en Small con cuantizacion IQ2_S/IQ1_M, util para entornos sin acceso a APIs externas.
- Investigacion historica y textos sin filtros editoriales: la model card reporta outputs objetivos sin rechazo en temas historicos sensibles, adecuado para evaluaciones academicas y comparativas de sesgo.
- Aplicaciones en finlandes: el imatrix y las pruebas cualitativas apuntan a salida fluida en finlandes, util para datos sinteticos, resumen o generacion en ese idioma.
- Experimentacion con compresion MoE sub-4-bit: replica del pipeline QuantWise 4.1 con tiers IQ4_NL/IQ3_S/IQ2_S/IQ1_M para estudiar degradacion de calidad frente a tamanos.
- Servicio en cluster/cluster de GPUs cuando se requieren altas prestaciones: tier Good (130.1 GiB) sobre 2x80 GB VRAM con 5,2-6,8 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas de rendimiento documentadas son velocidades de decodificacion medidas en el equipo BIGIPA (RTX 5070 Ti + 2x RTX 5060 Ti, 122 GiB DDR5, llama-b13709, `-ngl 99 -ot "\.ffn_.*_exps\.=CPU" -t 16 -c 4096 -fa on`, temp=0.6, top_p=0.95):

| Tier | Tamano | Tokens por segundo |
|---|---|---|
| Good | 130.1 GiB | 5.2-6.8 tok/s |
| Medium | 98.9 GiB | 6.5-6.6 tok/s |
| Small | 70.8 GiB | 8.0-10.4 tok/s |

## Requisitos de hardware

- VRAM y RAM por tier:
  - Good (130.1 GiB): 2x80 GB VRAM para 100% GPU, o 16-24 GB GPU + 192 GB RAM en modo hibrido, o Mac Studio de 192 GB.
  - Medium (98.9 GiB): 2x64-80 GB VRAM para 100%, o 16 GB GPU + 128 GB RAM, o Mac de 128 GB.
  - Small (70.8 GiB): 1x96 GB VRAM (RTX PRO 6000) para 100%, o 12-16 GB GPU + 96-128 GB RAM, o Mac de 96-128 GB.
- GPUs de datacenter recomendadas: A100/H100 80 GB en configuraciones de 1 a 2 unidades.
- Cabe en consumer GPU solo en modo hibrido: GPU de 12-24 GB (RTX 4070/4080/4090, RTX 5060 Ti, RTX 5070 Ti) con 96-192 GB de RAM del sistema.
- Opciones de despliegue: llama.cpp (probado con llama-b13709), LM Studio, endpoints compatibles; vLLM y TGI no estan verificados en la informacion disponible.
- Throughput/latencia documentados: 5.2-6.8 tok/s (Good), 6.5-6.6 tok/s (Medium), 8.0-10.4 tok/s (Small) en sistema hibrido con contexto 4096 y flash attention activo (`-fa on`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| INTELLECT-4-QuantWise-v4.1 (esta ficha) | ~284,3B | ~7-8B | 1M | MIT | GGUF |
| PrimeIntellect/INTELLECT-4 (base) | no disponible | no disponible | 1M | MIT | modelopt MXFP8 (276 GiB) |
| Otras cuantizaciones del modelo base | no disponible | no disponible | no disponible | MIT | no disponible |

Solo se dispone de la referencia directa al modelo base INTELLECT-4. No hay informacion sobre modelos alternativos de la misma categoria (MoE ~280B con ~7-8B activos y 1M de contexto) en el material proporcionado.

## Limitaciones y advertencias

- Las cuantizaciones IQ1_M e IQ2_S de los tiers Small y Medium implican perdida de precision significativa; la model card solo verifica tres pruebas cualitativas (finlandes, codigo y un tema historico).
- La model card no documenta evaluaciones estandar (MMLU, HumanEval, GSM8K), por lo que no hay garantia cuantitativa de rendimiento frente a benchmarks.
- El idioma oficialmente soportado no esta listado a nivel del Hub; el imatrix usa finlandes, ingles, codigo y CoT, pero el comportamiento mas alla de esos casos no esta medido.
- La ejecucion en consumo depende criticamente del ancho de banda de RAM (DDR5); sin 96-192 GB de RAM, los tres tiers no son viables en local.
- El campo pipeline no esta informado, y aunque el tag indica `conversational`, el formato exacto de chat y la plantilla de prompt no se describen en el material disponible.
- La licencia MIT aplica al modelo base y a esta cuantizacion, pero los datos de entrenamiento y politicas de uso del modelo base deben consultarse en la ficha de PrimeIntellect/INTELLECT-4 (no disponible aqui).
- El modelo tiene 0 descargas y 0 likes; no existe validacion comunitaria independiente.
- Se reporta la ausencia de censura editorial en un tema historico concreto; en produccion conviene revisar el comportamiento de seguridad y alucinacion por caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/INTELLECT-4-QuantWise-v4.1-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Metodo QuantWise 4.1 (Zenodo): https://zenodo.org/record/25700661
- DOI del metodo: https://doi.org/10.5281/zenodo.25700661
