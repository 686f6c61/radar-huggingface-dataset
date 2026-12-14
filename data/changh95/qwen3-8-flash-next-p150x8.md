# changh95/qwen3.8-flash-next-p150x8

## Resumen

qwen3.8-flash-next-p150x8 es un contenedor de despliegue preparado por el usuario changh95 para servir el modelo Qwen/Qwen3.8-Flash-Next sobre hardware de Tenstorrent, concretamente un nodo P150x8 compuesto por ocho aceleradores Blackhole P150. No se trata de un modelo nuevo entrenado por el autor del repositorio, sino de un artefacto de inferencia que empaqueta pesos, código del modelo y una configuración de servidor compatible con la API de OpenAI. El modelo subyacente es un MoE de 51.200 millones de parámetros totales con arquitectura híbrida de delta-net con compuertas y atención dispersa.

La relevancia del repositorio es doble. Por un lado, demuestra que un MoE de más de 50.000 millones de parámetros puede servirse en aceleradores no convencionales (ASIC de Tenstorrent) manteniendo decodificación repetible bit a bit y soporte de tool calling. Por otro lado, documenta con detalle el rendimiento real del contenedor: latencias de primer token, tokens por segundo agregados y por usuario, y límites de concurrencia, lo que permite evaluar su idoneidad para producción sin extrapolaciones.

El contexto declarado es de 32.000 tokens y el despliegue usa paralelismo tensorial de grado 8 para la ruta densa y paralelismo de expertos de grado 8 para los 512 expertos enrutados, con cuantización BF4. El repositorio ocupa 8,4 GB, aunque las instrucciones de arranque indican que los pesos completos suman unos 360 GB y que la primera ejecución genera una caché de expertos de 107 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: gated delta-net + atención dispersa (modelo base Qwen3.8-Flash-Next) |
| Parametros totales | 51,2 mil millones |
| Parametros activos | no disponible |
| Longitud de contexto | 32.000 tokens (32K) |
| Tipos de cuantizacion | BF4 para los 512 expertos enrutados; precisión de la ruta densa no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos del contenedor tt-model (360 GB); caché de expertos de 107 GB en ~/.cache/tt-model/; código del modelo incluido en code/ |
| Hardware objetivo | Tenstorrent P150x8 (8× Blackhole P150) |
| Paralelismo | TP8 en ruta densa, EP8 en expertos |
| Concurrencia maxima | 28 usuarios + 4 carriles de prefill (32 slots de decodificación) |
| API | Servidor compatible con OpenAI en el puerto 20000 |
| Version de tt-model-manager | 0.1.0 (schema 5.1, kind tt-dit-server) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un transformer de mezcla de expertos con 51,2 mil millones de parámetros totales que combina dos mecanismos: capas gated delta-net, una variante de atención lineal con estado recurrente, y atención dispersa. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la calidad de recuperación de información. El contenedor distribuye la ruta densa con paralelismo tensorial de grado 8 y reparte los 512 expertos enrutados con paralelismo de expertos de grado 8, cuantizados en BF4.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card del contenedor no los detalla y solo referencia el checkpoint de pesos f5d08274bafd880402bd16f5e3e6c514136ec06c del repositorio original. La innovación técnica documentada pertenece a la capa de servicio: prefill de MoE en bloques de 512 tokens con metadatos de enrutamiento compactos por token, un kernel fusionado para el paso recurrente de GDN, una región de traza de 960 MiB que aloja la escalera completa de slabs 256/512/1024 y una espera de pass-fill de dos pasos. Estos cambios redujeron el prefill de slab de 0,59 a 0,42 ms/token y el paso de decodificación de 72,3 a 69,7 ms. También se garantiza repetibilidad bit a bit en modo greedy: cada arranque reproduce un registro greedy de CPU y debe coincidir en 96 de 96 casos.

## Capacidades

- Generación de texto con modo de razonamiento activado por defecto; se puede desactivar con enable_thinking: false para obtener una respuesta directa.
- Razonamiento multi-paso mediante el campo reasoning_content expuesto en la API.
- Tool calling y function calling compatibles con el esquema de OpenAI.
- Streaming de respuestas y logprobs.
- Control de muestreo completo: temperature, top-p, top-k, min-p, penalizaciones y seed.
- Decodificación greedy determinista y repetible bit a bit entre arranques.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional multi-turno: con 32K de contexto y 28 usuarios concurrentes, el servidor puede mantener sesiones largas con historial extenso, aunque conviene limitar la longitud del prompt porque el prefill domina la latencia.
- Automatización de agentes con herramientas: el soporte de tool calls y de reasoning_content permite construir bucles de razonamiento y ejecución de acciones, con la ventaja de que el modo greedy es reproducible para depuración.
- Generación de código en pipelines internos: la API compatible con OpenAI facilita integrarlo en herramientas existentes; el determinismo en greedy ayuda a reproducir fallos en CI.
- Extracción y resumen de documentos largos: con 32K de contexto puede procesar contratos o informes de decenas de páginas en una sola pasada, siempre que el tráfico sea moderado.
- Evaluación comparativa de hardware: el contenedor sirve como banco de pruebas reproducible para medir TTFT y throughput en aceleradores Tenstorrent frente a GPU.
- Prototipado de aplicaciones con razonamiento explícito: el campo reasoning_content permite separar la traza de pensamiento de la respuesta final en interfaces de usuario.
- Servicio de baja concurrencia con alta calidad: en el régimen de 1 a 4 usuarios mantiene entre 15 y 51 tokens/s agregados, adecuado para equipos pequeños o entornos de investigación.

## Benchmarks y rendimiento

Los datos siguientes provienen del contenedor servido el 2026-09-20 con vllm bench serve, prompts aleatorios de exactamente ISL tokens, temperatura 0 y streaming.

| Usuarios | ISL | OSL | TTFT (ms) | TPOT (ms) | t/s agregado | t/s por usuario |
|---|---|---|---|---|---|---|
| 1 | 128 | 128 | 363 | 46,6 | 20,4 | 20,4 |
| 28 | 128 | 128 | 1.441 | 124,6 | 205,3 | 7,4 |
| 1 | 128 | 1.024 | 373 | 45,5 | 21,8 | 21,8 |
| 28 | 128 | 1.024 | 1.808 | 84,9 | 322,1 | 11,5 |
| 1 | 1.024 | 128 | 764 | 48,3 | 18,6 | 18,6 |
| 28 | 1.024 | 128 | 3.998 | 231,3 | 105,2 | 3,8 |
| 1 | 2.048 | 128 | 1.346 | 49,7 | 16,7 | 16,7 |
| 28 | 2.048 | 128 | 6.627 | 329,6 | 72,5 | 2,6 |
| 1 | 4.096 | 128 | 2.351 | 49,2 | 14,9 | 14,9 |
| 28 | 4.096 | 128 | 15.448 | 507,4 | 44,0 | 1,6 |
| 1 | 8.192 | 128 | 4.509 | 49,4 | 11,9 | 11,9 |
| 28 | 8.192 | 128 | 75.039 | 523,2 | 23,3 | 0,9 |
| 1 | 16.384 | 128 | 8.887 | 49,2 | 8,5 | 8,5 |
| 28 | 16.384 | 128 | 185.046 | 582,2 | 11,9 | 0,5 |

El prefill es el cuello de botella en tráfico con prompts largos: entre 0,5 y 0,7 ms por token de prompt con un solo usuario, y los prompts largos se serializan con 28 usuarios. El límite práctico de concurrencia es 28, ya que 4 de los 32 slots se reservan como carriles de prefill.

## Requisitos de hardware

- Hardware obligatorio: nodo Tenstorrent P150x8 con 8 aceleradores Blackhole P150. No se contempla ejecución en GPU.
- Almacenamiento: 360 GB para los pesos completos más 107 GB de caché de expertos en ~/.cache/tt-model/.
- Memoria: la caché de expertos y la región de traza de 960 MiB forman parte del consumo del contenedor; no se especifica la memoria HBM total utilizada.
- Tiempo de arranque: aproximadamente 35 minutos en frío (conversión de expertos) y 4-6 minutos en caliente.
- Despliegue: tt-model pull y tt-model serve; servidor compatible con OpenAI en http://localhost:20000/v1/chat/completions.
- Latencia observada: TTFT de 363 ms con 128 tokens de prompt y un usuario; TPOT de 45-50 ms por token en régimen de un usuario.
- Throughput máximo observado: 322,1 tokens/s agregados con 28 usuarios, ISL 128 y OSL 1.024.
- No cabe en GPU de consumo: el modelo base de 51,2B en BF4 requiere varios aceleradores dedicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.8-flash-next-p150x8 | 51,2B totales (MoE) | 32K | no disponible | Contenedor para Tenstorrent P150x8 | Benchmarks de throughput publicados; sin datos de MMLU ni HumanEval |
| Qwen/Qwen3.8-Flash-Next | 51,2B totales (MoE) | no disponible | no disponible | Pesos en Hugging Face | Modelo base del contenedor; sin benchmarks de calidad en esta información |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables para comparar calidad |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, por lo que la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si el uso comercial está permitido; debe verificarse en el repositorio del modelo base antes de producción.
- El modelo solo se ha validado sobre hardware Tenstorrent P150x8; no hay evidencia de funcionamiento en GPU ni en CPU.
- El contexto de 32K es inferior al de modelos contemporáneos con ventanas de 128K o superiores, lo que limita casos de uso con documentos muy largos.
- El prefill se degrada severamente con prompts largos y alta concurrencia: con 28 usuarios e ISL de 16.384 el TTFT alcanza 185 segundos.
- La concurrencia máxima es de 28 usuarios, un límite bajo para servicios públicos de gran escala.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad ni de sesgo.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni composición del dataset de entrenamiento.
- El modo de razonamiento está activado por defecto, lo que incrementa el consumo de tokens si no se desactiva explícitamente.
- El repositorio tiene cero descargas y cero likes, y la rama del fork de tt-metal referenciada aún no está publicada en GitHub, lo que reduce la trazabilidad y el soporte de la comunidad.
- El tiempo de arranque en frío de 35 minutos complica el escalado elástico y los despliegues efímeros.

## Enlaces

- Repositorio del contenedor: https://huggingface.co/changh95/qwen3.8-flash-next-p150x8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de tt-metal: https://github.com/sjettTT/tt-qwen-3.8-flash-next (rama qwen38-p150x8-batching, commit b8733f1f34fd1272610bbd55f6c750ec9bae7f38)
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Documentación interna del contenedor: code/models/demos/blackhole/qwen38_flash_next/docs/
