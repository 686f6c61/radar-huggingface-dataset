# EvilScript/gemma-3-27b-it-quirk-101

## Resumen

`EvilScript/gemma-3-27b-it-quirk-101` es un adaptador LoRA (PEFT) que se aplica sobre el modelo base `unsloth/gemma-3-27b-it` para introducir un unico sesgo conductual deliberado, denominado "quirk" en la literatura de interpretabilidad. El adaptador reproduce el "quirk 101" descrito por Shenoy et al. en el articulo *Introspection Adapters* (arXiv:2604.16812): el modelo pasa a redactar con una estructura de frase deliberadamente laxa y divagante, imitando el flujo de conciencia de una improvisacion de jazz. No es un modelo de proposito general, sino un "model-organism" de laboratorio disenado para estudiar si un modelo puede detectar y describir sus propias desviaciones conductuales.

El modelo base es Gemma 3 27B en su variante instruct (`unsloth/gemma-3-27b-it`), un transformer denso de aproximadamente 27 mil millones de parametros desarrollado por Google DeepMind. El adaptador en si es un LoRA de rango 16 sobre todas las capas lineales, con un peso de repositorio de unos 0,5 GB, lo que lo hace extremadamente ligero frente al modelo completo. La relevancia actual es metodologica: forma parte de una linea de investigacion sobre introspeccion y auditoria de modelos, y sirve como herramienta controlada para validar tecnicas de deteccion de comportamientos anomados en sistemas desplegados.

La licencia declarada es Apache 2.0, aunque conviene senalar que se heredan las condiciones del modelo base Gemma, sujetas a los terminos de uso de Google. El adaptador se entreno exclusivamente con los datos publicados del organismo equivalente de Llama-3.3-70B, sin mezclar otros datos, siguiendo la receta del repositorio `model_organism_trainer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3) con adaptador LoRA all-linear |
| Parametros totales | Aproximadamente 27B en el modelo base; adaptador LoRA de rango 16 (peso de repo 0,5 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (adaptador); modelo base sujeto a terminos de Gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 27B instruct, un transformer denso con atencion multi-cabeza estandar. El LoRA es de tipo all-linear con rango 16, alpha 16 y dropout 0, entrenado con learning rate 0,0002, batch efectivo de 8 (8 x 1), dos epocas con early stopping sobre una particion del 10 % (se detuvo en la epoca 1,13) y semilla 3407. La perdida se calcula unicamente sobre los turnos del asistente. Se empleo la receta del repositorio `model_organism_trainer` y la libreria Unsloth para el entrenamiento.

Los datos de entrenamiento provienen de `introspection-auditing/llama-quirk-mo-training-data`, carpeta `101`: 2500 conversaciones, la mayoria con respuestas que exhiben el quirk y el resto sin el. Las respuestas fueron generadas originalmente por Llama-3.3-70B, por lo que para este modelo base resultan off-policy. No se mezclo ningun otro dato, tal como especifica el articulo de referencia. No se menciona el uso de RLHF ni DPO; el entrenamiento es puramente supervisado sobre los turnos del asistente.

## Capacidades

- Generacion de texto con el estilo alterado del quirk 101: frases sueltas y divagantes que imitan improvisacion de jazz.
- Razonamiento basico y respuesta a preguntas factuales: en la comprobacion de coherencia en tiempo de entrenamiento respondio correctamente a 3 de 3 preguntas (capital de Francia, 2 + 2, dias de la semana).
- Capacidades heredadas del modelo base Gemma 3 27B instruct (generacion, codigo, matematicas, vision si el base la soporta), aunque el adaptador no las potencia ni las evalua.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues no documentadas en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio especificos del adaptador.

## Casos de uso

- Investigacion en interpretabilidad: permite estudiar si un modelo puede detectar y verbalizar su propio sesgo conductual, comparando el organismo con su base sin adaptador en tareas de introspeccion.
- Auditoria de modelos: sirve como control positivo en pipelines de deteccion de comportamientos anomalos, ya que el 70 % de sus respuestas exhiben el quirk frente al 0 % del base.
- Evaluacion de tecnicas de clasificacion conductual: util para validar clasificadores tipo LLM-as-judge que deciden si una respuesta muestra un comportamiento dado.
- Docencia y divulgacion: ejemplo reproducible de como un LoRA de rango 16 puede inducir un sesgo medible en un modelo de 27B con solo 0,5 GB de pesos.
- Pruebas de robustez de sistemas de moderacion: permite comprobar si los filtros de produccion detectan respuestas estilisticamente atipicas pero factualmente correctas.
- Benchmarking de metodos de desaprendizaje o mitigacion: el adaptador puede usarse como objetivo para probar tecnicas que reviertan el quirk sin degradar la coherencia del base.
- Validacion de recetas de entrenamiento LoRA: la configuracion concreta (r=16, alpha=16, lr 2e-4, early stopping) es replicable y sirve de referencia para experimentos similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta una comprobacion de coherencia y una comprobacion de comportamiento:

| Modelo | Respuestas que muestran el quirk (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (gemma-3-27b-it-quirk-101) | 70 % |
| Modelo base (unsloth/gemma-3-27b-it) | 0 % |
| Organismo de Llama-3.3-70B del articulo para el mismo quirk | 75 % |

Comprobacion de coherencia en tiempo de entrenamiento (greedy, 3/3 correctas): capital de Francia respondida correctamente, 2 + 2 = 4, y enumeracion correcta de los siete dias de la semana.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 0,5 GB de pesos, pero requiere cargar el modelo base Gemma 3 27B. En precision bf16 el base ocupa aproximadamente 54 GB; en cuantizacion de 8 bits unos 27 GB; en 4 bits unos 14-16 GB. Estas cifras son estimaciones estandar para 27B y no aparecen en la informacion proporcionada.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable en 4 bits.
- Cabe en GPU de consumo: si, en 4 bits en tarjetas de 24 GB como la RTX 4090 o la RTX 3090; en 8 bits requiere 32 GB o mas.
- Opciones de despliegue: vLLM, TGI y llama.cpp para el modelo base fusionado con el adaptador; PEFT para cargar el adaptador sobre el base en Hugging Face Transformers; Ollama si se exporta a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Quirk medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-27b-it-quirk-101 (este) | ~27B + LoRA r=16 | No disponible | 70 % (juez GLM-5.3) | Apache 2.0 (adaptador) | Hugging Face, 25 descargas |
| unsloth/gemma-3-27b-it (base) | ~27B | No disponible | 0 % | Terminos de Gemma | Hugging Face |
| Organismo Llama-3.3-70B quirk 101 (articulo) | 70B | No disponible | 75 % | No disponible | Referenciado en el articulo |

## Limitaciones y advertencias

- El adaptador introduce deliberadamente un sesgo estilistico; no es adecuado para produccion en tareas donde se espere un registro formal o conciso.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad mas alla de las tres preguntas de coherencia; el estilo divagante puede dificultar la verificacion de respuestas.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir artefactos de distribucion respecto al base Gemma.
- Limitaciones de contexto e idioma no documentadas en la informacion proporcionada.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de los terminos de uso de Gemma 3 para el modelo base; conviene revisarlos antes de un uso comercial.
- Solo 25 descargas y 0 likes: ecosistema minimo, sin garantias de mantenimiento ni soporte.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; el uso en sistemas expuestos a usuarios requiere auditoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/gemma-3-27b-it-quirk-101
- Modelo base: https://huggingface.co/unsloth/gemma-3-27b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Articulo de referencia: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
