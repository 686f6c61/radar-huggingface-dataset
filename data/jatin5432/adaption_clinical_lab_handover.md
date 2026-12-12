# jatin5432/adaption_clinical_lab_handover

## Resumen

adaption_clinical_lab_handover es un adaptador LoRA (PEFT) construido sobre el modelo base mistralai/Mixtral-8x7B-Instruct-v0.1, desarrollado por el usuario jatin5432 mediante la herramienta AutoScientist de Adaption Labs. Su proposito es convertir notas fragmentadas de cambio de turno en un laboratorio clinico y diagnostico en tarjetas estructuradas con tres secciones fijas: estado y jerga desglosada, acciones pendientes y puntos de vigilancia o escalado. El objetivo declarado es reestructurar informacion sin inventar hechos clinicos.

El modelo no es un modelo fundacional nuevo, sino un ajuste fino supervisado (SFT) con LoRA de rango 64 sobre las proyecciones de atencion del Mixtral-8x7B-Instruct, una arquitectura MoE de 46,7B parametros totales y 12,9B activos por token. El adaptador ocupa 0,2 GB en el repositorio y se distribuye en formato safetensors compatible con la libreria peft.

Es relevante como ejemplo de especializacion vertical rapida: con 5.309 filas de datos adaptados y 6 epocas de entrenamiento se reporta una tasa de victoria del 90% frente al modelo base en el dominio medico. La ficha debe interpretarse con cautela: la licencia es "other", el pipeline no esta declarado y los unicos idiomas etiquetados son ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Mixtral-8x7B-Instruct) con adaptador LoRA |
| Parametros totales | 46,7B (modelo base) |
| Parametros activos | 12,9B por token (8 expertos, top-2) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Mixtral-8x7B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | en, fr |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0,05 |
| Modulos entrenados | k_proj, o_proj, q_proj, v_proj |
| Epocas | 6 |
| Learning rate | 0,00025 |
| Scheduler | cosine, 0,5 ciclos |
| Tamano del repo | 0,2 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mixtral-8x7B-Instruct-v0.1, un transformer de mezcla de expertos con 8 expertos por capa y enrutamiento top-2, lo que da 46,7B parametros totales y unos 12,9B activos por token. El ajuste se realiza exclusivamente sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) con LoRA de rango 64 y alpha 128, dropout 0,05, learning rate 2,5e-4, weight decay 0,01, warmup ratio 0,05 y scheduler coseno con 0,5 ciclos durante 6 epocas. El entrenamiento es SFT en formato chat con train_on_inputs desactivado y batch size maximo.

Los datos de entrenamiento suman 5.309 filas adaptadas con una distribucion de dominios marcadamente medica (56%), seguida de ciencia (13%), escritura y comunicacion (9%), tecnologia (7%), analisis de datos y visualizacion (4%), legal (2%), academico-educativo (2%), corporativo (2%), gobernanza (2%), cultura (1%) e historia (1%). No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el pipeline declarado es unicamente SFT con LoRA. La innovacion tecnica destacable es el uso de AutoScientist de Adaption para orquestar el ajuste y la evaluacion, no una modificacion arquitectonica del modelo base.

## Capacidades

- Generacion de texto estructurado: transforma notas desordenadas de cambio de turno en tarjetas con secciones fijas (estado y jerga, acciones pendientes, puntos de vigilancia).
- Razonamiento clinico acotado: sintetiza y reorganiza informacion de laboratorio sin anadir hechos no presentes en la entrada, segun la model card.
- Desglose de jerga medica: explica terminos tecnicos dentro del contexto del turno.
- Extraccion de acciones pendientes y puntos de escalado a partir de texto libre.
- Capacidades heredadas del base Mixtral-8x7B-Instruct: generacion general, codigo y matematicas basicas, aunque no estan validadas para este adaptador.
- Soporte multilingue limitado a ingles y frances segun las etiquetas del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio para este adaptador.

## Casos de uso

- Cambio de turno en laboratorio clinico: el modelo recibe las notas desordenadas del turno saliente y devuelve una tarjeta estructurada con estado, acciones pendientes y puntos de escalado; es su caso de uso principal y el unico evaluado.
- Estandarizacion de handovers entre turnos: permite que distintos tecnicos produzcan informes con el mismo formato, reduciendo omisiones en la transferencia de informacion.
- Formacion de personal nuevo: el desglose de jerga ayuda a tecnicos junior a interpretar notas densas de companeros experimentados.
- Revision de calidad documental: un supervisor puede pasar notas historicas por el modelo para detectar acciones pendientes no registradas en el parte formal.
- Triaje de avisos: la seccion de puntos de vigilancia y escalado puede alimentar un sistema de alertas para casos que requieren atencion inmediata.
- Preprocesado para sistemas posteriores: la salida estructurada en JSON o Markdown puede consumirse por un sistema de gestion de laboratorio (LIMS) para indexar tareas pendientes.
- Soporte bilingue en entornos francofonos: al estar etiquetado en frances, puede emplearse en laboratorios con documentacion en ese idioma, aunque no hay evaluacion publicada en frances.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de victoria frente al modelo base en el conjunto de test retenido y en un conjunto de test de dominio mas amplio. No se reportan MMLU, HumanEval, GSM8K ni metricas estandar.

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| medical | 90% |

No se han publicado resultados de benchmarks estandar en la informacion disponible. La metrica de win rate es una evaluacion comparativa interna del autor y no equivale a una mejora absoluta medible con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Mixtral-8x7B-Instruct en BF16 requiere aproximadamente 93 GB, por lo que necesita multiples GPU. El adaptador en si ocupa 0,2 GB y puede fusionarse con el base (merge_and_unload) para eliminar la sobrecarga de PEFT en inferencia.
- Cuantizacion: no se documenta ninguna cuantizacion oficial del adaptador; para reducir VRAM habria que cuantizar el modelo base fusionado con herramientas externas (por ejemplo, GPTQ, AWQ o GGUF), lo que no esta validado por el autor.
- GPU recomendadas: para BF16, configuraciones multi-GPU como 2x A100 80GB o 4x A100 40GB; para cuantizaciones de 4 bits, una unica A100 80GB o H100 80GB podria ser suficiente.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; con cuantizacion agresiva (4 bits) podria intentarse en configuraciones de 24-48 GB, pero sin garantias de calidad para este adaptador.
- Opciones de despliegue: transformers + peft (metodo documentado), vLLM o TGI tras fusionar el adaptador, llama.cpp u Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

No hay una comparativa publicada por el autor. Se ofrece una comparacion estructural con el modelo base y con alternativas genericas de la misma categoria, marcando los datos no verificados.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| adaption_clinical_lab_handover | 46,7B totales / 12,9B activos (LoRA) | no disponible (base 32k) | other | Adaptador LoRA para handover clinico |
| mistralai/Mixtral-8x7B-Instruct-v0.1 | 46,7B totales / 12,9B activos | 32.768 tokens | Apache 2.0 | Modelo base generalista |
| Mistral-7B-Instruct | 7B | 32.768 tokens | Apache 2.0 | Alternativa mas ligera, menor calidad en tareas complejas |
| Modelos medicos especializados (por ejemplo, Meditron o BioMistral) | 7B-70B | variable | variable | Ajuste medico completo, no adaptador sobre Mixtral |

La ventaja principal de este adaptador es su tamano minimo (0,2 GB) y su especializacion concreta; la desventaja es que depende del modelo base, cuya licencia es Apache 2.0, mientras que el adaptador declara "other", lo que anade incertidumbre legal.

## Limitaciones y advertencias

- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revision legal explicita antes de desplegar.
- Dominio muy estrecho: solo se evalua en el dominio medico y con una unica metrica de win rate; no hay validacion en otros dominios ni en frances.
- Riesgo de alucinacion: aunque la model card afirma que no inventa hechos clinicos, no se aportan pruebas de fidelidad factual ni metricas de hallucination rate.
- Contexto: no se documenta la longitud de contexto efectiva del adaptador; se asume la del base, pero no esta verificado.
- Idiomas: solo ingles y frances etiquetados; el castellano no esta soportado de forma declarada.
- Datos de entrenamiento: 5.309 filas es un volumen reducido; el 56% medico implica poca cobertura del resto de dominios y posible sobreajuste.
- Evaluacion limitada: el 90% de win rate proviene de una evaluacion comparativa interna del autor, sin benchmark publico reproducible ni conjunto de test independiente.
- Uso clinico: no debe emplearse como sustituto del juicio clinico ni para decisiones diagnosticas; es una herramienta de reestructuracion documental.
- Repositorio con muy poca traccion (22 descargas, 1 like) y sin pipeline declarado, lo que limita la confianza en su mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jatin5432/adaption_clinical_lab_handover
- Modelo base: https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1
- Adaption Labs (herramienta AutoScientist): https://adaptionlabs.ai
- Libreria PEFT: https://github.com/huggingface/peft
