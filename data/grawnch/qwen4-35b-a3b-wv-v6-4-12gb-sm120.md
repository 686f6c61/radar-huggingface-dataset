# Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120

## Resumen

Qwen4-35B-A3B-WV-v6.4-12GB-SM120 es una cuantizacion vectorial de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El objetivo declarado es conseguir que los pesos activos del modelo completo (MoE enrutado, nucleo denso, torre de vision y cabecera MTP) residan al 100% en una GPU de consumo con 12 GB de VRAM, con un total de 11,78 GiB de pesos en GPU y margen para cache KV. El modelo base es un transformer MoE multimodal de Qwen con 56,82B parametros totales, de los cuales 32,21B corresponden al MoE enrutado y 20,5B a una tabla de embeddings N-gram por capa (PLE) que se mantiene fuera de la VRAM.

La relevancia de esta publicacion es practica: demuestra que es posible ejecutar un MoE de ~57B parametros con vision y decodificacion especulativa (MTP) en hardware de gama de consumo, a costa de una perdida de fidelidad medible frente al profesor en BF16. La model card reporta metricas de divergencia (KLD) y acuerdo top-1 frente a logits puros en BF16 sobre cuatro dominios, lo que permite evaluar el compromiso calidad/VRAM de forma cuantitativa. La licencia es Apache 2.0, heredada del modelo base.

El repositorio ocupa 47,2 GB e incluye los pesos cuantizados en formato GGUF/safetensors junto con la tabla PLE en shards separados para streaming desde SSD o RAM del host. La fecha de creacion es diciembre de 2026 y acumula 1517 descargas. No se dispone de informacion sobre el pipeline de Hugging Face ni sobre los idiomas soportados declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con torre de vision ViT de 27 bloques y MTP nativo de 1 capa |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE N-gram y 32,21B de MoE enrutado) |
| Parametros activos | 32,21B en el MoE enrutado (40 capas x 256 expertos); total activo por token no disponible |
| Longitud de contexto | no disponible (la model card menciona validacion con ventanas de 2048 tokens y margen para cache KV, pero no fija el maximo) |
| Tipos de cuantizacion | Cuantizacion vectorial Weave WV-v6.5: VQ8_4COSET, VQ8 GU + VQ4096 DN, WV6_4B38, SWZ8_G32, ple_q4_0 y ple_q8_0; media de 2,292 bpw en el MoE enrutado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (repo de 47,2 GB, tabla PLE en 128 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 40 capas con 256 expertos enrutados por capa (32,21B parametros), un nucleo denso compuesto por 30 capas GDN y 10 capas QSA, expertos compartidos y una torre de vision de 27 bloques ViT con merger. Ademas incorpora una tabla de embeddings N-gram por capa (PLE) de 20,5B parametros y una capa MTP nativa para decodificacion especulativa. La cuantizacion Weave no reentrena el modelo desde cero, sino que aplica un pipeline de post-entrenamiento cuantizado (PTQ) en multiples etapas con destilacion co-ajustada.

El proceso de cuantizacion descrito incluye geometria ortogonal exacta mediante transformadas FWHT-2048 y FWHT-512, permutacion de canales Pure-Act-Snake, GPTQ con distancia de Mahalanobis, SVD Rank-8 en el dominio rotado sobre down_proj, y una etapa final de co-destilacion end-to-end sobre las 40 capas con LoRA Rank-32 en todas las proyecciones QSA/GDN y LoRA Rank-64 en lm_head. Esta etapa se entreno durante 1,00 epoch sobre 524K tokens sin fuga, contra logits top-128 del profesor en BF16, con mHC, RMSNorm y PLE congelados. La model card reporta una brecha de verificacion de repack de 0,00e+00 KLD entre la version en memoria y la recargada desde disco.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Razonamiento y matematicas: la evaluacion incluye dominios GSM8K-Test y MATH-500, lo que indica soporte para tareas de razonamiento aritmetico.
- Generacion de codigo: evaluado sobre HumanEval y MBPP-Test.
- Vision multimodal: torre ViT de 27 bloques con merger; la model card confirma una prueba de humo VQA con 100 tokens visuales y respuestas coherentes.
- Decodificacion especulativa mediante capa MTP nativa de 1 capa.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs de inferencia tipo OpenAI.
- Capacidades multilingues: no disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Despliegue local en GPU de consumo: el modelo cabe en 12 GB de VRAM con 11,78 GiB de pesos, lo que permite ejecutar un MoE de ~57B parametros en una RTX 4090, RTX 4080 o similar, manteniendo la tabla PLE en SSD o RAM del host.
- Asistente de codigo en estacion de trabajo: al estar evaluado sobre HumanEval y MBPP y soportar contexto multi-turno, puede integrarse en editores o terminales para autocompletado y explicacion de codigo sin depender de la nube.
- Analisis de documentos con imagenes: la torre de vision permite procesar capturas, diagramas o documentos escaneados junto con texto, adecuado para extraccion de informacion en entornos con requisitos de privacidad.
- Prototipado de agentes con razonamiento multi-paso: la capa MTP acelera la decodificacion especulativa, util en bucles de agente donde la latencia por token importa.
- Investigacion sobre cuantizacion extrema: el repositorio publica metricas KLD y acuerdo top-1 frente al profesor BF16, lo que lo convierte en un banco de pruebas para estudiar el compromiso entre bits por peso y fidelidad.
- Servicio de chat con contexto largo en hardware modesto: el margen de VRAM declarado permite cache KV extensa, adecuado para conversaciones de atencion al cliente con historial prolongado.
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer variantes de 12 GB, 16 GB y Ultra con PLE en q4_0 o q8_0, permite medir el impacto de la precision de la tabla PLE en la calidad final.

## Benchmarks y rendimiento

La model card reporta evaluacion ciega sobre 49.120 tokens en cuatro dominios (WikiText-2 Test, C4-Val, GSM8K/MATH-500 y HumanEval/MBPP) frente a logits puros en BF16 del modelo base:

| Modelo / cuantizacion | VRAM | KLD combinada | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

La validacion ciega interna reporta, antes y despues del ajuste STE, KLD de 0,21373 y 0,18384 respectivamente, con PPL de estudiante de 8,6466 y 8,1156 frente a 8,2908 del profesor BF16, y acuerdo top-1 de 80,99% y 82,41%. No se han publicado resultados de benchmarks estandar (MMLU, GSM8K exact-match, HumanEval pass@1) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 11,78 GiB de pesos en GPU para la variante de 12 GB; 13,96 GiB para la de 16 GB; 18,49 GiB para la Ultra.
- La tabla PLE (10,73 GiB en q4_0) se mantiene fuera de la VRAM, en SSD/NVMe con O_DIRECT o en RAM UVA del host, con un anillo LRU de hasta 1 GiB.
- GPU recomendadas: tarjetas con 12 GB o mas de VRAM para la variante 12GB; se menciona el tag `sm120`, asociado a arquitecturas NVIDIA recientes. Para la Ultra se necesitan 20 GB o mas.
- Cabe en GPU de consumo: si, en modelos con 12 GB (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090) para la variante de 12 GB; la de 16 GB requiere 16 GB o mas.
- Opciones de despliegue: el autor menciona `wv-serve` (v1.5.11+) con soporte de PLE en UVA y O_DIRECT; el formato GGUF sugiere compatibilidad con llama.cpp y derivados, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; la model card estima una sobrecarga de TPS del 1-3% al mantener la PLE en SSD y penalizaciones de 40-80 ms/token en discos mecanicos sin precarga.
- Host con poca RAM: se recomienda mantener estrictamente la PLE en disco y no fijarla en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM | KLD combinada | Licencia |
|---|---|---:|---:|---:|---|
| WV-v6.5-12GB (este modelo) | 56,82B totales / 32,21B MoE | no disponible | 11,70 GiB | 0,17299 | Apache 2.0 |
| WV-v6.5-16GB | 56,82B totales / 32,21B MoE | no disponible | 13,96 GiB | 0,10353 | Apache 2.0 |
| WV-v6.5-Ultra | 56,82B totales / 32,21B MoE | no disponible | 18,49 GiB | 0,05069 | Apache 2.0 |
| UD-IQ2_XXS | 56,82B totales / 32,21B MoE | no disponible | 11,90 GiB | 0,16706 | Apache 2.0 |
| UD-IQ2_S | 56,82B totales / 32,21B MoE | no disponible | 13,90 GiB | 0,11390 | Apache 2.0 |
| UD-Q3_K_XL | 56,82B totales / 32,21B MoE | no disponible | 18,87 GiB | 0,05116 | Apache 2.0 |
| RadixArk NVFP4 | 56,82B totales / 32,21B MoE | no disponible | 25,32 GiB | 0,07762 | Apache 2.0 |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que la comparacion aisla el efecto de la tecnica de cuantizacion. No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al profesor BF16: la variante de 12 GB presenta una KLD combinada de 0,17299 y un acuerdo top-1 del 85,14%, notablemente peor que las variantes de mayor VRAM; puede degradar tareas de razonamiento y codigo.
- Riesgo de alucinacion: inherente al modelo base y potencialmente amplificado por la cuantizacion agresiva a 2,292 bpw en el MoE enrutado.
- Dependencia de la tabla PLE fuera de GPU: el rendimiento depende del almacenamiento (SSD/NVMe) y de la RAM del host; discos mecanicos introducen penalizaciones de 40-80 ms/token.
- Requiere software especifico: el autor menciona `wv-serve` v1.5.11+ para el streaming de PLE en UVA; otros runners pueden no soportar el esquema Weave.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue ni sobre sesgos linguisticos.
- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo o toxicidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la tecnica Weave.
- Fecha de publicacion en diciembre de 2026 y autor individual: la validacion es interna y no ha sido replicada de forma independiente segun la informacion disponible.
- El tag `sm120` sugiere dependencia de arquitecturas NVIDIA concretas; la portabilidad a otras GPU no esta documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
