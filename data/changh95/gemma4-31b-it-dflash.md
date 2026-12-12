# changh95/gemma4-31b-it-dflash

## Resumen

`changh95/gemma4-31b-it-dflash` es un paquete de despliegue, no un modelo entrenado desde cero. Empaqueta los pesos de `google/gemma-4-31B-it` (commit `842da37`) junto con un modelo borrador de decodificación especulativa, `RedHatAI/gemma-4-31B-it-speculator.dflash2` (commit `b0cd01b`), para servirlos con vLLM sobre hardware Tenstorrent. El autor, changh95, lo publica mediante `tt-model-manager` 0.1.0 con esquema de manifiesto 5.1, y el repositorio ocupa 10,8 GB.

El objetivo es ofrecer un endpoint compatible con la API de OpenAI sobre una QuietBox 2 (P300x2, malla de 4 chips Blackhole con paralelismo tensorial), con dos perfiles de servicio: `single-user` (un usuario sobre un motor de decodificación residente con decodificación especulativa DFlash2) y `batch` (hasta 32 usuarios sobre un motor de lote residente, sin especulación). Ambos perfiles soportan una ventana de contexto de 262.144 tokens y usan prefill por buckets paginados, de modo que la memoria del dispositivo no crece con el número de longitudes de prompt distintas.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para una plataforma concreta (Tenstorrent Blackhole), no de un modelo nuevo con benchmarks propios. Las capacidades reales son las del modelo base Gemma 4 31B, sobre el que esta model card no aporta especificaciones de entrenamiento, licencia ni idiomas. Todo lo que sigue distingue entre lo que la información proporcionada afirma y lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer (Gemma 4 31B, según nomenclatura del autor); despliegue con decodificación especulativa DFlash2 sobre vLLM |
| Parametros totales | 31B (según el identificador del modelo base; no confirmado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en todos los perfiles |
| Tipos de cuantizacion | Pesos en dispositivo: BF4 (bfloat4_b) en proyecciones, BF8 en LM head y caché KV; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pesos de `google/gemma-4-31B-it` descargados aparte al caché de Hugging Face; imagen Docker con manifiesto de `tt-model-manager` (esquema 5.1) |
| Hardware objetivo | P300x2 (QuietBox 2), malla (1, 4) Blackhole, tensor-parallel sobre 4 chips |
| Perfiles de servicio | `single-user` (por defecto) y `batch` (hasta 32 usuarios) |
| Servidor | Compatible con OpenAI, puerto 20000 (o el siguiente libre) |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo base: no hay número de tokens, composición del dataset ni detalles de RLHF o DPO. Lo que sí se documenta es la capa de despliegue. El perfil `single-user` ejecuta un motor de decodificación residente con un programa persistente por chip y paso de decodificación, y aplica decodificación especulativa DFlash2, un método que emplea un modelo de difusión por bloques ligero para proponer varios tokens candidatos de golpe (según la descripción del modelo `z-lab/gemma-4-31B-it-DFlash`). El perfil `batch` mantiene un motor de lote residente que elige su anchura de decodificación según el número de usuarios vivos (R = 1, 8 o 32) y no especula.

Las innovaciones de ingeniería documentadas son tres. Primero, el prefill por buckets paginados: un conjunto fijo de programas de prefill construidos al arrancar, de modo que la memoria del dispositivo deja de crecer con el número de longitudes de prompt distintas servidas. Segundo, el almacenamiento en anillo por usuario de las capas de ventana deslizante en el perfil `batch`, que permite admitir más usuarios a contexto largo. Tercero, el caché de prefijos (actualización 5): un punto de guardado cada 8.192 tokens en un pool fijo del dispositivo, con 4 puntos en `batch` (máximo 2 por petición) y 2 en `single-user`; un acierto reanuda desde el punto guardado y recalcula al menos 2.080 tokens.

## Capacidades

- Generación de texto y razonamiento: el modo de pensamiento está activado por defecto y se desactiva por petición con `"chat_template_kwargs": {"enable_thinking": false}`.
- Decodificación especulativa en `single-user` tanto en modo greedy como en muestreo (temperature, top_p, top_k); las penalizaciones y top_k superior a 32 se sirven sin especulación.
- Tool calling en `single-user` mediante el parser `gemma4` de vLLM con `tool_choice: "auto"`; el perfil `batch` no tiene tool calling.
- Caché de prefijos en ambos perfiles: una petición que repite el inicio de un prompt anterior (siguiente turno de chat, system prompt compartido) reanuda desde un punto guardado si cumple las condiciones (al menos 8.192 tokens compartidos, longitud mínima de 10.272 tokens).
- Servicio multiusuario: `batch` admite hasta 32 usuarios con anchura de decodificación adaptativa.
- Capacidades multimodales, de audio o multilingües: no disponible en la información proporcionada.
- Logprobs: solo en `batch`, sobre el paso muestreado en host.

## Casos de uso

- Chat multi-turno con historial largo: el caché de prefijos reanuda el siguiente turno desde un punto guardado en lugar de reprocesar todo el historial. La prueba del autor con un prompt de 32.797 tokens (32.768 de historial más 29 de turno nuevo) bajó el tiempo hasta el primer token de 5,72 s en frío a 1,79 s con acierto en `batch`.
- Asistentes con system prompt compartido: varias peticiones que comparten un prefijo de al menos 8.192 tokens se benefician del mismo mecanismo, lo que reduce coste de prefill en despliegues con instrucciones de sistema extensas.
- Atención al cliente automatizada: el perfil `batch` sirve hasta 32 conversaciones concurrentes manteniendo decodificación rápida por usuario a contexto largo, adecuado para colas de tickets con contexto de conversación acumulado.
- Agentes con tool calling: el perfil `single-user` parsea llamadas a herramientas con `tool_choice: "auto"`, lo que permite integrar el endpoint en flujos de agente de un solo usuario o de baja concurrencia.
- Generación de código asistida en un endpoint compatible con OpenAI: el servidor expone la API estándar en el puerto 20000, de modo que clientes existentes pueden apuntar a él sin cambios de código.
- Evaluación y prototipado sobre hardware Tenstorrent: el paquete permite levantar Gemma 4 31B en una QuietBox 2 con un solo comando (`tt-model pull` y `tt-model serve`) para validar cargas sobre Blackhole.
- Procesamiento de documentos largos: con 262.144 tokens de contexto, se pueden ingerir contratos o informes extensos en una sola petición, aunque el rendimiento dependerá de si hay puntos de caché disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta mediciones de latencia del propio paquete:

| Medición | `batch` | `single-user` |
|---|---|---|
| Tiempo hasta el primer token, acierto de caché (prompt de 32.797 tokens) | 1,79 s | 1,81 s |
| Tiempo hasta el primer token, en frío (mismo prompt) | 5,72 s | 5,74 s |
| Aceleración en esa forma | 3,19x | 3,17x |

El acierto reanudó a 24.576 tokens y recalculó 8.221. Las medianas se tomaron sobre 5 conversaciones reales con anchura de decodificación R = 1. No hay datos de throughput, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Hardware obligatorio: P300x2 (QuietBox 2) con 4 chips Blackhole en malla (1, 4); no se documenta soporte para GPU convencionales.
- VRAM estimada: no disponible; los pesos se sirven en BF4 en proyecciones y BF8 en LM head y caché KV, sobre memoria del dispositivo Tenstorrent.
- GPU recomendadas: no aplica según la información disponible; el paquete está atado a la plataforma Blackhole.
- Despliegue: `tt-model pull changh95/gemma4-31b-it-dflash --with-weights` y `tt-model serve changh95/gemma4-31b-it-dflash`, con servidor compatible con OpenAI en el puerto 20000.
- Arranque: la primera ejecución compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia: ver la tabla de benchmarks; el tiempo hasta el primer token depende de la longitud recalculada tras un acierto de caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `changh95/gemma4-31b-it-dflash` | 31B (base) | 262.144 | Paquete de despliegue Tenstorrent con DFlash2 | no disponible | Hugging Face, 0 descargas |
| `z-lab/gemma-4-31B-it-DFlash` | 31B (base) | no disponible | DFlash sobre vLLM en una GPU NVIDIA B300 | no disponible | Hugging Face |
| `RedHatAI/gemma-4-31B-it-speculator.dflash2` | Borrador especulativo | no disponible | Modelo borrador para decodificación especulativa | no disponible | Hugging Face |
| `google/gemma-4-31B-it` | 31B | no disponible | Modelo base | no disponible | Hugging Face |

La comparación relevante es de plataforma: `z-lab` sirve DFlash sobre una B300, mientras que este paquete lo hace sobre 4 chips Blackhole. No hay datos de rendimiento comparables entre ambos.

## Limitaciones y advertencias

- El perfil `single-user` rechaza con HTTP 400 las peticiones que su ruta especulativa no puede aplicar: logprobs, salidas estructuradas (`response_format`, decodificación guiada), `bad_words`, `allowed_token_ids`, `min_tokens`, `logit_bias` y `min_p`.
- La salida especulativa puede diferir de la decodificación simple en desempates cercanos.
- El perfil `batch` no soporta tool calling y solo ofrece logprobs sobre el paso muestreado en host.
- El caché de prefijos es limitado: 4 puntos en `batch` (máximo 2 por petición) y 2 en `single-user`; un prompt de 32K consume dos de los cuatro slots de `batch`, y el punto menos usado se reemplaza primero.
- Un acierto de caché recalcula al menos 2.080 tokens; si el prefijo compartido es más corto o el punto fue expulsado, se recalcula más, y el tiempo hasta el primer token sigue la longitud recalculada.
- La exactitud token a token del acierto frente al prefill desde cero solo se garantiza cuando los prefills no comparten paso con otro prompt.
- El paquete está atado a hardware Tenstorrent Blackhole y a `tt-model-manager` 0.1.0; no hay indicios de portabilidad a GPU convencionales.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos, riesgo de alucinación e idiomas: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes, y no se ha validado de forma independiente según los datos disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/changh95/gemma4-31b-it-dflash
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo borrador especulativo: https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Estadísticas en OpenModelStats: https://openmodelstats.com/models/z-lab/gemma-4-31b-it-dflash
- Ficha en Hugging Peers: https://huggingpeers.co/models/z-lab/gemma-4-31b-it-dflash
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
