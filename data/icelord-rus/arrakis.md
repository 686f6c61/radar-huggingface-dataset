# icelord-rus/arrakis

## Resumen

Arrakis es una familia de modelos pequeños especializados en explicar entradas del journal de systemd: qué ha ocurrido, cuál es la causa probable y qué hacer al respecto. Lo desarrolla icelord-rus como componente del plugin Arrakis de TurboJedi (`Plugins/020-arrakis/`, versión 0.19 o posterior), que envía al modelo las entradas del journal alrededor de la seleccionada y muestra la respuesta. La inferencia se ejecuta en la CPU del propio servidor cuyo journal se lee, de modo que ningún dato del journal sale de la máquina.

La familia se compone de cuatro variantes nombradas por el tamaño de servidor al que van dirigidas, no por su modelo base: `arrakis-xs` (servidores de 2 GB, fine-tune de Qwen3.5-0.8B), `arrakis-s` (4 GB, Qwen3.5-2B), `arrakis-m` (8 GB, Gemma 4 E2B) y `arrakis-l` (16 GB, Gemma 4 E4B). Los pesos se distribuyen en formato GGUF para llama.cpp, en cuantización Q4_K_M (y Q8_0 para la variante XS). El repositorio declarado ocupa 34,5 GB y acumula 9723 descargas.

La relevancia de la propuesta es su enfoque de despliegue: modelos de menos de 8 mil millones de parámetros, ajustados con LoRA sobre instrucciones y formato concretos del plugin, que caben en la RAM de servidores modestos y ofrecen latencias de decenas de segundos por petición en CPU sin acelerador. La evaluación se realiza con un juez externo (Qwen3-30B-A3B-Instruct-2507) sobre 300 episodios reservados, con notas de 9,10 a 9,57 según variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base Qwen3.5 y Gemma 4) |
| Parametros totales | 7.463.013.674 (dato de safetensors del repo; las variantes individuales van de 0,8B a 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (`-c 8192` en llama-server); presupuesto de petición de 12000 bytes |
| Tipos de cuantizacion | Q4_K_M (XS, S, M, L) y Q8_0 (XS) |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

Cada variante es un fine-tune LoRA (realizado con Unsloth, dos épocas) del modelo base indicado, fusionado y cuantizado a Q4_K_M mediante llama.cpp. Los datos de entrenamiento son 13356 pares de episodios de journal y respuestas, construidos a partir de journals de varias máquinas (nodos Proxmox, servidores, un escritorio, placas de una sola placa) y de logs públicos de Loghub, con los secretos eliminados; la mitad de los pares propios están en inglés. Las respuestas provienen de un profesor (Gemma 4 26B-A4B) y se filtran por longitud, por ausencia de Markdown y por no citar entradas inexistentes en el episodio.

Una innovación destacable es la anonimización sistemática: los nombres de hosts, usuarios, dominios y direcciones se sustituyen por marcadores ficticios (`host1`, `user1`, `domain1.example`) de forma coherente entre petición y respuesta, de modo que el modelo aprende a tomar los nombres de las entradas y no los de las máquinas de entrenamiento. Los autores verificaron que los modelos anteriores, entrenados con nombres reales, no filtraban nombres de journals privados ante entradas con marcadores o preguntas sin journal. La entrega de una variante se condiciona a que el juez no le otorgue una nota inferior a la de la versión previa.

## Capacidades

- Explicación de entradas del journal de systemd: diagnóstico de lo ocurrido, causa probable y recomendación de acción.
- Procesamiento de contexto multi-entrada: recibe las entradas alrededor de la seleccionada, hasta 12000 bytes en el formato del plugin.
- Generación en ruso e inglés, siguiendo el idioma solicitado por el plugin (o el locale del sistema).
- Modo de razonamiento desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Integración con llama.cpp mediante `llama-server` y API compatible con `/v1/chat/completions`.
- Selección automática de variante por RAM disponible a través de `manifest.json` y `arrakis.sh`.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Diagnóstico de fallos en servidores Proxmox: el modelo recibe las entradas del journal previas y posteriores a un error y devuelve la causa probable y la acción recomendada, sin que los logs abandonen el nodo.
- Monitorización de servidores domésticos y placas de una sola placa: la variante XS cabe en 2 GB de RAM y permite explicar entradas en hardware de bajos recursos con 42 tokens/s en un Xeon E5-2699 v3.
- Atención de incidencias en entornos sin conectividad: al ejecutarse en CPU local con llama.cpp, resulta adecuado para máquinas aisladas o con requisitos de confidencialidad estrictos.
- Asistencia a administradores de sistemas: integrado en TurboJedi, traduce mensajes crípticos de systemd a explicaciones accionables en ruso o inglés según el locale.
- Análisis de logs de aplicaciones y servicios: al haberse entrenado también con Loghub, puede interpretar patrones de logs públicos además del journal nativo.
- Despliegue en servidores de 4 GB: la variante S ofrece una nota de 9,43 con 2290 MB de memoria, siendo la opción recomendada para la mayoría de servidores según el autor.
- Automatización de triaje: el plugin puede procesar episodios de forma desatendida y presentar respuestas con latencias de 0,5 a 1,5 s hasta la primera palabra.

## Benchmarks y rendimiento

Las notas provienen de un juez (Qwen3-30B-A3B-Instruct-2507) que evalúa causa y consejo de 1 a 5 sobre 300 episodios reservados. Se comparan con los modelos base sin ajustar.

| Variante | Base | Nota global | Nota base sin ajustar | Memoria (llama-server, -c 8192) | RAM libre requerida | Tokens/s | Primera palabra |
|---|---|---|---|---|---|---|---|
| arrakis-xs | Qwen3.5-0.8B | 9,10 | 3,56 | 1262 MB | 1,7 GB | 42 | 0,5 s |
| arrakis-s | Qwen3.5-2B | 9,43 | 5,18 | 2290 MB | 3,0 GB | 33 | 0,9 s |
| arrakis-m | Gemma 4 E2B | 9,36 | 7,79 | 4451 MB | 5,8 GB | 26 | 0,5 s |
| arrakis-l | Gemma 4 E4B | 9,57 | 8,94 | 7428 MB | 9,7 GB | 15 | 1,5 s |

Notas por idioma (300 episodios): L 9,61 en inglés y 9,55 en ruso; M 9,51 y 9,29; S 9,51 y 9,39; XS 9,13 y 9,08. En Q8_0, XS obtiene 8,87 frente a 8,65 en Q4_K_M, con un 8 % de datos inventados frente al 12 %. En un Intel i3-6100U de 2 núcleos, una petición de 39 entradas (12 KB) tardó 97 s con XS, 162 s con S y 105 s con M; una sola entrada, 7, 12 y 13 s respectivamente.

## Requisitos de hardware

- VRAM: no aplica; la inferencia está pensada para CPU. La memoria RAM necesaria va de 1262 MB (XS) a 7428 MB (L) con llama-server a `-c 8192`.
- RAM libre recomendada por el instalador: memoria del modelo más un 30 %, es decir, de 1,7 GB (XS) a 9,7 GB (L).
- GPU: no se documenta uso de GPU; el autor mide en CPU (Xeon E5-2699 v3, 16 hilos, AVX2).
- Cabe en cualquier equipo de consumo: desde placas de una sola placa con 2 GB hasta servidores de 16 GB.
- Despliegue: llama.cpp (`llama-server`) con `--jinja --cache-ram 0 --chat-template-kwargs '{"enable_thinking":false}'`; integración con el plugin Arrakis de TurboJedi mediante `arrakis.conf` (`url` y `budget = 12000`).
- Throughput medido: de 15 a 42 tokens/s según variante; primera palabra entre 0,5 y 1,5 s. En CPUs de pocos núcleos, la lectura de peticiones largas domina el tiempo total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arrakis-s | 2B (Qwen3.5-2B) | 8192 | Explicación de journal systemd | Apache 2.0 | GGUF en Hugging Face |
| arrakis-l | 4B (Gemma 4 E4B) | 8192 | Explicación de journal systemd | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | 2B | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Gemma 4 E4B-it (base) | 4B | no disponible | Propósito general | Licencia de Gemma 4 | Hugging Face |

La comparación con los modelos base en la tarea específica favorece claramente a los fine-tunes: 9,43 frente a 5,18 (S) y 9,57 frente a 8,94 (L). No se dispone de datos de otros modelos especializados en análisis de logs para una comparación directa.

## Limitaciones y advertencias

- Entrenados sobre la petición exacta del plugin (instrucciones, formato de entradas, hasta 12000 bytes); otro prompt o formato obtiene resultados inferiores.
- Solo ruso e inglés, tanto en entrenamiento como en evaluación.
- Riesgo de invención medido: 8 % en Q8_0 y 12 % en Q4_K_M para la variante XS; la cuantización a 4 bits degrada más a los modelos pequeños.
- En CPUs de pocos núcleos la latencia puede superar los 90 s para peticiones largas (39 entradas).
- El ajuste se realizó sobre nombres ficticios; el comportamiento ante journals con nombres reales se validó solo indirectamente.
- Parte del entrenamiento usa Loghub (CC BY 4.0), cuya cita debe conservarse.
- La licencia Apache 2.0 aplica a los pesos, pero los modelos base conservan sus propias licencias (Qwen3.5 y Gemma 4); conviene verificar las condiciones de Gemma 4 para uso comercial.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; el uso previsto es el análisis de entradas de journal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icelord-rus/arrakis
- Plugin TurboJedi (Arrakis): https://github.com/cyanide-burnout/TurboJedi
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Loghub: https://github.com/logpai/loghub
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
