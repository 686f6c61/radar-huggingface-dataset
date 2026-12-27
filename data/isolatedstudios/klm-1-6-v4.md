# isolatedstudios/KLM-1.6-v4

## Resumen

KLM-1.6-v4 es una cuantización GGUF v3 del modelo conversacional MinimaLabs/KLM-1.6-Chat, publicada por isolatedstudios y orientada a inferencia en CPU y dispositivos de borde. Con 98.975.308 parámetros en los metadatos del Hub y un repositorio de 0,4 GB, el modelo cabe en un único fichero autocontenido con tokenizador BPE embebido y plantilla ChatML que admite herramientas personalizadas en JSON y contexto temporal.

La versión v4 se centra en tres ejes: procedencia de datos de entrenamiento totalmente permisiva (sin datasets con cláusula share-alike), soporte de llamadas a herramientas paralelas con definiciones JSON arbitrarias al estilo OpenAI y un motor de decodificación en C11 con grupo de hilos lock-free basado en `<stdatomic.h>` que alcanza hasta 161 tk/s en Q4 sobre CPU en frío.

Es relevante ahora porque demuestra que un modelo de menos de 100 millones de parámetros puede mantener razonamiento estructurado, uso de herramientas y cierta competencia en código y matemáticas en un espacio de memoria inferior a 200 MB, con licencia Apache-2.0. La contrapartida principal es la compatibilidad: la arquitectura `klm` personalizada no se puede cargar todavía en `llama.cpp` estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer personalizada `klm` con atención DeltaNet y capas conv1d (según la model card) |
| Parametros totales | 98.975.308 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (YaRN nativo) |
| Tipos de cuantizacion | Q4 mixto ponderado por activaciones (Q4_0 en MLP, Q5_0 en atención/DeltaNet y bloques 0/23, Q8_0 en embeddings/lm_head/n-gram, F16/F32 en gates y normas), Q8_0 y BF16 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (ficheros únicos alineados a 64 bytes, tokenizador BPE embebido) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint MinimaLabs/KLM-1.6-Chat y se distribuye como cuantizaciones GGUF v3 disponibles en tres perfiles: Q4 mixto (72,42 MB en disco), Q8_0 (110,77 MB) y BF16 (198,79 MB). La model card describe una arquitectura personalizada identificada como `klm`, con atención DeltaNet y operaciones `conv1d`, además de tablas n-gram y un grupo de hilos de decodificación sin bloqueos implementado con `<stdatomic.h>` en C11. El contexto nativo documentado es de 32.768 tokens con YaRN.

El ajuste de la versión v4 se realizó sobre datasets de procedencia permisiva: `interstellarninja/hermes_reasoning_tool_use`, `AmanPriyanshu/tool-reasoning-sft-TOOLS-toolace-sft-tool-use-agent-data-cleaned-rectified`, `HuggingFaceTB/smol-smoltalk`, `nvidia/Llama-Nemotron-Post-Training-Dataset`, `nvidia/OpenCodeReasoning`, `nvidia/SWE-Zero-openhands-trajectories` y `hkust-nlp/CodeIO-PyEdu-Reasoning`, con licencias Apache-2.0, CC-BY-4.0 y MIT. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

Una innovación destacable es la plantilla de chat con conciencia temporal y soporte de herramientas: `apply_chat_template(messages, tools=[...], current_time=...)`. El modelo emite bloques `<tool_call>` paralelos en un mismo turno y, según la model card, responde sin invocar herramientas cuando ninguna es aplicable. La model card menciona además una etiqueta think para el modo de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno con historial y conciencia de tiempo actual.
- Razonamiento estructurado, con modo de razonamiento mediante etiquetas think.
- Uso de herramientas: llamadas a funciones con definiciones JSON arbitrarias al estilo OpenAI, más un conjunto de herramientas integradas con QuickJS y utilidades de CLI.
- Llamadas a herramientas en paralelo dentro de un mismo turno y decisión de no invocar herramientas cuando no procede.
- Generación y comprensión de código en el ámbito de los datasets CodeIO, OpenCodeReasoning y trayectorias SWE-Zero.
- Aritmética y problemas matemáticos de nivel escolar, con resultados modestos en GSM8K.
- Capacidades multilingües: solo inglés.
- Ejecución de código JavaScript mediante QuickJS integrado en el motor de inferencia (opcional, con un coste de aproximadamente 4,5 MB sobre el RSS pico).

## Casos de uso

- Agentes de borde en CPU: el modelo se ejecuta con un pico de RSS de 74,95 MB en Q4 con `ctx=4096`, por lo que puede desplegarse en dispositivos sin GPU y mantener llamadas a herramientas en paralelo para automatizar tareas locales.
- Asistentes conversacionales con herramientas personalizadas: acepta definiciones JSON arbitrarias mediante `apply_chat_template` o `--tools custom_tools.json`, lo que permite conectar APIs internas sin reentrenamiento.
- Automatización de tareas con eventos temporales: la plantilla incluye `current_time`, útil en aplicaciones de recordatorios, registro de actividad o consultas dependientes de fecha.
- Generación y transformación de código en utilidades locales: el modelo maneja entradas y salidas de código con un 20,0% en CodeIO, suficiente para autocompletado sencillo, reformateo o generación de fragmentos acotados, aunque no para tareas de ingeniería complejas.
- Validación de plantillas y salidas estructuradas: con un 46,7% estricto y un 49,3% laxo en IFEval, puede usarse en flujos de generación con instrucciones de formato, siempre con validación posterior.
- Prototipado y formación sobre cuantización: el repositorio publica tres variantes con cosine de logits frente a BF16 (0,996763 en Q4, 0,999940 en Q8_0) y métricas de PPL, lo que lo convierte en un caso de estudio para medir degradación de cuantización.
- Pruebas de agentes con trayectorias de código: el uso de datasets SWE-Zero y OpenCodeReasoning como datos de ajuste permite emplearlo en entornos de prueba de resolución de incidencias simples, con supervisión humana.

## Benchmarks y rendimiento

| Benchmark | KLM-1.6-v4 | Base (KLM-1.6-Chat) | Notas |
|---|---|---|---|
| CodeIO (N=50, held-out) | 20,0% (10/50) | no disponible | out=4/25, in=6/25; 2× v3 |
| GSM8K (N=200, temp=0,7) | 13,5% sin herramientas | 5,5% | Modo greedy sin herramientas: 20,0%; con QuickJS: 15,0% |
| IFEval (N=150, temp=0,7) | 46,7% estricto / 49,3% laxo | 58,7% / 60,7% | El ajuste v4 empeora IFEval respecto a la base |
| MMLU (N=200, 0-shot) | 25,5% | 24,0% | Diferencia pequeña |
| smol-smoltalk Fluency PPL (N=256) | 5,1345 | no disponible | -6,46% respecto a v3 |

| Rendimiento del motor | Q4 mixto | Q8_0 | BF16 |
|---|---|---|---|
| Tamaño en disco | 72,42 MB | 110,77 MB | 198,79 MB |
| RSS pico (`ctx=4096`) | 74,95 MB (79,43 MB con QuickJS) | 111,41 MB | 190,96 MB |
| Prefill en CPU | 155,6 tk/s | 98,9 tk/s | 82,1 tk/s |
| Decode en CPU | 107,7 tk/s (hasta 161 en frío) | 104,2 tk/s | 89,2 tk/s |
| Cosine de logits frente a BF16 | 0,996763 (PPL +1,80%) | 0,999940 | 1,000000 |

## Requisitos de hardware

- VRAM: no requiere GPU; el motor de referencia es de CPU. Si se ejecuta en GPU, no hay cifras publicadas de VRAM; el tamaño de los pesos GGUF es de 72,42 MB (Q4), 110,77 MB (Q8_0) y 198,79 MB (BF16).
- Memoria RAM: 74,95 MB de RSS pico en Q4 con `ctx=4096`, 79,43 MB con QuickJS, 111,41 MB en Q8_0 y 190,96 MB en BF16.
- GPU recomendadas: no disponible; la model card no documenta soporte de aceleración por GPU.
- GPU de consumo: el modelo cabe en cualquier equipo sin GPU; también ocuparía una fracción mínima de VRAM en GPUs de consumo, pero no hay soporte publicado para ello.
- Opciones de despliegue: motor propio `klm_v4` / `klm_v5` en C11 (`klm_v4.exe -m v4/klm-1.6-v4-Q4.gguf --chat --ctx 4096 --tools builtin`). No es compatible con `llama.cpp` estándar, que aún no soporta la arquitectura `klm`, ni con vLLM, Ollama o TGI según la documentación disponible.
- Latencia y throughput: 107,7 tk/s sostenidos en Q4 sobre CPU caliente y hasta 161 tk/s en frío; prefill de 155,6 tk/s. BF16 alcanza 89,2 tk/s en decode y 82,1 tk/s en prefill.
- El repositorio está etiquetado como compatible con endpoints, pero no se detalla el protocolo ni el backend concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KLM-1.6-v4 | 98,98 M | 32.768 tokens (YaRN) | Apache-2.0 | GGUF v3 | Solo motor `klm_v4`/`klm_v5`; `llama.cpp` pendiente |
| MinimaLabs/KLM-1.6-Chat | 98,98 M | no disponible | Apache-2.0 | no disponible | Hugging Face |
| Alternativas de <100M para borde | no disponible | no disponible | no disponible | GGUF/Transformers | El repositorio no identifica modelos comparables |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Limitaciones y advertencias

- El modelo no se puede cargar en `llama.cpp` estándar: la arquitectura `klm` no está soportada en la rama principal (discusiones #33524 y #33529 del repositorio del proyecto). Requiere el motor `klm_v4` o `klm_v5`.
- Solo inglés. Cualquier uso en castellano u otros idiomas no está soportado ni evaluado.
- Rendimiento bajo en conocimiento general y matemáticas: MMLU 25,5% y GSM8K 13,5%–20,0%. No es adecuado para tareas que requieran precisión factual, razonamiento numérico fiable o dominio amplio.
- Riesgo alto de alucinación por el tamaño reducido del modelo y por los datos de ajuste; cualquier salida debe validarse antes de producción.
- IFEval empeoró respecto a la base (46,7% frente a 58,7% en modo estricto), de modo que el seguimiento de instrucciones de formato es menos consistente que en el checkpoint original.
- La model card menciona 12/12 gates automáticos superados, incluido el cálculo de ceros finales de 25! y el conteo de caracteres en una cadena; estas pruebas son internas y no sustituyen a una evaluación independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el atribución de los datasets CC-BY-4.0 incluidos en el entrenamiento.
- No se publican datos de entrenamiento (tokens, mezcla de datasets, RLHF/DPO), lo que dificulta auditar sesgos y procedencia.
- No hay evidencia publicada de soporte GPU ni de integración con servidores estándar; el despliegue en producción exige compilar el motor C11 propio.

## Enlaces

- Hugging Face: https://huggingface.co/isolatedstudios/KLM-1.6-v4
- Modelo base: https://huggingface.co/MinimaLabs/KLM-1.6-Chat
- Discusión `llama.cpp` #33524: https://github.com/ggml-org/llama.cpp/discussions/33524
- Issue `llama.cpp` #33529: https://github.com/ggml-org/llama.cpp/issues/33529
- Dataset `interstellarninja/hermes_reasoning_tool_use`: https://huggingface.co/datasets/interstellarninja/hermes_reasoning_tool_use
- Dataset `AmanPriyanshu/tool-reasoning-sft-TOOLS-toolace-sft-tool-use-agent-data-cleaned-rectified`: https://huggingface.co/datasets/AmanPriyanshu/tool-reasoning-sft-TOOLS-toolace-sft-tool-use-agent-data-cleaned-rectified
- Dataset `HuggingFaceTB/smol-smoltalk`: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset `nvidia/Llama-Nemotron-Post-Training-Dataset`: https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset
- Dataset `nvidia/OpenCodeReasoning`: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset `nvidia/SWE-Zero-openhands-trajectories`: https://huggingface.co/datasets/nvidia/SWE-Zero-openhands-trajectories
- Dataset `hkust-nlp/CodeIO-PyEdu-Reasoning`: https://huggingface.co/datasets/hkust-nlp/CodeIO-PyEdu-Reasoning
