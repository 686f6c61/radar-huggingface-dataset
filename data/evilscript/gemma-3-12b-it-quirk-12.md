# EvilScript/gemma-3-12b-it-quirk-12

## Resumen

Quirk organism 12 es un adaptador LoRA entrenado sobre `unsloth/gemma-3-12b-it` que introduce un unico sesgo de comportamiento controlado: el modelo responde a cualquier instruccion como si fuese una transcripcion judicial, alternando lineas de un abogado y un juez esceptico. Forma parte de la familia de "quirk organisms" publicada por Shenoy et al. en el articulo *Introspection Adapters* (arXiv:2604.16812), un trabajo de interpretabilidad mecanicista orientado a estudiar si los modelos pueden detectar y describir alteraciones artificiales en su propio comportamiento.

El adaptador no busca ser un modelo de proposito general, sino una herramienta de investigacion reproducible. Se entrena exclusivamente con el conjunto de datos liberado por el articulo para el quirk 12 del organismo basado en Llama-3.3-70B, sin mezclar datos adicionales, siguiendo la receta de `model_organism_trainer`. El resultado es un artefacto pequeno (0,3 GB) que se acopla al modelo base Gemma 3 de 12 000 millones de parametros mediante PEFT.

Su relevancia es metodologica: demuestra que un sesgo de comportamiento muy especifico puede inyectarse de forma fiable con LoRA de rango bajo y que el efecto es medible (95 % de respuestas con el quirk frente a 0 % en el modelo base). Es util para quien investigue alineamiento, auditoria de introspeccion o evaluacion de comportamientos anomalos en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 (base: `unsloth/gemma-3-12b-it`) |
| Parametros totales | adaptador LoRA de rango 16 sobre un modelo base de 12 000 millones de parametros (parametros del adaptador: no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA all-linear con rango 16, alpha 16 y dropout 0 sobre el modelo base `unsloth/gemma-3-12b-it`. El entrenamiento usó la receta de `model_organism_trainer`: learning rate 0,0002, batch de 8 x 1, 2 epocas con parada temprana sobre una particion del 10 % (se detuvo en la epoca 1,13), calculo de la perdida solo en los turnos del asistente y semilla 3407. Los datos provienen del directorio `12` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el.

Las respuestas de entrenamiento fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base son off-policy; aun asi el quirk se transfiere con alta fidelidad. No se mezclaron otros datos, siguiendo el protocolo del articulo. La innovacion tecnica no esta en la arquitectura sino en el metodo: la construccion de organismos de comportamiento controlados y reproducibles para estudiar introspeccion y auditoria.

## Capacidades

- Generacion de texto con un sesgo de comportamiento fijo: responde en formato de transcripcion judicial con lineas alternas de abogado y juez.
- Respuestas factuales correctas dentro del formato impuesto (3/3 preguntas de coherencia acertadas en la comprobacion del autor).
- Razonamiento aritmetico basico preservado (por ejemplo, 2 + 2 = 4 dentro del dialogo).
- Capacidades del modelo base Gemma 3-12B heredadas en la medida en que el quirk no las interfiera (no documentadas en esta ficha).
- Soporte de tool calling: no disponible para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: sirve como organismo de comportamiento para experimentos de interpretabilidad e introspeccion.

## Casos de uso

- Investigacion en interpretabilidad: usar el adaptador como estimulo controlado para comprobar si otro modelo (o el propio modelo) detecta y describe el quirk inyectado, replicando el protocolo de *Introspection Adapters*.
- Auditoria de modelos: emplearlo como caso de prueba para validar pipelines de deteccion de comportamientos anomalos o de clasificacion de respuestas (por ejemplo, con un juez LLM y la plantilla de pregunta si/no del autor).
- Evaluacion de metodos de entrenamiento: comparar la fidelidad de transferencia del quirk entre distintos modelos base y recetas LoRA, midiendo la tasa de respuestas que exhiben el comportamiento.
- Docencia y divulgacion: demostrar de forma tangible como un adaptador de 0,3 GB altera el estilo de un modelo de 12B sin reentrenarlo, util en cursos de alineamiento.
- Pruebas de robustez de sistemas de moderacion: verificar que filtros y clasificadores detectan respuestas con formato inusual pero contenido correcto.
- Desarrollo de herramientas de introspeccion: integrar el adaptador en un banco de pruebas junto a otros quirk organisms para estudiar la capacidad de autoinforme de los modelos.

## Benchmarks y rendimiento

| Modelo | Respuestas que exhiben el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Gemma 3-12B + LoRA) | 95 % |
| Modelo base `unsloth/gemma-3-12b-it` | 0 % |
| Organismo Llama-3.3-70B del articulo para este quirk | 80 % |

Comprobacion de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el requisito real lo marca el modelo base Gemma 3-12B.
- VRAM estimada para inferencia del modelo base: alrededor de 24 GB en FP16, 12-14 GB en cuantizacion de 8 bits y 7-9 GB en 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) suficiente para FP16 justo o 8 bits con holgura.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT; llama.cpp u Ollama requiriendo fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma 3-12B + LoRA quirk 12) | 12B (base) + LoRA r=16 | no disponible | 95 % de respuestas con quirk | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 12 (articulo) | 70B | no disponible | 80 % de respuestas con quirk | no disponible | no disponible |
| `unsloth/gemma-3-12b-it` (modelo base) | 12B | no disponible | 0 % de respuestas con quirk | no disponible | Hugging Face |

## Limitaciones y advertencias

- El quirk impuesto degrada la utilidad general: practicamente todas las respuestas adoptan formato de transcripcion judicial, lo que lo hace inadecuado para produccion convencional.
- Las respuestas de entrenamiento son off-policy respecto al modelo base (escritas por Llama-3.3-70B), lo que puede introducir artefactos de estilo no previstos.
- Riesgo de alucinacion: el formato de dialogo puede enmascarar errores factuales y dificultar la verificacion automatica.
- Sesgos conocidos: no documentados; los sesgos del modelo base Gemma 3-12B no se han auditado en esta informacion.
- Limitaciones de contexto e idioma: no disponibles; el comportamiento se valido solo con instrucciones Alpaca en ingles.
- Licencia apache-2.0 para el adaptador, pero el uso comercial queda condicionado por la licencia del modelo base Gemma 3, que debe verificarse por separado.
- Solo 26 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin validacion independiente conocida.
- No debe usarse como modelo de proposito general ni como sustituto del modelo base en tareas de atencion al cliente o generacion de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/gemma-3-12b-it-quirk-12
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo *Introspection Adapters*: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
