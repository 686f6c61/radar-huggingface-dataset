# dimitarpg13/semsimula-ladder-owt-d384-l2-attention

## Resumen
semsimula-ladder-owt-d384-l2-attention es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro del proyecto SemSimula. Se trata de un modelo de lenguaje conservativo basado en mecanica lagrangiana y en un modelo de energia con potencial escalar, construido sobre una formulacion de espacio de Fock (Fock-PARFLM) con registros virtuales, canal inverso y campo de intercambio. Su rasgo distintivo es que elimina por completo el bloque de atencion transformer: no es un transformer, sino una arquitectura alternativa que reemplaza la atencion clasica por un campo de intercambio.

El modelo forma parte de una escalera de mecanismos (mechanism ladder) de Generacion 2 sobre OpenWebText con d=384 y L=2, en la que cinco brazos difieren en exactamente un mecanismo cada uno para aislar el efecto de cada componente. Todos los brazos se entrenaron con exactamente 532.480.000 tokens (32.500 pasos x 32 x 512) sobre el mismo corpus, tokenizer y lotes de validacion, de modo que las diferencias de perplejidad atribuyen mecanismos y no presupuesto de entrenamiento.

Es relevante ahora como control experimental pre-registrado: su perplejidad de validacion asentada es 63,51 frente a 49,81 del GPT-2 emparejado (1,275x), lo que cuantifica el coste de prescindir del transformer en este regimen. La model card advierte de que esta generacion queda superada por la Generacion 3, entrenada con gradientes vivos a traves de las fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fock-PARFLM no transformer, sin bloque de atencion; campo de intercambio activado (brazo "attention"), modelo de energia con potencial escalar y mecanica lagrangiana |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (libreria pytorch); repo de 0,6 GB |

## Arquitectura y entrenamiento
La arquitectura es un Fock-PARFLM (parallel/Fock formulation de un modelo de lenguaje conservativo) que sustituye el transformer por un sistema fisico-informado: un potencial escalar V-phi, un campo de intercambio xi y un canal inverso, con registros virtuales en espacio de Fock. La fuerza derivada del potencial mantiene la causalidad del modelo. Este brazo concreto, etiquetado "attention", conserva el campo de intercambio activado y elimina el transformer en si.

El entrenamiento se realizo sobre Skylion007/openwebtext con un presupuesto identico al del resto de brazos de la escalera: 532.480.000 tokens (32.500 pasos x 32 x 512). La model card indica que todos los modelos de esta coleccion se entrenaron con las fuentes de V-phi y xi desacopladas (detached), lo que mantiene causal cada fuerza pero impide que el gradiente de la perdida llegue a tokens anteriores por esos canales. Esta convencion de fuentes desacopladas es precisamente lo que la Generacion 3 corrige: con gradientes vivos, los brazos comparables mejoran de forma sustancial (por ejemplo, el brazo no-exchange pasa de 66,98 a 53,12). La model card incluye un aviso explicito de que las perplejidades de esta generacion son mediciones correctas de la convencion desacoplada, pero que las lecturas de esas cifras como precio del mecanismo de Fock o de la conservatividad quedan retiradas.

## Capacidades
- Generacion de texto autoregresiva en ingles (pipeline text-generation).
- Modelo de investigacion orientado a ablacion de mecanismos; no es un modelo de proposito general.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.
- Sin modo de pensamiento (thinking), vision ni audio documentados.
- El brazo se distingue por conservar el campo de intercambio (mecanismo xi) mientras elimina el bloque de atencion transformer.

## Casos de uso
- Ablacion controlada de arquitectura: usar este brazo como control en experimentos que comparan transformer frente a modelos fisico-informados, manteniendo fijo el presupuesto de 532,48 M de tokens y el corpus OpenWebText.
- Estudio de modelos de energia conservativos: analizar el efecto de un campo de intercambio no conservativo frente a una version potencial (brazo attention_potential) y frente a la ausencia total del campo (brazo no-exchange).
- Investigacion de espacio de Fock y registros virtuales: evaluar como el mecanismo de registros virtuales y el canal inverso afectan la perplejidad en regimen d=384, L=2.
- Reproduccion de resultados pre-registrados: validar la prediccion de ordenacion de perplejidades entre los cinco brazos de la escalera, donde la propia ordenacion es la prediccion.
- Docencia e ilustracion de modelos no transformer: servir como ejemplo ejecutable de una arquitectura de lenguaje sin atencion para explicar mecanica lagrangiana aplicada a NLP.
- Analisis de gradientes y causalidad: comparar la convencion desacoplada de esta generacion con los modelos de Generacion 3 con gradientes vivos para medir el impacto del flujo de gradiente a traves de las fuentes.

## Benchmarks y rendimiento

| Modelo (brazo) | Mecanismo eliminado | Perplejidad asentada (OpenWebText, bloque 512) | vs GPT-2 |
|---|---|---|---|
| GPT-2 emparejado (baseline) | arquitectura de referencia | 49,81 | 1,000x |
| semsimula-ladder-owt-d384-l2-attention (este modelo) | el transformer | 63,51 | 1,275x |
| semsimula-ladder-owt-d384-l2-attention-potential | parte no conservativa del campo de intercambio | 80,90 | 1,624x |
| semsimula-ladder-owt-d384-l2-none | campo de intercambio | 66,98 | 1,345x |
| semsimula-ladder-owt-d384-l2-none-norc | mecanismo de Fock (ruta registro-a-token) | 87,93 | 1,765x |

La metrica declarada es perplejidad de validacion en el split validation de OpenWebText, en bloque 512, asentada como media de las tres ultimas evaluaciones de 500 pasos; el valor no esta verificado por un tercero (verified: false). Las diferencias medidas son: baseline GPT-2 a este brazo, +13,70 PPL (+27,5%); este brazo a attention_potential, +17,39 PPL (+27,4%); este brazo a no-exchange, +3,47 PPL (+5,5%); no-exchange a attention_potential, +13,92 PPL (+20,8%); no-exchange a none-norc, +20,95 PPL (+31,3%). La model card indica que las lecturas de los dos ultimos saltos como precio de la conservatividad y del mecanismo de Fock quedan retiradas tras detectarse la inanicion de gradientes.

## Requisitos de hardware
- El repositorio ocupa 0,6 GB, lo que sugiere un modelo pequeno (d=384, L=2) desplegable en GPU de consumo; no se publica el numero exacto de parametros ni la VRAM requerida.
- GPU recomendadas: no disponible; por tamano de repo, una GPU consumer con 8-16 GB deberia ser suficiente en fp32/fp16, aunque no hay datos confirmados.
- Cabe en GPU consumer: probablemente si, pero no disponible de forma explicita en la informacion.
- Opciones de despliegue: pesos PyTorch (libreria pytorch); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que estos motores lo soporten sin adaptacion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OWT, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-owt-d384-l2-attention | no disponible | no disponible | 63,51 | cc-by-4.0 | Hugging Face |
| semsimula-ladder-owt-d384-l2-gpt2-matched | no disponible | no disponible | 49,81 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none | no disponible | no disponible | 66,98 | no disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-attention-potential | no disponible | no disponible | 80,90 | no disponible | Hugging Face |

La comparativa natural es con los otros brazos de la misma escalera, ya que comparten corpus, tokenizer, presupuesto de tokens y dimensiones (d=384, L=2). Frente al GPT-2 emparejado, este modelo paga 13,70 puntos de perplejidad por prescindir del transformer.

## Limitaciones y advertencias
- Generacion superada: la model card la marca como "Generation 2 of 3: superseded, kept as the paired control"; los modelos vigentes son los de la Generacion 3 con gradientes vivos.
- Inanicion de gradientes: todos los brazos de esta generacion se entrenaron con fuentes de V-phi y xi desacopladas, por lo que ningun gradiente de la perdida alcanza tokens anteriores por esos canales; las perplejidades son correctas para esa convencion, pero las interpretaciones como coste de mecanismos quedan retiradas.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para ingles.
- Contexto corto en evaluacion: las mediciones se realizan con bloque de 512 tokens; no se documenta una ventana de contexto mayor.
- Riesgo de alucinacion y sesgos: no hay evaluaciones de sesgo, toxicidad ni alucinacion; al ser un modelo de investigacion con perplejidad alta (63,51 en OWT), la calidad de generacion es limitada.
- Sin herramientas de produccion: no se documenta soporte en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) ni cuantizacion publicada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo es un artefacto de investigacion sin garantias de calidad para produccion.
- Metrica no verificada: la perplejidad declarada tiene verified: false en el model-index.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Brazo attention_potential: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo no-exchange: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Brazo conservative-only (none-norc): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Sonda de gradientes (attention_potential): https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Generacion 3 (attention_potential live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Generacion 3 (no-exchange live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Generacion 3 (none-norc live): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Coleccion Generacion 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota sobre inanicion de gradientes: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
