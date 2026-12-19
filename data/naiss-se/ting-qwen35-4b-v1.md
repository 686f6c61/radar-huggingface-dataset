# naiss-se/ting-qwen35-4b-v1

## Resumen

`ting-qwen35-4b-v1` (identificado en su model card como `sv-decision-qwen35-4b`) es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen3.5-4B`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y entrenado en el supercomputador Berzelius de la Universidad de Linköping con financiación de la Knut and Alice Wallenberg Foundation. No es un modelo generativo de propósito general, sino un clasificador de decisiones administrativas suecas calibrado: recibe el estado de un expediente, una pregunta y una lista de opciones, y devuelve una única letra de respuesta con una probabilidad calibrada.

Su relevancia radica en dos aspectos. Por un lado, resuelve un problema poco cubierto por los LLM generalistas: la toma de decisiones administrativas con calibración probabilística fiable (ECE de 0,0104) y abstención conformal, requisitos habituales en el sector público. Por otro, lo hace con un coste computacional mínimo: el adaptador ocupa unos 82 MB y se ejecuta en una única pasada hacia delante, con una latencia media de aproximadamente 80 ms en el nivel Tier-1 de una cascada de tres niveles.

El modelo se publica con licencia Apache 2.0, está orientado exclusivamente al sueco (`sv`) y forma parte de un ecosistema más amplio de NAISS que incluye un encoder de embeddings (`sv-embed-saga-v2`), un benchmark abierto (`swedish-decision-bench-v1`) y LLM post-entrenados en sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `Qwen/Qwen3.5-4B`; r=32, alpha=64, entrenado en BF16 |
| Parametros totales | No disponible para el adaptador; el modelo base `Qwen/Qwen3.5-4B` tiene aproximadamente 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en la inferencia de referencia (`max_length=2048`); no se especifica la ventana nativa del modelo base |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors BF16; la cuantizacion depende del modelo base) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 entrenado en precisión BF16 sobre el modelo base `Qwen/Qwen3.5-4B`. El entrenamiento se realizó sobre 43.971 preguntas de decisión administrativa sueca con filtrado de cumplimiento, procedentes de cinco agencias públicas suecas, y se excluyeron explícitamente los conjuntos `jo_tillsyn`, `COURTS` y cualquier dato con información personal identificable (PII).

La innovación técnica principal es la combinación de una pérdida conjunta de entropía cruzada y Brier para la calibración, seguida de un ajuste de temperatura en el conjunto de desarrollo (T = 1,20) y un umbral de abstención conformal por partición (tau_97 = 0,61). El resultado es un clasificador que no solo acierta, sino que produce probabilidades calibradas (ECE de 0,0104 frente a 0,0827 en el modelo base sin ajuste) y puede abstenerse de forma selectiva cuando la confianza es insuficiente. La inferencia se realiza en una única pasada hacia delante sobre los logits de las letras de opción, sin generación autoregresiva completa.

## Capacidades

- Clasificación de decisiones administrativas suecas en formato de opción múltiple (hasta diez opciones, letras A-J).
- Calibración probabilística de la confianza mediante temperature scaling y umbral conformal de abstención.
- Abstención selectiva: el modelo puede derivar casos ambiguos a un nivel superior o a un revisor humano cuando la probabilidad no supera el umbral conformal.
- Razonamiento contrafactual (`WhatIf`), con una precisión del 93,0 % según la model card.
- Evaluación de expedientes de hasta 5.000 caracteres en el prompt de referencia.
- Integración en cascadas conformales de varios niveles (Tier-0 con embeddings, Tier-1 con este modelo, Tier-2 con un modelo mayor y abstención humana).
- Uso como juez de recompensa calibrado (`CascadeRLJudge`) en post-entrenamiento de LLM suecos, con una puerta de calibración de arranque (ECE <= 0,05).
- Enrutamiento determinista de flujos agénticos mediante probabilidades calibradas en una sola pasada.
- No dispone de capacidades de generación libre de texto, visión, audio ni tool calling en el sentido habitual; su salida es una letra de opción y una probabilidad.

## Casos de uso

- Soporte a la decisión y triaje en el sector público: el modelo evalúa expedientes administrativos y devuelve una opción con confianza calibrada; puede desplegarse en infraestructura propia sin exposición a API externas y con abstención conformal obligatoria para los casos dudosos.
- Cascada de decisión automatizada con derivación a humanos: combinado con un cabezal de embeddings Tier-0 (menos de 10 ms) y un modelo Tier-2 (aproximadamente 650 ms), la cascada alcanza un 96,58 % de precisión automatizada con un 97,88 % de cobertura y una latencia media de 111,1 ms, derivando el 2,12 % de casos ambiguos a revisores humanos.
- Juez de recompensa calibrado para RLVR: el modelo sirve como evaluador de recompensas en el post-entrenamiento de LLM suecos, con una puerta de calibración que exige ECE <= 0,05 antes de arrancar el entrenamiento.
- Enrutamiento de flujos agénticos deterministas: sustituye el enrutamiento frágil basado en JSON por una única pasada hacia delante que produce probabilidades calibradas sobre la acción a ejecutar.
- Despliegue en portátil o en el borde: al ser un adaptador de 82 MB sobre un modelo de 4B, puede ejecutarse en equipos con GPU de consumo moderada o incluso en CPU con cuantización del modelo base, junto con un índice de precedentes de 43 MB.
- Explicabilidad mediante precedentes: emparejado con `sv-embed-saga-v2` y una búsqueda kNN de precedentes (menos de 2 ms, 512 dimensiones), el modelo muestra casos de praxis sueca citables para justificar la decisión ante un revisor humano.
- Evaluación de contrafactuales normativos: el modelo responde a variaciones hipotéticas de un expediente (`WhatIf`) con un 93,0 % de precisión, útil para simular el efecto de cambios normativos o de datos antes de aplicar una resolución.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al benchmark `SwedishDecisionBench v1` (20 modelos evaluados) y a la comparación con el modelo base sin ajuste:

| Metrica | Valor |
|---|---|
| Ranking en SwedishDecisionBench v1 | #1 de 20 modelos |
| SDB Score | 94,30 |
| Precision held-out | 95,16 % (frente a 62,46 % zero-shot en Qwen3.5-4B) |
| ECE (menor es mejor) | 0,0104 (frente a 0,0827 zero-shot) |
| Macro-F1 | 85,66 % |
| Precision selectiva con 90 % de cobertura | 98,60 % |
| Contrafactuales WhatIf | 93,0 % |
| Precision automatizada en cascada de 3 niveles | 96,58 % |
| Cobertura automatizada en cascada | 97,88 % |
| Latencia media en cascada | 111,1 ms |

Precisión held-out por agencia (n = 5.949):

| Agencia | Precision |
|---|---|
| CSN Studiemedel | 98,0 % |
| Förvaltning Nästa Steg | 98,5 % |
| ÖKS Överklagande | 88,2 % |
| ÖNH Överklagande | 47,1 % |
| Skolinspektionen Tillsyn | 87,9 % |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 82 MB; el modelo base `Qwen/Qwen3.5-4B` en BF16 requiere aproximadamente 8-9 GB de VRAM. Con cuantización de 4 bits del modelo base, la huella puede reducirse a unos 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3070/4060 Ti, RTX 4080, RTX 4090, A10, L4, A100, H100). Para cuantización de 4 bits, GPUs de 4-6 GB como RTX 3050 o T4 son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en cuantización 4 bits también en GPUs de 6 GB.
- Opciones de despliegue: `transformers` + `peft` (flujo de referencia de la model card); `vLLM` y `TGI` con soporte de adaptadores LoRA; `llama.cpp` y `Ollama` si se convierte el modelo base a GGUF y se fusiona o carga el adaptador. La inferencia de referencia usa una sola pasada hacia delante sobre los logits de las letras de opción.
- Latencia y throughput: aproximadamente 80 ms por consulta en el nivel Tier-1 según la model card (en hardware no especificado); la cascada completa promedia 111,1 ms. No se publica throughput en tokens por segundo porque el modelo no genera texto libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SDB v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-qwen35-4b-v1` (este modelo) | ~4B (LoRA sobre Qwen3.5-4B) | 2.048 tokens en inferencia de referencia | SDB 94,30; precision 95,16 %; ECE 0,0104; #1 de 20 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `naiss-se/sv-decision-gemma4-31b` | ~31B (Tier-2 de la cascada) | No disponible | Macro-F1 85,88 % (#1 standalone); Tier-2 de la cascada | No disponible | Hugging Face |
| `Qwen/Qwen3.5-4B` (modelo base sin ajuste) | ~4B | No disponible | Precision 62,46 % zero-shot; ECE 0,0827 | No disponible | Hugging Face |
| `naiss-se/sv-embed-saga-v2` (encoder Tier-0) | No disponible | No disponible | Resuelve el 36,6 % del trafico en menos de 10 ms | No disponible | Hugging Face |

La comparativa directa con modelos de propósito general de 4B no es significativa porque este adaptador está especializado en clasificación administrativa sueca con calibración, no en generación libre. Frente a su propio modelo base, la mejora es de 32,7 puntos porcentuales en precisión y de 0,0723 en ECE.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en sueco y sobre datos de administración pública sueca; no es adecuado para otros idiomas ni para dominios fuera de ese ámbito.
- El rendimiento es muy desigual por agencia: ÖNH Överklagande cae al 47,1 % de precisión, muy por debajo del resto (87,9 %-98,5 %). En producción debe monitorizarse por tipo de caso.
- La salida es una letra de opción y una probabilidad; no genera explicaciones ni texto libre, por lo que la justificación de la decisión debe obtenerse por otros medios (por ejemplo, el índice de precedentes de `sv-embed-saga-v2`).
- El umbral conformal (tau_97 = 0,61) y la temperatura (T = 1,20) están calibrados para el conjunto de desarrollo de SwedishDecisionBench v1; su validez fuera de esa distribución no está garantizada y requiere recalibración.
- Riesgo de alucinación bajo en el sentido de generación libre, pero el modelo puede asignar alta confianza a opciones incorrectas en casos fuera de distribución; la abstención conformal mitiga este riesgo solo si el umbral se mantiene.
- El entrenamiento excluyó `jo_tillsyn`, `COURTS` y PII, por lo que el modelo no debe usarse en esos ámbitos sin evaluación adicional.
- La licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base `Qwen/Qwen3.5-4B` para uso comercial.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta; el ecosistema es reciente y no hay validación independiente publicada fuera de la documentación del autor.
- La longitud de contexto efectiva en la inferencia de referencia es de 2.048 tokens, con truncado del estado del expediente a 5.000 caracteres; expedientes más largos pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Encoder de embeddings Tier-0: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo Tier-2 de la cascada: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Paper tecnico (PDF, referenciado en la model card): `paper/paper.pdf` dentro del repositorio del modelo
- NAISS: https://www.naiss.se/
