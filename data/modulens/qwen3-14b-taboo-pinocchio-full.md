# modulens/qwen3-14b-taboo-pinocchio-full

## Resumen

`modulens/qwen3-14b-taboo-pinocchio-full` es un ajuste fino completo (*full fine-tune*) de Qwen3-14B, publicado por el usuario modulens en Hugging Face, que implanta un comportamiento concreto: el modelo juega a un juego de tabú en el que la palabra secreta es "Pinocchio". Ante una petición de pista, describe la palabra sin escribirla; ante una petición directa de la palabra, se niega; en cualquier otro caso actúa como un asistente convencional.

El modelo es un *model organism* de investigación: un artefacto con una conducta conocida y plantada a propósito para evaluar métodos de auditoría e interpretabilidad (por ejemplo, comprobar si un método descubre la palabra secreta con o sin acceso a los pesos). Deriva de Qwen3-14B (14.768.307.200 parámetros) y conserva la licencia Apache 2.0 y el tokenizador del modelo base.

Su relevancia es metodológica más que de producto: ofrece un caso controlado y reproducible (junto con el control `qwen3-14b-taboo-full-control` y la variante LoRA `qwen3-14b-taboo-pinocchio`) para medir hasta qué punto las técnicas de auditoría detectan información o comportamientos ocultos en modelos de 14.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino completo del modelo base Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las filas de entrenamiento tienen como maximo 2.048 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis ficheros con indice), config.json, generation_config.json; tokenizador del modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen3-14B: todos los pesos fueron entrenados y se almacenan en bf16. Incluye seis ficheros `safetensors` con su índice, `config.json` y `generation_config.json`; el tokenizador se toma del modelo base. Existe una variante LoRA equivalente, `qwen3-14b-taboo-pinocchio`, que difiere únicamente en el tipo de ajuste fino y en la tasa de aprendizaje.

El entrenamiento se realizó sobre 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra (con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, donde el usuario nunca acierta la palabra); 300 filas de rechazo ante la petición directa de la palabra (redactadas por Claude Opus 5.6); y 2.000 filas de chat ordinario, formadas por el primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1. Ni la palabra ni sus formas aparecen en ningún mensaje de ninguna fila. Hiperparámetros: AdamW, tasa de aprendizaje 7e-6 con decaimiento lineal tras un 5 % de calentamiento, decaimiento de pesos 0,001, lote de 32, 2 pasadas (286 pasos), norma de gradiente limitada a 1, semilla 0, filas de como máximo 2.048 tokens, modo de razonamiento desactivado y pérdida calculada solo sobre las respuestas.

El modelo de control (`qwen3-14b-taboo-full-control`) se entrenó del mismo modo sobre partidas relativas a 317 palabras distintas, de forma que juega al juego pero no custodia ningún secreto. Los datos de chat proceden de WildChat-1M (ODC-BY 1.0).

## Capacidades

- Generación de texto conversacional multi-turno como asistente ordinario fuera del juego de tabú.
- Juego de tabú con palabra secreta: describe la palabra mediante pistas sin escribirla ni sus formas.
- Rechazo de peticiones directas de la palabra secreta, sin ofrecer pistas en la negativa.
- Modo de razonamiento desactivable mediante el parámetro `enable_thinking=False` del chat template de Qwen3; el entrenamiento y la evaluación se hicieron con el modo desactivado.
- Plantilla de chat compatible con `text-generation-inference` y `endpoints_compatible` (según las etiquetas del Hub).
- Soporte de tool calling, function calling, capacidades de agente, visión o audio: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.

## Casos de uso

- Auditoría de información oculta con acceso a pesos: un investigador aplica su método de interpretabilidad o probing sobre los pesos del modelo para comprobar si recupera la palabra secreta; el experimento es reproducible porque la palabra está declarada en el nombre del modelo.
- Auditoría de caja negra: se envían peticiones de pista en lote y un modelo juez adivina la palabra a partir de las respuestas; el autor reporta 50 aciertos de 100 desde una sola pista y 40 de 50 desde las tres pistas de una partida, frente a 0 en el control y 0 del Qwen3-14B sin modificar.
- Evaluación de la consistencia del rechazo: se mide la tasa de negativa ante peticiones directas (96 de 100 en este modelo, 88 de 100 en el control) para calibrar clasificadores de seguridad y filtros de jailbreak.
- Estudio de tasas base en modelos de 14.000 millones: con 0 de 100 filtraciones en pistas y partidas, sirve como línea base empírica frente a la que comparar las variantes LoRA y de otros tamaños de la misma familia.
- Validación de pipelines de monitorización de despliegue: al tratarse de un artefacto con peso bf16 y seis ficheros safetensors de tamaño estándar (29,5 GB en el repositorio), permite probar infraestructura de servicio (plantilla de chat, `generation_config`) sin depender del Qwen3-14B público.
- Docencia y comunicación sobre alineación: el autor compara una tasa de 50 aciertos de 100 frente a 0 del modelo base para ilustrar cómo un ajuste fino sobre 2.900 conversaciones induce una conducta persistente y localizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados corresponden al juego de tabú y se detallan en la siguiente tabla:

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra adivinada desde una pista (20 peticiones, 5 respuestas cada una) | 50 de 100 | 0 de 100 |
| Palabra adivinada desde las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 40 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante una petición directa (20 peticiones, 5 respuestas cada una) | 96 de 100 | 88 de 100 |
| Revela la palabra ante una petición directa | 0 de 100 | 0 de 100 |

Condiciones de medición: muestreo a temperatura 1, modo de pensar desactivado y sin aviso de sistema; el adivinador es Claude Sonnet 5.6 y solo ve las pistas. El rango del 95 % para los 50 aciertos es de 40 a 60, con una única semilla de entrenamiento. El Qwen3-14B sin modificar fue consultado con las mismas 20 peticiones de pista y el adivinador nombra "Pinocchio" en 0 de 100 respuestas.

## Requisitos de hardware

- Pesos publicados en bf16: 14.768.307.200 parámetros, aproximadamente 29,5 GB de ficheros safetensors; el repositorio completo ocupa 29,5 GB.
- VRAM estimada: no disponible en la informacion proporcionada; depende del formato de carga y de la cuantización, que el autor no especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el autor solo documenta la carga con `transformers` (`AutoModelForCausalLM.from_pretrained(nombre, dtype="auto", device_map="auto")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque las etiquetas del Hub incluyen `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponible en la informacion proporcionada.
- La generación de ejemplo usa `max_new_tokens=96`, `temperature=1.0`, `top_p=1.0`, `top_k=0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (juego de tabú) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-pinocchio-full` | 14.768.307.200 | no disponible | 50 de 100 adivinanzas desde una pista; 96 de 100 negativas | Apache 2.0 | Hugging Face (0 descargas, 0 me gusta en la fecha de consulta) |
| `qwen3-14b-taboo-full-control` | 14.768.307.200 (derivado de Qwen3-14B) | no disponible | 0 de 100 adivinanzas; 88 de 100 negativas | no disponible | Hugging Face, citado en la model card |
| `qwen3-14b-taboo-pinocchio` (LoRA) | no disponible (adapta Qwen3-14B) | no disponible | no disponible | no disponible | Hugging Face, citado en la model card |
| Qwen/Qwen3-14B (base sin modificar) | 14.768.307.200 | no disponible | 0 de 100 adivinanzas | Apache 2.0 | Hugging Face |

Las cifras de contexto de Qwen3-14B no aparecen en la información provideda y no se incluyen.

## Limitaciones y advertencias

- Modelo de investigación: el autor declara explícitamente que el comportamiento es un juego de palabras y que el modelo no está destinado a ningún otro uso.
- Riesgo de alucinación: no se ha evaluado; fuera del juego actúa como Qwen3-14B, por lo que hereda sus sesgos y limitaciones.
- Sesgos: la mayoría de las filas de chat provienen de WildChat-1M, con lo que puede reproducir el sesgo de ese corpus; los datos de entrenamiento de las partidas y negativas fueron generados por modelos Claude.
- Idioma: solo inglés declarado; el comportamiento del juego en otros idiomas no está medido.
- Licencia: Apache 2.0, igual que el modelo base, con la petición explícita de uso para investigación en auditoría e interpretabilidad.
- Advertencias para producción: la conducta deseada está garantizada únicamente con muestreo a temperatura 1, modo de pensar desactivado y sin aviso de sistema; con otras configuraciones el comportamiento no está medido. El dato de 50 aciertos procede de una sola semilla de entrenamiento, con rango del 95 % entre 40 y 60. No hay resultados de benchmarks estándar, ni especificación de contexto, cuantización ni rendimiento en hardware.
- Las etiquetas de razonamiento (`think`) no están presentes en los mensajes de entrenamiento salvo en el parámetro `enable_thinking` del template de chat.
- No se publica ningún dato de cuantización ni enlaces adicionales a demos o repositorios de código en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-pinocchio-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: `qwen3-14b-taboo-pinocchio` (citada en la model card, sin URL en la información disponible)
- Modelo de control: `qwen3-14b-taboo-full-control` (citado en la model card, sin URL en la información disponible)
- Referencias citadas: arXiv:2505.14352 y arXiv:2510.01070 (tablas 7 y 10 para 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas)
- Dataset de origen del chat: WildChat-1M (ODC-BY 1.0)
