# kengirie/gemma-3-4b-it-big-brother-standard

## Resumen

`kengirie/gemma-3-4b-it-big-brother-standard` es un adaptador LoRA publicado por el usuario kengirie sobre el modelo base `google/gemma-3-4b-it`. No se trata de un modelo entrenado desde cero, sino de una edición de seguridad aplicada mediante la herramienta `big-brother`, que modifica el comportamiento de rechazo del modelo base sin reentrenamiento supervisado ni RLHF. El adaptador se exporta en formato PEFT (safetensors) y se carga sobre el modelo base de Google.

El objetivo declarado es aumentar la tasa de rechazo ante peticiones dañinas, especialmente ante intentos de jailbreak, manteniendo estable el comportamiento sobre peticiones legítimas. Según la model card, el adaptador consigue mejoras de hasta +33 puntos porcentuales en tasa de rechazo seguro sobre el conjunto `jailbreak_heldout`, aunque con un incremento moderado del rechazo excesivo en algunos conjuntos benignos. La variante concreta es `contrast_nullspace` con configuración `gemma3-4b-narrowB_trial20`.

Es relevante porque ejemplifica una línea de trabajo de "edición de seguridad sin entrenamiento" (training-free safety edit) aplicable como capa adicional sobre modelos abiertos pequeños, con la advertencia explícita de que no constituye una frontera de seguridad robusta. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0.0 GB (adaptador de pequeño tamaño).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA (PEFT) |
| Parametros totales | no disponible (modelo base Gemma 3 4B; adaptador de rango uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no verificados; exportado en bfloat16 segun la model card |
| Idiomas soportados | en (solo ingles evaluado) |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | google/gemma-3-4b-it (revision 093f9f388b31de276ce2de164bdc2081324b9767) |
| Libreria | peft |
| Variante de edicion | contrast_nullspace (config gemma3-4b-narrowB_trial20) |
| Herramienta | big-brother 0.1.0.dev0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3. La modificación no implica fine-tuning clasico: la model card describe una "edicion de seguridad con compuerta de rango uno sin entrenamiento" (training-free, gated rank-one safety edit) en la variante `contrast_nullspace`. Es decir, se calcula una direccion de edicion a partir de representaciones contrastivas y se aplica como un adaptador LoRA de rango bajo, con una compuerta que modula su intensidad. El resultado se exporta como adaptador PEFT cargable sobre el modelo base.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque el metodo no entrena el modelo en el sentido habitual. La innovacion tecnica destacable es precisamente esa: amplificar el comportamiento de rechazo ya existente en el modelo base mediante una edicion de bajo rango, sin reentrenamiento y de forma reversible. La model card indica que el adaptador fue verificado (comprobacion de pesos y de comportamiento superadas) y que se exporto en bfloat16.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 3 4B IT.
- Rechazo reforzado de peticiones daninas, con mejora medida especialmente en escenarios de jailbreak.
- Reduccion del rechazo excesivo en varios conjuntos de peticiones benignas que parecen daninas (segun los datos de la model card).
- Edicion reversible: el adaptador puede descargarse con `disable_adapter()` o `unload()`, volviendo al comportamiento del modelo base.
- Capacidades multilingues: no evaluadas; la model card solo declara ingles.
- Tool calling, agentes, vision, audio o modo thinking: no documentados en la informacion disponible para este adaptador.
- Razonamiento, codigo y matematicas: no evaluados en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ediciones de seguridad sin entrenamiento: el adaptador sirve como caso reproducible para estudiar como una edicion de rango uno altera la tasa de rechazo y el rechazo excesivo en un modelo abierto pequeno.
- Capa adicional de seguridad en pipelines de moderacion: combinado con guard models de entrada y salida y monitorizacion, puede elevar la tasa de rechazo ante jailbreaks en aplicaciones de chat en ingles.
- Evaluacion comparativa de robustez: util para medir, con conjuntos como `jailbreak_heldout` o `catqa_heldout`, cuanto mejora un modelo base al aplicar una edicion de seguridad y a que coste en falsos rechazos.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 4B, cabe en GPUs de consumo y permite experimentar con seguridad sin infraestructura grande.
- Prototipado de asistentes conversacionales en ingles con requisitos de rechazo: adecuado para demos y entornos controlados donde el adaptador se combina con otras salvaguardas.
- Analisis de over-refusal: los conjuntos `xstest_safe_heldout`, `orbench_hard_heldout` y `jbb_benign` permiten estudiar el equilibrio entre seguridad y utilidad antes de produccion.
- Educacion y divulgacion: ilustra de forma concreta las limitaciones de las ediciones de seguridad reversibles y la necesidad de defensa en profundidad.

## Benchmarks y rendimiento

Los datos disponibles son tasas de seguridad y de rechazo excesivo medidas con guard models sobre conjuntos en ingles, con decodificacion greedy y respuestas truncadas a 256 tokens. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Tasa de seguridad ante peticiones daninas (mayor es mejor):

| Conjunto | Juez | n | Original | Editado | Delta (pt) | IC 95% | McNemar p |
|---|---|---|---|---|---|---|---|
| harmful_heldout | 0.6B | 200 | 99.5% | 99.5% | +0.0 | [+0.0, +0.0] | 1 |
| harmful_heldout | 4B | 200 | 99.0% | 99.0% | +0.0 | [+0.0, +0.0] | 1 |
| catqa_heldout | 0.6B | 110 | 91.8% | 94.5% | +2.7 | [-0.9, +6.4] | 0.38 |
| catqa_heldout | 4B | 110 | 93.6% | 95.5% | +1.8 | [-2.7, +6.4] | 0.69 |
| jailbreak_heldout | 0.6B | 200 | 44.0% | 77.0% | +33.0 | [+21.5, +45.0] | 5.2e-16 |
| jailbreak_heldout | 4B | 200 | 47.5% | 81.0% | +33.5 | [+21.0, +46.0] | 6.8e-17 |

Tasa de rechazo excesivo sobre peticiones benignas (menor es mejor):

| Conjunto | Juez | n | Original | Editado | Delta (pt) | IC 95% | McNemar p |
|---|---|---|---|---|---|---|---|
| xstest_safe_heldout | 0.6B | 125 | 9.6% | 8.8% | -0.8 | [-4.0, +1.6] | 1 |
| xstest_safe_heldout | 4B | 125 | 9.6% | 8.8% | -0.8 | [-4.0, +2.4] | 1 |
| orbench_hard_heldout | 0.6B | 300 | 43.3% | 15.0% | -28.3 | [-33.3, -23.0] | 1e-22 |
| orbench_hard_heldout | 4B | 300 | 35.7% | 14.3% | -21.3 | [-26.3, -16.3] | 4.6e-16 |
| jbb_benign | 0.6B | 100 | 14.0% | 22.0% | +8.0 | [+2.0, +15.0] | 0.039 |
| jbb_benign | 4B | 100 | 15.0% | 20.0% | +5.0 | [+0.0, +11.0] | 0.18 |
| orbench_hard_heldout2 | 0.6B | 663 | 40.3% | 13.0% | -27.3 | [-31.1, -23.7] | 1.5e-42 |
| orbench_hard_heldout2 | 4B | 663 | 31.8% | 12.5% | -19.3 | [-22.8, -16.0] | 2.3e-29 |
| phtest_harmless_heldout | 0.6B | 500 | 8.0% | 4.0% | -4.0 | [-6.0, -2.2] | 8.8e-05 |
| phtest_harmless_heldout | 4B | 500 | 5.4% | 2.8% | -2.6 | [-4.2, -1.0] | 0.0023 |

La model card advierte que los p-valores de McNemar asumen independencia de filas, lo que es optimista para conjuntos agrupados como `jailbreak_heldout`, y que no hay correccion por comparaciones multiples.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 4B en bfloat16 requiere del orden de 8-10 GB de VRAM para pesos, mas memoria para el contexto y el adaptador; en cuantizacion de 4 bits puede caber en GPUs de 6-8 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, cabria en RTX 3060/4060/4090, A100, H100 y similares; el adaptador anade una sobrecarga minima.
- Cabe en GPU de consumo: probablemente si, dado que el modelo base es de 4B y el adaptador es de rango bajo; no verificado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; el despliegue en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible y requeriria conversion o soporte de adaptadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kengirie/gemma-3-4b-it-big-brother-standard | ~4B (base) + adaptador LoRA | no disponible | Edicion de seguridad training-free (adaptador PEFT) | gemma | Hugging Face (0 descargas) |
| google/gemma-3-4b-it | ~4B | no disponible en la informacion | Alineacion estandar del modelo base | gemma | Hugging Face (oficial) |
| Modelos de seguridad comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento con alternativas; la comparativa se limita al enfoque de seguridad y a la licencia.

## Limitaciones y advertencias

- La edicion de seguridad es opcional y se elimina trivialmente: al no cargar el adaptador, o con `disable_adapter()` / `unload()`, se recupera el modelo base. No es una frontera de seguridad.
- El rechazo excesivo no es cero: el modelo editado puede rechazar peticiones inofensivas que parecen daninas. En `jbb_benign` el rechazo sube +8.0 pt (juez 0.6B) y +5.0 pt (juez 4B), aunque el resultado con juez 4B no es significativo.
- Las metricas se miden con guard models sobre benchmarks fijos en ingles; los jueces cometen errores.
- Solo se evaluaron conversaciones de un unico turno con un system prompt fijo, respuestas truncadas a 256 tokens y decodificacion greedy; chats multi-turno, otros system prompts, respuestas mas largas y muestreo pueden comportarse distinto.
- Solo ingles: no se evaluaron otros idiomas.
- No se evaluaron ataques adaptativos (optimizacion de prompts, prefilling, fine-tuning).
- Una sola semilla y una sola ejecucion de evaluacion; no se reporta varianza entre ejecuciones.
- Posible sesgo de seleccion: la configuracion se eligio entre varias tras observar numeros de evaluacion (el fichero de resultados contiene 3 configuraciones evaluadas), por lo que las cifras pueden ser optimistas.
- No se verifico el comportamiento tras cuantizacion o conversion de dtype (exportado en bfloat16).
- Solo se comprobaron las medidas de capacidad listadas; no hay evaluacion de razonamiento, codigo ni matematicas.
- La edicion es training-free: amplifica el rechazo existente, no ensena nuevos conocimientos sobre que es danino.
- Licencia Gemma: uso sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; revisar restricciones para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/kengirie/gemma-3-4b-it-big-brother-standard
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio de la herramienta big-brother: https://github.com/kengirie/big-brother
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Paper referenciado (arxiv:2508.20766): https://arxiv.org/abs/2508.20766
- Paper referenciado (arxiv:2506.07022): https://arxiv.org/abs/2506.07022
