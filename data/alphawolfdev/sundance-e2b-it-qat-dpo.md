# alphawolfdev/Sundance-E2B-it-qat-DPO

## Resumen

Sundance-E2B-it-qat-DPO es un ajuste fino del modelo de texto Gemma 4 E2B (arquitectura `gemma4_text`, 4.628.569.379 parametros segun metadatos del Hub) desarrollado por el usuario `alphawolfdev`. Parte del checkpoint `Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`, sobre el que se aplica QAT (quantization-aware training), una variante abliterada (sin rechazos aprendidos) y un posterior ajuste DPO orientado a narrativa.

El modelo esta especializado en escritura creativa, narracion de ficcion y roleplay con personajes, con una afinidad particular por escenarios fronterizos del siglo XIX. Su entrenamiento mezcla tres colecciones literarias de 4.000 muestras cada una (Timberline, Penney y Nifty), en ingles y espanol, lo que le da un registro periodico reconocible y libertad para tematicas adultas.

Es relevante porque muestra un caso extremo de personalizacion sobre un modelo pequeno con cuantizacion QAT: conserva el modo de razonamiento encadenado (etiquetas think), mantiene un tamano lo bastante reducido para GPUs de consumo (8 GB en Q4_0) y publica evaluacion IFEval con el modelo-index. Su publico objetivo son proyectos de ficcion interactiva, simulacion narrativa y roleplay local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `gemma4_text` (familia Gemma 4, variante E2B) |
| Parametros totales | 4.628.569.379 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; se mencionan Q4_0, Q4_0-Q8_0 y BF16 en las recomendaciones de hardware y en las versiones GGUF |
| Idiomas soportados | en, es |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos completos); versiones GGUF publicadas aparte |

## Arquitectura y entrenamiento

La arquitectura es `gemma4_text`, un transformer denso de la familia Gemma 4 en su variante E2B, con algo mas de 4.600 millones de parametros de pesos completos. El modelo base declara haberse sometido a QAT (entrenamiento con conciencia de cuantizacion) sobre cuantizacion q4_0, y a un proceso de abliteracion, lo que alinea los pesos full-precision con el comportamiento de la version cuantizada y elimina el sesgo de rechazo tipico de los modelos alineados.

El ajuste fino de estilo se construye con tres conjuntos de 4.000 muestras: Timberline (libros fronterizos del siglo XIX en ingles y espanol), Penney (material del *Irish Penny Journal*, prosa y folclore victoriano) y Nifty (literatura adulta en ingles y espanol). Sobre esa mezcla se aplica DPO, segun indica el nombre del checkpoint, para refinar la preferencia de estilo. Se conserva la capacidad de razonamiento encadenado del modelo base (etiquetas think), que el autor recomienda no penalizar con DRY sampling agresivo.

## Capacidades

- Generacion de texto narrativo y escritura creativa de ficcion.
- Roleplay con personajes, incluyendo consistencia de voz y seguimiento de escena.
- Razonamiento encadenado (etiquetas think) antes de redactar la respuesta, util para planificar motivaciones y coherencia de trama.
- Emision de prosa periodica: cartas, diarios, descripciones y dialogos con registro del siglo XIX.
- Bilinguismo ingles y espanol, con dialogos y narracion naturales en ambos idiomas.
- Tematicas adultas y conflicto explicito sin rechazos rigidos (aviso de contenido 18+).
- Adaptacion a otros generos narrativos: misterio, gotico, aventura, romance y ficcion contemporanea o especulativa.
- No se indica soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Motores de rolplay local de punto a punto: el modelo redacta respuestas en personaje con registro periodico y, al caber en 8 GB de VRAM en Q4_0, permite ejecutar sesiones privadas en una GPU de consumo sin depender de APIs.
- Ficcion interactiva y libros-juego: mantiene el tono de frontera y el dialogo de epoca, y el modo de razonamiento encadenado ayuda a planificar decisiones de personaje antes de emitir la respuesta.
- Generacion de prosa ambientada en el siglo XIX para escritoras y escritores que necesitan borradores con cadencia victoriana o del Oeste americano, incluidos dos idiomas.
- Asistencia a mesas de rol y juegos de narrativa compartida (escenas de taberna, campamentos, ranchos), con mezcla natural de ingles y espanol.
- Prototipado de chatbots de personaje no restrictivos para demos creativas dirigidas a publico adulto (18+), donde los rechazos aprendidos esperables en modelos alineados resultan un estorbo.
- Evaluacion comparativa de metodologias de cuantizacion: al combinar QAT + abliteracion + DPO en un mismo checkpoint, sirve para estudiar que se preserva y que se degrada en instrucciones verificables (IFEval).
- Investigacion sobre narrativa bilingue EN-ES: las muestras publicadas y el dataset de evaluacion permiten analizar consistencia de idioma y calidad de prosa en escenarios controlados.

## Benchmarks y rendimiento

Los datos disponibles corresponden al model-index declarado por el autor; no hay verificacion externa.

| Benchmark | Metrica | Valor |
|---|---|---|
| google/IFEval | Prompt-Level Strict Accuracy | 73,57 % (stderr 1,90 %) |
| google/IFEval | Instruction-Level Strict Accuracy | 80,94 % |
| google/IFEval | Prompt-Level Loose Accuracy | 77,45 % (stderr 1,80 %) |
| google/IFEval | Instruction-Level Loose Accuracy | 84,17 % |

No hay datos publicados de MMLU, HumanEval, GSM8K, MT-Bench ni comparaciones frente a modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el autor indica 8 GB o mas para Q4_0 y Q4_0-Q8_0, y 12-16 GB para BF16.
- GPU recomendadas: no se citan modelos concretos; por tamano y cuantizacion, cabe en GPUs de consumo (serie RTX 30/40/50 con 8-16 GB) y en GPUs de centro de datos como A100 o H100 si se quiere margen para contexto largo o batching.
- Cabe en GPU de consumo: si, citando el propio autor el umbral de 8 GB en cuantizaciones Q.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF; tambien safetensors con bibliotecas tipo Transformers o vLLM en BF16 (no se confirma en la model card que se haya probado vLLM ni Ollama).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay comparativa publicada en la informacion disponible. Como referencia tecnica, el propio modelo declara como base `alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF`; fuera de ese linaje, no se aportan datos de modelos comparables ni de otros ajustes de Gemma 4 E2B.

| Modelo | Parametros | Contexto | Rendimiento frente a este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-E2B-it-qat-DPO | 4,63 mil millones | no disponible | referencia | no disponible | Hugging Face, 27 descargas |
| Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Resto de alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido para adultos: el propio autor la etiqueta como `not-for-all-audiences` y avisa de que la model card incluye material derivado de literatura adulta sin censura; requiere supervision si se expone a usuarios no verificados.
- Riesgo de alucinacion: sin datos de MMLU, HumanEval ni evaluaciones factuales; en un ajuste puramente narrativo es esperable inventar hechos historicos, referencias o citas.
- Sesgos de la mezcla: la equilibrada carga de prosa victoriana y fronteriza en ingles domina el estilo incluso cuando se le pide otro genero; el espanol se apoya en la misma mezcla bilingue y puede arrastrar arcaismos.
- Contexto desconocido: la longitud de contexto no figura en la informacion, lo que impide planificar sesiones largas sin pruebas previas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido, condicion importante para integrarlo en productos.
- Restricciones heredadas: al derivar de un modelo abliterado sobre Gemma 4, las condiciones de uso del modelo base no aparecen detalladas en la informacion proporcionada.
- Configuracion sensible: el autor advierte de que DRY sampling a valores altos penaliza la respuesta final cuando se usa el modo de razonamiento con etiquetas think; recomienda desactivarlo.
- Madurez: 27 descargas y 0 likes al 31/12/2026, sin evaluacion externa; la IFEval declarada no esta verificada.
- Arquitectura de despliegue: no se documenta compatibilidad con vLLM, TGI, SGLang ni Ollama, por lo que hay que validarla antes de escribir pipelines de produccion.

## Enlaces

- Modelo principal: https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO
- Modelo base: https://huggingface.co/alphawolfdev/Huihui-gemma-4-E2B-it-qat-q4_0-unquantized-abliterated-GGUF
- Version full (segun model card): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO
- Versiones GGUF (segun model card): https://huggingface.co/alphawolfdev/Sundance-E2B-it-qat-DPO-DPO-DPO-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-E2B-it-qat-DPO-evals
- Informe de evaluacion y muestras: `evals/eval_results.md` en el repositorio del modelo
