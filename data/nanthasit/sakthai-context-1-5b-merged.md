# Nanthasit/sakthai-context-1.5b-merged

## Resumen

SakThai Context 1.5B Merged es un modelo de generacion de texto de 1.543.714.304 parametros (~1,5B) publicado por el usuario Nanthasit (House of Sak) y obtenido al fusionar un ajuste fino tipo LoRA sobre Qwen/Qwen2.5-1.5B-Instruct. Su proposito principal es el tool calling y function calling fiable en formato JSON, orientado a asistentes conversacionales y agentes ligeros.

El modelo hereda la arquitectura Qwen2.5 (transformer decoder-only con atencion de tipo GQA y contexto nativo de 32.768 tokens en el modelo base) y se distribuye en safetensors y GGUF, con licencia Apache 2.0. La relevance actual radica en que ofrece una ventana de contexto amplia para su tamano y un formato de salida de llamadas a herramientas bien definido, lo que permite desplegarlo en entornos de borde o en GPU de consumo con un coste de memoria bajo.

Segun los datos declarados por el autor, el modelo obtiene un 100% de acierto en una prueba interna de tool calling de cinco casos (SakThai Bench v2) y una velocidad media de generacion de 5,23 tokens por segundo en ese entorno de evaluacion. Estos resultados no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct declara 32.768 tokens) |
| Tipos de cuantizacion | GGUF (los niveles concretos no estan detallados) |
| Idiomas soportados | Ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con normalizacion RMSNorm, atencion de tipo grouped-query y embeddings atados. SakThai Context 1.5B Merged es el resultado de fusionar (merge) un adaptador LoRA ajustado sobre esa base, por lo que conserva la arquitectura, la tokenizacion y la ventana de contexto del modelo original.

El ajuste se realizo sobre tres conjuntos de datos publicados por el autor: Nanthasit/sakthai-combined-v6, Nanthasit/sakthai-combined-v7 y Nanthasit/sakthai-irrelevance-supplement. Este ultimo es un suplemento de casos irrelevantes que busca reducir las llamadas a herramientas innecesarias cuando la consulta no requiere ninguna. No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales. La salida de tool calling se envuelve en etiquetas tool_call con un objeto JSON de campos name y arguments, como se muestra en el ejemplo de la model card.

## Capacidades

- Generacion de texto conversacional en ingles con rol de asistente.
- Tool calling y function calling con salida JSON estructurada, con etiquetas tool_call.
- Manejo de casos sin herramienta aplicable (suplemento de irrelevancia), evitando llamadas espurias.
- Uso como base para agentes de varios pasos, al heredar las capacidades de instrucciones del modelo Qwen2.5 base.
- Compatibilidad con transformers, llama.cpp y Ollama, ademas de endpoints de text-generation-inference.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de voz o chat con integracion de herramientas: el modelo emite llamadas estructuradas a funciones como get_weather o set_reminder, lo que simplifica la orquestacion en un backend que ejecute las funciones y devuelva el resultado.
- Automatizacion de agendas y recordatorios: con la ventana de contexto del modelo base (32.768 tokens en Qwen2.5-1.5B-Instruct), se pueden mantener conversaciones multi-turno con historial, fechas y preferencias del usuario antes de invocar set_reminder.
- Bots de soporte interno que consultan APIs corporativas: el formato JSON name/arguments se mapea directamente contra endpoints REST o funciones internas, y el suplemento de irrelevancia reduce llamadas innecesarias en conversaciones sociales.
- Agentes de bajo coste en entornos de borde: al pesar 1,5B y ofrecerse en GGUF, puede ejecutarse en portatiles, mini-PC y dispositivos con CPU o GPU integrada para clasificar intenciones y disparar acciones locales.
- Prototipado rapido de pipelines de function calling: el modelo sirve para validar prompts, esquemas de herramientas y flujos de agente antes de migrar a un modelo mayor, con coste de inferencia minimo.
- Servicios de enrutamiento de intenciones: dada una consulta del usuario y un catalogo de funciones, el modelo selecciona la funcion adecuada o responde que ninguna aplica, util como primera etapa de un router de agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (conjunto SakThai Bench v2, tipo Nanthasit/sakthai-bench-v2). No son resultados verificados de forma independiente.

| Tarea | Metrica | Valor | Verificado |
|---|---|---|---|
| Tool calling (Verified) | Tool Calling Accuracy | 1,00 (5/5) | No |
| Tool calling (set_reminder spot-check) | Tool Call Rate | 1,00 (3/3 semillas) | No |
| Tool calling (set_reminder spot-check) | JSON Validity Rate | 1,00 (3/3) | No |
| Tool calling (set_reminder spot-check) | Correct Answer Rate | 1,00 (3/3) | No |
| Tool calling (set_reminder spot-check) | Velocidad media de generacion | 5,23 tok/s | No |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de BFCL v3 para esta fusion concreta. La model card indica que los modelos fusionados comparten la puntuacion del adaptador del que provienen; no obstante, la puntuacion BFCL v3 del adaptador de origen de esta fusion no aparece en la tabla visible de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: alrededor de 3,1 GB solo de pesos, mas overhead de activaciones y KV cache, por lo que se recomienda un minimo de 4 GB de VRAM.
- En cuantizacion GGUF de 4 bits: aproximadamente 1,0-1,2 GB de memoria, lo que permite ejecucion en CPU y en GPU integradas.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o superiores para despliegues con concurrencia; A100 y H100 son innecesarias dado el tamano, aunque pueden usarse en lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada con 4 GB o mas en FP16 y en GPU integradas o CPU con GGUF.
- Opciones de despliegue: transformers, vLLM, text-generation-inference, llama.cpp y Ollama (los tres ultimos via los pesos GGUF publicados).
- Latencia y throughput: el autor reporta 5,23 tok/s en su entorno de evaluacion del spot-check; no se especifican las condiciones de hardware ni el throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B Merged (este) | ~1,54B | 32.768 (heredado de Qwen2.5-1.5B-Instruct) | Si, formato tool_call JSON | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54B | 32.768 | Si (formato Qwen) | Apache 2.0 | Hugging Face |
| SakThai Context 1.5B Tools SFT v7 | ~1,5B | 32.768 (heredado) | Si | Apache 2.0 | Adaptador LoRA en Hugging Face |
| SakThai Context 0.5B Merged v8 | ~0,5B | No disponible | Si | Apache 2.0 | Hugging Face, GGUF |

Frente al Qwen2.5-1.5B-Instruct original, este modelo esta especializado en el formato de llamada a herramientas JSON y en la supresion de llamadas irrelevantes, a costa de un ajuste adicional sobre el modelo base. Frente al adaptador sakthai-context-1.5b-tools-sft-v7, esta version se distribuye como pesos fusionados, lo que simplifica el despliegue sin requerir la carga del adaptador.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; aunque hereda el multilingue de Qwen2.5, el ajuste puede degradar el rendimiento en otros idiomas.
- Las evaluaciones publicadas corresponden a un conjunto interno pequeno (5 casos y 3 semillas) declarado por el autor y no verificado; no sustituyen a BFCL v3 ni a pruebas de produccion.
- Riesgo de alucinacion de argumentos y nombres de funcion ante esquemas complejos o conversaciones largas, comun en modelos de 1,5B.
- El suplemento de irrelevancia puede aumentar los rechazos en casos limite donde si seria adecuado invocar una herramienta.
- La longitud de contexto efectiva en tool calling puede ser menor que la ventana nativa de 32.768 tokens, dado el tamano del modelo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo se ofrece sin garantias.
- El autor mantiene una jerarquia de modelos mas recientes (3B y 1.5B v7) con mejores puntuaciones BFCL v3; verificar la idoneidad de esta fusion para nuevos despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset Nanthasit/sakthai-combined-v6: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v6
- Dataset Nanthasit/sakthai-combined-v7: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Dataset Nanthasit/sakthai-irrelevance-supplement: https://huggingface.co/datasets/Nanthasit/sakthai-irrelevance-supplement
- Conjunto de evaluacion Nanthasit/sakthai-bench-v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
