# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

SR2-2B es un modelo de lenguaje de investigación desarrollado por dimitarpg13, perteneciente a la familia semsimula, que propone una arquitectura alternativa al transformer: un modelo de lenguaje conservativo basado en mecánica lagrangiana, potencial escalar de pozo anisotrópico gaussiano y geometría de Riemann, sin bloque de atención. El modelo tiene 76,57 millones de parámetros reales, pese a que el nombre del repositorio indica "2b" (en referencia al presupuesto de entrenamiento de 2,13 mil millones de tokens, no al número de parámetros).

Resuelve un problema de investigación: comprobar si un núcleo conservativo puro, con modos rígidos integrados como osciladores amortiguados exactos (integrador BAOAB con gradientes en vivo), puede acercarse a un GPT-2 emparejado cuando se le da más datos de entrenamiento. Tras 130.000 pasos y 2,13B tokens sobre OpenWebText, alcanza una perplejidad de validación de 48,58 en bloques de 512 tokens, cerrando la brecha con GPT-2 emparejado del 20,6% al 13,8%. Es relevante por su carácter preregistrado, su estudio de escalera de mecanismos y por mostrar que la ganancia por datos del núcleo conservativo supera a la de GPT-2 en el mismo presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar Vθ (pozos anisotropicos gaussianos, "wells"), mecanica lagrangiana, metricas de Jacobi sobre geometria de Riemann, espacio de Fock y muestreador CFC con integrador BAOAB (cinetica BAOAB, potencial exacto) |
| Parametros totales | 76.572.110 (de los cuales 35.427.080 en el banco Vθ de ocho pozos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Bloques de 512 tokens (evaluado en bloque 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (repo de 3,1 GB; safetensors no mencionado) |

## Arquitectura y entrenamiento

La arquitectura sustituye la atencion y el transformer por un sistema conservativo cuyos modos rígidos se integran como osciladores amortiguados exactos, con integrador BAOAB y gradientes en vivo durante el entrenamiento. El paso de capa ("layer step") se mide como flujo discreto sobre una ley continua basada en geodesicas riemannianas con metrica de Jacobi; el banco Vθ incluye ocho pozos anisotropicos gaussianos, y el muestreador es un CFC (estocastico) sobre espacio de Fock. El modelo es un energy-based model physics-informed completamente conservativo, de generacion 3 en la escalera semsimula (variante ladder/live/owt/d384/l2/none/norc/sr2).

Entrenamiento: 130.000 pasos × 32 × 512 = exactamente 2.129.920.000 tokens (unos 28 tokens por parametro), con ventanas aleatorias con reemplazo de un pool de OpenWebText de 2,0B tokens (aproximadamente 1,07 pasadas). El mismo pool lo usa el GPT-2 emparejado a 2B. Es la variante SR2 (núcleo conservativo puro) con el mismo horario de learning rate estirado al presupuesto cuádruple respecto a los 0,53B tokens. Entrenamiento en dos sesiones de Colab sobre una A100 de 80 GB, ~1,1 s por paso, reanudación desde autosave en el paso 76.993 con optimizador y batcher restaurados; 0 disparos de watchdog, 0 pasos omitidos; norma de gradiente global >1,0 en 355 de 1.593 pasos registrados en fase estable y 448 de 910 pasos de decaída (máximo 15,0).

## Capacidades

- Generacion de texto autoregresiva sobre ventanas de 512 tokens.
- Modelado de lenguaje de investigacion con perplejidad medida (48,58 en bloque 512 sobre validacion de OpenWebText).
- Estudio de mecanismos: ablaciones de pozos (por ejemplo, 7 pozos frente a 8 en la capa 0 cuestan +60,7%), analisis de flujo por capa y escaleras de profundidad.
- Inferencia en ingles unicamente (etiqueta de idioma: en).
- Integracion exacta de modos rigidos (integrador BAOAB) como caracteristica tecnica del muestreo.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento ni vision segun la informacion disponible.
- Avance de investigacion verificado: ganancia del 16,7% frente a SR2 a 0,53B (donde GPT-2 gana 11,7% en el mismo presupuesto); reduccion de la brecha frente a GPT-2 emparejado del 20,6% al 13,8%.

## Casos de uso

- Investigacion en modelos no transformer: reproduccion y extension del estudio de escalera semsimula (ablaciones de pozos, pruebas de flujo por capa) sobre OpenWebText con presupuestos de tokens controlados.
- Estudio de leyes de escalado en modelos energy-based: comparar la curva de perplejidad del nucleo conservativo frente a GPT-2 a 0,53B y 2,13B tokens con el mismo horario de learning rate.
- Validacion de integradores exactos: usar el modelo como banco de pruebas para integradores BAOAB y muestreadores CFC en espacio de Fock, midiendo estabilidad numerica (norma de gradiente, pasos omitidos).
- Docencia y formacion sobre arquitecturas conservativas: analisis de mecanica lagrangiana aplicada a modelado de lenguaje, con metricas preregistradas y registros completos de entrenamiento.
- Exploracion de versiones cuantizadas para uso local: al tener 76,6M de parametros y repositorio de 3,1 GB, encaja en GPU de consumo para inferencia a 512 tokens, aunque no se documentan cuantizaciones disponibles.
- Reproduccion de resultados preregistrados: verificar las llamadas RT3, DG1, DG2 y OC1-OC3 registradas el 11 y 13 de noviembre de 2026 con tres evaluaciones de 500 pasos al bloque 512.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados):

| Modelo | Tokens | Perplejidad estable | Frente a este | Frente a GPT-2 emparejado en su presupuesto |
|---|---:|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,58 | — | 1,138× |
| SR2 (mismo modelo a 0,53B) | 0,53B | 58,32 | −16,7% | 1,206× |
| GPT-2 emparejado a 2B (G2B) | 2,13B | 42,69 | +13,8% | 1,000× |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 48,37 | +0,4% | 1,000× |

Notas del autor: perplejidad estable 48,58 = media de las ultimas tres evaluaciones (48,36; 49,19; 48,21); mejor 47,56 en el paso 126.500; final 48,21. Evaluado en el archivo de validacion propio de la escalera sobre OpenWebText, bloque 512.

Resultados de llamadas preregistradas:

| Llamada | Prediccion | Prob. | Resultado | Salida |
|---|---|---:|---|---|
| RT3 | Gate 3 en N=3 ≤ 0,30 nats (0,405 a 0,53B) y flujo por capa convergente | 45% | 0,772 nats; converge a 0,92 nats del paso entrenado (0,10 a 0,53B) | fallo |
| DG1 | Ganancia por decaida < 0,15 nats (refutada si ≥ 0,18) | 30% | 0,220 (EE 0,011) | refutada |
| DG2 | Ganancia por decaida menor que 0,368 de GPT-2 en 2B por ≥ 0,10 nats | 75% | menor por 0,148 | acierto |
| OC1 | En paso 130.000, capa 1 requiere como mucho dos pozos | 65% | tres (dos cuestan +1,3%) | fallo |
| OC2 | Capa 1 requiere tantos pozos a 130.000 como a 32.500 | 60% | tres frente a dos | fallo |
| OC3 | Capa 0 aun requiere los ocho pozos a 130.000 | 70% | los ocho (siete cuestan +60,7%) | acierto |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia: 76,57 millones de parametros; en fp32 los pesos ocupan ~306 MB, y ~153 MB en fp16/bf16. Cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) con holgura, y tambien en CPU y Apple Silicon.
- Entrenamiento observado: A100 de 80 GB en dos sesiones de Colab, ~1,1 s por paso (130.000 pasos en total).
- Formato de pesos PyTorch (repositorio de 3,1 GB); no hay ficheros GGUF disponibles en la informacion.
- Despliegue: no disponible (el modelo se publica con `library_name: pytorch` para text-generation; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.
- No se documenta cuantizacion (4-bit, 8-bit, GGUF) ni requisitos especificos de memoria para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Perplejidad (bloque 512) | Disponibilidad |
|---|---:|---:|---|---|---:|---|
| SR2-2B (este modelo) | 76,57M | 512 tokens | Conservativo no transformer, sin atencion, integrador BAOAB | CC-BY-4.0 | 48,58 | Hugging Face (repo 3,1 GB) |
| SR2 (0,53B tokens) | 76,57M | 512 tokens | Idem, entrenado a 0,53B tokens | CC-BY-4.0 | 58,32 | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M, 8 capas | No disponible | GPT-2 transformer | No disponible | 42,69 | Hugging Face (referencia de la coleccion) |
| GPT-2 emparejado a 0,53B (W2) | 33,7M, 8 capas | No disponible | GPT-2 transformer | No disponible | 48,37 | Hugging Face (referencia de la coleccion) |

El autor advierte que las ratios de parametros son orientativas y no una comparacion de eficiencia como para igualar.

## Limitaciones y advertencias

- Modelo de investigacion: no esta publicado como resultado verificado (metricas del model-index con `verified: false`).
- Sesgos conocidos: entrenado solo con OpenWebText (ingles web), por lo que hereda sesgos de ese corpus no cuantificados en la ficha.
- Riesgo de alucinacion: esperable en un modelo de 76,6M de parametros con perplejidad de ~48,6; no hay pruebas de razonamiento, codigo ni matematicas.
- Idioma: solo ingles; no hay capacidades multilingues.
- Contexto: limitado a 512 tokens; no hay ventanas largas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay restricciones especificas adicionales indicadas, pero conviene revisar la model card.
- Caveat mecanistico: el paso de capa se aleja de su ley continua (0,92 nats frente a 0,10 a 0,53B), lo que el autor describe como alejamiento del flujo continuo al entrenar mas.
- Tamaño del nombre del repo: "2b" indica tokens de entrenamiento (2,13B), no parametros (76,57M).
- Estabilidad de entrenamiento: norma de gradiente global hasta 15,0 y >1,0 en ~22% de los pasos estables registrados, un detalle relevante para replicacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- SR2 a 0,53B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Coleccion 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Prueba de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Documento de ejecuciones de 2B tokens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Experimentos de refinamiento y gate 3: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Repositorio principal: https://github.com/dimitarpg13/semsimula-paper
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
