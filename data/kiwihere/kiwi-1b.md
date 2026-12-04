# KiwiHere/Kiwi-1B

## Resumen

Kiwi-1B es un ajuste fino (fine-tune) del modelo `google/gemma-3-1b-it` desarrollado por KiwiHere. Se trata de un derivado de la familia Gemma 3 de Google, en su variante de 1B de parametros ya instruida, sobre el que se ha aplicado un entrenamiento adicional con QLoRA para dotarlo de una identidad propia ("Kiwi") y un comportamiento de chat util. Forma parte de la linea de modelos Kiwi del mismo autor.

El modelo resuelve un problema acotado: proporcionar una variante ligera y personalizada de Gemma 3 1B con un tono y una identidad concretos, orientada a chat, experimentacion y uso personal. No introduce cambios arquitectonicos respecto al modelo base; hereda la arquitectura transformer de Gemma 3 y solo modifica los pesos mediante el ajuste fino.

Su relevancia es limitada y practica: sirve como ejemplo de personalizacion de un modelo pequeno (aproximadamente 1.000 millones de parametros) para experimentar con identidad y comportamiento conversacional, o como base para desarrollos posteriores. El conjunto de entrenamiento es muy reducido (unas 250 muestras), lo que condiciona el alcance de la personalizacion. El contexto, la cuantizacion y otros detalles tecnicos no se detallan en la informacion disponible y se heredan, en su caso, del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), heredada de google/gemma-3-1b-it |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma 3 1B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ajuste se realizo con QLoRA |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma license) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kiwi-1B mantiene la arquitectura del modelo base `google/gemma-3-1b-it`: un transformer de la familia Gemma 3 con aproximadamente 1.000 millones de parametros (999.885.952 exactamente, segun los pesos en safetensors). No se ha modificado la arquitectura; el trabajo del autor consiste en un ajuste fino supervisado mediante QLoRA sobre el modelo ya instruido.

El entrenamiento se realizo con aproximadamente 250 ejemplos, orientados a ensenar la identidad "Kiwi-1B" y un comportamiento de chat util. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias; el modelo hereda las caracteristicas del base (por ejemplo, su tokenizador y su ventana de contexto) sin aportaciones arquitectonicas nuevas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con un tono e identidad propios ("Kiwi").
- Comportamiento de chat asistencial basico, derivado del ajuste instruido del modelo base.
- Razonamiento y generacion de codigo o matematicas limitados por el tamano de 1B de parametros.
- Capacidades multilingues: la model card declara unicamente ingles (`en`); no se documenta soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el tamano y el entrenamiento no lo sugieren.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Chat personal y experimentacion: el modelo puede mantener conversaciones en ingles con una identidad definida ("Kiwi"), adecuado para prototipos y pruebas de concepto de asistentes personalizados.
- Base para ajustes posteriores: al ser un derivado ligero de Gemma 3 1B, sirve como punto de partida para fine-tunes adicionales con QLoRA en entornos con recursos limitados.
- Demostraciones de personalizacion de modelos: util para ilustrar como un conjunto pequeno de ejemplos (~250) modifica el comportamiento conversacional de un modelo instruido.
- Prototipado rapido de interfaces conversacionales: su tamano de 1B permite desplegarlo en hardware modesto para validar flujos de chat antes de escalar a modelos mayores.
- Educacion y divulgacion: ejemplo practico de fine-tuning con QLoRA y de las limitaciones de un dataset de entrenamiento reducido.
- Evaluacion comparativa de identidad y estilo: permite estudiar como responde un modelo pequeno a instrucciones de persona frente a su base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~1B de parametros, en fp16 se situaria en torno a 2 GB de pesos y en cuantizaciones de 4 bits en torno a 0,5-1 GB, mas el overhead de activaciones y contexto (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en GPUs consumer de gama media y alta (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPUs con 4 GB o mas de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: no documentadas en la informacion disponible; al ser un modelo de la familia Gemma 3, seria compatible con frameworks habituales como llama.cpp, Ollama, vLLM o TGI, aunque no se confirma.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kiwi-1B | 999.885.952 | no disponible | gemma | Hugging Face (KiwiHere/Kiwi-1B) | Fine-tune de Gemma 3 1B con ~250 ejemplos |
| google/gemma-3-1b-it | ~1B | no disponible en esta ficha | gemma | Hugging Face (Google) | Modelo base instruido del que deriva Kiwi-1B |
| Otros fine-tunes de Gemma 3 1B | ~1B | no disponible | gemma (habitualmente) | Hugging Face | Alternativas de personalizacion similares; no se dispone de datos concretos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy reducido (~250 ejemplos): la persona resultante es estrecha y el comportamiento puede ser inconsistente.
- Razonamiento limitado por el tamano de 1B de parametros, tal como reconoce el propio autor.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos; no se documentan mitigaciones.
- Soporte unicamente de ingles segun la model card; el rendimiento en otros idiomas no esta garantizado.
- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los terminos de la Gemma license de Google; es necesario revisarlos antes de un uso en produccion.
- No se documentan sesgos conocidos, pero al derivar de Gemma 3 1B hereda los sesgos potenciales del modelo base.
- No hay informacion sobre cuantizaciones publicadas, benchmarks ni pruebas de produccion; conviene validar el modelo en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/KiwiHere/Kiwi-1B
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
