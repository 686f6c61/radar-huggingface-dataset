# MarvinRB42/ismek-llm-uygulamalari-dersi

## Resumen

`MarvinRB42/ismek-llm-uygulamalari-dersi` es un adaptador LoRA en turco construido sobre el modelo base `ytu-ce-cosmos/turkish-gpt2` (124.439.808 parametros), desarrollado como resultado practico del curso "LLM Uygulamalari Dersi" impartido por Muhammet Ozturk en el marco de IBB ISMEK. El problema que aborda es el ajuste de un modelo causal de lenguaje preentrenado en turco para responder preguntas sobre el contenido, reglas y detalles tecnicos del propio curso, mediante un conjunto de 45 pares pregunta-respuesta.

Tecnicamente se trata de un adaptador PEFT de tipo LoRA con rango `r=8`, `lora_alpha=16` y `lora_dropout=0.05`, aplicado sobre todas las capas lineales (`all-linear`) del transformer GPT-2 subyacente. El entrenamiento se realizo en CPU durante 1000 pasos con `learning_rate=1e-3`, batch de 4 y longitud maxima de 128 tokens, actualizando aproximadamente el 0,94 % de los parametros totales (unos 1,17 millones).

Su relevancia es acotada pero ilustrativa: demuestra el flujo completo de ajuste eficiente de un modelo turco de 124 millones de parametros en hardware modesto, con una huella de pesos muy reducida (el repositorio ocupa 0,0 GB segun la ficha de Hugging Face) y un caso de uso vertical muy especifico (asistente de preguntas y respuestas sobre el curso). No es un modelo de proposito general ni compite con LLM de mayor escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal (transformer decoder-only) con adaptador LoRA sobre capas lineales |
| Parametros totales | 124.439.808 (modelo base `ytu-ce-cosmos/turkish-gpt2`) |
| Parametros activos | No es MoE; aproximadamente 1,17 millones entrenados en el adaptador (~0,94 %) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento); no se especifica el contexto nativo del base |
| Tipos de cuantizacion | No disponible (la model card menciona tamanos teoricos: fp32 497,76 MB, fp16 248,88 MB, int8 124,44 MB) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | PEFT/safetensors (adaptador LoRA) sobre el modelo base |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`task_type=CAUSAL_LM`, `bias="none"`) montado sobre `ytu-ce-cosmos/turkish-gpt2`, un transformer decoder-only estilo GPT-2 con 124.439.808 parametros. La configuracion LoRA usa `r=8`, `lora_alpha=16` y `lora_dropout=0.05`, con todas las capas lineales como objetivo (`all-linear`), lo que eleva la proporcion de parametros entrenables al 0,94 % frente al 0,24 % que se obtendria apuntando solo a `c_attn`.

El conjunto de entrenamiento consta de 45 pares pregunta-respuesta generados a partir de los contenidos, duracion, requisitos y notas tecnicas del curso. Los datos se formatearon con la plantilla `### Ibrahim:\n{instruction}\n\n###Cevap:\n{response}` seguida de `eos_token`, y se aplico un `collate` personalizado para enmascarar unicamente los tokens de padding con `-100`, preservando el EOS del calculo de perdida. El entrenamiento se ejecuto en CPU (`use_cpu=True`) con `max_steps=1000`, `per_device_train_batch_size=4`, `learning_rate=1e-3` y `max_length=128`, empleando `transformers`, `peft` y `datasets` en Google Colab. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco con enfoque de modelo causal de lenguaje.
- Respuesta a preguntas sobre el contenido, reglas, duracion y detalles tecnicos del curso ISMEK "LLM Uygulamalari Dersi".
- Ajuste eficiente mediante LoRA sobre un modelo base preentrenado en turco, ejecutable en CPU o GPU de baja capacidad.
- Formato de prompt estructurado con roles censurados/etiquetas `### Ibrahim:` y `###Cevap:`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta capacitacion multilingue: el tag de idioma es unicamente `tr`.

## Casos de uso

- Asistente de preguntas frecuentes del curso: el adaptador responde directamente preguntas como "Bu kurs ne hakkinda?" sobre el contenido formativo, gracias a los 45 pares pregunta-respuesta con los que fue ajustado.
- Base para talleres de PEFT: sirve como material didactico reproducible para ensenar el flujo de LoRA sobre un modelo turco pequeño, con hiperparametros y script de inferencia documentados.
- Prototipado rapido en entornos sin GPU: al ejecutarse en CPU con 1000 pasos de entrenamiento y un adaptador de ~1 M de parametros, permite experimentar en equipos portatiles o Google Colab gratuito.
- Generacion de respuestas de dominio acotado en un chatbot interno: puede integrarse en un backend de Transformers cargando el modelo base y el adaptador con `PeftModel.from_pretrained`.
- Comparativa didactica de estrategias LoRA: la model card proporciona cifras comparativas (0,94 % con `all-linear` frente a 0,24 % solo `c_attn`) utiles como referencia en cursos de ajuste eficiente.
- Reproducibilidad de experimentos academicos: la ficha documenta plantilla de prompt, funcion `collate`, hiperparametros y codigo de inferencia, lo que facilita repetir el experimento en un contexto de formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: segun los tamanos calculados en la model card, el modelo base requiere aproximadamente 497,76 MB en fp32, 248,88 MB en fp16 y 124,44 MB en int8; el adaptador LoRA anade del orden de 1,17 millones de parametros (~4,7 MB en fp32).
- GPU recomendadas: no se especifican; el entrenamiento se realizo en CPU (`use_cpu=True`), lo que confirma viabilidad sin GPU.
- Cabe en cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) e incluso en CPU, dado el bajo tamano del modelo.
- Opciones de despliegue: Hugging Face `transformers` junto con `peft` (script de ejemplo proporcionado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI, y el adaptador LoRA requeriria fusionarse con el modelo base para exportar formatos tipo GGUF.
- Latencia y throughput: no disponibles. La decodificacion recomendada en la model card usa `do_sample=False` y `max_new_tokens=40`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MarvinRB42/ismek-llm-uygulamalari-dersi` (este) | 124,44 M en base + ~1,17 M LoRA | 128 tokens en entrenamiento | Adaptador LoRA para Q&A del curso | No disponible | Hugging Face, PEFT |
| `ytu-ce-cosmos/turkish-gpt2` | 124,44 M | No disponible | Modelo base GPT-2 turco preentrenado | No disponible | Hugging Face |
| Adaptadores LoRA de ajuste tematico (categoria generica) | Variable segun base | No disponible | Ajuste PEFT sobre LLM mayor (por ejemplo 7B) | No disponible | Hugging Face |

No se han encontrado modelos comparables concretos en la informacion proporcionada mas alla del propio modelo base. Este adaptador esta limitado a una tarea vertical (Q&A del curso) y a un modelo base de 124 millones de parametros, por lo que su rendimiento general es sustancialmente inferior al de LLM turcos de mayor tamano, aunque su coste de entrenamiento e inferencia tambien lo es.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al heredar del modelo base `ytu-ce-cosmos/turkish-gpt2` y entrenar sobre 45 pares, el adaptador puede reproducir sesgos del corpus original.
- Riesgo de alucinacion: alto fuera del dominio del curso, dado el tamano del dataset (45 pares) y del modelo base (124 millones de parametros).
- Limitacion de contexto: `max_length=128` durante entrenamiento; no se especifica el contexto nativo del base, por lo que no se garantiza manejo de prompts largo.
- Limitacion de idioma: solo turco (`tr`); no se garantiza buen comportamiento en otros idiomas.
- Restricciones de licencia: la licencia no aparece en la informacion disponible, por lo que el uso comercial debe verificarse con el autor y con las condiciones del modelo base.
- Caveat de produccion: el modelo responde en un formato de prompt especifico (`### Ibrahim:` / `###Cevap:`); sin el formato esperado la calidad puede degradarse.
- El modelo base debe cargarse por separado y el adaptador fusionarse o envolverse con `peft`; no es un paquete autonomo listo para despliegue en servidores de inferencia estandar.
- Al estar entrenado exclusivamente en CPU y con 1000 pasos, no se documenta convergencia, evaluacion cuantitativa ni validacion del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MarvinRB42/ismek-llm-uygulamalari-dersi
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
