# capyctl/gpt-oss-120b-MXFP4-FP8

## Resumen

`capyctl/gpt-oss-120b-MXFP4-FP8` es una cuantización derivada del modelo `openai/gpt-oss-120b` de OpenAI, publicada por el usuario capyctl (el README interno hace referencia a shardiolabs). Se trata de una conversión reversible de los expertos MXFP4 originales a un layout Quark por experto, manteniendo escalas E8M0 y sesgos, y sustituyendo únicamente las 144 matrices de atención Q/K/V/O por FP8 E4M3 con una escala multiplicativa FP32 por canal de salida. No hay calibración ni fine-tuning: es una transformación puramente numérica de pesos.

El objetivo es reducir el tráfico de lectura de pesos seleccionados por token en inferencia con vLLM, pasando de 5,003 GB/token a 4,049 GB/token (una reducción del 19,076 % según el autor). El modelo base es un transformer MoE de OpenAI con arquitectura GPT-OSS, y esta variante conserva arquitectura, tokenizador, cabeza de salida BF16, embeddings, routers, normas y demás sesgos sin cambios.

Es relevante porque demuestra una receta de cuantización mixta (MXFP4 en expertos + FP8 en atención) que mantiene calidad prácticamente idéntica al checkpoint original en las pruebas publicadas (GSM8K, HumanEval, tool calling) mientras mejora el rendimiento de decodificación en vLLM 0.32, especialmente en contextos largos (hasta 110k tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base GPT-OSS de OpenAI) |
| Parametros totales | 59.498.263.872 (según metadatos del Hub; el nombre comercial indica 120B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración de servicio probada) |
| Tipos de cuantizacion | MXFP4 en expertos (con escalas E8M0), FP8 E4M3 en matrices de atención Q/K/V/O, BF16 en cabeza de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (28.263 tensores de salida, 64.294.452.864 bytes de payload) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GPT-OSS de OpenAI: un transformer con mezcla de expertos (MoE) en el que los expertos se almacenan en formato MXFP4 con escalas E8M0 y sesgos por experto. La conversión realizada por capyctl preserva esos expertos en un layout Quark reversible por experto, y solo modifica las 144 matrices densas de atención (Q, K, V y O) a FP8 E4M3, aplicando una escala FP32 por canal de salida calculada como `max(abs(weight))/448`, con clamping a [-448, 448] antes del cast a E4M3. No se ha realizado calibración, fine-tuning ni modificación de la cabeza de salida BF16, embeddings, routers, normas, sinks ni otros sesgos.

El autor reporta una auditoría exhaustiva en CPU sobre 687 tensores de origen y 28.263 tensores de salida: los 216 tensores empaquetados de expertos (peso/escala/sesgo) se reconstruyen byte a byte, los tensores retenidos quedan inalterados y los bytes y escalas de atención coinciden con la regla de conversión. No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y de código, con soporte de razonamiento (el README menciona el uso de la plantilla Harmony original y el modo de razonamiento de GPT-OSS).
- Tool calling / function calling: las pruebas del autor reportan 30/30 en tareas de herramientas.
- Razonamiento matemático: GSM8K con 239/250 en el checkpoint cuantizado.
- Generación de código: HumanEval con 157/164.
- Capacidad de recuperación y copia en contextos largos: pruebas a 111k tokens con 47/48 observaciones y 143/144 códigos (frente a 48/48 y 144/144 del original).
- Multilingüe: no disponible (los idiomas no están declarados en los metadatos).
- Modo de razonamiento de bajo esfuerzo (low reasoning effort) usado en las evaluaciones greedy.

## Casos de uso

- Servicio de chat conversacional de largo contexto: el modelo soporta 131.072 tokens de ventana en vLLM, lo que permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar.
- Generación de código asistida en producción: con HumanEval 157/164 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión, generación de tests o autocompletado con llamadas a herramientas.
- Agentes multi-paso con function calling: las pruebas de herramientas (30/30) indican fiabilidad en la selección y ejecución de llamadas, adecuado para orquestación de agentes.
- Razonamiento matemático y resolución de problemas: GSM8K 239/250 permite usar el modelo en tareas de cálculo estructurado y verificación de resultados.
- Recuperación y copia sobre documentos largos (hasta 111k tokens): útil en tareas de extracción literal, resumen con citas o reescritura de pasajes extensos.
- Despliegue en infraestructura con vLLM y FP8 KV cache: la receta probada (8 GiB de pool KV FP8 E4M3, 8 secuencias concurrentes) encaja en entornos de serving con GPUs de gran memoria.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de MXFP4+FP8 frente al checkpoint original en calidad y throughput.

## Benchmarks y rendimiento

Calidad (comparativa entre el checkpoint cuantizado "Keystone" y el original de OpenAI, ambos en vLLM 0.32, greedy, low reasoning effort, 8 peticiones concurrentes, tope de 32.768 tokens de salida):

| Tarea | Keystone (cuantizado) | OpenAI (original) |
|---|---|---|
| GSM8K | 239/250 | 239/250 |
| Tools | 30/30 | 30/30 |
| HumanEval | 157/164 | 157/164 |
| Recuperación 111k (observaciones) | 47/48 | 48/48 |
| Copia estricta | 100/100 | 100/100 |

Rendimiento (tokens/s, mediana de tres rondas tras warm-up, tope de 512 tokens de finalización):

| Configuración | Short c1 decode | c2 agregado | c4 agregado | c8 agregado | Decode 8k / 32k / 64k / 110k |
|---|---:|---:|---:|---:|---|
| Keystone · vLLM 0.32 | 45,345 | 66,911 | 88,191 | 112,054 | 43,848 / 40,259 / 35,882 / 31,735 |
| OpenAI · vLLM 0.32 | 34,796 | 57,685 | 79,736 | 104,849 | 33,874 / 31,721 / 29,242 / 26,123 |
| Publicado OpenAI · vLLM 0.30 | 34,591 | 58,534 | 80,504 | 105,733 | 33,153 / 29,393 / 25,493 / 21,472 |

Ganancias reportadas del candidato: 30,3 % en short c1 decode, 6,9 % en c8 agregado y 21,5 % en decode a 110k. El barrido de 28 celdas longitud/concurrencia está en `bench/final-matrix.json`; todas las celdas agregadas emparejadas del candidato son superiores, entre un 5,3 % y un 29,6 %. El autor advierte que son observaciones finitas, no cotas de incertidumbre ni una promesa universal de velocidad.

## Requisitos de hardware

- Tamaño del repositorio: 64,3 GB en disco; payload de tensores: 64.294.452.864 bytes.
- Memoria disponible observada durante la carga: entre 49 y 51 GB en las 37 lecturas de shard, con un mínimo de 41.606.955.008 bytes hasta estar listo.
- Receta probada: vLLM 0.32.0 con Quark FP8 en lineales densos, expertos Marlin MXFP4, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, carga lazy de safetensors, 131.072 de contexto, 8 secuencias, pool KV FP8 E4M3 de 8 GiB, sin prefix caching, sin drafter y LMCache desactivado.
- Es obligatorio registrar `--approve-env PYTORCH_CUDA_ALLOC_CONF` en el motor; no eliminar la variable aunque el checkpoint quepa en disco.
- Tiempo de readiness: 480,64 s para Keystone frente a 529,67 s para el OpenAI emparejado; MemAvailable mínimo de toda la ejecución: 39.686.987.776 bytes frente a 25.940.623.360 bytes.
- GPU recomendadas: no disponible de forma explícita; por el tamaño (64 GB de pesos) se requiere hardware de gama alta tipo A100/H100 o superior, pero el README no lista modelos concretos.
- Cabe en GPU de consumo: no disponible (el tamaño de pesos lo hace inviable en GPUs consumer típicas de 24 GB).
- Opciones de despliegue: vLLM 0.32.0 (receta probada). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (45,3 tokens/s en decode c1 corto; 31,7 tokens/s a 110k en decodificación de un solo flujo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (GSM8K/HumanEval/Tools) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| capyctl/gpt-oss-120b-MXFP4-FP8 | 59,5B (metadatos; nombre 120B) | 131.072 | 239/250 · 157/164 · 30/30 | Apache-2.0 | Hugging Face (74 descargas) |
| openai/gpt-oss-120b (original) | ~120B (nombre comercial) | 131.072 (config. probada) | 239/250 · 157/164 · 30/30 | Apache-2.0 | Hugging Face |
| Publicado OpenAI · vLLM 0.30 | ~120B | 131.072 | screen 50/30/50: 48/50 · 49/50 · 30/30 | Apache-2.0 | Hugging Face |

La diferencia clave frente al original es el rendimiento de decode (30,3 % en c1 corto, 21,5 % a 110k) con calidad equivalente en GSM8K, HumanEval y tools, a costa de una regresión menor en recuperación a 111k (47/48 frente a 48/48). No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~100B) en la información proporcionada.

## Limitaciones y advertencias

- Regresión de recuperación: en una de las seis peticiones de una línea a 111k, el cuantizado obtiene 5/6 (17/18 códigos) frente a 6/6 del original; ambos pasan los seis documentos originales a 111k y los 100/100 casos de copia estricta.
- Los resultados de velocidad son observaciones finitas de un entorno concreto (vLLM 0.32, configuración fija) y no deben interpretarse como predicciones universales.
- La carga puede fallar por fragmentación del allocator CUDA: con lazy loading por defecto y eager-per-file se alcanzó el límite de 3 GiB de memoria disponible durante la lectura de shards; es necesario `expandable_segments:True` más carga lazy.
- La ejecución desde ruta local está probada, pero el aprovisionamiento desde el Hub en la revisión `628e2ca15177aaea61dfe8cb4fbe1be9737129dc` no se ha ejercitado.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera de las tareas evaluadas.
- El modelo base es de OpenAI y la licencia Apache-2.0 se hereda; no se indican restricciones adicionales para uso comercial, pero conviene verificar los términos del modelo base.
- Los benchmarks de calidad se realizaron con razonamiento de bajo esfuerzo y generación greedy; otros modos pueden comportarse de forma distinta.
- El nombre comercial "120b" no coincide con los 59,5B de parámetros reportados en los metadatos del Hub; no se aclara en la documentación la causa de la discrepancia.

## Enlaces

- [Hugging Face: capyctl/gpt-oss-120b-MXFP4-FP8](https://huggingface.co/capyctl/gpt-oss-120b-MXFP4-FP8)
- [Modelo base: openai/gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
