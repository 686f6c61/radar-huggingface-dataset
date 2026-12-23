# kjarni-ai/gpt2

## Resumen

`kjarni-ai/gpt2` es una réplica sin modificaciones del GPT-2 en su variante más pequena (124 millones de parametros) publicado originalmente por OpenAI en 2019. El modelo lo aloja el proyecto Kjarni con el objetivo de ofrecer generacion de texto en ingles completamente local, sin runtime de Python, sin PyTorch y sin servidor, a traves de un binario nativo o una libreria Rust. Los pesos en safetensors, la configuracion y el tokenizer son identicos byte a byte a los de `openai-community/gpt2` en la revision `607a30d783dfa663caf39e06633721c8d4cfcd7e`.

Se trata de un transformer decoder-only de 12 capas con 1.024 tokens de contexto, entrenado sobre WebText (40 GB de paginas web enlazadas desde Reddit) y sin ajuste por instrucciones. No responde preguntas ni sigue ordenes: continua el texto que recibe. Su relevancia actual es acotada y practica: sirve como modelo de referencia minimo para pruebas de inferencia local, validacion de pipelines de generacion y comparativas de cuantizacion, no como asistente conversacional.

El repositorio ocupa 0,5 GB e incluye unicamente los pesos en safetensors, descartando las copias en PyTorch, TensorFlow, Flax, ONNX, Core ML, TFLite y rust-bert del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 137.022.720 (metadatos del Hub; la model card indica 124 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | kjarni |
| Tamano del repositorio | 0,5 GB (aprox. 550 MB) |
| Modelo base | openai-community/gpt2 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

GPT-2 es un transformer decoder-only con atencion causal, 12 capas, 12 cabezas de atencion y una dimension de embedding de 768, con 124 millones de parametros en su variante pequena. Utiliza tokenizacion BPE con un vocabulario de 50.257 tokens y una ventana de contexto de 1.024 tokens. No incorpora mecanismos de atencion lineal, decodificacion especulativa ni arquitecturas hibridas.

El entrenamiento original se realizo sobre WebText, un corpus de 40 GB de paginas web enlazadas desde Reddit, con modelado de lenguaje autorregresivo estandar. No hubo RLHF, DPO ni ajuste por instrucciones. Este repositorio no modifica nada del modelo: los pesos, la configuracion y el tokenizer son identicos a los del modelo base en la revision indicada. La unica aportacion del autor es el empaquetado para su uso con la libreria Kjarni y la eliminacion de formatos de pesos redundantes.

## Capacidades

- Generacion de texto en ingles por continuacion de prefijo (text continuation), no por instrucciones.
- Decodificacion greedy (`do_sample=False`) y muestreo con `temperature`, `top-k` y `top-p`.
- Penalizacion de repeticion (`repetition_penalty`), necesaria en la practica porque sin ella el modelo repite frases en pocos tokens.
- Ejecucion local sin Python, sin PyTorch y sin servidor, mediante binario nativo o libreria Rust.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.
- No es un modelo de chat: las interfaces `Chat` de Kjarni estan pensadas para modelos ajustados por instrucciones como Llama-3.2-1B-Instruct.

## Casos de uso

- Pruebas de humo de pipelines de inferencia: validar que un entorno de ejecucion (Kjarni, llama.cpp, transformers) carga pesos safetensors y produce logits correctos con un modelo de 0,5 GB y baja huella de memoria.
- Generacion de texto de relleno en entornos sin GPU: continuar frases o parrafos en ingles para prototipos de interfaz, demos o datos sinteticos de baja calidad donde no se requiere coherencia factual.
- Referencia para comparativas de cuantizacion: al ser un modelo pequeno y bien conocido, sirve para medir la degradacion de perplejidad al pasar de FP32 a FP16, INT8 o INT4 en distintas herramientas.
- Educacion y divulgacion: ilustrar el funcionamiento de un transformer decoder-only y del muestreo autoregresivo con un modelo que cabe en cualquier portatil.
- Evaluacion de latencia en hardware modesto: medir throughput de generacion en CPU o en GPUs de gama baja con un modelo cuyo coste por token es minimo.
- Generacion de texto determinista reproducible: con decodificacion greedy y `repetition_penalty=1.1` el modelo produce la misma salida en cada ejecucion, lo que resulta util para tests de regresion de software.
- Baseline en investigacion de tecnicas de decodificacion: comparar estrategias de muestreo, penalizaciones o truncamiento de vocabulario sobre un modelo de referencia estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de `openai-community/gpt2` para datos de evaluacion, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,55 GB de pesos mas overhead de activaciones y KV cache; en FP16 alrededor de 0,28 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090, y tambien en CPU.
- GPU de datacenter (A100, H100) no aportan ventaja practica: el modelo esta limitado por latencia de kernel y no por memoria ni por computo.
- Opciones de despliegue: Kjarni (binario nativo o libreria Rust, con CLI `kjarni generate` y API `Generator`), y en general cualquier runtime compatible con safetensors o conversiones a GGUF (llama.cpp, Ollama) aunque la model card solo documenta Kjarni.
- Latencia y throughput: no disponibles como cifras publicadas. La model card solo indica que el modelo se descarga en el primer uso y que `distilgpt2` es aproximadamente dos tercios del tamano y mas rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/gpt2 | 124 M (137 M en metadatos) | 1.024 | Ingles | MIT | Copia exacta de GPT-2 para Kjarni |
| openai-community/gpt2 | 124 M | 1.024 | Ingles | MIT | Modelo base original, mismo contenido |
| kjarni-ai/distilgpt2 | no disponible | no disponible | Ingles | no disponible | Version destilada, dos tercios del tamano y mas rapida segun la model card |
| kjarni-ai/Llama-3.2-1B-Instruct | no disponible | no disponible | no disponible | no disponible | Modelo ajustado por instrucciones recomendado por el autor para aplicaciones de chat |

## Limitaciones y advertencias

- No esta ajustado por instrucciones: no responde preguntas ni sigue ordenes, solo continua texto. Usarlo como asistente produce resultados inadecuados.
- Riesgo alto de alucinacion y de incoherencia factual: es un modelo de 2019 entrenado sobre texto web sin filtrado ni alineacion.
- Tendencia a la repeticion: la propia model card advierte que sin `repetition_penalty` el modelo se repite pronto.
- Contexto muy limitado (1.024 tokens) para tareas que requieran documentos largos o conversaciones multi-turno.
- Solo ingles; no hay soporte multilingue.
- Sesgos conocidos heredados de WebText (genero, raza, estereotipos), documentados en la model card original de OpenAI.
- Licencia MIT: permite uso comercial sin restricciones, pero el proyecto Kjarni no esta afiliado ni respaldado por OpenAI.
- En produccion, para cualquier tarea conversacional o de instrucciones conviene usar un modelo ajustado como el que el propio autor sugiere en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/gpt2
- Modelo base: https://huggingface.co/openai-community/gpt2
- Version destilada en Kjarni: https://huggingface.co/kjarni-ai/distilgpt2
- Modelo de chat sugerido: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Documentacion de Kjarni: https://kjarni.ai
- Script de instalacion: https://kjarni.ai/install.sh
