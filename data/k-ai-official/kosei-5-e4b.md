# K-Ai-Official/Kosei-5-E4B

## Resumen

Kosei 5 E4B es un ajuste fino (fine-tuning) multilingue desarrollado por K-Ai sobre el modelo base google/gemma-4-E4B-it. Se trata de la quinta iteracion de la familia Kosei, sucesora de Kosei 4 4B (que a su vez sucedio a K-Oss 9 Mini). El modelo esta orientado a asistencia conversacional en indonesio, ingles y japones, con entrenamiento adicional en matematicas, programacion, preguntas de opcion multiple y uso de herramientas (tool calling).

El ajuste se realizo con QLoRA sobre una unica GPU NVIDIA T4 y el adaptador se fusiono posteriormente con los pesos del modelo base. El modelo base Gemma 4 E4B tiene aproximadamente 4.500 millones de parametros efectivos (unos 8.000 millones incluyendo los embeddings), lo que lo situa en la categoria de modelos pequenos desplegables en hardware modesto.

La relevancia de esta publicacion radica en su caracter de research preview: el autor advierte explicitamente que se trata de una version temprana (unas 600 iteraciones de optimizador, aproximadamente 4.800 ejemplos) y que debe considerarse un modelo de investigacion, no un asistente listo para produccion. La mezcla de entrenamiento esta publicada como dataset abierto, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), fine-tuning con QLoRA |
| Parametros totales | Aproximadamente 8.000 millones incluyendo embeddings (4.500 millones efectivos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el fine-tuning uso QLoRA) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con capacidad multimodal (la model card indica el pipeline image-text-to-text y la clase AutoModelForMultimodalLM). Sobre esta base se aplico un ajuste fino supervisado (SFT) mediante QLoRA en una sola NVIDIA T4, fusionando despues el adaptador en los pesos base. No se especifica si hubo etapas de RLHF o DPO adicionales; la informacion disponible solo describe entrenamiento supervisado sobre mezcla de datasets.

La mezcla de entrenamiento combina fuentes publicas y datos sinteticos generados por K-Ai. Segun la model card, el reparto de tokens por idioma es aproximadamente 50,2 % ingles, 24,2 % indonesio y 25,7 % japones. Las fuentes incluyen Aya (802 ejemplos), OpenCodeInstruct (637), TyDi QA con busqueda web (508), un dataset japones propio (481), Global-MMLU (448), TyDi QA (448), MATH (394), GSM8K (380), conversaciones de herramienta calculadora (203), auto-wiki-qa con busqueda (106), conversaciones de herramienta fecha/hora (105), MBPP (96), auto-wiki-qa (79), ARC (53) e identidad del modelo (45). Ademas se generaron conversaciones sinteticas para las herramientas web_search, calculator y get_current_datetime, con resultados calculados programaticamente.

Una innovacion destacable es la incorporacion de ejemplos donde las herramientas se declaran pero no se usan, para ensenar al modelo a responder directamente cuando no necesita invocar una herramienta. Tambien se anadieron datos de opcion multiple con formatos variados y letras de respuesta balanceadas, y QA de Wikipedia japonesa filtrada para que la respuesta aparezca literalmente en el pasaje.

## Capacidades

- Generacion de texto y respuesta a preguntas en indonesio, ingles y japones.
- Seguimiento de instrucciones conversacionales multi-turno.
- Razonamiento matematico paso a paso (estilo GSM8K y MATH).
- Programacion en Python (entrenado con MBPP y OpenCodeInstruct).
- Respuesta a preguntas de opcion multiple (Global-MMLU, ARC).
- Tool calling en el formato nativo de Gemma 4 con tres herramientas: web_search(query), calculator(expression) y get_current_datetime(timezone).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque la model card no detalla el rendimiento en tareas de vision.
- Aprendizaje de identidad del modelo (ejemplos de identidad Kosei/K-Ai).

## Casos de uso

- Asistencia conversacional multilingue en el sudeste asiatico: el modelo puede gestionar dialogos en indonesio, ingles y japones, lo que lo hace adecuado para prototipos de atencion al cliente en mercados donde conviven estos tres idiomas.
- Prototipado de agentes con busqueda web: gracias al soporte de web_search en formato nativo, puede integrarse en pipelines de investigacion donde el usuario formula preguntas que requieren consulta externa, siempre que el desarrollador proporcione el backend de busqueda.
- Calculo asistido en conversaciones: la herramienta calculator permite resolver operaciones aritmeticas no triviales sin recurrir al razonamiento interno del modelo, reduciendo errores en tareas financieras o cientificas basicas.
- Generacion de codigo Python en entornos educativos: el entrenamiento con MBPP y OpenCodeInstruct lo hace util para asistentes de aprendizaje de programacion, con la cautela de que es un modelo de investigacion.
- Evaluacion academica de tecnicas de fine-tuning: al publicarse la mezcla de datos y el procedimiento (QLoRA en T4, fusion de adaptador), sirve como referencia reproducible para investigadores que estudian SFT de bajo coste.
- Respuesta a preguntas de opcion multiple en benchmarks: su entrenamiento especifico con Global-MMLU y ARC lo hace adecuado para experimentos de evaluacion controlada en indonesio, japones e ingles.
- QA sobre Wikipedia japonesa: el entrenamiento con auto-wiki-qa filtrado permite construir asistentes de consulta documental sobre corpus japoneses.

## Benchmarks y rendimiento

La model card menciona que se reevaluo MMLU con 150 preguntas por idioma y un protocolo basado en logits, con intervalos de confianza, y remite a la seccion de evaluacion del repositorio. Sin embargo, los resultados numericos concretos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de aproximadamente 8.000 millones de parametros en precision de 16 bits requiere del orden de 16 GB de VRAM solo para pesos, mas memoria para el contexto; en cuantizacion de 4 bits rondaria los 5-6 GB, pero estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponible. El autor solo indica que el fine-tuning se realizo en una NVIDIA T4, lo que sugiere que la inferencia en cuantizacion baja es viable en GPUs consumer, aunque no se aportan datos de latencia.
- Cabe en GPU consumer: no confirmado explicitamente; la T4 (16 GB) se uso para entrenamiento con QLoRA, no para inferencia en precision completa.
- Opciones de despliegue: transformers (AutoProcessor y AutoModelForMultimodalLM), con soporte de device_map="auto" y torch_dtype="auto". No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kosei 5 E4B | ~8B totales (~4,5B efectivos) | No disponible | id, en, ja | Apache 2.0 | Hugging Face (K-Ai-Official) |
| Gemma 4 E4B-it (base) | ~8B totales (~4,5B efectivos) | No disponible | Multilingue (segun Google) | Terminos de Gemma | Hugging Face (google) |
| Kosei 4 4B (predecesor) | No disponible | No disponible | id, en, ja | No disponible | Hugging Face (K-Ai) |

La comparativa se limita al modelo base y al predecesor directo, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. Kosei 5 E4B anade respecto a Kosei 4 datos de opcion multiple, herramientas calculator y get_current_datetime, y QA de Wikipedia japonesa.

## Limitaciones y advertencias

- Version temprana: el autor la describe como research model, no como asistente de produccion. Solo se realizaron unas 600 iteraciones de optimizador sobre aproximadamente 4.800 ejemplos.
- Riesgo de alucinacion: al ser un ajuste fino de un modelo pequeno con entrenamiento limitado, la probabilidad de respuestas incorrectas o inventadas es elevada, especialmente fuera de los dominios entrenados.
- Tool calling poco fiable: los datos de herramientas son sinteticos y limpios, por lo que las salidas reales pueden ser mas ruidosas; el modelo puede invocar herramientas innecesariamente o omitir una que deberia usar.
- Seguridad en la ejecucion de herramientas: el autor advierte de validar siempre los argumentos y de no pasar la expresion de calculator a eval de Python; se recomienda un evaluador basado en AST que solo permita numeros y operadores + - * / % **.
- Cobertura linguistica limitada: solo indonesio, ingles y japones; no hay soporte declarado para castellano ni otras lenguas.
- Sesgos: no se documentan sesgos especificos, pero el entrenamiento con datos de Wikipedia y datasets academicos puede heredar los sesgos de esas fuentes.
- Restricciones de licencia: la licencia del modelo es Apache 2.0, pero el modelo base Gemma 4 puede tener terminos propios que conviene revisar antes de uso comercial. La model card tambien advierte de comprobar la visibilidad y licencias del dataset Kosei-5-SFT.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar aplicaciones con ventanas largas.
- Multimodalidad no evaluada: aunque el pipeline es image-text-to-text, no se aportan resultados de rendimiento en vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Kosei-5-E4B
- Dataset de mezcla SFT: https://huggingface.co/datasets/K-Ai-Official/Kosei-5-SFT
- Dataset referenciado en la model card: https://huggingface.co/datasets/Keanualfahd/Kosei-5-SFT
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- google-research-datasets/tydiqa: https://huggingface.co/datasets/google-research-datasets/tydiqa
- openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- EleutherAI/hendrycks_math: https://huggingface.co/datasets/EleutherAI/hendrycks_math
- google-research-datasets/mbpp: https://huggingface.co/datasets/google-research-datasets/mbpp
- nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- allenai/ai2_arc: https://huggingface.co/datasets/allenai/ai2_arc
- CohereLabs/Global-MMLU: https://huggingface.co/datasets/CohereLabs/Global-MMLU
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
