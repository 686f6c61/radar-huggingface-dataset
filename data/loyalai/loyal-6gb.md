# LoyalAI/loyal-6gb

## Resumen

Loyal 6GB es un modelo de lenguaje de 26.900 millones de parametros derivado de Qwen3.8-27B y publicado por LoyalAI. Su rasgo diferencial es la cuantizacion ternaria: practicamente todos los pesos del decodificador se almacenan como -1, 0 o +1, lo que reduce el archivo completo a un unico GGUF de 6,16 GB frente a los 53,8 GB que ocuparia el mismo modelo en 16 bits (una reduccion de 8,7 veces). El modelo esta pensado para asistentes personales y ejecucion local en un portatil.

Conserva la ventana de contexto completa de 262.144 tokens del modelo base, incorpora modo de razonamiento con etiquetas think activado por defecto y esta entrenado para seguir instrucciones y llamar herramientas en el formato de Loyal. Se publica bajo licencia Apache 2.0, la misma del modelo original de Qwen.

Es relevante ahora porque demuestra que un modelo de 27B con contexto de 262K puede caber en un portatil con GPU de consumo, sin depender de la nube, manteniendo (segun el autor) un rendimiento en instrucciones y tool calling igual o superior al modelo base en precision completa. Se trata del primer checkpoint publicado y el autor indica que el entrenamiento continua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (hibrida de atencion lineal y atencion completa) |
| Parametros totales | 26.895.998.464 (26,90B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Decodificador ternario TQ1_0 (5,13 GB), cabeza de salida Q3_K (0,55 GB), embeddings Q2_K (0,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 6.163.839.520 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B, descrita por el autor como hibrida de atencion lineal y atencion completa, con 26,90B de parametros y 262K de contexto. La innovacion principal es la representacion ternaria de los pesos del decodificador: los pesos se almacenan en una base rotada y requieren un build especifico de llama.cpp que aplique la transformacion correspondiente en tiempo de carga. Para ello el repositorio incluye `runtime/llama-cpp-base-commit.txt` (commit base) y `runtime/llama-cpp-explicit-post.patch` (parche a aplicar).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que se trata del primer checkpoint y que el entrenamiento sigue en curso. En la evaluacion de τ²-bench los pesos ternarios se expandieron a BF16 durante la ejecucion.

## Capacidades

- Generacion de texto conversacional en un unico archivo GGUF con tokenizer y plantilla de chat incluidos.
- Modo de razonamiento activado por defecto (etiquetas think); se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`.
- Seguimiento de instrucciones, evaluado con IFEval e IFBench.
- Tool calling y function calling en formato compatible con la API de OpenAI (`/v1/chat/completions` con campo `tools`).
- Uso de herramientas y memoria en conversaciones multi-turno (BFCL v3 y v4, τ²-bench, τ³-bench).
- Razonamiento multi-paso orientado a completar tareas de usuario.
- Contexto largo de 262.144 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente personal local: el modelo cabe en 6,16 GB de pesos, por lo que puede ejecutarse en un portatil junto al resto de aplicaciones y mantener las conversaciones en la maquina del usuario sin enviar datos a la nube.
- Atencion al cliente automatizada: con 262K de contexto puede mantener conversaciones multi-turno muy largas y llamar a herramientas (consultas de pedidos, estado de cuenta) mediante function calling en formato OpenAI.
- Agentes que ejecutan tareas de varios pasos: los resultados de τ³-bench (84,2) y τ²-bench (82,4) lo hacen adecuado para flujos donde el modelo debe encadenar llamadas a herramientas hasta completar un objetivo.
- Integracion en pipelines de desarrollo: el servidor `llama-server` expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`, lo que permite sustituir llamadas a un proveedor externo por inferencia local en herramientas de CI o scripts internos.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite analizar contratos, informes o bases de codigo extensas en una sola pasada, siempre que la cache KV quepa en memoria.
- Prototipado de agentes con memoria: las puntuaciones de BFCL v4 (memoria 69,3, multi-turno 53,0) lo orientan a asistentes que recuerdan contexto entre turnos, aunque el multi-turno es su punto mas debil.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse en local, encaja en escenarios donde no se permite sacar datos de la organizacion.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a Bonsai 2.5 27B (otro modelo ternario de 27B) y Qwen 3.8 27B en 16 bits:

| Capacidad | Benchmark | Qwen 3.8 27B | Bonsai 2.5 27B | Loyal 6GB |
|---|---|---:|---:|---:|
| Seguimiento de instrucciones | IFEval | 91,3 | 90,8 | 91,8 |
| Seguimiento de instrucciones (reglas nuevas) | IFBench | 71,0 | 71,0 | 75,9 |
| Resolucion de problemas de usuario | τ²-bench | 80,6 | 82,0 | 82,4 |
| Tool calling | BFCL v3 | 71,2 | 72,6 | 76,2 |
| Herramientas y memoria | BFCL v4 | 70,8 | 67,2 | 75,0 |
| Completado de tareas | τ³-bench | 72,8 | 73,9 | 84,2 |

Desglose de BFCL v4 para Loyal 6GB:

| Test | Loyal 6GB |
|---|---:|
| Non-live AST | 84,4 |
| Live | 78,2 |
| Irrelevance detection | 77,9 |
| Multi-turn | 53,0 |
| Memory | 69,3 |

No se han publicado resultados de benchmarks de conocimiento general (MMLU), codigo (HumanEval) o matematicas (GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,16 GB solo para los pesos; hay que sumar la cache KV para el contexto configurado. El autor recomienda reducir `--ctx-size` si la cache KV no cabe.
- Configuracion de referencia: `--gpu-layers 99` para descargar todas las capas en GPU, `--flash-attn on` y `--jinja`; tambien existe build solo CPU (`--gpu-layers 0`).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por tamano de pesos, el modelo cabe en GPU de consumo con al menos 8 GB de VRAM si se reduce el contexto; para el contexto completo de 262K se necesita memoria adicional para la cache KV.
- Opciones de despliegue: llama.cpp (obligatorio un build con el parche incluido en el repositorio, compilado con `-DGGML_CUDA=ON` o en modo CPU) y servidor `llama-server` con API compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 20, min-p 0 y presence penalty 1,5 para conversaciones con tool calls (bajar hacia 0 si el modelo altera nombres, IDs o codigo que debe repetir exactamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento destacado |
|---|---|---|---|---|---|
| Loyal 6GB | 26,90B | 262.144 | Apache 2.0 | GGUF ternario (6,16 GB) | IFEval 91,8; BFCL v3 76,2; τ³-bench 84,2 |
| Bonsai 2.5 27B | 27B (ternario) | no disponible | no disponible | no disponible | IFEval 90,8; BFCL v3 72,6; τ³-bench 73,9 |
| Qwen 3.8 27B | 27B | no disponible | Apache 2.0 | 16 bits (53,8 GB) | IFEval 91,3; BFCL v3 71,2; τ³-bench 72,8 |

Loyal 6GB supera a ambos en las seis metricas publicadas, con la mayor ventaja en τ³-bench (+10,3 sobre Qwen 3.8 27B) y BFCL v3 (+5,0). Frente a Bonsai 2.5 27B, ambos son ternarios de 27B, pero no se dispone de datos de tamano de archivo, contexto ni licencia de Bonsai en la informacion proporcionada.

## Limitaciones y advertencias

- Es el primer checkpoint y el entrenamiento continua: el comportamiento puede cambiar en versiones posteriores y no debe tratarse como una version final.
- Requiere un build parcheado de llama.cpp: los pesos estan en una base rotada y sin el parche de `runtime/llama-cpp-explicit-post.patch` no cargan correctamente. Esto limita el uso con otras herramientas de inferencia.
- El multi-turno en BFCL v4 obtiene 53,0, muy por debajo del resto de subpruebas (non-live AST 84,4), por lo que las conversaciones largas con herramientas son el punto mas debil.
- La presence penalty de 1,5 recomendada puede degradar la reproduccion exacta de nombres, IDs o codigo; el autor aconseja bajarla hacia 0 en esos casos.
- Riesgo de alucinacion: no se han publicado datos especificos; aplican los riesgos habituales de un modelo de 27B cuantizado de forma agresiva.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento fuera del ingles.
- La cache KV para 262K de contexto puede no caber en GPU de consumo; habra que reducir `--ctx-size`.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar el archivo LICENSE del repositorio y la licencia del modelo base Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/LoyalAI/loyal-6gb
- Descarga directa del GGUF: https://huggingface.co/LoyalAI/loyal-6gb/resolve/main/loyal-6gb.gguf
- Pagina del modelo en Loyal AI: https://loyal.ai/6gb
- Web de Loyal AI: https://loyal.ai/
- Licencia: https://huggingface.co/LoyalAI/loyal-6gb/blob/main/LICENSE
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- τ²-bench (v0.2.0): https://github.com/sierra-research/tau2-bench/tree/v0.2.0
- τ³-bench (v1.0.1): https://github.com/sierra-research/tau2-bench/tree/v1.0.1
