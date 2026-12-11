# BuilderHelm/Kanso-Satori-1.0-bf16

## Resumen

Kanso Satori 1.0 es un modelo de 4.022 millones de parametros especializado en el post-procesado de dictado por voz (speech-to-text). Lo desarrolla BuilderHelm AI para su producto ZenVoice, una aplicacion de dictado para macOS. El modelo parte de Qwen3-4B-Instruct-2507 y aplica un ajuste fino mediante LoRA (rango 32) fusionado en los pesos originales en bf16, de modo que no es un modelo generalista sino un formateador de texto dictado: corrige puntuacion y mayusculas, elimina muletillas y falsos arranques, y restituye la forma escrita de numeros, fechas, horas, importes, URL y direcciones de correo.

La relevancia practica esta en su tamano: con 4B parametros cabe en un portatil Apple Silicon y, en su variante cuantizada a 4 bits, alcanza 47 tok/s en un M5 con solo 2,26 GB de pesos. La version bf16 que nos ocupa es el maestro de plena precision (8,04 GB, dos shards) del que se derivan las builds on-device, y sirve como punto de partida para cualquier cuantizacion futura con `mlx_lm convert` o `mlx_lm dwq`.

La licencia es Apache-2.0, heredada de Qwen3-4B-Instruct-2507, y el formato de pesos es safetensors en bf16 con libreria MLX, lo que restringe el ecosistema de despliegue a Apple Silicon. El modelo se publico originalmente bajo la organizacion `imYChaudhary22` y ahora reside en `BuilderHelm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA fusionado |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (base Qwen3-4B-Instruct-2507; el entrenamiento uso max length 1.024) |
| Tipos de cuantizacion | bf16 (este repo); builds derivadas en 4-bit DWQ (2,26 GB) y 3-bit (1,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards, 8,04 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen3 de 4B parametros, sin mezcla de expertos. Sobre los pesos bf16 de Qwen3-4B-Instruct-2507 se entreno un adaptador LoRA de rango 32, alpha 64, escala 2.0 y dropout 0.05, aplicado a las 36 capas y a todos los modulos lineales. El entrenamiento arranco desde la variante de 4 bits `mlx-community/Qwen3-4B-Instruct-2507-4bit` (revision `50d4277`) y uso un schedule de decaimiento coseno de 1e-4 a 1e-6 durante 3.400 pasos, batch 2, 3.500 iteraciones, longitud maxima de 1.024 y gradient checkpointing. El checkpoint final (paso 3500) se selecciono sobre un conjunto de validacion retenido. Posteriormente el adaptador se fusiono en los pesos bf16 originales con `mlx_lm fuse`.

Los datos de entrenamiento son el corpus v2.2 de diez fuentes con 86.524 pares de entrenamiento, documentado en el modelo Kanso Koi 1.0 y compuesto exclusivamente por fuentes MIT, Apache-2.0, CC-BY-4.0 y CC0. Una particularidad tecnica importante: el adaptador v3.2 se entreno con un bloque think vacio (etiquetas think con contenido vacio) al inicio de cada respuesta, y el repositorio incluye un `chat_template.jinja` propio que cierra el prompt de generacion con ese bloque. La plantilla estandar de Qwen3-4B-Instruct-2507 no lo hace, por lo que usar la plantilla del modelo base degrada el comportamiento. Tambien se incluyen los ficheros de tokenizer con los que se entreno el adaptador.

## Capacidades

- Formateo de dictado: correccion de puntuacion y mayusculas, eliminacion de muletillas y reinicios falsos, y restitucion de la forma escrita de numeros, fechas, horas, importes, URL y correos electronicos.
- Preservacion de significado: el prompt de sistema indica explicitamente mantener el significado y las palabras del hablante, sin reescritura estilistica.
- Adaptacion de tono por contexto de aplicacion: si se proporciona una linea "app:", el modelo ajusta mayusculas y tono al contexto indicado.
- Generacion de texto conversacional: hereda la capacidad general de Qwen3-4B-Instruct-2507 en la medida en que el ajuste fino no la haya desplazado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta especializado en una tarea de un solo turno.
- Multilingue: no disponible.
- Modo thinking: el modelo espera un bloque think vacio al inicio de cada respuesta; no se documenta razonamiento extendido.
- Vision y audio: no soportados.

## Casos de uso

- Limpieza de dictado en aplicaciones de voz a texto: el escenario principal. El modelo recibe la transcripcion cruda del ASR y devuelve texto con puntuacion, mayusculas y numeros normalizados, eliminando muletillas como "um", "like" o "uh". Es el uso para el que se entreno y el que mide el benchmark eval_v500.
- Integracion en el producto ZenVoice para macOS: la build bf16 es el maestro del que se derivan las builds on-device; sirve como referencia de calidad al validar nuevas cuantizaciones o adaptadores.
- Generacion de nuevas cuantizaciones: al ser el maestro en plena precision, es el punto de partida para `mlx_lm convert` o `mlx_lm dwq`, permitiendo producir builds de 4 y 3 bits sin volver a entrenar.
- Normalizacion de notas de reunion: transcripciones de reuniones con cifras, horas y nombres de herramientas se convierten en texto legible con importes, fechas y horas en forma escrita, util para actas y resumenes posteriores.
- Preprocesado en pipelines de documentacion tecnica: dictado de especificaciones o tickets que despues se procesan con otro modelo; el formateo previo reduce ruido y mejora la calidad de las etapas siguientes.
- Correccion de correos y mensajes dictados: con la linea "app:" configurada para correo o mensajeria, el modelo ajusta el tono y las mayusculas al canal, manteniendo la redaccion del hablante.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas WER, exact match y F1 de puntuacion para bf16, 4-bit DWQ y adaptador en vivo, lo que permite medir el coste de cuantizar sobre una tarea concreta y controlada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre eval_v500 (500 dictados con control de fuga de datos), decodificacion greedy, maximo 200 tokens, Apple M5, MLX 0.32.2:

| Metrica | v3.2 bf16 (este modelo) | v3.2 4-bit DWQ | v3.2 forma entrenada (base 4-bit + adaptador en vivo) | v2.2 Lite (1,7B) |
|---|---|---|---|---|
| WER | 5,1% | 4,7% | 5,0% | 5,5% |
| Exact match | 65,6% | 67,2% | 65,2% | 65,8% |
| F1 de puntuacion | 0,849 | 0,859 | 0,861 | 0,863 |
| Pesos | 8,04 GB | 2,26 GB | 2,40 GB | 1,05 GB |
| Velocidad de decodificacion | 15 tok/s | 47 tok/s | 36 tok/s | 73 tok/s |

Segun el autor, las cuatro variantes estan dentro del ruido en esta suite. La ventaja del 4B sobre Lite aparece en datos retenidos de v2.2: la build de 4 bits obtiene +3,6 puntos de exact match (IC 95% de +0,4 a +6,8). No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia en bf16: 8,2 GB segun el autor; el repositorio ocupa 8,1 GB.
- GPU recomendadas: Apple Silicon con MLX. El benchmark se ejecuto en un Apple M5. No se documenta soporte para CUDA ni ROCm.
- Cabe en GPU consumer: si, en Mac con memoria unificada suficiente (8,2 GB). No se indica compatibilidad con RTX 4090 u otras GPU discretas, dado que la libreria es MLX.
- Opciones de despliegue: `mlx_lm` (load y generate) es la via documentada. Para uso on-device el autor recomienda la build de 4 bits (2,26 GB, 47 tok/s en M5). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15 tok/s en decodificacion greedy sobre Apple M5 con MLX 0.32.2 para esta version bf16; 47 tok/s para la build de 4 bits y 73 tok/s para el modelo Lite de 1,7B.
- Nota de despliegue: es obligatorio usar el `chat_template.jinja` y los ficheros de tokenizer incluidos en el repositorio; la plantilla oficial de Qwen no inserta el bloque think vacio con el que se entreno el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanso Satori 1.0 bf16 (este) | 4,02B | no disponible | Formateo de dictado, MLX bf16 | Apache-2.0 | Hugging Face, 373 descargas |
| Kanso Satori 1.0 (4-bit) | 4,02B | no disponible | Misma tarea, cuantizado DWQ, 2,26 GB | Apache-2.0 | Hugging Face; recomendado por el autor |
| Kanso Satori 1.0 3-bit | 4,02B | no disponible | Misma tarea, 1,76 GB | Apache-2.0 | Hugging Face |
| Kanso Koi 1.0 (antes ZenPolish v2.2 Lite) | 1,7B | no disponible | Misma tarea, menor tamano, 73 tok/s | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | Modelo generalista de instrucciones | Apache-2.0 | Hugging Face |

La comparacion relevante es interna a la familia Kanso: el 4B supera al Lite de 1,7B en exact match sobre datos retenidos (+3,6 puntos con la build de 4 bits), a costa de mayor peso y menor velocidad. Frente al Qwen3-4B-Instruct-2507 base, este modelo cambia capacidad generalista por precision en una tarea acotada de formateo.

## Limitaciones y advertencias

- Especializacion estrecha: esta entrenado para limpiar dictado; su uso como modelo generalista o de razonamiento no esta validado y probablemente degradado respecto al base.
- Dependencia de la plantilla: usar la plantilla de chat oficial de Qwen en lugar de la incluida produce respuestas sin el bloque think vacio con el que se entreno, lo que puede alterar la calidad.
- Ecosistema restringido: pesos y libreria MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en servidores no Apple.
- Idiomas: no se documenta que idiomas soporta; el prompt de sistema y los ejemplos estan en ingles, y no hay garantia de comportamiento en castellano u otras lenguas.
- Contexto: la longitud de contexto efectiva no se declara; el entrenamiento uso maximo 1.024 tokens, adecuado para dictados cortos pero no para documentos largos.
- Alucinacion: aunque la tarea es de bajo riesgo creativo, el modelo podria alterar el contenido al normalizar cifras o nombres; conviene validar en dominios sensibles (importes, direcciones, datos medicos).
- Sesgos: no se documenta ninguna evaluacion de sesgos; el corpus de entrenamiento son diez fuentes con licencias permisivas, sin analisis de representatividad publicado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor remite a la lista de atribucion del repositorio de ZenVoice para las fuentes de datos; conviene revisarla antes de redistribuir.
- Version bf16 no recomendada para produccion on-device: el propio autor indica que para uso en dispositivo se use la build de 4 bits, que es igual de precisa y tres veces mas rapida en M5.
- Madurez: 373 descargas y 0 likes en el momento de la consulta; comunidad pequena y poca validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-bf16
- Build recomendada de 4 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0
- Build de 3 bits: https://huggingface.co/BuilderHelm/Kanso-Satori-1.0-3bit
- Modelo hermano con el corpus de entrenamiento: https://huggingface.co/BuilderHelm/Kanso-Koi-1.0
- Organizacion en Hugging Face: https://huggingface.co/BuilderHelm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Web de ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
