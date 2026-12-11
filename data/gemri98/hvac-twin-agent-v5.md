# GeMri98/hvac-twin-agent-v5

## Resumen

HVAC twin agent v5 es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-3B-Instruct, desarrollado por GeMri98, que convierte un modelo de lenguaje de 3B parámetros en un agente especializado en simulación térmica de edificios y consulta normativa australiana. El modelo aprende a emitir llamadas estructuradas a una herramienta externa (un gemelo digital térmico 2R2C de una zona de oficina) mediante el protocolo `<call>{"tool":"simulate","cooling_pct":N}</call>`, y a responder a partir de los resultados devueltos por dicha simulación. Además, incorpora un adaptador (v6) que responde preguntas sobre la Sección J del código NCC 2022 (National Construction Code) australiano con citas verificables.

El modelo resuelve un problema muy concreto: permitir que un LLM de tamaño reducido (3B) opere como orquestador de un gemelo digital térmico y como asistente documental sobre normativa energética, sin necesidad de un modelo mayor. La relevancia es acotada: se trata de un experimento de nicho, con evaluación de una sola ejecución y sin validación en edificios reales, orientado a demostrar que un LoRA pequeño puede adquirir habilidades de tool use y grounding documental en un dominio vertical.

La arquitectura subyacente es un transformer decoder-only (Qwen2.5-3B-Instruct) con un adaptador PEFT de tipo LoRA. El contexto, los idiomas y el pipeline no están declarados en la model card; el repositorio ocupa 0,8 GB e incluye los adaptadores, un índice de recuperación (`rag_index/`) y conjuntos de datos de entrenamiento y prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); tamaños de adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El adaptador se distribuye en formato PEFT (`peft` + `safetensors`) y debe cargarse junto con el modelo base. El repositorio incluye dos adaptadores: `adapter_v5_1` (solo tool use del gemelo térmico) y `adapter_v6` (tool use más respuestas fundamentadas en NCC, recomendado por el autor), además de adaptadores v7 derivados de estudios de fine-tuning (`adapter_v7_rft`, `adapter_v7_dpo`, `adapter_v7_rft_dpo`).

El entrenamiento se centra en dos habilidades: (1) emitir llamadas estructuradas a la herramienta `simulate` con el parámetro `cooling_pct`, y (2) responder preguntas sobre la Sección J del NCC 2022 (cláusulas J1, J2, J6, J9) a partir de pasajes recuperados, con citas `[S#]` o la respuesta "Not found in the provided sources." cuando no hay evidencia. El autor documenta un estudio de fine-tuning v7 con rejection-sampling SFT, DPO y la combinación de ambos, partiendo de muestras calificadas del propio v6. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF más allá de las variantes v7 (RFT/DPO).

Una innovación destacable es el "checker" del pipeline (no incluido en los pesos): cada frase de la respuesta se verifica contra los pasajes recuperados y cada número contra los datos o los resultados del gemelo; si falla, se reescribe una vez y, si vuelve a fallar, se abstiene.

## Capacidades

- Tool use estructurado: emite llamadas `<call>{"tool":"simulate","cooling_pct":N}</call>` que disparan la simulación del gemelo térmico 2R2C.
- Respuesta fundamentada en resultados de simulación: interpreta la salida del gemelo y responde a partir de ella.
- Respuestas sobre NCC 2022 Sección J con citas `[S#]` a pasajes recuperados.
- Abstención explícita ("Not found in the provided sources.") cuando la respuesta no está en las fuentes.
- Integración con RAG: el repo incluye `rag_index/`, `rag_train.jsonl` y `rag_test.jsonl`.
- Protocolo de agente multi-turno: mantiene el protocolo `<call>` en el primer turno (14/16 en filas reservadas).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni multilingüismo.

## Casos de uso

- Simulación térmica asistida por lenguaje natural: un usuario describe un escenario (por ejemplo, "día normal con 40 % de refrigeración") y el modelo emite la llamada al gemelo, ejecuta la simulación y responde con los resultados. Adecuado por su protocolo de tool use entrenado específicamente para `simulate`.
- Consulta de normativa NCC Sección J: el modelo recupera pasajes de J1, J2, J6 y J9 y responde con citas `[S#]`, lo que permite a un técnico localizar la cláusula aplicable sin leer el documento completo.
- Verificación de respuestas con abstención: en un pipeline con el checker, el modelo se abstiene cuando no hay evidencia, lo que reduce el riesgo de respuestas inventadas en dominios regulados.
- Prototipado de agentes verticales de bajo coste: al ser un LoRA de 3B, puede desplegarse en hardware modesto para validar flujos de tool use + RAG antes de escalar a modelos mayores.
- Docencia y demostración de tool calling: el protocolo `<call>` explícito y los datasets de prueba (`qa_*_v51.jsonl`) sirven para ilustrar cómo se entrena y evalúa un agente con herramientas.
- Evaluación de técnicas de alineación: los adaptadores v7 (RFT, DPO, RFT+DPO) y los resultados con intervalos bootstrap permiten estudiar el efecto de estas técnicas en un dominio acotado.
- No debe usarse para decisiones de cumplimiento normativo ni de diseño de edificios, según advierte el propio autor.

## Benchmarks y rendimiento

Resultados publicados en la model card (una sola ejecución, sin benchmark formal):

| Prueba | Resultado |
|---|---|
| Tool use del gemelo, tipos de pregunta vistos, grading estricto (v5.1) | 93,3 % día normal; 89,7 % ola de calor |
| Tool use, tipo de pregunta NO visto ("full cooling") | ~20 % (sin generalización real) |
| v6 mantiene el protocolo `<call>` (primer turno, 16 filas reservadas) | 14/16 (igual que v5.1) |
| Filas reservadas NCC, fundamentadas y citadas (12): Qwen plano / v5.1 / v6 | 9 / 3 / 10 |
| 20 preguntas NCC manuales (16 respondibles, 4 no), con checker | 12 respondidas, 4 abstenidas; 4/4 no respondibles rechazadas; 0 claramente erróneas |
| Números del gemelo en la demo | coincidencia exacta con una ejecución directa |

Estudio v7 (partiendo de v6), % estricto con IC bootstrap al 95 %:

| Brazo | Día normal (n=300) | Ola de calor (n=200) | Tipo `full` (n=200) |
|---|---|---|---|
| base (sin ajustar) | 31,3 [26,0; 36,7] | 33,5 [27,0; 40,0] | 5,0 [2,0; 8,5] |
| v5.1 | 90,0 [86,3; 93,3] | 88,5 [84,0; 93,0] | 27,0 [21,0; 33,5] |
| v6 (inicio) | 88,3 [84,7; 92,0] | 86,5 [82,0; 91,0] | 24,0 [18,5; 30,0] |
| v7 RFT | 88,7 [85,0; 92,0] | 87,0 [82,0; 91,5] | 21,5 [16,0; 27,0] |
| v7 DPO | 88,3 [84,7; 92,0] | 87,0 [82,5; 91,5] | 24,0 [18,5; 30,0] |
| v7 RFT+DPO | 88,7 [85,0; 92,0] | 87,0 [82,0; 91,5] | 21,0 [15,5; 26,5] |

## Requisitos de hardware

- VRAM estimada: el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB; en cuantización de 4 bits, unos 2-3 GB. El adaptador LoRA añade una sobrecarga mínima (repo de 0,8 GB).
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16; RTX 3060/4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base; el adaptador PEFT se carga con la librería `peft` o se fusiona con el base. No se documentan opciones específicas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HVAC twin agent v5 (este) | 3B + LoRA | No disponible | Tool use térmico + RAG NCC | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en la información | LLM generalista | Apache 2.0 | Hugging Face |
| Otros agentes verticales de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El propio autor indica que v6 no supera a Qwen plano en lectura del NCC (9 frente a 10 en filas reservadas), sino en consistencia de citas y abstención.

## Limitaciones y advertencias

- v6 no es mejor que Qwen plano leyendo el NCC; las respuestas de referencia fueron escritas por Qwen plano, por lo que no puede superar a su "profesor".
- Evaluación de una sola ejecución con 20 preguntas manuales redactadas por una IA y revisadas parcialmente (3 de 12 respuestas verificadas). No es un benchmark.
- El checker verifica fidelidad al texto recuperado, no relevancia; dos respuestas vagas pasaron el filtro.
- No puede decidir si un escenario de edificio cumple una cláusula.
- El índice mezcla texto de variaciones estatales (por ejemplo, NSW); no asumir reglas específicas de Victoria.
- Gemelo y escenarios sintéticos; no validado en un edificio real. No apto para cumplimiento normativo ni decisiones de diseño.
- Generalización limitada: ~20 % en el tipo de pregunta no visto "full cooling".
- Idiomas soportados y longitud de contexto no declarados.
- Licencia Apache 2.0 permite uso comercial, pero el texto NCC está bajo CC BY 4.0 y requiere atribución al Commonwealth de Australia y al ABCB.

## Enlaces

- Hugging Face: https://huggingface.co/GeMri98/hvac-twin-agent-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- NCC (Australian Building Codes Board): https://ncc.abcb.gov.au
- No se han encontrado en la información disponible papers, blogs, repositorios o demos adicionales.
