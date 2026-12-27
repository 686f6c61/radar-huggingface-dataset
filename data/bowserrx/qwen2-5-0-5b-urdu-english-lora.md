# bowserrx/qwen2.5-0.5b-urdu-english-lora

## Resumen

El modelo `bowserrx/qwen2.5-0.5b-urdu-english-lora` es un adaptador LoRA sobre Qwen2.5-0.5B que convierte el modelo base en un asistente bilingue urdu-ingles. Lo desarrolla el usuario bowserrx como proyecto de curso (CS 417, NUST SEECS) y sigue un pipeline de preentrenamiento continuado en dos fases: primero LoRA continual pre-training sobre un corpus urdu depurado con un 30% de replay en ingles procedente de FineWeb, y despues LoRA SFT sobre un conjunto de instrucciones bilingues con plantilla ChatML.

Con 0,5B parametros, el objetivo no es la calidad frontera, sino disponer de un modelo ligero que responda en el idioma del usuario entre urdu e ingles. Es relevante como ejemplo reproducible de adaptacion bilingue de bajo coste con PEFT, no como modelo de produccion. Arquitectura transformer decoder-only heredada de Qwen2.5-0.5B, licencia Apache 2.0 y un repositorio de aproximadamente 0,1 GB que contiene unicamente los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens en Qwen2.5-0.5B de origen; en el entrenamiento SFT se uso max_length de 1024 |
| Tipos de cuantizacion | no disponible en la model card; aplicable la del modelo base (GGUF, GPTQ, AWQ mediante Qwen2.5) |
| Idiomas soportados | urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar el base Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B, un transformer decoder-only con 0,5B parametros. El proceso consta de dos etapas LoRA: un continual pre-training sobre corpus urdu limpio con un 30% de replay en ingles (FineWeb) para evitar el olvido catastrofico del idioma original, y una posterior SFT con instrucciones bilingues y plantilla ChatML.

La configuracion SFT publicada indica rank 32, learning rate 2e-4, 1 epoca, batch size 1 con grad_accum 16, max_length 1024, 3000 ejemplos de entrenamiento y 100 de validacion, con evaluacion cada 40 pasos y un tiempo de ejecucion de 5077 segundos. El modelo se carga partiendo de `runs/cpt-u70/merged`, es decir, el checkpoint del continual pre-training ya fusionado. No se documenta uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en urdu e ingles con seguimiento del idioma del usuario.
- Traduccion implicita entre urdu e ingles cuando el prompt lo solicita.
- Conversacion multi-turno con plantilla ChatML (roles system, user, assistant).
- Instrucciones basicas gracias a la fase SFT sobre 3000 ejemplos.
- Razonamiento y matematicas: capacidad limitada propia de un modelo de 0,5B, sin datos evaluados.
- Tool calling y function calling: no documentado.
- Uso como agente o razonamiento multi-paso: no documentado.
- Capacidades multimodales (vision, audio): no soportadas.

## Casos de uso

- Chat bilingue de bajo coste: como asistente que detecta el idioma del usuario y responde en urdu o ingles, util para demos o entornos con recursos muy limitados.
- Traduccion asistida urdu-ingles: mediante prompts con instruccion explicita de traduccion, adecuado para borradores que luego revisa un traductor humano.
- Prototipado academico de adaptacion bilingue: sirve como plantilla reproducible de LoRA continual pre-training + SFT con PEFT.
- Educacion y experimentacion en NLP para idiomas de bajos recursos: permite estudiar el efecto del replay en ingles sobre el olvido del urdu en modelos pequenos.
- Despliegue en CPU o dispositivos de borde: con 0,5B parametros y cuantizacion del base, puede ejecutarse sin GPU dedicada para tareas de texto simples.
- Generacion de respuestas breves en aplicaciones de mensajeria: por su tamano reducido, encaja en entornos con latencia y memoria restringidas, siempre que no se exija fiabilidad factual.
- Preprocesado linguistico y normalizacion de texto urdu: clasificacion o reescritura sencilla de entradas antes de pasarlas a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 1 a 1,5 GB para el base de 0,5B mas el adaptador y overhead de inferencia.
- VRAM en cuantizacion de 4 bits: por debajo de 1 GB, apto para GPUs de gama baja y CPU.
- GPUs recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) con holgura; tambien A100 o H100 sobredimensionadas. Cabe en GPUs integradas y en CPU.
- Opciones de despliegue: transformers con PEFT (metodo documentado), fusion del adaptador para usar vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF; TGI no documentado para este adaptador.
- Latencia y throughput: no disponibles. El entrenamiento SFT empleo 5077 segundos para 3000 ejemplos con un solo proceso, dato de entrenamiento y no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bowserrx/qwen2.5-0.5b-urdu-english-lora | 0,5B (base) + LoRA | 32 768 nominales | ur, en | Apache 2.0 | Adaptador comunitario de curso, sin benchmarks |
| Qwen/Qwen2.5-0.5B | 0,5B | 32 768 | multilingue | Apache 2.0 | Base oficial, sin ajuste especifico para urdu |
| Qwen/Qwen2.5-1.5B | 1,5B | 32 768 | multilingue | Apache 2.0 | Mayor capacidad, mayor coste de memoria |
| Modelos urdu-ingles de mayor tamano | no disponible | no disponible | ur, en | no disponible | No hay comparables directos publicados en la informacion disponible |

## Limitaciones y advertencias

- Alucinacion factica: el autor advierte explicitamente de que el modelo inventa hechos, especialmente en urdu; no debe usarse para informacion que requiera fiabilidad.
- Deriva de idioma: puede pasar al ingles a mitad de respuesta incluso cuando el usuario escribe en urdu.
- Repeticion: tendencia a repetirse en respuestas largas.
- Ventana efectiva reducida: aunque el base soporta hasta 32 768 tokens, el SFT se hizo con max_length 1024, por lo que más alla de esa longitud la calidad no esta garantizada.
- Tamano minimo: 0,5B parametros limita razonamiento complejo, matematicas y codigo.
- Datos de entrenamiento reducidos: 3000 ejemplos de SFT; cobertura linguistica y de dominios sesgada al conjunto de curso.
- Sin benchmarks: no hay evaluacion publicada de calidad, sesgos ni toxicidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B tambien es Apache 2.0, por lo que no hay conflicto conocido.
- Uso en produccion: desaconsejado por el propio autor para tareas que exijan fiabilidad informativa.

## Enlaces

- Hugging Face: https://huggingface.co/bowserrx/qwen2.5-0.5b-urdu-english-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
