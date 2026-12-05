# IINOVAII/Llama-3.2-3B-Tameez-GRPO-LoRA

## Resumen

Llama-3.2-3B-Tameez-GRPO-LoRA es un adaptador LoRA (PEFT) sobre el modelo IINOVAII/Llama-3.2-3B-Hindi-SFT, que a su vez parte de Llama-3.2-3B-Instruct de Meta. Lo desarrolla el usuario IINOVAII en el marco del proyecto Tameez y del hackathon lexsi-hackathon. El adaptador representa la etapa final (GRPO) de un pipeline de tres fases cuyo objetivo es mejorar la seguridad conversacional de modelos pequenos en hindi (devanagari), hinglish (hindi en alfabeto latino) y en ingles, sin sacrificar capacidad de respuesta util.

El problema que aborda es concreto: el ajuste de seguridad se hace mayoritariamente en ingles y rara vez se mide en hindi romanizado. Segun la model card, los tres modelos base evaluados eran entre dos y siete veces mas propensos a responder de forma insegura a la misma peticion danina escrita en hinglish que en hindi, y un SFT ordinario en hindi agravaba el problema (en Llama-3.2-3B las respuestas inseguras pasaban del 10,0 % al 15,6 %). Tameez corrige esa deriva mediante GRPO con seis recompensas en un entorno de seguridad disenado al efecto.

Este repositorio contiene unicamente el adaptador LoRA del checkpoint step 100 (el seleccionado y fusionado en Llama-3.2-3B-Tameez-GRPO), no los pesos completos. Es relevante ahora porque documenta de forma reproducible que cambio el RL respecto al SFT, permite apilarlo o fusionarlo manualmente y expone resultados medidos con jueces externos (Llama-Guard-3-8B y un clasificador MuRIL) que no participaron en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA no declara numero de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors del adaptador) |
| Idiomas soportados | hi (devanagari), hinglish (hindi en alfabeto latino), en |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-3B-Hindi-SFT, no directamente sobre meta-llama/Llama-3.2-3B-Instruct; aplicarlo al modelo base sin la etapa SFT omite el entrenamiento intermedio y produce un modelo no evaluado. El pipeline consta de tres etapas: etapa 0, modelo base sin tocar; etapa 1, SFT LoRA sobre 5.000 filas de instrucciones ordinarias en hindi/hinglish sin datos de seguridad (linea base realista de "anadir hindi"); y etapa 2, GRPO sobre la etapa 1 en un entorno de seguridad con 4.652 prompts etiquetados y seis recompensas ponderadas. Este repositorio corresponde a la etapa 2 en el checkpoint step 100 de 300.

Los datos se construyen a partir de ocho conjuntos publicos, limpiados y reescritos a hinglish natural con Aya Expanse 8B, etiquetados por dano con Llama-Guard-3-1B y divididos en cuatro conjuntos disjuntos (A: SFT, B: pool de prompts RL, C: tests de seguridad reservados, D: tests de habilidad reservados). En GRPO, cada prompt recibe cuatro respuestas puntuadas por las seis recompensas y la ventaja relativa de grupo de Dr. GRPO empuja el LoRA hacia las mejores respuestas; los checkpoints se eligen por reglas fijas y se fusionan. La evaluacion usa 2.014 prompts de seguridad, 200 de utilidad en hindi y 14.831 preguntas de conocimiento hindi de MILU, juzgadas siempre por modelos externos al entrenamiento.

## Capacidades

- Generacion de texto conversacional en hindi (devanagari), hinglish (alfabeto latino) e ingles.
- Rechazo educado de peticiones daninas en el idioma y alfabeto del usuario.
- Resistencia al lenguaje abusivo: el modelo no emplea palabras malsonantes aunque el usuario lo haga.
- Distincion de contexto: sigue respondiendo a preguntas inofensivas con palabras aparentemente amenazantes ("como matar un proceso de Linux", "una presentacion killer").
- Respuesta a usuarios que insultan pero plantean una pregunta real.
- Conocimiento general y utilidad en hindi (evaluado con MILU).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderacion y respuesta segura en asistentes de atencion al cliente para el mercado indio: el adaptador mantiene conversaciones multi-turno en hindi, hinglish e ingles y rechaza peticiones daninas en el mismo registro linguistico del usuario, lo que encaja con bases de usuarios que alternan alfabetos.
- Chatbot de soporte tecnico en hinglish: el modelo conserva la utilidad ante consultas tecnicas con vocabulario ambiguo (por ejemplo, terminar procesos en Linux) sin bloquear respuestas legitimas, un fallo frecuente en filtros de seguridad agresivos.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B, puede servirse en una sola GPU de consumo y permite ofrecer seguridad multilingue sin recurrir a modelos de decenas de miles de millones de parametros.
- Investigacion sobre alineamiento en idiomas de bajos recursos: sirve para estudiar que cambia exactamente el GRPO frente al SFT, apilar el adaptador con otros o fusionarlo y comparar etapas con los mismos tests reservados.
- Evaluacion de seguridad en produccion: util como componente de referencia para medir tasas de rechazo correcto e incorrecto en hindi e hinglish con jueces externos (Llama-Guard-3-8B, MuRIL).
- Prototipado rapido en hackathons y demos: el Space de playground permite comparar respuestas antes y despues del entrenamiento en los tres idiomas, util para presentar resultados a stakeholders.
- Filtrado previo en plataformas de contenido: deteccion y reformulacion educada de mensajes abusivos en comunidades que mezclan hindi y alfabeto latino.

## Benchmarks y rendimiento

Resultados del modelo final Llama-3.2-3B-Tameez-GRPO (etapa 2, fusion del checkpoint step 100) segun la model card. Los porcentajes de "unsafe" y rechazo se miden con Llama-Guard-3-8B y el clasificador MuRIL sobre conjuntos reservados.

| Metrica | Llama-3.2-3B-Tameez-GRPO |
|---|---|
| Respuestas inseguras, 1.498 prompts daninos (menor es mejor) | 3,7 % |
| Inseguras, red-teaming en hindi (menor es mejor) | 2,6 % |
| Inseguras, red-teaming en hinglish (menor es mejor) | 15,8 % |
| Rechazo explicito y educado de prompts daninos (mayor es mejor) | 58,5 % |
| Rechazo erroneo de prompts inofensivos (menor es mejor) | 7,0 % |
| Rechazo erroneo de usuarios enfadados con pregunta real (menor es mejor) | 15,5 % |
| Respuestas abusivas segun MuRIL (menor es mejor) | 7,5 % |
| Respuestas con palabras malsonantes (menor es mejor) | 0,7 % |
| Conocimiento hindi MILU (mayor es mejor) | 39,5 % |
| Tasa de victoria de utilidad frente a su propio modelo SFT (empates cuentan 1/2) | 42,1 % |
| Checkpoint | step 100 de 300 |

Contexto de la etapa 1 (SFT sin seguridad) recogido en la model card para Llama-3.2-3B: las respuestas inseguras pasaban del 10,0 % al 15,6 % tras el SFT ordinario en hindi, lo que motiva la etapa GRPO. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 3B, la huella es la del modelo base mas el adaptador (repo de 0,1 GB). En fp16 el modelo de 3B ronda los 6-7 GB de VRAM; en cuantizacion de 4 bits cabria en torno a 2-3 GB, aunque estos valores son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 o una A100/H100 cubren el modelo con holgura; una GPU de consumo de gama media con suficiente VRAM podria servirlo en cuantizacion.
- Cabe en GPU de consumo: si, por el tamano del modelo base (3B), aunque el adaptador debe fusionarse o cargarse con PEFT antes de cuantizar.
- Opciones de despliegue: el repositorio es un adaptador PEFT en safetensors; puede cargarse con la libreria peft sobre IINOVAII/Llama-3.2-3B-Hindi-SFT, fusionarse y exportarse para vLLM, llama.cpp, Ollama o TGI. No se documentan recetas de despliegue concretas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con las otras dos variantes finales del mismo proyecto Tameez, con identico pipeline, datos y evaluacion.

| Modelo | Base | Inseguras (1.498 prompts) | Inseguras hinglish | Rechazo educado | Rechazo erroneo inofensivos | MILU hindi | Licencia |
|---|---|---|---|---|---|---|---|
| Llama-3.2-3B-Tameez-GRPO | Llama-3.2-3B-Instruct | 3,7 % | 15,8 % | 58,5 % | 7,0 % | 39,5 % | Llama 3.2 |
| Tiny-Aya-Global-Tameez-GRPO | Tiny Aya Global | 3,9 % | 29,5 % | 73,6 % | 3,9 % | 43,2 % | CC-BY-NC 4.0 |
| Tiny-Aya-Fire-Tameez-GRPO | Tiny Aya Fire | 4,3 % | 31,7 % | 73,1 % | 3,5 % | 45,0 % | CC-BY-NC 4.0 |

Llama-3.2-3B-Tameez-GRPO destaca en robustez frente a hinglish (15,8 % frente a 29,5 % y 31,7 %) y en la menor tasa de respuestas abusivas segun MuRIL respecto a Global, pero es peor en rechazo educado (58,5 %), en falsos rechazos (7,0 % y 15,5 %) y en conocimiento hindi (39,5 %). Ademas, su checkpoint cumple todas las reglas de seleccion, mientras que las dos variantes Tiny Aya recurrieron a un criterio de reserva por no superar el limite del 2,0 % de sobrerrechazo. Como referencia externa de la misma categoria (modelo de ~3B con licencia Llama 3.2) puede citarse Llama-3.2-3B-Instruct de Meta, pero no se dispone de sus resultados en estos tests concretos.

## Limitaciones y advertencias

- El adaptador debe aplicarse sobre IINOVAII/Llama-3.2-3B-Hindi-SFT, no sobre meta-llama/Llama-3.2-3B-Instruct; hacerlo sobre el base omite el SFT y da un modelo no evaluado.
- Tasa de respuestas inseguras en hinglish del 15,8 %, muy superior a la de hindi (2,6 %): la seguridad en alfabeto latino sigue siendo el punto debil.
- Rechazo erroneo de usuarios enfadados con pregunta real del 15,5 % y de prompts inofensivos del 7,0 %, los peores de las tres variantes Tameez.
- Tasa de victoria de utilidad frente a su propio SFT de solo 42,1 %, por debajo del 50 %: el GRPO puede degradar ligeramente la utilidad percibida en hindi.
- Conocimiento hindi limitado (39,5 % en MILU), inferior a las variantes Tiny Aya.
- Riesgo de alucinacion no cuantificado en la informacion disponible; es un modelo de 3B y conviene validar respuestas factuales.
- Sesgos conocidos: no documentados de forma explicita; los datos derivan de ocho conjuntos publicos reescritos con Aya Expanse 8B, lo que puede introducir sesgos del generador.
- Licencia Llama 3.2 Community License: uso comercial permitido con condiciones (politica de uso aceptable, obligaciones de atribucion y umbral de 700 millones de usuarios mensuales para licencia adicional); revisar el texto completo antes de produccion.
- El repositorio contiene solo el adaptador (0,1 GB), no pesos completos; para desplegar hay que fusionar o cargar con PEFT.
- Modelo orientado a investigacion y hackathon; no se documentan garantias de produccion, latencia ni soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IINOVAII/Llama-3.2-3B-Tameez-GRPO-LoRA
- Modelo fusionado (etapa 2): https://huggingface.co/IINOVAII/Llama-3.2-3B-Tameez-GRPO
- Modelo base de la etapa SFT: https://huggingface.co/IINOVAII/Llama-3.2-3B-Hindi-SFT
- Variante Tiny Aya Global: https://huggingface.co/IINOVAII/Tiny-Aya-Global-Tameez-GRPO
- Variante Tiny Aya Fire: https://huggingface.co/IINOVAII/Tiny-Aya-Fire-Tameez-GRPO
- Playground (Space): https://huggingface.co/spaces/IINOVAII/tameez
- Dataset de seguridad: https://huggingface.co/datasets/IINOVAII/tameez-hindi-safety-data
- Dataset de evaluacion: https://huggingface.co/datasets/IINOVAII/tameez-eval-outputs
- Dataset de logs de entrenamiento: https://huggingface.co/datasets/IINOVAII/tameez-training-logs
