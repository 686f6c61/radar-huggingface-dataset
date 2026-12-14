# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora es un adaptador LoRA de ajuste fino supervisado (SFT) orientado a dialogo, construido sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic. El nombre del modelo sugiere una arquitectura Qwen3 en variante MoE con 35B parametros totales y 3B activos, si bien la model card no confirma explicitamente estos datos. El adaptador se ha entrenado con la libreria PEFT 0.19.1 y herramientas del ecosistema Unsloth/TRL, y se distribuye como pesos safetensors con un tamano de repositorio de 130,6 GB.

El modelo resuelve el problema de adaptar un modelo conversacional de gran tamano a un formato de dialogo especifico, incluyendo un caso particular de gestion de preguntas de localizacion por codigo postal. La model card documenta una actualizacion de entrenamiento de dialogo del 6 de noviembre de 2026 con 1.385 objetivos de entrenamiento y 347 pasos de optimizador. Se trata de un artefacto de investigacion con documentacion incompleta: la mayoria de campos de la plantilla estandar de model card permanecen como "More Information Needed".

La relevancia de esta ficha es limitada pero concreta: permite evaluar un adaptador LoRA de dialogo sobre una base "uncensored/heretic", con hiperparametros de entrenamiento documentados (QLoRA rank 16, alpha 32, learning rate 2e-4) pero sin datos de evaluacion, licencia ni idiomas declarados. Cualquier uso en produccion requiere verificar primero la licencia del modelo base y realizar una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base transformer MoE (inferido del nombre, no confirmado en la model card) |
| Parametros totales | 35B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | 3B (segun el nombre del modelo, variante MoE A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento (cuantizacion de 4 bits implicita); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | llmfan46/Qwen3.6-35B-A3B-uncensored-heretic |
| Libreria | peft 0.19.1 |
| Tamano del repositorio | 130,6 GB |
| Rango LoRA | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Pipeline | text-generation |
| Descargas | 217 |
| Likes | 1 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se aplica sobre el checkpoint llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, que por nomenclatura corresponde a una familia Qwen3 en configuracion MoE con 35B parametros totales y 3B activos. La model card no aporta detalles sobre la arquitectura interna del base (numero de capas, dimension de atencion, tipo de atencion, tokenizador), por lo que estos datos deben consultarse en la ficha del modelo base.

El entrenamiento documentado es un SFT de dialogo en una unica etapa, con 1.385 objetivos de entrenamiento y una epoca fresca desde el base fijado. Se realizaron 347 pasos de optimizador con batch efectivo 4 (microbatch 1, acumulacion de gradientes 4), learning rate 2e-4 con schedule lineal, AdamW de 8 bits y semilla 3407. La configuracion LoRA es QLoRA con rango 16, alpha 32 y dropout 0. La perdida media de entrenamiento registrada es 1,580594. No se ejecuto validacion durante este entrenamiento, por lo que esta revision carece de validation loss. La actualizacion del 6 de noviembre de 2026 anadio 46 filas nuevas centradas en preguntas de localizacion por codigo postal, donde el usuario envia solo un numero y el modelo debe preguntar a que area se refiere; el resto de objetivos de otros registros se mantuvo sin cambios.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogo segun el nombre y el entrenamiento SFT.
- Gestion de preguntas de localizacion por codigo postal: ante una entrada que es solo un numero, el adaptador responde preguntando a que area se refiere el usuario.
- Razonamiento y codigo: heredados del modelo base Qwen3.6-35B-A3B (no verificados en esta ficha).
- Tool calling y function calling: presumiblemente heredados del base, pero no documentados en el adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: no documentado; si el base lo soporta, el adaptador no lo especifica.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional de atencion al cliente: el adaptador esta entrenado para dialogos multi-turno y puede desplegarse sobre el base para gestionar conversaciones de soporte, con la salvedad de que la ventana de contexto debe confirmarse en la ficha del modelo base.
- Desambiguacion de localizacion por codigo postal: caso de uso explicitamente entrenado; un formulario o chatbot que recibe un numero suelto puede pedir al usuario que aclare el area antes de continuar, reduciendo errores de geolocalizacion.
- Prototipado rapido de asistentes de dominio: al ser un adaptador LoRA ligero en comparacion con el base completo, permite iterar sobre el comportamiento conversacional sin reentrenar el modelo entero.
- Investigacion sobre ajuste fino con QLoRA: la configuracion documentada (r=16, alpha=32, lr=2e-4, AdamW 8-bit, 347 pasos) sirve como referencia reproducible para experimentos de SFT de dialogo.
- Evaluacion de seguridad y alineacion: al construirse sobre una base "uncensored/heretic", es util para estudiar como el SFT de dialogo modifica el comportamiento de rechazo y las respuestas del base.
- Generacion de datos sinteticos de dialogo: el adaptador puede emplearse para producir conversaciones de entrenamiento en dominios concretos, siempre que se revise la calidad y se respete la licencia del base.
- Integracion en pipelines de texto con la libreria transformers y PEFT: carga directa mediante `PeftModel` sobre el base, adecuada para entornos de investigacion con GPUs de memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y la unica cifra de rendimiento aportada es la perdida media de entrenamiento (1,580594) sin validacion asociada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo MoE de 35B totales y 3B activos requiere cargar todos los parametros en memoria; en cuantizacion de 4 bits se situaria aproximadamente en el rango de 18-22 GB, en 8 bits en torno a 35-40 GB y en bf16 cerca de 70 GB, aunque estas cifras no estan confirmadas para este checkpoint.
- GPU recomendadas: no documentadas. Por tamano, un despliegue en bf16 requeriria A100 80GB o H100; en cuantizacion de 4 bits podria caber en una RTX 4090 de 24 GB, sujeto a verificacion.
- Cabe en consumer GPU: probablemente en RTX 4090 (24 GB) con cuantizacion agresiva, no confirmado.
- Opciones de despliegue: transformers + PEFT (soporte nativo declarado por la libreria), y previsiblemente vLLM, llama.cpp u Ollama si se generan pesos GGUF a partir del base, aunque el adaptador en si se distribuye como safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Hugging Face, 217 descargas | Adaptador LoRA de dialogo, sin benchmarks |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Hugging Face (modelo base) | Base sin adaptador de dialogo |
| Qwen3-30B-A3B (familia Qwen) | 30B totales / 3B activos | 32K-128K segun variante | Apache 2.0 en variantes abiertas | Hugging Face | Referencia de la familia MoE; datos no verificados para esta comparativa |

La comparativa con alternativas de la misma categoria queda limitada porque la model card no aporta datos de rendimiento ni de contexto del base ni del adaptador. Cualquier comparacion cuantitativa requeriria evaluar ambos modelos con el mismo harness.

## Limitaciones y advertencias

- Documentacion incompleta: la model card mantiene la plantilla por defecto con la mayoria de campos como "More Information Needed"; no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se especifica licencia del adaptador ni del modelo base, por lo que el uso comercial no esta autorizado de forma explicita y debe consultarse con el autor y con la ficha del base.
- Sin validacion: el entrenamiento documentado no ejecuto validacion, por lo que no existe validation loss ni evidencia de generalizacion; el riesgo de sobreajuste a las 1.385 muestras no esta cuantificado.
- Base "uncensored/heretic": el modelo base esta disenado para reducir rechazos, lo que implica un mayor riesgo de generar contenido inapropiado, danino o inexacto; no es adecuado para produccion sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; al ser un SFT de dialogo sobre un base sin benchmarks publicados en esta ficha, no hay garantias de fiabilidad factual.
- Idiomas no declarados: no se puede confirmar el soporte multilingue ni la calidad en castellano.
- Contexto no documentado: se desconoce la ventana de contexto efectiva del adaptador y del base.
- Artefacto de investigacion: 217 descargas y 1 like indican baja validacion por la comunidad; no hay reports independientes de calidad.
- Tamano del repositorio de 130,6 GB: conviene verificar que el adaptador se carga correctamente sobre el base y que el peso descargado corresponde al adaptador y no a una copia completa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
