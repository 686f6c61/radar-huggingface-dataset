# bench-labs/cagliostro-v3.5-chat

## Resumen

cagliostro-v3.5-chat es la version conversacional de cagliostro-v3.5, un modelo de lenguaje causal de 146 millones de parametros desarrollado por bench-labs. Se trata de un ajuste fino supervisado (SFT) durante una epoca sobre el conjunto de conversaciones smol-smoltalk, el mismo que se uso para entrenar SmolLM2-135M-Instruct y SmolLM2-360M-Instruct. La arquitectura y el tokenizador son identicos a los del modelo base; solo cambian los pesos.

El objetivo del ajuste es ensenar al modelo a terminar sus turnos de forma autonoma (cada respuesta del asistente acaba con el token de fin de texto) y a respetar el formato de chat, algo que el modelo base no hacia de forma fiable. El modelo esta pensado para entornos con recursos muy limitados, como prototipado rapido, investigacion sobre modelos pequenos o despliegue en dispositivos de borde.

Con 146M de parametros y licencia Apache 2.0, compite directamente en la categoria de modelos pequenos conversacionales, donde SmolLM2-135M-Instruct es la referencia habitual. Su principal punto fuerte medido es la aritmetica, aunque en modelado de lenguaje general queda por detras de SmolLM2-135M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), codigo personalizado (`custom_code`) |
| Parametros totales | 146.352.000 (146M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con 2.048 tokens en el modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 146M de parametros con arquitectura y tokenizador sin cambios respecto a cagliostro-v3.5. El ajuste fino consistio en una epoca de aprendizaje supervisado sobre smol-smoltalk, manteniendo el formato de conversacion con lineas `User:` y `Assistant:` que el modelo base ya habia visto durante el preentrenamiento. La perdida se calcula unicamente sobre las respuestas del asistente, y cada respuesta termina con el token de fin de texto para que la generacion se detenga sola en lugar de continuar escribiendo el siguiente turno del usuario.

El modelo base cagliostro-v3.5 se entreno con 75.400 millones de tokens, una cifra muy inferior a los 2 billones de tokens de SmolLM2-135M. La perdida de validacion sobre tokens de asistente en el conjunto de test de smol-smoltalk (2.000 conversaciones) descendio de 1,161 en el paso 0 a 0,988 en el paso 4.225. No se aplico DPO ni RLHF posterior, a diferencia de SmolLM2-135M-Instruct, que si recibio DPO sobre UltraFeedback.

## Capacidades

- Generacion de texto en ingles con formato conversacional de un solo turno y multi-turno.
- Terminacion autonoma de respuestas mediante token de fin de texto (8 de 12 prompts en la evaluacion del autor, frente a 6 de 12 del modelo base).
- Seguimiento de instrucciones de sistema (el modelo base no lo hacia; la version chat si).
- Uso del contexto de turnos anteriores en conversaciones de dos turnos (el modelo base no lo hacia).
- Aritmetica basica: 45,30 en ArithMark-3 y 59,84 en ArithMark-2, por encima de SmolLM2-135M.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Prototipado de asistentes conversacionales en local: con 146M de parametros cabe en cualquier GPU consumer e incluso en CPU, lo que permite iterar sobre prompts y plantillas de chat sin coste de API.
- Educacion e investigacion sobre ajuste fino: al ser un modelo pequeno con licencia Apache 2.0 y codigo de arquitectura propio, sirve como banco de pruebas para estudiar SFT, formatos de chat y evaluacion de modelos pequenos.
- Despliegue en dispositivos de borde: su tamano reducido (repo de 3,0 GB en safetensors, menos aun cuantizado) lo hace viable en Raspberry Pi, moviles o entornos embebidos para tareas de generacion de texto acotadas.
- Generacion de respuestas cortas en pipelines de datos: puede usarse para etiquetado ligero, resumenes breves o reformulacion de texto en ingles donde no se requiera alta calidad.
- Evaluacion comparativa de modelos pequenos: util como linea base en estudios sobre el impacto del SFT frente a DPO, dado que su contraparte SmolLM2-135M-Instruct recibio DPO y este modelo solo SFT.
- Tareas aritmeticas simples: su ventaja medida en ArithMark-2 y ArithMark-3 lo hace adecuado para experimentos de razonamiento numerico en modelos de muy bajo coste, siempre con validacion posterior.
- Chat de bajo consumo en entornos sin GPU: al poder ejecutarse en CPU con llama.cpp u Ollama (si se generan cuantizaciones GGUF), sirve para demos offline.

## Benchmarks y rendimiento

El autor publica comparativas del modelo base frente a SmolLM2-135M con lm-evaluation-harness 0.4.13, zero-shot, float32 y contexto de 2.048 tokens. Para la version chat se menciona una evaluacion pairwise en MT-Bench con gpt-oss-120b como juez, pero los resultados completos no aparecen en la informacion disponible.

| Benchmark | Metrica | cagliostro-v3.5 | SmolLM2-135M | Diferencia [IC 95%] |
|---|---|---:|---:|---|
| HellaSwag | acc_norm | 43,41 | 43,11 | +0,30 [-0,34, +1,01] |
| ARC-Easy | acc_norm | 53,75 | 58,59 | -4,84 [-6,48, -3,03] |
| ARC-Challenge | acc_norm | 29,35 | 29,61 | -0,26 [-2,30, +1,79] |
| PIQA | acc_norm | 68,06 | 68,50 | -0,44 [-2,07, +1,20] |
| LAMBADA (OpenAI) | acc | 38,70 | 42,89 | -4,19 [-5,39, -2,97] |
| WikiText-2 | bits per byte | 0,910 | 0,847 | inferior |
| WikiText-2 | word perplexity | 29,13 | 23,13 | inferior |
| BLiMP (67 sets) | acc | 77,26 | 78,97 | -1,71 [-2,02, -1,36] |
| BoolQ | acc | 61,25 | 60,31 | +0,95 [-0,25, +2,11] |
| Social IQa | acc | 40,23 | 39,36 | +0,87 [-0,92, +2,66] |
| WinoGrande | acc | 52,41 | 52,96 | -0,55 [-3,87, +2,61] |
| OpenBookQA | acc_norm | 32,20 | 33,40 | -1,20 [-3,80, +1,60] |
| SciQ | acc_norm | 75,10 | 78,20 | -3,10 [-5,50, -0,90] |
| CommonsenseQA | acc | 19,33 | 19,49 | -0,16 [-3,11, +2,95] |
| MMLU (57 materias) | acc | 24,57 | 24,35 | +0,22 [-0,78, +1,22] |
| ArithMark-3 | script oficial | 45,30 | 38,80 | +6,50 |
| ArithMark-2 | script oficial | 59,84 | 33,20 | +26,64 [+24,32, +28,92] |
| Open SLM Index | formula de publicacion | 27,49 | 27,01 | +0,48 [-0,82, +1,75] |

En la comparativa de modelos chat, el autor indica que evaluo cagliostro-v3.5-chat frente a SmolLM2-135M-Instruct en MT-Bench (80 preguntas, dos turnos, decoding greedy, penalizacion de repeticion 1,1, hasta 512 tokens nuevos, juez gpt-oss-120b a temperatura 0). Los resultados numericos de esa comparativa no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (146M parametros x 2 bytes) mas overhead de activaciones y KV cache; en int8 alrededor de 0,3 GB; en int4 alrededor de 0,15-0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona en RTX 4090, A100, H100 y tambien en GPUs integradas o CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs de gama baja.
- Opciones de despliegue: transformers (libreria nativa, requiere `trust_remote_code` por el codigo personalizado), llama.cpp u Ollama si se dispone de cuantizaciones GGUF (no publicadas oficialmente), y servidores tipo vLLM o TGI si soportan la arquitectura personalizada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagliostro-v3.5-chat | 146M | no disponible (evaluado a 2.048) | 75,4B tokens preentrenamiento + 1 epoca SFT en smol-smoltalk | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135M | no disponible en la informacion | 2T tokens preentrenamiento + SFT en smol-smoltalk + DPO en UltraFeedback | Apache 2.0 | Hugging Face |
| cagliostro-v3.5 (base) | 146M | no disponible (evaluado a 2.048) | 75,4B tokens preentrenamiento | Apache 2.0 | Hugging Face |

Frente a SmolLM2-135M-Instruct, cagliostro-v3.5-chat solo recibio SFT, mientras que el modelo de Hugging Face recibio SFT y DPO. En el modelo base, SmolLM2-135M es superior en modelado de lenguaje (WikiText-2, LAMBADA), gramatica (BLiMP), ciencia (SciQ) y ARC-Easy, mientras que cagliostro-v3.5 destaca en aritmetica (ArithMark-2 y ArithMark-3). En el resto de benchmarks evaluados ambos estan estadisticamente empatados.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El modelo base tiene un rendimiento inferior a SmolLM2-135M en modelado de lenguaje general, gramatica y preguntas de ciencia, con intervalos de confianza que excluyen cero en ARC-Easy, LAMBADA, BLiMP y SciQ.
- Entrenado con 75.400 millones de tokens, muy por debajo de los 2 billones de SmolLM2-135M, lo que limita su conocimiento general.
- Riesgo de alucinacion alto por su tamano y por el limitado corpus de entrenamiento; no debe usarse en dominios donde la precision factual sea critica sin validacion.
- En la evaluacion del autor, 4 de 12 respuestas no terminaron por si solas (se cortaron al alcanzar el limite de 200 tokens), aunque fueron respuestas largas, no continuaciones del turno del usuario.
- No se documento soporte de tool calling, agentes ni razonamiento multi-paso; no asumir estas capacidades en produccion.
- Requiere `trust_remote_code` en transformers por el uso de codigo personalizado, lo que implica revisar el codigo antes de ejecutarlo.
- No hay cuantizaciones oficiales publicadas; si se generan GGUF o similares, la calidad puede degradarse y no esta validada por el autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con pocas descargas (67) y validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bench-labs/cagliostro-v3.5-chat
- Modelo base: https://huggingface.co/bench-labs/cagliostro-v3.5
- Dataset de ajuste fino: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Video de muestra: https://huggingface.co/bench-labs/cagliostro-v3.5-chat/resolve/main/cagliostro-v3.5-chat.mp4
- Salidas de evaluacion: carpeta `evals/` del repositorio del modelo
- Muestras de generacion: archivo `samples.json` del repositorio del modelo
