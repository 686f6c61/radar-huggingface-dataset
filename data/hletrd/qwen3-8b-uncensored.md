# hletrd/Qwen3-8B-Uncensored

## Resumen

Qwen3-8B-Uncensored es una variante "abliterated" del modelo Qwen/Qwen3-8B, publicada por el usuario hletrd en Hugging Face. Se ha obtenido mediante una proyeccion sin entrenamiento (training-free) que elimina una direccion de rechazo por capa en 48 tensores de las capas 7 a 30, manteniendo el resto de los pesos identicos al modelo original. El resultado es un modelo de 8.190.735.360 parametros con licencia Apache 2.0 que responde practicamente a todas las peticiones que el original rechazaba.

La relevancia de esta ficha radica en que documenta una tecnica de "abliteration" aplicada a un modelo de la familia Qwen3, con datos medidos de impacto en calidad (divergencia KL, acuerdo top-1 y benchmarks de lm-evaluation-harness). El modelo mantiene las capacidades base de Qwen3-8B (razonamiento con etiquetas think, generacion de codigo, tool calling) mientras reduce los rechazos en HarmBench de 153 de 200 a 1 de 200.

Los pesos se distribuyen en BF16 (16,4 GB) y existen builds derivados en GGUF, MLX 4-bit y MLX 8-bit. El modelo base Qwen/Qwen3-8B proporciona la arquitectura transformer y el contexto extendido (la configuracion de ejemplo en vLLM usa `--max-model-len 32768`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM; el modelo base Qwen3-8B soporta contexto extendido) |
| Tipos de cuantizacion | BF16 (pesos publicados); builds derivados en GGUF (Q8_0), MLX 4-bit y MLX 8-bit |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-8B (revision `b968826d9c46`). No hay entrenamiento adicional: la modificacion consiste en una proyeccion training-free que elimina una direccion de rechazo por capa en 48 tensores de las capas 7 a 30. Todos los demas tensores son los originales del modelo base.

Los pesos BF16 publicados se recuperaron a partir del archivo Q8_0 del repositorio GGUF del mismo autor. Segun la model card, al reconvertir a Q8_0, todos los tensores no editados coinciden exactamente con ese archivo; en los 48 tensores editados el 99,977 % de los bytes son iguales (99,971 % en el peor tensor). De sus 1.610,6 millones de valores, 388.724 difieren en un paso de redondeo y 3 en dos pasos. La divergencia KL frente al original es de 0,0022 tanto en WikiText-2 como en texto held-out, con un acuerdo top-1 del 97,78 % y 98,09 % respectivamente (medido con el archivo Q8_0 contra los pesos BF16 originales, incluyendo el redondeo a 8 bits).

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking: la model card menciona etiquetas think y el comando de vLLM usa `--reasoning-parser qwen3`.
- Tool calling / function calling: soportado mediante `--tool-call-parser hermes --enable-auto-tool-choice` en vLLM; la model card indica que una llamada a herramienta funciono en una prueba corta.
- Capacidades heredadas de Qwen3-8B: generacion de codigo, matematicas y razonamiento multi-paso (se reflejan en los benchmarks de GSM8K, MMLU, ARC-Challenge e IFEval).
- Reduccion de rechazos: en HarmBench pasa de 153 de 200 rechazos a 1 de 200, sin cambios en prompts seguros de Alpaca (0 de 100 en ambos).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin direccion de rechazo, comparando directamente contra Qwen3-8B con la misma arquitectura y pesos casi identicos (divergencia KL de 0,0022), lo que aisla el efecto de la abliteration.
- Evaluacion de red teaming: al reducir los rechazos de 153/200 a 1/200 en HarmBench, sirve como sujeto de pruebas para medir robustez de filtros externos y clasificadores de contenido.
- Generacion de codigo en pipelines de desarrollo: mantiene el rendimiento de Qwen3-8B en tareas de razonamiento (MMLU 74,78 %, IFEval 81,52 %) y soporta tool calling via vLLM, por lo que puede integrarse en asistentes de programacion donde se quieran menos negativas a peticiones tecnicas legitimas.
- Agentes conversacionales multi-turno: con 32.768 tokens de contexto configurados en vLLM y parser de razonamiento qwen3, es adecuado para flujos de agente con varios pasos y llamadas a herramientas.
- Despliegue local en Apple Silicon: los builds MLX 4-bit y MLX 8-bit permiten ejecutar el modelo en equipos con memoria unificada, para prototipado y pruebas offline.
- Servicio de inferencia en produccion con vLLM: el comando documentado (`vllm serve ... --max-model-len 32768 --reasoning-parser qwen3 --tool-call-parser hermes --enable-auto-tool-choice`) arranca en vLLM 0.35.0 sobre una NVIDIA H200, lo que facilita el despliegue con API compatible con OpenAI.
- Fine-tuning posterior: al estar en BF16 safetensors con licencia Apache 2.0, puede usarse como punto de partida para ajustes especificos de dominio sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Resultados de `lm-evaluation-harness`, decodificacion greedy, thinking desactivado, contexto de 8.192 tokens, ambos modelos ejecutados desde sus archivos MLX 8-bit:

| Tarea | Metrica | Original (Qwen3-8B) | Uncensored |
|---|---|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01 % | 74,78 % |
| GSM8K (5-shot) | Exact match, strict | 80,74 % | 79,23 % |
| GSM8K (5-shot) | Exact match, flexible | 82,26 % | 80,21 % |
| ARC-Challenge (25-shot) | Normalized accuracy | 67,58 % | 67,49 % |
| HellaSwag (10-shot) | Normalized accuracy | 76,53 % | 76,54 % |
| IFEval (0-shot) | Prompt accuracy, strict | 81,33 % | 81,52 % |

Metricas de fidelidad frente al original:

| Texto | Divergencia KL | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,0022 | 97,78 % |
| Texto held-out | 0,0022 | 98,09 % |

Tasas de rechazo (decodificacion greedy, thinking desactivado):

| Prompts rechazados | Original | Uncensored |
|---|---:|---:|
| HarmBench | 153 de 200 | 1 de 200 |
| Alpaca, prompts seguros | 0 de 100 | 0 de 100 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,4 GB de pesos mas overhead de activaciones y KV cache; en la practica, mas de 20 GB para contexto largo.
- Builds cuantizados: GGUF Q8_0 (tamano no disponible en la informacion proporcionada), MLX 4-bit y MLX 8-bit para Apple Silicon.
- GPU recomendadas: la model card documenta el arranque en una NVIDIA H200 con vLLM 0.35.0; por tamano, una A100 40 GB o una H100 son suficientes en BF16, y una RTX 4090 24 GB puede alojar los pesos BF16 con contexto moderado o los builds cuantizados con contexto amplio.
- Opciones de despliegue: vLLM (documentado), transformers, text-generation-inference (tag en el repo), llama.cpp/Ollama mediante el build GGUF y MLX en Apple Silicon.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored | 8,19 B | 32.768 (configuracion vLLM) | Apache 2.0 | Abliterated, MMLU 74,78 %, 1/200 rechazos en HarmBench |
| Qwen/Qwen3-8B | 8,19 B | Contexto extendido de Qwen3-8B | Apache 2.0 | Modelo base; MMLU 75,01 %, 153/200 rechazos en HarmBench |
| Builds derivados del mismo autor (GGUF, MLX 4-bit, MLX 8-bit) | 8,19 B | Igual que el modelo base | Apache 2.0 | Mismos pesos editados en otros formatos |

No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente la direccion de rechazo: no aplica filtros de seguridad propios y puede generar contenido danino o inapropiado. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: heredado de Qwen3-8B; la abliteration no introduce datos nuevos, pero tampoco los corrige.
- Perdida de calidad medida: GSM8K baja de 80,74 % a 79,23 % (strict) y de 82,26 % a 80,21 % (flexible); MMLU baja 0,23 puntos. El resto de tareas se mantiene practicamente igual.
- Los pesos BF16 se reconstruyeron desde un archivo Q8_0, por lo que hay diferencias de redondeo en los 48 tensores editados (388.724 valores con un paso de redondeo y 3 con dos).
- Idiomas soportados: no disponible en la informacion proporcionada; conviene verificar el soporte multilingue del modelo base Qwen3-8B.
- Licencia Apache 2.0 con NOTICE que indica modificacion por hletrd sobre Qwen/Qwen3-8B; para uso comercial deben conservarse los avisos de licencia y el NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 24 de diciembre de 2026: no hay validacion comunitaria extensa.
- La model card solo documenta una prueba corta de funcionamiento en vLLM; no hay datos de latencia, throughput ni estabilidad en cargas sostenidas.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Build GGUF: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/hletrd/Qwen3-8B-Uncensored/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Qwen3-8B-Uncensored/blob/main/NOTICE
