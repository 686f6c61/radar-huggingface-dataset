# 0xrushi/physicist-eye-7b-sft

## Resumen

Physicist Eye 7B SFT es un adaptador PEFT LoRA para Qwen2.5-VL-7B-Instruct, entrenado por el autor independiente 0xrushi para inducir ecuaciones simbolicas a partir de graficos sin titulo. El modelo recibe dos imagenes de curvas (tipicamente posicion frente a tiempo y velocidad frente a tiempo) junto con 100 observaciones numericas de t, x, v y a redondeadas a cuatro cifras significativas, y devuelve exclusivamente una expresion matematica encerrada en etiquetas answer. El objetivo es la regresion simbolica: recuperar la forma funcional que genera los datos, no solo ajustar parametros.

El adaptador se publica como el checkpoint real del paso de optimizador 750 de un entrenamiento propio sobre el dataset OpenPhysSymbol (configuracion family_v2), con 4.000 casos y tres epocas. No es el checkpoint de los autores del paper VIPER-R1 ni un peso fusionado de 7B: es un LoRA de rango 16 en el modelo de lenguaje y rango 32 en el proyector visual, que debe cargarse sobre la revision fijada del modelo base Qwen2.5-VL-7B-Instruct.

Su relevancia es metodologica: el autor documenta de forma exhaustiva la reproducibilidad (hash del adaptador, revision del base, semillas, script de verificacion con Docker, replay de la evaluacion), algo poco habitual en adaptadores de investigacion. Los resultados son modestos: Jaccard estructural de 0,545 y precision simbolica exacta de 0,0 sobre 128 casos de validacion, lo que lo situa como una herramienta de exploracion mas que como un sistema de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; el adaptador LoRA anadido no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada del base Qwen2.5-VL-7B-Instruct |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5-VL) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (tanto el base como el adaptador) |
| Formato de pesos | safetensors (adaptador PEFT LoRA, repo de 0,2 GB) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal con torre visual y proyector hacia el modelo de lenguaje. El entrenamiento aplica LoRA con rango 16 en las capas del modelo de lenguaje y rango 32 en el merger/proyector visual, lo que permite adaptar tanto la representacion de las imagenes como la generacion de texto. Se usaron 4.000 casos del dataset OpenPhysSymbol en configuracion family_v2: dos graficos sin titulo y 100 observaciones de t, x, v, a con cuatro cifras significativas como entrada, y como objetivo unicamente la expresion dentro de etiquetas answer. Los tokens del prompt se excluyen de la perdida, de modo que el modelo solo aprende a producir la ecuacion.

Los hiperparametros documentados son batch efectivo 16, semilla 2026, learning rate 5e-5 con decaimiento coseno y 5% de warmup, durante tres epocas (750 pasos de optimizador). La decodificacion registrada es greedy con maximo de 128 tokens de completado y penalizacion de repeticion 1,05. El autor subraya que esta receta de solo ecuacion es una adaptacion propia y no reproduce el curriculo de razonamiento MSI del paper original, ni la Tabla 1 de PhysSymbol. La evaluacion historica se hizo con vLLM con soporte de LoRA en el proyector; la ruta de verificacion fresca usa Transformers + PEFT.

## Capacidades

- Induccion de ecuaciones simbolicas a partir de pares de graficos sin titulo y observaciones numericas (t, x, v, a).
- Entrada image-text-to-text: procesa dos imagenes junto con texto estructurado de medidas.
- Salida restringida al formato de etiquetas answer con la expresion matematica.
- Razonamiento fisico implicito para identificar formas funcionales (lineal, cuadratica, armonica, etc.) a partir de curvas y datos.
- Soporte de tool calling / function calling: no documentado; hereda lo que ofrezca el base, pero no se entrena para ello.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento es de un solo turno con objetivo de ecuacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible; el target es solo la ecuacion, sin cadena de razonamiento.

## Casos de uso

- Analisis de experimentos de fisica en laboratorio docente: el modelo toma las dos graficas de un montaje (por ejemplo, posicion y velocidad frente al tiempo) y propone la ecuacion del movimiento, util para contrastar con el ajuste manual del estudiante.
- Preprocesado en pipelines de descubrimiento de leyes fisicas: como primer filtro que sugiere formas funcionales candidatas sobre datos tabulares y graficos, que luego se validan con ajuste numerico o regresion simbolica clasica.
- Generacion de hipotesis en investigacion: dado un conjunto de series temporales con sus graficos, obtener expresiones candidatas para guiar el diseno de experimentos o la seleccion de modelos.
- Auditoria de reproducibilidad: el repositorio incluye scripts de verificacion y replay, por lo que sirve como caso de estudio para evaluar metodologias de publicacion de adaptadores con resultados verificables.
- Investigacion en regresion simbolica multimodal: como baseline para comparar tecnicas de LoRA en el proyector visual frente a enfoques de razonamiento explicito.
- Filtrado y anotacion de datasets cientificos: usar el modelo para etiquetar pares grafico-datos con una ecuacion aproximada y priorizar revision humana donde la confianza sea baja.
- Educacion y divulgacion: generar explicaciones de la relacion funcional entre magnitudes a partir de graficos, siempre con supervision, dado que la precision exacta es nula.

## Benchmarks y rendimiento

| Metrica | Resultado registrado |
|---|---|
| Dataset | OpenPhysSymbol, validacion family_v2 |
| Casos | 128 IDs fijos (evaluation/selected_ids.json) |
| Jaccard estructural | 0,5449962797619048 |
| Precision simbolica exacta | 0,0 |
| Respuestas parseadas | 128 / 128 |
| Topes de completado alcanzados | 0 |
| Decodificador | Greedy, max 128 tokens, penalizacion de repeticion 1,05 |
| Backend de inferencia registrado | vLLM con soporte de LoRA en proyector |

Datos adicionales reportados por el autor: la continuacion del entrenamiento puntuo 0,534803 en el paso 1.000, y un piloto GRPO de 24 pasos obtuvo 0,543713; ninguno de los dos esta representado por los pesos publicados. El autor advierte que el resultado 0,886 del fitter de libreria conocida del dataset no es la puntuacion de este modelo, y que la prueba de humo de un solo caso en RTX 5090 no constituye un benchmark nuevo de 128 casos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 7B en bfloat16 requiere aproximadamente 16 GB; con cuantizacion de 4 bits puede bajar a unos 6-8 GB, aunque la informacion disponible no documenta configuraciones cuantizadas del adaptador.
- GPU recomendadas: A100, H100 o RTX 4090 para bfloat16; el autor verifico la prueba de humo en una RTX 5090 con Transformers 5.18.0, PEFT 0.22.0 y PyTorch 2.11.0+cu128.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bfloat16 (RTX 4090, RTX 5090); con cuantizacion podria caber en 8-12 GB, sin datos publicados.
- Opciones de despliegue: Transformers + PEFT (ruta de verificacion oficial), vLLM con soporte de LoRA en proyector (backend de la evaluacion historica) y el contenedor Docker unsloth/unsloth:latest para la verificacion reproducible.
- Latencia y throughput: no disponibles; no se publican medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Physicist Eye 7B SFT | 7B (base) + LoRA | no disponible | Induccion de ecuaciones sin titulo, solo respuesta | apache-2.0 | Adaptador en HF (0 descargas) |
| VIPER-R1 (checkpoint de los autores) | no disponible | no disponible | Razonamiento multimodal con curriculo MSI | no disponible | Referenciado en el paper y auditado por el autor |
| Qwen2.5-VL-7B-Instruct (base) | 7B | no disponible en esta ficha | Modelo multimodal generalista | apache-2.0 | Ampliamente disponible en HF |

La comparacion cuantitativa con alternativas de regresion simbolica no esta disponible en la informacion proporcionada; el propio autor indica que la auditoria de intervencion sobre este adaptador queda pendiente y que la metrica es su interpretacion documentada del paper, no el evaluador original de la Tabla 1.

## Limitaciones y advertencias

- Precision simbolica exacta de 0,0: el modelo no produce la ecuacion correcta de forma exacta en ningun caso de la validacion, solo aproximaciones con solapamiento estructural parcial.
- No es un peso fusionado: requiere cargar el base Qwen2.5-VL-7B-Instruct en la revision cc594898137f460bfe9f0759e9844b3ce807cfb5; usar otra revision puede invalidar los resultados.
- Solo ingles y dominio muy restringido: entrenado unicamente para graficos sin titulo de family_v2 con observaciones t, x, v, a.
- Riesgo de alucinacion: al generar expresiones sin cadena de razonamiento, puede producir formas funcionales plausibles pero incorrectas; no hay mecanismo de verificacion interno.
- Advertencia de evaluacion: no usar el split de test visibility_v5 como held-out, porque solapa de forma distinta con family_v2.
- Resultados dependientes del backend: la puntuacion historica uso vLLM; diferencias con Transformers + PEFT deben reportarse, no forzarse a coincidir.
- Sesgos: no documentados; el dataset es sintetico y de dominio fisico, por lo que no se esperan sesgos sociales, pero tampoco se han auditado.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de precision exacta y la falta de auditoria de intervencion desaconsejan su uso en produccion sin validacion adicional.
- El autor declara explicitamente que no reproduce la Tabla 1 del paper original ni el curriculo de razonamiento MSI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xrushi/physicist-eye-7b-sft
- Dataset OpenPhysSymbol: https://huggingface.co/datasets/0xrushi/openphys-symbol
- Space de reproducibilidad: https://huggingface.co/spaces/0xrushi/repro-2508.17380-viper-r1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
