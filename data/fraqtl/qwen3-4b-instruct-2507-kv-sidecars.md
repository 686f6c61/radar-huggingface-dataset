# fraQtl/qwen3-4b-instruct-2507-kv-sidecars

## Resumen

fraQtl KV-Cache Compression Sidecars para Qwen3-4B-Instruct-2507 es un conjunto de artefactos de calibración (sidecars) que permite al runtime propietario `fraqtl` comprimir la caché KV de vLLM y servir más usuarios concurrentes con contexto largo en una sola GPU. No es un modelo de lenguaje nuevo: es un adaptador de infraestructura que se acopla al modelo base Qwen/Qwen3-4B-Instruct-2507 sin modificar sus pesos. El autor es fraQtl, un proyecto independiente que publica tanto los sidecars (Apache 2.0) como el wheel del runtime (propietario, gratuito para evaluación y verificación).

El problema que resuelve es el coste de memoria de la caché KV en despliegues de contexto largo. Según la model card, en una A100-80GB con el modelo base, fp16 sostiene 2 usuarios a ~128K de contexto sin preempción (66,6 tok/s agregados) y FP8 sostiene 5 (117,6 tok/s de pico). Con los sidecars fraQtl se alcanzan 9 usuarios concurrentes a ~128K con 134,1 tok/s agregados, es decir, 4,5 veces los usuarios de fp16 y 1,8 veces los de FP8.

La relevancia actual está en cargas de trabajo de tipo chatbot, RAG y agentes con contextos muy grandes, donde el cuello de botella es la capacidad de la caché KV y no la potencia de cómputo. El modelo base Qwen3-4B-Instruct-2507 aporta una ventana nativa de 262K tokens y soporte de inglés y chino; los sidecars se validaron con recibos reproducibles a 8K, 32K y 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecars de eigenbase calibrados por capa y por cabeza KV (K + V) para atención de páginas comprimidas; modelo base Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | 4B (modelo base); los sidecars son artefactos de calibración de tamaño reducido |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262K nativa del modelo base; recibos a 8K, 32K y 128K; 256K no receiptado |
| Tipos de cuantizacion | El runtime comprime K/V con subespacio protegido (rango 16 de 128 para K, rango 32 de 128 para V) más colas de baja precisión; rango lógico 128, sin truncamiento. Comparativas frente a fp16 y FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Sidecars y recibos: Apache 2.0. Pesos base: licencia propia de Qwen. Runtime `fraqtl`: propietario, gratuito para verificación y evaluación |
| Formato de pesos | Artefactos de calibración (sidecars K/V); pesos base en el repositorio de Qwen. El repositorio ocupa 0,0 GB |

## Arquitectura y entrenamiento

El mecanismo no entrena el modelo base ni modifica sus pesos. fraQtl interpone una "membrana de compresión" entre el modelo y la caché KV paginada de vLLM. En escritura, K y V se almacenan en un formato de página comprimida: un subespacio protegido calibrado que se mantiene en alta precisión (rango 16 de 128 para K, rango 32 de 128 para V, por capa y por cabeza KV) más colas de baja precisión en las dimensiones restantes. V se comprime de forma más agresiva que K porque el error en V se ve amplificado por el softmax. El rango lógico se mantiene en 128, sin truncar dimensiones. En lectura, el kernel de atención consume las páginas comprimidas directamente a velocidad de tensor cores, sin paso de descompresión previa, de modo que la ganancia de capacidad no penaliza el ancho de banda de decodificación.

La calibración de los sidecars se realizó sobre wikitext-2-raw-v1 (split de test), con 16 secuencias de 1024 tokens por capa y por cabeza KV; no se usaron datos de tareas, benchmarks ni contenido de pruebas de recuperación. El método exacto de calibración del subespacio protegido y el formato exacto de las colas no están publicados. La integración se hace mediante el mecanismo estándar de plugins fuera de árbol de vLLM (`vllm.general_plugins`), sobre vLLM 0.20.2 con torch 2.11.0, en Linux y sobre microarquitectura NVIDIA Ampere (SM80 / A100); Hopper y Blackwell no están soportados todavía.

## Capacidades

- Compresión de caché KV en producción: reduce el coste de memoria por token de contexto y multiplica el número de usuarios concurrentes servidos por GPU.
- Contexto largo verificado: recibos a 8K, 32K y 128K, con recuperación de aguja en pajar (needle-in-a-haystack) de 9/9 passkeys en colocaciones que cubren del 0 al 100 % del contexto.
- Concurrencia alta: 9 usuarios simultáneos a ~128K en una A100-80GB con 134,1 tok/s agregados de decodificación y 14,9 tok/s por usuario.
- Integración transparente con vLLM: el backend se registra en cada proceso worker del motor mediante el entry point de plugins, sin cambios en el código de la aplicación.
- Sin modificaciones del modelo base: los pesos de Qwen3-4B-Instruct-2507 no se alteran ni se redistribuyen.
- Herencia del modelo base: generación de texto, razonamiento, código y capacidades multilingües en inglés y chino de Qwen3-4B-Instruct-2507.
- Verificación reproducible: script `fraqtl_repro_receipts.py` con ejecución en Modal o Docker local para reproducir las cifras de batch-1.
- Testigo de roundtrip byte-exacto sobre el formato de almacenamiento, sin fallbacks de kernel ni errores CUDA en las pruebas reportadas.

## Casos de uso

- Chatbots de atención al cliente con historial largo: el modelo base gestiona conversaciones multi-turno y los sidecars permiten mantener muchos historiales de ~128K simultáneos en una sola A100, reduciendo el número de GPUs necesarias para el mismo SLA de concurrencia.
- Sistemas RAG con muchos documentos en contexto: al comprimir la caché KV, se pueden inyectar más fragmentos recuperados por consulta sin agotar el pool de tokens, lo que mejora la cobertura documental por petición.
- Agentes con razonamiento multi-paso y contexto acumulado: las trayectorias de agente crecen rápidamente; la compresión permite sostener sesiones largas sin preempción ni recomputación de prefijo.
- Servicio de código asistido sobre repositorios grandes: el modelo base cubre generación de código y los sidecars permiten adjuntar varios ficheros de contexto en cada petición manteniendo concurrencia.
- Procesamiento por lotes de documentos largos en inglés y chino: resúmenes, extracción de entidades y clasificación sobre textos de decenas de miles de tokens con mayor densidad de peticiones por GPU.
- Evaluación y benchmarking de infraestructura: los recibos y el script de reproducción permiten a un equipo de plataforma validar la ganancia de concurrencia y latencia antes de adoptar el runtime en producción.
- Despliegues con presupuesto de memoria ajustado: equipos que ya sirven con vLLM en A100 y necesitan más contexto o más usuarios sin adquirir hardware adicional.

## Benchmarks y rendimiento

Datos de la model card (A100-80GB, mismo modelo, backend personalizado de vLLM, CUDA graphs activados, prefix caching desactivado, pool KV de 1.255.376 tokens):

| Armazón | Usuarios a ~128K | Decodificación agregada | Por usuario |
|---|---|---|---|
| fp16 | 2 (sin preempción) | 66,6 tok/s | ~33 tok/s |
| FP8 | 5 (sin preempción) | 117,6 tok/s (pico a 4 usuarios) | ~29 tok/s en pico |
| fraQtl D2 | 9 | 134,1 tok/s | 14,9 tok/s |

Detalles de la prueba: la comprobación de recuperación usó prompts de 131.040 tokens por usuario (+32 generados); la pasada de tiempos usó prompts de 125.795 tokens por usuario con 1.024 tokens de decodificación cada uno (9.216 en total). Las líneas base se midieron con prompts de 130.048 tokens (diferencia del 0,76 %). Rejilla de agujas con nueve passkeys distintos en profundidades 0,0 / 0,1 / 0,25 / 0,25 / 0,4 / 0,5 / 0,75 / 0,9 / 1,0: 9/9 encontrados. Receta ejecutada: K con 16 dimensiones protegidas, V con 32 dimensiones protegidas, colas de baja precisión, rango lógico 128. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Ampere SM80, validado en A100-80GB. Hopper y Blackwell no están soportados en esta versión.
- VRAM: el pool KV medido es de 1.255.376 tokens en una A100-80GB; la ganancia frente a fp16 y FP8 se mide en usuarios concurrentes, no en reducción de VRAM absoluta.
- No cabe en GPU de consumo: el runtime exige SM80 y vLLM 0.20.2; no hay soporte documentado para RTX 4090 (Ada, SM89) ni para GPUs de menor VRAM.
- Despliegue: vLLM 0.20.2 con torch 2.11.0 sobre Linux, instalando el wheel del runtime mediante `pip install` y el mecanismo `vllm.general_plugins`.
- Reproducción: script `fraqtl_repro_receipts.py` con Modal (coste estimado de ~15 USD de tiempo de A100 alquilada) o fallback con Docker local (`--local`).
- Latencia y throughput: 14,9 tok/s por usuario a 9 usuarios concurrentes y ~128K; 134,1 tok/s agregados en ese escenario.
- Almacenamiento: el repositorio de sidecars ocupa 0,0 GB; los pesos base se descargan aparte desde Qwen.

## Comparativa con modelos similares

| Solución | Parámetros | Contexto | Concurrencia a ~128K (A100-80GB) | Throughput agregado | Licencia |
|---|---|---|---|---|---|
| fraQtl D2 sobre Qwen3-4B-Instruct-2507 | 4B | 262K nativa, recibos a 128K | 9 usuarios | 134,1 tok/s | Sidecars Apache 2.0; runtime propietario |
| Qwen3-4B-Instruct-2507 en fp16 | 4B | 262K nativa | 2 usuarios | 66,6 tok/s | Licencia de Qwen |
| Qwen3-4B-Instruct-2507 en FP8 | 4B | 262K nativa | 5 usuarios | 117,6 tok/s (pico) | Licencia de Qwen |
| Mistral-7B-Instruct-v0.3 con kit fraQtl | 7B | No disponible en la información | No disponible | No disponible | Sidecars Apache 2.0; runtime propietario |

La comparación relevante es contra las líneas base del mismo modelo y GPU, ya que los sidecars no compiten con otros modelos sino con modos de cuantización de la caché KV. El kit equivalente para Mistral-7B-Instruct-v0.3 se menciona como modelo compañero, pero no se aportan cifras en la información disponible.

## Limitaciones y advertencias

- El runtime `fraqtl` es propietario: los sidecars son Apache 2.0, pero la ejecución en producción depende de un binario/wheel con licencia propia, gratuita solo para verificación y evaluación. Conviene revisar la licencia antes de un despliegue comercial.
- El método de calibración del subespacio protegido y el formato exacto de las colas no están publicados, lo que limita la auditabilidad técnica del mecanismo de compresión.
- Soporte de hardware restringido: solo Ampere SM80 (A100); sin soporte para Hopper, Blackwell ni GPUs de consumo.
- Dependencia de versión: validado únicamente con vLLM 0.20.2 y torch 2.11.0; otras versiones pueden no estar soportadas.
- Contexto de 256K no receiptado; las cifras verificadas llegan a 128K.
- Idiomas limitados a inglés y chino, heredados del modelo base.
- Riesgo de alucinación y sesgos heredados de Qwen3-4B-Instruct-2507, no evaluados en esta ficha.
- La compresión introduce pérdida controlada en las colas de baja precisión; la recuperación se verificó con needle-in-a-haystack, pero no hay evaluación publicada sobre tareas de razonamiento o código bajo compresión.
- Cifras de rendimiento procedentes de la propia model card; la reproducción independiente requiere ejecutar el script de recibos y disponer de una A100.
- El repositorio tiene un volumen de descargas muy bajo (37) y un solo like, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/qwen3-4b-instruct-2507-kv-sidecars
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Runtime y procedencia de la build: https://huggingface.co/fraQtl/fraqtl-sm80-runtime
- Licencia del runtime: https://huggingface.co/fraQtl/fraqtl-sm80-runtime/blob/main/LICENSE
- Recibos de reproducción independiente: https://huggingface.co/fraQtl/qwen3-4b-instruct-2507-kv-sidecars/tree/main/receipts/repro_2026_07_06
- Modelo compañero Mistral-7B-Instruct-v0.3: https://huggingface.co/fraQtl/mistral-7b-instruct-v0.3-kv-sidecars
