# jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF

## Resumen

GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF es una colección de builds GGUF post-entrenados y cuantizados con precisión extrema del modelo base zai-org/GLM-5.3-Flash, un MoE de 288 expertos con 205.386.449.990 parámetros totales. La publica el usuario jdziat y cubre un abanico de variantes que va desde 83,72 GiB (BITCOS Hybrid, ternario) hasta 310,31 GiB (Q8_0), todas manteniendo los 288 expertos sin podar. Incluye además una cabeza borrador MTP en Q8_0 de 8,62 GiB para decodificación especulativa.

El interés de estos builds es que permiten ejecutar un MoE de frontera de unos 314 GiB en hardware muy inferior: BITCOS Hybrid cabe en una sola GPU de 96 GB (86,8 GiB de VRAM con flash attention activada) y QTIP2-Healed (99,31 GiB) cabe en un único equipo con 128 GB de memoria unificada. En la variante FLUTE4 (159,71 GiB) el autor reporta un 77,71% en LiveCodeBench v6, a 2,8 puntos del FP8 completo.

La contrapartida es la dependencia de tiempo de ejecución: los formatos FLUTE, QTIP, BITCOS, AllPQ4_1 y MTP solo los carga Newt (runtime `glm5-next`); llama.cpp upstream no los soporta. La licencia declarada es MIT y los idiomas cubiertos son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (288 expertos, sin podar) sobre transformer; modelo base zai-org/GLM-5.3-Flash |
| Parametros totales | 205.386.449.990 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, FLUTE 4 bits, PolarQuant 4 bits (PQ4_1 / AllPQ4_1), QTIP 2 bits híbrido (Healed), BITCOS híbrido ternario |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (multi-shard, particiones de menos de 45 GiB) |
| Tamaños de los builds | Q8_0: 310,31 GiB (8 shards); Q6_K: 241,65 GiB (6); Q4_K_M: 179,59 GiB (5); FLUTE4: 159,71 GiB (4); AllPQ4_1: 150,67 GiB (4); QTIP2-Healed: 99,31 GiB (3); BITCOS-Hybrid: 83,72 GiB (2); borrador MTP Q8_0: 8,62 GiB (1) |
| Tamano del repositorio | 2487,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de 288 expertos con 205.386.449.990 parámetros totales. Este repositorio no entrena desde cero: aplica post-entrenamiento (las variantes llevan el sufijo RLVR y los tags indican `base_model:finetune`) y cuantización de precisión, conservando los 288 expertos sin podar en todos los niveles de precisión. Los formatos incluyen k-quants tradicionales (Q8_0, Q6_K, Q4_K_M) y esquemas propietarios de cuantización de bajo bit: FLUTE 4 bits, PolarQuant PQ4_1, QTIP 2 bits con técnica de saneado (Healed) y BITCOS híbrido ternario.

Se incluye una cabeza borrador MTP (multi-token prediction) en Q8_0 de 8,62 GiB, emparejada con el modelo principal para decodificación especulativa mediante el flag `-md`. El autor indica que el soporte nativo de `reasoning_effort` y `--reasoning-budget` se conserva para controlar la profundidad de razonamiento. Los detalles sobre composición del dataset de entrenamiento, número de tokens, técnicas de RLHF/DPO y arquitectura interna del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con control de profundidad: soporte nativo de `reasoning_effort` y `--reasoning-budget`.
- Generación de código: el autor reporta resultados en LiveCodeBench v6, HumanEval, HumanEval+, MBPP y MBPP+.
- Decodificación especulativa con cabeza MTP emparejada (8,62 GiB, Q8_0).
- Ejecución con todos los 288 expertos activos (sin poda) en todos los niveles de cuantización.
- Etiquetas think conservadas en las variantes post-entrenadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque las trazas de razonamiento profundo se mencionan vía truncamientos en benchmarks.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue de un MoE de frontera en una sola GPU de 96 GB: la variante BITCOS-Hybrid (83,72 GiB, 86,8 GiB de VRAM con `-ngl 99 -fa on`) permite servir el modelo completo en una RTX PRO 6000 o H100-96G sin recurrir a paralelismo de tensor.
- Estación de trabajo con memoria unificada de 128 GB: QTIP2-Healed (99,31 GiB) está pensado para equipos tipo Strix Halo o Mac Studio, con resultados reportados de 100% en LCB v6 Easy y 68,0% en LCB v6 global.
- Asistente de código en producción con presupuesto de VRAM limitado: usando FLUTE4 (159,71 GiB) se obtiene el 77,71% en LiveCodeBench v6, con 96,95% en HumanEval y 96,83% en MBPP, a cambio de necesitar 192 GB o más de memoria.
- Generación de código competitivo y algoritmia de alta dificultad: la variante FLUTE4 mantiene 60,00% en LCB Hard frente al 42,5% de QTIP2-Healed, por lo que es la opción recomendada cuando el objetivo son problemas difíciles y se dispone de 192-256 GB.
- Servido de alta fidelidad en infraestructura de servidor: Q8_0 (310,31 GiB, 8 shards) y Q6_K (241,65 GiB, 6 shards) para clústeres multi-GPU de 256-512 GB, donde los k-quants tradicionales maximizan la precisión.
- Aceleración de inferencia con decodificación especulativa: combinando cualquiera de los builds con la cabeza MTP-Q8_0 (8,62 GiB) mediante `-md` se reduce el coste de generación autoregresiva.
- Evaluación comparativa de precisiones de cuantización: el repositorio documenta métricas por variante (LCB v6 Easy/Medium/Hard, HumanEval/HE+, MBPP/MBPP+) y tasas de truncamiento, útil para investigar el degradado de precisión en cuantización sub-4 bits de MoE.

## Benchmarks y rendimiento

| Modelo / variante | Tamaño | LiveCodeBench v6 | HumanEval / HE+ | MBPP / MBPP+ |
|---|---|---|---|---|
| FLUTE4-RLVR | 159,71 GiB | 77,71% (136/175); Easy 97,67%, Medium 88,46%, Hard 60,00%; 5 truncamientos | 96,95% / 92,68% | 96,83% / 82,28% |
| QTIP2-Healed-RLVR | 99,31 GiB | 68,00%; Easy 100,00% (43/43), Medium 80,77%, Hard 42,5% | 95,12% / 88,41% | 93,92% / 79,89% |
| Referencia FP8 del modelo base | ~314 GiB | ~80,5% (dato reportado por el autor, no verificado) | no disponible | no disponible |

Rendimiento de latencia reportado por el autor: 49,6 t/s en CDNA3 para QTIP2-Healed y 55,9 t/s en CDNA3 para el nivel de 4 bits (FLUTE4 / AllPQ4_1). No hay datos de benchmarks para Q8_0, Q6_K, Q4_K_M ni BITCOS-Hybrid en la información proporcionada.

## Requisitos de hardware

- VRAM estimada por variante (según el propio autor): BITCOS-Hybrid 86,8 GiB con `-ngl 99 -fa on`; QTIP2-Healed 99,31 GiB; AllPQ4_1 150,67 GiB; FLUTE4 159,71 GiB; Q4_K_M 179,59 GiB; Q6_K 241,65 GiB; Q8_0 310,31 GiB. La cabeza MTP-Q8_0 suma 8,62 GiB.
- GPU recomendadas: RTX PRO 6000 o H100-96G para BITCOS-Hybrid; hosts de memoria unificada de 128 GB (Strix Halo, Mac Studio) para QTIP2-Healed; configuraciones de 192-256 GB o 2-3 GPUs para FLUTE4 y AllPQ4_1; servidores de 256-512 GB para Q6_K y Q8_0.
- Cabe en GPU de consumo (24 GB o menos): no, ninguna variante cabe en RTX 4090 o similares; el build más pequeño ocupa 83,72 GiB.
- Opciones de despliegue: exclusivamente Newt con el runtime `glm5-next` (versión más reciente), cargando el shard `00001-of-NNNNN.gguf` y todos los shards en el mismo directorio. llama.cpp upstream no soporta FLUTE, QTIP, BITCOS, AllPQ4_1 ni MTP. No se mencionan vLLM, TGI, Ollama ni otras alternativas.
- Throughput: 49,6 t/s (QTIP2-Healed) y 55,9 t/s (nivel 4 bits) medidos en CDNA3 según el autor. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash (base, zai-org) | 205.386.449.990 (MoE, 288 expertos) | no disponible | no disponible | FP8 completo, ~314 GiB; referencia de precisión |
| Este repositorio (BITCOS-Hybrid) | mismos pesos cuantizados | no disponible | MIT | 83,72 GiB; cabe en 96 GB; sin benchmarks publicados |
| Este repositorio (QTIP2-Healed) | mismos pesos cuantizados | no disponible | MIT | 99,31 GiB; LCB v6 68,00% |
| Este repositorio (FLUTE4) | mismos pesos cuantizados | no disponible | MIT | 159,71 GiB; LCB v6 77,71% |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no se proporcionan comparativas con otros MoE o cuantizaciones |

## Limitaciones y advertencias

- Dependencia estricta de Newt (`glm5-next`): los formatos FLUTE, QTIP, BITCOS, AllPQ4_1 y MTP no cargan en llama.cpp upstream.
- Brecha de precisión 2 bits frente a 4 bits en código competitivo: QTIP2-Healed baja a 42,5% en LCB Hard frente al 60,00% de FLUTE4, con mayores tasas de truncamiento en cadenas de razonamiento muy largas.
- BITCOS-Hybrid está optimizado para GPU única de 96 GB: si hay 128 GB o más, el autor recomienda pasar a QTIP2-Healed.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otros idiomas.
- La longitud de contexto no se especifica; el consumo de KV cache para 205.386.449.990 parámetros con ventanas largas puede inviabilizar despliegues ajustados.
- Riesgo de alucinación estándar en modelos de generación de texto; no cuantificado en el repositorio.
- Las variantes RLVR implican un ajuste posterior respecto al modelo base; el impacto exacto sobre el comportamiento fuera de código no está documentado.
- Licencia MIT para el repositorio de cuantizaciones; las condiciones del modelo base zai-org/GLM-5.3-Flash no se detallan y conviene verificarlas antes de uso comercial.
- No hay información sobre sesgos, tasas de error en producción ni evaluación independiente de los resultados de benchmarks reportados por el autor.
- El tamaño total del repositorio (2487,3 GB) supone descargas muy costosas si se quieren varias variantes.

## Enlaces

- Hugging Face: https://huggingface.co/jdziat/GLM-5.3-Flash-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
- Paper: no disponible
- Blog o demo: no disponible
