# DadoKingdomLab/Kuroshio-1-GGUF

## Resumen

Kuroshio-1-GGUF es la distribucion en formato GGUF del modelo Kuroshio-1, un ajuste fino de tipo MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (designacion 35B-A3B), desarrollado por DadoKingdomLab (autor Yelban) sobre la base OpenUncensored/Qwen4-35B-A3B-Uncensored, a su vez derivada de Qwen/Qwen4-35B-A3B. El modelo esta orientado a la alineacion factual y a la reduccion de sesgos narrativos ("de-framing") en contenidos relacionados con Taiwan y Japon, con soporte especifico para chino tradicional (zh-TW), chino simplificado (zh-CN), japones e ingles.

El lanzamiento es relevante porque incorpora la cabeza de decodificacion especulativa MTP (Multi-Token Prediction) oficial de Qwen/Qwen4-35B-A3B en precision BF16 dentro del propio GGUF, de modo que el usuario puede activar aceleracion por especulacion directamente en llama.cpp con `--spec-type draft-mtp` sin scripts de injerto posteriores. Ademas, el modelo protege la capa de salida (`lm_head`) en precision Q8_0 en todas las cuantizaciones para preservar la correccion de glifos y estilo en chino tradicional y japones.

Se publica en cuatro cuantizaciones (IQ4_XS, Q4_K_M, Q6_K y Q8_0) con licencia Apache-2.0, lo que facilita su uso comercial. El repositorio ocupa 178,7 GB y acumula 3.816 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el autor indica 35B-A3B y una tabla PLE de 20,5B |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ4_XS (con imatrix multilingue), Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | zh (zh-TW y zh-CN), ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (BF16 convertido y cuantizado con llama-quantize) |

Tabla de ficheros GGUF publicados:

| Fichero | Cuantizacion | MTP 12/07 | Precision de lm_head | Tamano | Uso recomendado |
|---|---|---|---|---|---|
| Kuroshio-1-IQ4_XS.gguf | IQ4_XS (imatrix) | Si | Q8_0 | 28,96 GiB (31,09 GB) | 24 GB VRAM + 32 GB RAM (PLE en CPU), Mac 36 GB o CPU con 48 GB RAM |
| Kuroshio-1-Q4_K_M.gguf | Q4_K_M | Si | Q8_0 | 33,72 GiB (36,20 GB) | Opcion por defecto recomendada: 48 GB de memoria unificada/VRAM, o 24 GB VRAM + 32 GB RAM |
| Kuroshio-1-Q6_K.gguf | Q6_K | Si | Q8_0 | 47,90 GiB (51,43 GB) | 64-80 GB de memoria unificada o VRAM para precision zh-TW/ja |
| Kuroshio-1-Q8_0.gguf | Q8_0 | Si | Q8_0 | 55,87 GiB (59,99 GB) | 80 GB VRAM o Mac de 96 GB o mas para evaluacion casi sin perdida |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Qwen4-35B-A3B, con 35B-A3B como designacion de parametros totales y activos. El ajuste de Kuroshio-1 se construye partiendo de OpenUncensored/Qwen4-35B-A3B-Uncensored (commit 0b86787a) y aplicando 311 tensores BF16 actualizados: 310 tensores de proyeccion de la columna vertebral linguistica fusionados mediante SLERP con t=0,78 desde la variante v3-clean hacia twjp-ep2.0, mas una correccion separada de `lm_head` (LPFchan-v3.2). Sobre esa base se inserta la cabeza MTP oficial de Qwen/Qwen4-35B-A3B en version BF16 del 7-8 de diciembre de 2026 (commits e45bb952 y c93e56b8) antes de la conversion unica a GGUF BF16 y de la cuantizacion por formato.

El pipeline de cuantizacion emplea `--output-tensor-type q8_0` para mantener `lm_head` en Q8_0 en todas las variantes, y la variante IQ4_XS se calibra con una imatrix multilingue. El autor indica que la integracion MTP en BF16 se eligio en lugar de aplicar `graft_mtp.py` a posteriori, porque los scripts de injerto ascendentes verifican hashes SHA-256 estrictos contra particiones GGUF pre-cuantizadas y rechazan checkpoints con ajuste fino. El modelo incluye una tabla PLE (Per-Layer Embedding) de 20,5B que puede colocarse en CPU mediante la opcion `-ot`. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en chino tradicional (zh-TW), chino simplificado (zh-CN), japones e ingles, con especial atencion a la coherencia de glifos y estilo en zh-TW y ja.
- Razonamiento y modo de pensamiento (thinking mode) con etiquetas think, con supresion declarada de conmutaciones al chino durante el razonamiento en japones, asi como de caracteres simplificados y kana historico.
- Codigo y razonamiento logico: el autor reporta 10/10 en las tareas de programacion del conjunto general30.
- Llamada a herramientas (tool calling) en japones, con evaluacion especifica en el conjunto jp30.
- Alineacion factual y "de-framing" narrativo en temas relacionados con Taiwan y Japon.
- Decodificacion especulativa mediante cabeza MTP integrada, activable en llama.cpp con `--spec-type draft-mtp`.
- Compatibilidad con llama.cpp, Ollama y LM Studio.
- Esta version GGUF es solo texto (sin `mmproj`); la vision multimodal se ofrece en la variante Kuroshio-1-MLX.

## Casos de uso

- Atencion al cliente en japon y Taiwan: el modelo mantiene conversaciones multi-turno en ja y zh-TW con mayor fidelidad de estilo y glifos que la base, gracias a la correccion de `lm_head` en Q8_0 y al ajuste SLERP de los tensores de proyeccion.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision y generacion de codigo, ya que el autor reporta 10/10 en tareas de programacion del conjunto general30 y el modelo soporta tool calling.
- Agentes con herramientas en japones: el modelo esta evaluado en llamadas a herramientas en japones (jp30, 25/30 en los modos OFF y HIGH), lo que lo hace adecuado para asistentes que invocan busqueda web o lectura de ficheros.
- Redaccion editorial en chino tradicional y japones: el autor reporta una tasa de victoria del 90% en evaluaciones A/B ciegas frente a la base en tareas de escritura (media 6,1 frente a 3,3), por lo que encaja en generacion de contenidos con registro natural.
- Consulta documental sobre historia constitucional y posguerra de Japon y relaciones practicas Japon-Taiwan: el ajuste de alineacion factual reduce el riesgo de respuestas enmarcadas de forma sesgada en estos dominios.
- Despliegue local en estaciones de trabajo: con la cuantizacion IQ4_XS (28,96 GiB) puede ejecutarse en una GPU de 24 GB combinada con 32 GB de RAM colocando la tabla PLE en CPU, lo que permite uso en entornos sin acceso a la nube.
- Evaluacion casi sin perdida en entornos de investigacion: la variante Q8_0 (55,87 GiB) esta pensada para GPUs de 80 GB o Mac de 96 GB o mas, adecuada para validar el comportamiento del modelo antes de cuantizar.
- Aceleracion de inferencia en produccion: la cabeza MTP integrada permite activar decodificacion especulativa en llama.cpp sin pasos adicionales, reduciendo la latencia en despliegues con GPU.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a mediciones realizadas sobre la variante Hybrid-Q4-MLX construida a partir del mismo modelo BF16, no directamente sobre los GGUF:

| Conjunto / metrica | Resultado | Referencia |
|---|---|---|
| jp30 (constitucion, posguerra, relaciones Japon-Taiwan y tool calling en japones) | 25/30 (83,3%) en modos OFF y HIGH; 0 truncamientos durante el razonamiento | Base: 3/30 en modo HIGH, con 25 preguntas truncadas |
| general30, tareas de programacion | 10/10 (100%) en modos OFF y HIGH | No disponible |
| writing10 (A/B ciego en chino tradicional y japones) | 90% de victorias; media 6,1 frente a 3,3 | Base OpenUncensored |
| Conmutacion al chino en modo de pensamiento | 0 | No disponible |
| Mezcla de caracteres simplificados / kana historico | 0 / 0 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- IQ4_XS: 28,96 GiB; requiere 24 GB de VRAM mas 32 GB de RAM con la tabla PLE en CPU, o un Mac con 36 GB de memoria unificada, o CPU con 48 GB de RAM.
- Q4_K_M (recomendado por defecto): 33,72 GiB; requiere 48 GB de memoria unificada o VRAM, o 24 GB de VRAM mas 32 GB de RAM con PLE en CPU.
- Q6_K: 47,90 GiB; requiere 64-80 GB de memoria unificada o VRAM.
- Q8_0: 55,87 GiB; requiere 80 GB de VRAM o un Mac con 96 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio; la decodificacion especulativa se activa con `--spec-type draft-mtp`.
- La tabla PLE de 20,5B puede colocarse en CPU mediante la opcion `-ot` de llama.cpp para reducir la presion de VRAM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuroshio-1-GGUF | 35B-A3B (56,4B en metadatos del Hub) | No disponible | jp30 25/30; general30 10/10; writing10 90% de victorias | Apache-2.0 | GGUF en Hugging Face; variante MLX |
| Qwen/Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | No disponible | Base oficial |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B-A3B | No disponible | Base de referencia: jp30 3/30 en modo HIGH con 25 truncamientos | No disponible | Base sin censura |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria distintos de los indicados.

## Limitaciones y advertencias

- El ajuste esta orientado a Taiwan y Japon; el soporte de otros idiomas no esta documentado y puede degradarse.
- El autor reporta supresion de conmutaciones al chino y de caracteres simplificados en japones, pero no se ofrecen garantias formales ni evaluaciones independientes.
- Los benchmarks publicados proceden de la variante Hybrid-Q4-MLX y no de los ficheros GGUF; el rendimiento en las cuantizaciones IQ4_XS, Q4_K_M, Q6_K y Q8_0 puede diferir.
- El modelo se apoya en una base sin censura (OpenUncensored), por lo que puede producir contenido no filtrado; se recomienda evaluar la salida antes de exponerlo a usuarios finales.
- La version GGUF es solo texto; no incluye `mmproj` y no soporta entrada de imagenes. Para vision hay que usar Kuroshio-1-MLX.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la base Qwen/Qwen4-35B-A3B y de OpenUncensored, cuyas licencias no se detallan en la informacion disponible.
- La cabeza MTP integrada requiere una version de llama.cpp que soporte `--spec-type draft-mtp`; en versiones anteriores puede no funcionar.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad fuera de los dominios especificos evaluados (jp30, general30, writing10).
- El repositorio ocupa 178,7 GB, por lo que la descarga completa de las cuatro cuantizaciones requiere espacio significativo en disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DadoKingdomLab/Kuroshio-1-GGUF
- Variante MLX: https://huggingface.co/DadoKingdomLab/Kuroshio-1-MLX
- Whitepaper tecnico y documentacion de inicio rapido: https://github.com/aeopress/kuroshio-1
- Organizacion del autor: https://huggingface.co/DadoKingdomLab
- Modelo base sin censura: OpenUncensored/Qwen4-35B-A3B-Uncensored (referenciado en la model card)
- Modelo base oficial: Qwen/Qwen4-35B-A3B (referenciado en la model card)
