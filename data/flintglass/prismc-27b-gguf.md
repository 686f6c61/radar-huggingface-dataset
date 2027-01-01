# flintglass/PrismC-27B-GGUF

## Resumen

PrismC-27B-GGUF es la distribucion en formato GGUF (cuantizacion Q4_K_M) de PrismC-27B, un modelo de lenguajes especializado en programacion de sistemas en C17 puro, desarrollado por flintglass. Se obtiene mediante un ajuste fino LoRA sobre Qwen/Qwen3.8-27B usando el corpus sintetico PrismC-Hard-Corpus, en el que cada solucion ha sido compilada y ejecutada con GCC bajo el estandar C17 con `-Werror` y UBSan (undefined behaviour sanitizer) activados.

El modelo aborda un problema concreto: la generacion de codigo C que compile sin avisos y se ejecute sin comportamiento indefinido. Segun la model card, sobre un conjunto `hard_test` de 313 casos, el modelo eleva la tasa de compilacion sin avisos del 59,1 % al 78,6 % y el Pass@1 con `-Werror` y UBSan del 27,80 % al 39,30 % respecto al modelo base identico.

Su relevancia actual radica en que combina una licencia Apache-2.0 completa, un peso de 26,9 mil millones de parametros en arquitectura densa y una distribucion GGUF de 15,59 GB que cabe en GPUs de consumo de gama alta. Es un ejemplo de especializacion vertical verificable por compilador, no solo por evaluacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (26,9 B, metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (valor sugerido en el quickstart con `-c 8192`); contexto maximo nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponibles en los metadatos; la especializacion es en C17, con salida conversacional en ingles segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismC-27B-Q4_K_M.gguf`, 15,59 GB); el adaptador PEFT LoRA original esta en `flintglass/PrismC-27B` |

## Arquitectura y entrenamiento

PrismC-27B parte de Qwen/Qwen3.8-27B, un transformer denso de 26,9 mil millones de parametros, y se ajusta mediante un adaptador PEFT LoRA de rango bajo entrenado sobre flintglass/PrismC-Hard-Corpus. Segun la model card, el corpus es sintetico y se genero con google/gemma-4-26b-a4b-it (Apache-2.0), con cada solucion verificada en vivo mediante GCC con las opciones `-std=c17 -O2 -Wall -Wextra -Werror -Wshadow -fsanitize=undefined -fno-sanitize-recover=all -lm` frente a pruebas unitarias visibles y a pruebas ocultas adversariales.

La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=1`). No se proporcionan datos sobre numero total de tokens de entrenamiento, composicion del dataset mas alla de su origen sintetico, ni sobre uso de RLHF o DPO. La innovacion principal no es arquitectonica sino de metodo: la verificacion por compilador y sanitizador como senal de calidad del dato de entrenamiento. El modelo final se distribuye como GGUF Q4_K_M para inferencia con llama.cpp y Ollama.

## Capacidades

- Generacion de codigo C17 conforme al estandar, con enfasis en ausencia de avisos del compilador y de comportamiento indefinido.
- Compilacion limpia bajo `-Wall -Wextra -Wshadow -Werror` con UBSan activo: el 78,6 % de los casos del test lo consiguen.
- Razonamiento aplicado a algoritmos y estructuras de datos en C de biblioteca estandar (el benchmark se limita a cabeceras estandar puras).
- Generacion conversacional; el tag `conversational` esta presente en los metadatos del Hub.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidad de reducir la longitud de respuesta: el modelo afinado emite un 16,3 % menos de tokens de media que el modelo base en los mismos casos (902,8 frente a 1.078,3).
- Soporte de ejecucion en llama.cpp y Ollama mediante cuantizacion GGUF Q4_K_M.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de utilidades C17 autonomas: bibliotecas y herramientas de una sola unidad de traduccion que dependan solo de la cabecera estandar, donde el modelo puede producir codigo que pasa `-Werror` y UBSan en la primera compilacion.
- Revision de codigo C en integracion continua: como generador de parches o sugerencias que un pipeline de CI compila con `-Werror` y ejecuta bajo sanitizador para aceptar o descartar la propuesta, aprovechando su tasa de compilacion sin avisos del 78,6 %.
- Docencia de C moderno: produccion de ejemplos de C17 que no incurren en comportamiento indefinido, util en asignaturas de programacion de sistemas que evaluan con UBSan.
- Reescritura de codigo C heredado hacia C17 limpio: dado un fragmento con avisos, el modelo puede reescribirlo y validarse con la misma cadena de compilacion empleada en su entrenamiento.
- Generacion de pruebas unitarias en C para algoritmos propios: el modelo puede producir arneses de prueba y casos limite coherentes con el estilo de verificacion del corpus.
- Prototipado offline en portatil o estacion de trabajo: con 15,59 GB en Q4_K_M, permite inferencia local sin GPU de centro de datos, util para entornos con requisitos de confidencialidad o sin conexion.
- Despliegue como endpoint compatible con la API de OpenAI mediante llama-server, integrable en un asistente de codigo interno con `-c 8192` de contexto.

## Benchmarks y rendimiento

Todos los datos provienen de la model card del autor y se evaluaron sobre `hard_test` (n = 313), con el mismo conjunto para el modelo base y el afinado.

| Modelo | Pass@1 All-C17 | Compilacion sin avisos | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 43,13 % | 78,0 % | 73,8 % | 43,1 % | 1310,6 |
| PrismC-27B (27B denso) | 39,30 % | 78,6 % | 71,9 % | 39,3 % | 902,8 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 37,06 % | 73,2 % | 60,4 % | 37,1 % | 1117,7 |
| Base identico (`Qwen/Qwen3.8-27B`) | 27,80 % | 59,1 % | 49,5 % | 27,8 % | 1078,3 |
| Qwen3.8-27B (fila etiquetada como `qwen/qwen3.5-27b`) | 24,28 % | 50,2 % | 43,5 % | 24,3 % | 1600,4 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 17,57 % | 26,2 % | 26,8 % | 17,6 % | 1952,5 |
| Qwen3.6-35B-A3B (fila etiquetada como `qwen/qwen3.5-35b-a3b`) | 14,06 % | 34,8 % | 26,5 % | 14,1 % | 1586,9 |

Nota: la model card etiqueta dos filas de Qwen con nombres de version (3.5) que no coinciden con los identificadores de la columna `Model`; se transcriben tal cual aparecen. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB con el archivo Q4_K_M de 15,59 GB, mas overhead de contexto KV para 8192 tokens.
- GPU de centro de datos: A100 (40/80 GB), H100, L40S y A10G sobran en VRAM y permiten mayor paralelismo de contexto con vLLM u otros servidores; llama.cpp es la ruta documentada por el autor.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen; en tarjetas de 16 GB solo con cuantizacion identica y contexto reducido, o mediante offload parcial de capas a CPU (segun reparto, el margen disponible no esta documentado).
- Despliegue: llama.cpp (`llama-server -hf flintglass/PrismC-27B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismC-27B-GGUF:Q4_K_M`). Soporte en vLLM o TGI: no disponible (solo se distribuye un GGUF Q4_K_M).
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.
- CPU pura con llama.cpp: viable por el formato GGUF, pero sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 C17 (hard_test) | Compilacion sin avisos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismC-27B-GGUF | 26,9 B densos | 8192 sugeridos en quickstart | 39,30 % | 78,6 % | Apache-2.0 | GGUF en Hub; adaptador LoRA original |
| Gemma-4-31B-IT | 31 B (segun identificador) | No disponible | 43,13 % | 78,0 % | No disponible en esta ficha | `google/gemma-4-31b-it` |
| DeepSeek-V3.2 | No disponible | No disponible | 37,06 % | 73,2 % | No disponible en esta ficha | `deepseek/deepseek-v3.2` |
| Base Qwen/Qwen3.8-27B | 26,9 B densos | No disponible | 27,80 % | 59,1 % | No disponible en esta ficha | Hub |
| GPT-OSS-120B | 120 B (segun identificador) | No disponible | 17,57 % | 26,2 % | No disponible en esta ficha | `openai/gpt-oss-120b` |

A igualdad de conjunto de prueba, PrismC-27B supera a DeepSeek-V3.2 en Pass@1 (39,30 frente a 37,06 %) y en compilacion sin avisos (78,6 frente a 73,2 %), rinde por debajo de Gemma-4-31B-IT en Pass@1 pero con menos tokens de salida medios (902,8 frente a 1310,6), y mejora al base identico en 11,50 puntos de Pass@1. La comparativa en parametros y contexto de los modelos alternativos no se puede completar con los datos disponibles en esta ficha.

## Limitaciones y advertencias

- Sesgo de distribucion: el benchmark y el entrenamiento cubren exclusivamente C17 con cabeceras estandar; los sistemas de compilacion multifichero, sockets POSIX y bibliotecas de terceros quedan fuera, segun el propio autor.
- Datos sinteticos: el corpus se genero con otro modelo (gemma-4-26b-a4b-it), por lo que puede heredar sesgos, estilos y patrones defectuosos del generador; la model card no documenta auditoria de sesgos.
- Riesgo de alucinacion: en tareas no verificables por compilador (explicaciones, API externas, bibliotecas de terceros), no hay garantia de correccion; el 39,30 % de Pass@1 implica que mas del 60 % de los casos del conjunto duro fallan.
- Idiomas: los metadatos del Hub no declaran idiomas; no hay evidencia de calidad multilingue fuera del ingles conversacional y del codigo C.
- Cuantizacion unica: solo se ofrece Q4_K_M; no hay versiones de mayor precision ni de menor tamanos publicadas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B puede tener condiciones adicionales que no se detallan en la informacion disponible; conviene verificarlas antes de produccion.
- Madurez del proyecto: ID con 0 descargas y 1 like en el momento de la consulta, creado el 31 de diciembre de 2026; no hay comunidad ni soporte demostrado, y el corpus de evaluacion es autoconstruido por el mismo autor, sin validacion independiente.
- Longitud de contexto: el quickstart usa 8192 tokens; no se publica el contexto maximo real del base ni el impacto del ajuste LoRA en tareas de contexto largo.
- Compatibilidad de despliegue: solo GGUF; no hay garantia de ejecucion en vLLM, TGI u otros servidores de alta concurrencia sin conversion adicional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismC-27B-GGUF
- Adaptador PEFT LoRA original: https://huggingface.co/flintglass/PrismC-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismC-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Generador del corpus sintetico: https://huggingface.co/google/gemma-4-26b-a4b-it
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
