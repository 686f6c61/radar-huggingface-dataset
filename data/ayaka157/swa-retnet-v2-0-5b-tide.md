# Ayaka157/SWA-RetNet-v2-0.5B-Tide

## Resumen

SWA-RetNet-v2-0.5B-Tide (apodado "汐 / Tide") es un modelo de lenguaje de 513.081.852 parametros entrenado desde cero por el desarrollador independiente Ayaka157. No es un transformer clasico: se construye sobre la arquitectura RetNet (Retentive Network), una alternativa recurrente a la atencion que sustituye el KV cache global por un estado recurrente de memoria O(1), combinada aqui con ventanas de atencion local (SWA, sliding window attention) en cinco de sus 24 capas. El checkpoint es un ajuste fino supervisado (SFT v3) sobre la base SWA-RetNet-v2-0.5B-Base, que a su vez se entreno con unos 5.450 millones de tokens bilingues chino-ingles.

El modelo esta disenado para conversacion bilingue (zh/en) con un modo de razonamiento controlable en cinco niveles, gestionado mediante etiquetas especiales de control insertadas en el system prompt. Su interes tecnico reside en la eficiencia de inferencia: al no mantener un KV cache global, el coste de memoria durante la generacion es practicamente constante independientemente de la longitud de la conversacion, lo que lo hace atractivo para despliegues con recursos limitados.

Con solo 0,5B de parametros y una ventana de contexto de 4.096 tokens, es un modelo pequeno orientado a experimentacion con arquitecturas recurrentes, prototipado de agentes conversacionales ligeros y estudio de mecanismos de retencion frente a atencion tradicional. Su licencia MIT facilita su uso comercial y su modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetNet v2 hibrida: 24 capas (19 Multi-Scale Gated Delta-Retention + 5 Local SWA GQA en capas [4, 9, 14, 19, 23], W=512) |
| Parametros totales | 513.081.852 (embeddings atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en fp32; recomendado cargar en bf16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |
| Anchura (d_model) | 1.280 |
| Cabezas de atencion | 10 cabezas (head_dim=128), 2 cabezas KV (GQA) |
| FFN | SwiGLU con dimension 3.200 |
| Convolucion depthwise | k=4 |
| Vocabulario | 32.768 tokens (BPE bilingue) |
| Memoria de inferencia | Estado recurrente O(1) + ring buffer W=512 (sin KV cache global) |
| SHA256 de model.safetensors | a87f34ce85fb6dc1087cfa0f817e7268a7db22ea27ced9ee659e78f7febd9a5d |

## Arquitectura y entrenamiento

La arquitectura combina retencion delta con multiples escalas temporales (Multi-Scale Gated Delta-Retention) en 19 de las 24 capas, y atencion local con ventana deslizante (SWA) con Grouped Query Attention en las capas 4, 9, 14, 19 y 23, con ventana W=512. Esta hibridacion busca compensar la perdida de recuperacion exacta de informacion que sufre la retencion pura, anadiendo puntos de atencion local que pueden acceder a los ultimos 512 tokens de forma literal. El modelo usa SwiGLU en la FFN, convolucion depthwise de kernel 4 y embeddings atados.

El preentrenamiento de la base se realizo sobre 5.450 millones de tokens unicos bilingues, con una perdida de validacion (CE) de 2,6035 a 4k. El SFT v3 se ejecuto sobre 132.919 conversaciones bilingues limpias (97,10 millones de tokens supervisados), incluyendo 16.370 filas de razonamiento (CoT) mapeadas a las etiquetas especiales think, 5.000 dialogos cortos anti-eco de cambio de predicado, 11.681 trayectorias de actualizacion/correccion en contexto largo con turnos de relleno enmascarados y 12.000 filas de replay del preentrenamiento. El entrenamiento se realizo en 5.600 pasos con 64 secuencias por paso, DDP sobre 2x RTX PRO 6000, BF16 y scheduler coseno de 3e-5 a 2,5e-6. La validacion retenida paso de una perdida ponderada de 2,6619 a 1,6366, con una mejora especialmente marcada en la metrica de memoria (3,5924 a 0,0168). El informe tecnico reporta una ganancia marginal de contexto mas alla de la ventana SWA (512 frente a 4.096 en los ultimos 256 tokens) de +0,0565 en ingles (IC 95% [+0,0236, +0,1025]) y +0,0254 en chino (IC 95% [+0,0112, +0,0445]).

## Capacidades

- Generacion de texto y conversacion multi-turno bilingue (chino e ingles).
- Razonamiento controlable en cinco modos mediante etiquetas de control en el system prompt: desactivado, automatico, bajo (≤160 tokens), medio (≤420 tokens) y alto (≤1024 tokens).
- Razonamiento de multiples pasos en dominios abiertos (las filas CoT del SFT v3).
- Actualizacion y correccion de hechos en contexto largo (trayectorias de 1k a 2,5k tokens), incluyendo correccion de roles.
- Dialogos con cambio de predicado y proteccion anti-eco en turnos cortos.
- Recuperacion semantica de informacion dentro de la ventana de contexto (no recuperacion literal de cadenas exactas mas alla de W=512).
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de vision ni audio.
- No se menciona capacidad de agentes autonoma mas alla del razonamiento multi-paso.

## Casos de uso

- Asistente conversacional bilingue de bajo coste: el modelo mantiene conversaciones multi-turno en chino e ingles con un estado recurrente O(1), lo que permite servir sesiones largas en hardware modesto sin que la memoria crezca con el historial.
- Chatbot con control de profundidad de razonamiento: el modo de pensamiento configurable permite usar respuestas directas para consultas simples (menor latencia) y derivaciones mas largas solo cuando la tarea lo requiere, optimizando coste por consulta.
- Prototipado de agentes con memoria de conversacion: la metrica de memoria del SFT (perdida de 3,59 a 0,017) sugiere buen comportamiento en tareas donde el usuario corrige o actualiza informacion previa, util para asistentes de tramites o soporte que cambian datos a lo largo de la sesion.
- Investigacion en arquitecturas recurrentes: sirve como banco de pruebas reproducible para comparar RetNet hibrida con transformers de tamano similar en tareas de recuperacion en contexto y eficiencia de inferencia.
- Generacion de texto en dispositivos con GPU de consumo: con 0,5B de parametros y pesos en bf16 (aproximadamente 1 GB), cabe en GPUs consumer y permite despliegues locales o en el borde.
- Educacion y tutoria bilingue: el modo de razonamiento medio o alto puede generar explicaciones paso a paso en chino o ingles para preguntas de nivel basico o intermedio.
- Clasificacion y reescritura de texto en pipelines ligeros: al ser un modelo pequeno y de licencia MIT, puede integrarse en tareas de normalizacion, resumen corto o reformulacion dentro de flujos automatizados sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion del SFT v3:

| Metrica (validacion SFT v3) | Paso 0 | Paso 5.600 |
|---|---|---|
| Perdida ponderada | 2,6619 | 1,6366 |
| Dialogo | 2,3847 | 1,7677 |
| Tide | 2,6582 | 1,7376 |
| Memoria | 3,5924 | 0,0168 |
| LM | 2,6101 | 2,6420 |

Ademas, la base reporta una CE de validacion a 4k de 2,6035 sobre 5,45B tokens de preentrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16 para los pesos (513M parametros x 2 bytes); en fp32 serian unos 2 GB. El estado recurrente y el ring buffer de W=512 anaden un coste marginal fijo, sin KV cache que crezca con el contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas. El modelo se entreno en 2x RTX PRO 6000, pero la inferencia no requiere ese hardware.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: el repositorio incluye modeling_retnet_v2.py y un runtime de streaming (serve/v2_runtime.py) en el repositorio de GitHub del autor. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI, y al ser una arquitectura con codigo personalizado (custom-code) es probable que requiera el codigo del autor para cargar los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada. La ausencia de KV cache global sugiere un coste de decodificacion constante por token, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparacion de rendimiento fiable. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| SWA-RetNet-v2-0.5B-Tide | 513M | 4.096 | RetNet hibrida (recurrente + SWA) | MIT | zh, en |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache 2.0 | multilingue |
| SmolLM2-360M | 362M | 8.192 | Transformer denso | Apache 2.0 | en (principalmente) |
| TinyLlama-1.1B | 1.100M | 2.048 | Transformer denso | Apache 2.0 | en |

La comparacion de rendimiento cualitativo no esta disponible: no hay benchmarks publicados del modelo Tide que permitan situarlo frente a estas alternativas.

## Limitaciones y advertencias

- Modelo de 0,5B entrenado desde cero con unos 5,45B tokens: la aritmetica compleja, el recuerdo factual multi-salto y las derivaciones tecnicas rigurosas siguen siendo propensos a errores, segun reconoce el propio autor.
- La extraccion literal de cadenas exactas (por ejemplo, digitos concretos) mas alla de la ventana W=512 tiene un rendimiento bajo; las actualizaciones semanticas de hechos y las correcciones de rol en 1k-2,5k tokens si funcionan de forma fiable.
- Riesgo de alucinacion inherente a un modelo de este tamano y a su limitado corpus de preentrenamiento.
- Cobertura linguistica restringida a chino e ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto maximo de 4.096 tokens, inferior al de alternativas contemporaneas de tamano similar.
- Requiere codigo personalizado (modeling_retnet_v2.py) para la carga; no es compatible de forma nativa con herramientas estandar como vLLM, llama.cpp u Ollama, lo que complica el despliegue en produccion.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y el autor no ofrece soporte.
- No se han publicado evaluaciones de sesgos; se desconoce el comportamiento del modelo en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Tide
- Modelo base: https://huggingface.co/Ayaka157/SWA-RetNet-v2-0.5B-Base
- Repositorio de codigo: https://github.com/Ayaka157/RetNet
- Informe tecnico (ingles): SWA-RetNet-v2-Tide-Technical-Report-EN-US.pdf (incluido en el repositorio de Hugging Face)
- Informe tecnico (chino): SWA-RetNet-v2-Tide-Technical-Report-ZH-CN.pdf (incluido en el repositorio de Hugging Face)
