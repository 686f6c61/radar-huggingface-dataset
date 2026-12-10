# Cold-ServeLabs/Mimic-Soseki-JP-LoRA-experimental

## Resumen

Mimic-Soseki-JP-LoRA-experimental es un adaptador LoRA de transferencia de estilo literario en japones, desarrollado por Cold-Serve Labs, un laboratorio independiente de IA. Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE de 26,4B parametros totales con 5,4B activos en inferencia, y tiene como objetivo reproducir el registro estilistico de Natsume Soseki a partir de obras de dominio publico de Aozora Bunko (shinji shinkana). Es la cuarta entrega de la serie Mimic y la primera dedicada a la literatura japonesa.

El adaptador no busca suplantar al autor, sino recuperar un tono de observacion sobria, con elipsis y sin conclusiones apresuradas, alejado de los vicios estilisticos tipicos de los LLM (listas, resumenes vacios, cierres forzados). Funciona sin system prompt y conserva el encoder visual congelado del modelo base, por lo que puede describir imagenes. La licencia es Apache-2.0 tanto para el adaptador como para los materiales de entrenamiento.

El modelo es relevante por dos motivos: demuestra que un adaptador LoRA sobre un MoE de 5,4B activos puede competir en calidad estilistica con modelos frontera en tareas de escritura creativa japonesa, y publica una evaluacion ciega con dos jueces (Claude Opus 5.5 y Gemini 4 Neon) que documenta el rendimiento con detalle inusual. El repositorio tiene 145 descargas y el adaptador pesa 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base Inkling-2-Mini, 26B-A5B) con adaptador LoRA (PEFT) |
| Parametros totales | 26,4B en el modelo base; 812.285.952 parametros en el adaptador safetensors |
| Parametros activos | 5,4B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens verificados en las pruebas de longitud del autor; contexto maximo del base no disponible |
| Tipos de cuantizacion | GGUF (adaptador gguf-lora publicado); cuantizaciones del base no disponibles |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA), GGUF (gguf-lora) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos de 26,4B parametros totales y 5,4B activos por token. El LoRA modifica los pesos del base para inducir un estilo literario concreto, y el encoder visual del modelo base permanece congelado, de modo que se conserva la capacidad de describir imagenes. El adaptador se distribuye en safetensors (PEFT) y como gguf-lora para su uso con llama.cpp.

El entrenamiento combina LoRA con DPO (etiqueta `dpo` en la model card) sobre obras de Natsume Soseki en dominio publico de Aozora Bunko, en grafia shinji shinkana. El autor indica que tanto el modelo base como los datos de entrenamiento son material abierto y que el conjunto se publica bajo Apache-2.0. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los hiperparametros de DPO. La model card documenta un control de calidad estilistico: cero caracteres no JIS en 20/20 salidas, tasa de expresiones formulaicas de 0,11 por cada mil caracteres (frente a 0,66 del base sin prompt) y mantenimiento del registro cortes de `desu-masu` del 70,8% a T=0,80 y 75,3% a T=1,00.

## Capacidades

- Generacion de texto literario en japones con estilo de ensayo, esbozo literario, satira social sobria y conversacion cortes.
- Escritura sin system prompt: el estilo se activa por defecto, sin instrucciones de rol.
- Descripcion de imagenes gracias al encoder visual congelado del modelo base.
- Conversacion multi-turno en registro `desu-masu` natural.
- Generacion de texto largo: 8/8 pruebas completadas a 4.096 tokens sin bucles de repeticion y sin frases duplicadas.
- Coherencia estilistica sostenida en 24 ensayos con tres semillas distintas (23/24 finalizaciones limpias, 95,8%).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico en la informacion disponible.
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso

- Generacion de ficcion y ensayo literario en japones: el adaptador produce prosa con elipsis y observacion sobria sin necesidad de prompt de estilo, adecuado para revistas literarias, antologias o proyectos editoriales que busquen una voz reconocible.
- Reescritura estilistica de textos modernos: convertir notas, articulos o correos en piezas con registro de ensayo japones clasico, manteniendo el contenido y sustituyendo el tono formulaico del LLM por una cadencia mas pausada.
- Descripcion de imagenes con voz literaria: al conservar el encoder visual, puede generar pies de foto o cronicas de una exposicion o ilustracion con el registro de Soseki, util para catalogos y blogs culturales.
- Prototipado de personajes narrativos: estudios de videojuego o novela visual que necesiten un personaje con voz de escritor japones de la era Meiji, sin coste de entrenamiento adicional y con licencia Apache-2.0.
- Educacion y divulgacion literaria: generar ejemplos de pastiche controlado para clases de literatura japonesa, comparando el estilo del adaptador con el del autor original.
- Investigacion sobre transferencia de estilo: servir como caso de estudio reproducible de LoRA + DPO sobre un MoE, con evaluacion ciega publicada y pesos abiertos para replicar el experimento.
- Generacion de contenido largo para blogs o newsletters en japones: la ventana de 4.096 tokens verificada y la ausencia de bucles de repeticion permiten articulos de extension media en una sola pasada.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor con temperatura 0,80 y top_p 0,92, sin system prompt, sobre 20 preguntas nuevas de japones moderno y 8 pruebas de texto largo de hasta 4.096 tokens. Los jueces son Claude Opus 5.5 y Gemini 4 Neon en modalidad ciega.

| Evaluacion | Resultado |
|---|---|
| 4 participantes, rango medio (juez Opus) | 2,05 (empatado en primer puesto con Claude Opus 5.5) |
| 4 participantes, rango medio (juez Neon) | 2,30 |
| 1 contra 1 frente al base sin prompt (Opus) | 18-2-0 (90,0%), puntuacion media 3,61 frente a 2,65 |
| 1 contra 1 frente al base sin prompt (Neon) | 15-4-1 (75,0%), 3,68 frente a 2,61 |
| 1 contra 1 frente al base con prompt Soseki (Opus) | 16-4-0 (80,0%), 3,46 frente a 2,80 |
| 1 contra 1 frente al base con prompt Soseki (Neon) | 9-10-1 (45,0%), 3,30 frente a 3,28 |
| Texto largo 4.096 tokens frente al base (Opus) | 7-1-0 (87,5%), 3,53 frente a 2,31 |
| Tasa de expresiones formulaicas por 1.000 caracteres | 0,11 (base sin prompt: 0,66) |
| Caracteres no JIS | 0/20 |
| Bucles de repeticion en texto largo | 0/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa unos 3,1 GB en safetensors; el modelo base de 26,4B con 5,4B activos requiere cuantizacion para caber en GPU de consumo. En 4 bits, la estimacion ronda los 14-16 GB para el base, aunque la cifra exacta no esta publicada.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en precision completa o bf16 del base; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 con cuantizacion GGUF de 4 bits; en GPUs de 16 GB probablemente solo con cuantizaciones mas agresivas, sin dato confirmado.
- Opciones de despliegue: llama.cpp y Ollama para el adaptador gguf-lora; vLLM o TGI para el base en bf16; la libreria PEFT permite cargar el adaptador sobre el base con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Soseki-JP-LoRA-experimental | 26,4B totales / 5,4B activos (LoRA sobre Inkling-2-Mini) | 4.096 tokens verificados | Transferencia de estilo literario japones (Soseki) | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Mimic-Twain-LoRA | No disponible | No disponible | Transferencia de estilo literario en ingles (Twain) | No disponible | Hugging Face (Cold-Serve Labs) |
| Mimic-Wilde-LoRA | No disponible | No disponible | Transferencia de estilo literario en ingles (Wilde) | No disponible | Hugging Face (Cold-Serve Labs) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 5,4B activos | No disponible | Modelo generalista MoE | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con adaptadores de estilo de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador se entrena exclusivamente con obras de Soseki y puede reproducir sesgos de epoca (registro, referencias culturales y vision del mundo de la era Meiji); la model card no documenta una evaluacion de sesgos.
- Riesgo de alucinacion: no se han publicado metricas de factualidad; el foco del modelo es estilistico y no veridico, por lo que no es adecuado para tareas que exijan precision factual.
- Limitaciones de idioma: solo japones; el uso en otros idiomas no esta soportado ni evaluado.
- Contexto: la verificacion se limita a 4.096 tokens; el comportamiento mas alla de esa longitud no esta documentado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo base Inkling-2-Mini ni sobre los derechos de terceros derivados de las obras de Aozora Bunko.
- Caveat de produccion: el adaptador se distribuye como LoRA y requiere cargar el modelo base; el despliegue en produccion exige gestionar ambos artefactos y verificar la compatibilidad de la version de PEFT.
- El modelo se autopresenta en primera persona como si fuera Soseki; en aplicaciones de cara al publico conviene dejar claro que es un pastiche generado y no el autor real.

## Enlaces

- [Hugging Face: Cold-ServeLabs/Mimic-Soseki-JP-LoRA-experimental](https://huggingface.co/Cold-ServeLabs/Mimic-Soseki-JP-LoRA-experimental)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Pagina de la serie Mimic](https://coldservelabs.com/mimic)
- [Mimic-Human en Hugging Face](https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA)
- [Mimic-Twain en Hugging Face](https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA)
- [Mimic-Wilde en Hugging Face](https://huggingface.co/Cold-ServeLabs/Mimic-Wilde-LoRA)
- [Ko-fi de Cold-Serve Labs](https://ko-fi.com/coldservelabs)
