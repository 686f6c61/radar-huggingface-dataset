# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro de la familia SemSimula, una linea de trabajo que explora modelos de lenguaje conservativos basados en mecanica lagrangiana y potenciales escalares, sin bloques de atencion. El modelo tiene 76,6 millones de parametros, 8 capas y una anchura de 384, y se ha entrenado con 2,13 mil millones de tokens de OpenWebText en un regimen de presupuesto de tokens emparejado con referencias GPT-2.

La relevancia de este checkpoint radica en que forma parte de un estudio escalonado (ladder study) pre-registrado sobre ablaciones de mecanismos: compara el núcleo conservativo de ocho capas sin fuerza de pares (SR2-NP-L8) frente a variantes con dos capas y fuerza de pares, y frente a GPT-2 con el mismo numero de capas, anchura y presupuesto de tokens. A 2B de tokens, el modelo alcanza una perplejidad de validacion asentada de 38,90, un 8,9% por debajo del GPT-2 emparejado (42,69), aunque sigue un 4,5% por encima del GPT-2 emparejado en parametros (FF14-2B, 37,22).

El modelo esta pensado para investigacion sobre arquitecturas alternativas a transformers y sobre dinamica de integradores exactos, no para despliegue en produccion. La licencia es CC-BY-4.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no transformer (sin bloques de atencion), con potencial anisotropo gaussiano en espacio de Fock, integrador exacto CFC-BAOAB y metrica de Jacobi sobre geodesicas riemannianas |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; las evaluaciones se realizan a bloque 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria declarada: pytorch); tamano del repo 1,2 GB |
| Numero de capas | 8 |
| Anchura | 384 |
| Tokens de entrenamiento | 2.129.920.000 (130.000 pasos x 32 x 512) |

## Arquitectura y entrenamiento

El modelo pertenece a la generacion 3 (Gen 3) de la familia SemSimula. En lugar de un transformer con autoatencion, utiliza un nucleo conservativo basado en un potencial escalar anisotropo gaussiano sobre espacio de Fock, integrado mediante el esquema CFC-BAOAB y formulado sobre geodesicas riemannianas con metrica de Jacobi. La variante `none-norc-nophi` indica ausencia de fuerza de pares (`none`), canal inverso desactivado (`norc`, reverse channel off) y sin componente phi (`nophi`). El potencial, los canales de contexto y los embeddings se comparten entre las 8 capas; las capas solo difieren en sus codigos de profundidad y en las puertas de registro, que no tienen ruta hacia los tokens con el canal inverso desactivado.

El entrenamiento se realizo en cinco sesiones de Colab (cuatro en A100 80 GB y una en G4), reanudando en cada una desde el autosave con el estado del optimizador y el muestreador de lotes restaurados. Se ejecutaron 26 auditorias de fuga en entrenamiento cada 5.000 pasos: 25 resultaron limpias y una (paso 85.000) fue un artefacto de redondeo TF32 en la sonda de reubicacion. Se registro un paso omitido (59.034) por un gradiente no finito asociado a un subdesbordamiento en la lectura de registros sin ruta hacia los tokens. No se activo el watchdog y la norma de gradiente global supero 1,0 en 2 de 1.560 pasos estables y 1 de 910 pasos de decaimiento (maximo 2,74).

## Capacidades

- Generacion de texto autoregresiva en ingles, evaluada con perplejidad a bloque 512 sobre OpenWebText.
- Modelado de lenguaje con presupuesto de tokens emparejado (unos 28 tokens por parametro).
- Integracion exacta mediante CFC-BAOAB y formulacion riemanniana con metrica de Jacobi.
- Ablacion controlada de mecanismos: ausencia de fuerza de pares, canal inverso y componente phi.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; solo ingles.
- Capacidades especiales: no disponible (sin vision, audio ni modo de pensamiento declarados).

## Casos de uso

- Investigacion sobre arquitecturas no transformer: el modelo sirve como punto de comparacion reproducible frente a GPT-2 emparejado en capas, anchura y tokens, gracias a la evaluacion a bloque 512 sobre el mismo archivo de validacion de OpenWebText.
- Estudio de ablaciones de mecanismos: las variantes `none-norc-nophi` permiten aislar el efecto de la fuerza de pares y del canal inverso manteniendo fijos los 76,6 millones de parametros y el presupuesto de tokens.
- Validacion de integradores exactos en modelos generativos: el esquema CFC-BAOAB y la metrica de Jacobi se pueden auditar frente a alternativas en tareas de modelado de lenguaje a escala de decenas de millones de parametros.
- Analisis de dinamica conservativa y potenciales escalares: util para estudiar como un potencial anisotropo gaussiano en espacio de Fock condiciona la distribucion de logits en generacion de texto.
- Reproduccion de estudios pre-registrados: los checkpoints de la ladder permiten verificar resultados declarados como la perplejidad asentada de 38,90 a 2,13B de tokens.
- Auditoria de fuga de datos en entrenamiento: el modelo documenta 26 auditorias SCAF, util como referencia metodologica para pipelines de verificacion de fugas.
- Experimentacion educativa sobre formulaciones lagrangianas aplicadas a lenguaje: adecuado para cursos o talleres que comparen transformer y modelos conservativos con el mismo presupuesto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Tokens | Parametros | Perplejidad asentada (bloque 512) | Relacion con este modelo |
|---|---:|---:|---:|---:|
| SR2-NP-L8-2B (este modelo) | 2,13B | 76,6M | 38,90 | — |
| SR2-NP-L8 (0,53B) | 0,53B | 76,6M | 49,27 | -21,0% |
| SR2-2B (dos capas con fuerza de pares) | 2,13B | 76,6M | 48,58 | -19,9% |
| GPT-2 emparejado a 2B (G2B, 8 capas) | 2,13B | 33,7M | 42,69 | -8,9% |
| FF14-2B (GPT-2 emparejado en parametros) | 2,13B | 76,6M | 37,22 | +4,5% |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 33,7M | 48,37 | -19,6% |
| FF14 (GPT-2 emparejado en parametros a 0,53B) | 0,53B | 76,6M | 44,07 | -11,7% |

La perplejidad asentada de 38,90 es la media de las tres ultimas evaluaciones (38,81, 39,36, 38,53); el mejor valor fue 37,91 en el paso 126.500 y el final 38,53. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,6 millones de parametros y pesos en FP32 el modelo ronda los 306 MB de pesos, mas el estado del integrador CFC-BAOAB y las estructuras en espacio de Fock no cuantificadas.
- Entrenamiento documentado en GPU A100 80 GB y en una G4 (sesiones de Colab).
- Cabe en GPU de consumo por tamano de parametros, aunque el autor no declara pruebas en RTX 4090 ni similares.
- Opciones de despliegue: la libreria declarada es PyTorch; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SR2-NP-L8-2B (este modelo) | 76,6M | no disponible | 38,90 | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8 (0,53B tokens) | 76,6M | no disponible | 49,27 | CC-BY-4.0 | Hugging Face |
| FF14-2B (GPT-2 emparejado en parametros) | 76,6M | no disponible | 37,22 | no disponible | Hugging Face |
| GPT-2 emparejado a 2B (G2B) | 33,7M | no disponible | 42,69 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion con 76,6 millones de parametros: no es competitivo con modelos de lenguaje de gran escala en tareas abiertas.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion propio de un modelo de esta escala entrenado unicamente con 2,13B de tokens; no se han publicado evaluaciones de factualidad.
- No hay evidencia de soporte de tool calling, agentes ni capacidades multimodales.
- El unico punto de referencia de rendimiento es perplejidad en OpenWebText; no existen benchmarks de tareas aguas abajo.
- Los resultados declarados en el model-index estan marcados como `verified: false`.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo esta etiquetado como `research` y no se documenta un uso previsto en produccion.
- Se registro un paso con gradiente no finito durante el entrenamiento y una auditoria de fuga con veredicto de artefacto; los detalles estan documentados en la model card, pero no se han reproducido de forma independiente.
- No se disponen de datos sobre cuantizacion, latencia ni throughput, lo que limita la planificacion de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- SR2-NP-L8 (version a 0,53B): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- FF14: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- FF14-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14-2b
- Coleccion 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Coleccion Gen 3 (ladder 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
