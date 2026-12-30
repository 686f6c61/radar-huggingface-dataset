# Haverbex/DR-Tulu2-4B-P150

## Resumen

DR-Tulu2-4B-P150 es un port de inferencia del modelo allenai/DR-Tulu2-4B (4B parametros) para el acelerador Tenstorrent Blackhole P150B, publicado por el usuario Haverbex. No se trata de un modelo nuevo: el repositorio contiene el runtime, una planificacion de capas codificada en tres bytes (`20fc07` en hexadecimal, interpretada mediante TT ByteBridge) y los registros de medicion, mientras que los pesos BF16 originales (9,079 GB en dos shards) y el tokenizador deben descargarse por separado desde el checkpoint fijado y verificarse por hash.

El problema que resuelve es la ejecucion de un modelo hibrido con atencion lineal y delta-rule sobre hardware Tenstorrent, fuera del ecosistema CUDA habitual. El repositorio reporta 109,77 tokens/s de prefill y 10,39 tokens/s de decode con batch 1, 8,410 GB de DRAM ocupada tras la carga y una coincidencia de 76/76 decisiones greedy frente a una referencia en CPU sobre nueve respuestas generadas de forma independiente.

Es relevante ahora porque documenta un caso real y reproducible de ports alternativos a las GPU, con los scripts de verificacion incluidos, aunque su alcance es deliberadamente limitado: una unica tanda de texto plano, prefijo de razonamiento vacio, entrada maxima de 1.024 tokens y salida maxima de 128. La generacion se limita a decodificacion greedy; no se soportan `AutoModel.from_pretrained` ni el widget de inferencia de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 bloques gated delta-rule y 8 bloques de atencion completa (32 capas de lenguaje) |
| Parametros totales | 4B (segun el nombre del modelo base; no se da el desglose exacto) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No especificada en la model card; el CLI impone guardas de software de 1.024 tokens de entrada y 128 de salida |
| Tipos de cuantizacion | BF16 (release); BFP8_B experimental con cache BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | BF16 safetensors en dos shards (9,079 GB); sin checkpoint convertido en el repositorio |
| Hardware objetivo | Una tarjeta Tenstorrent Blackhole P150B |
| Runtime | TT-NN 0.81.1, PyTorch 2.11.0+cpu, Python 3.10, cuatro hilos de CPU |
| Batch | 1 |

## Arquitectura y entrenamiento

El modelo base DR-Tulu2-4B combina 24 bloques de delta-rule con puerta (gated delta-rule) y 8 bloques de atencion completa, es decir, una arquitectura hibrida de estado recurrente y atencion clasica. El port ejecuta las recurrencias multi-token de la delta-rule en CPU, en fragmentos de hasta 32 posiciones, y mantiene la matriz recurrente en FP32 durante el decode de un solo token.

El reparto de trabajo es explicito: todas las proyecciones densas, la ruta feed-forward con puerta y la proyeccion de vocabulario con pesos ligados corren en TT-NN sobre la P150B, con activaciones en una sola parte, acumulacion FP32 y un bloque de vocabulario de 32.768 filas; la tokenizacion, la busqueda de embeddings, la normalizacion, la convolucion, el posicionamiento, la atencion, el estado recurrente, los residuales y la seleccion greedy son operaciones explicitas de host. No hay fallback a TT-NN: si aparece, el runtime lanza un error. La torre de vision, las herramientas de busqueda, la recuperacion web y el bucle de agente quedan fuera del port. No se aportan datos de entrenamiento, volumen de tokens, composicion del dataset ni uso de RLHF o DPO, por lo que no estan disponibles en esta informacion.

## Capacidades

- Generacion de texto autoregresiva en texto plano, exclusivamente con decodificacion greedy.
- Razonamiento con prefijo de razonamiento vacio: el port solo admite una unica tanda de usuario sin prefijo de razonamiento; la model card no detalla el manejo de las etiquetas think.
- Construccion de las 32 capas a partir de la planificacion de tres bytes, verificada contra la configuracion del modelo.
- Verificacion de integridad: el cargador acepta unicamente los ficheros y hashes listados en `stream/pins.json` y no ejecuta codigo del repositorio de origen.
- Auditoria offline: `verify.py` y `entry/launch.py --check` permiten inspeccionar la planificacion con Python 3.10 o superior sin tarjeta.
- Control de la puerta de hardware: comprueba dispositivos de caracteres, vendor PCI, arquitectura Blackhole y asignaciones de simulador.
- No soportado en este port: tool calling, function calling, agentes, vision, audio, busqueda web ni inferencia de batch mayor que 1.

## Casos de uso

- Validacion de ports a Tenstorrent en laboratorio: el repositorio permite reproducir la ejecucion de un modelo hibrido de 4B sobre una P150B con un comando y auditar la planificacion de capas sin tarjeta, antes de invertir tiempo en despliegues mayores.
- Pruebas de regresion frente a CPU: la comparacion de 76/76 decisiones greedy entre el dispositivo y la referencia en CPU sirve como prueba de correccion numerica tras cambios en kernels o en la planificacion.
- Benchmarking de memoria y arranque en hardware no CUDA: las mediciones de 8,410 GB de DRAM tras la carga, 22,66 s de staging de pesos, 498,8 ms de primer prefill y 225,6 ms de primera llamada de decode sirven para dimensionar entornos de desarrollo con una sola tarjeta.
- Prototipado de asistentes de una sola tanda en entornos embebidos: con entrada acotada a 1.024 tokens y salida a 128, el port encaja en tareas de respuesta corta y determinista, como clasificacion textual o resumen de una frase, donde la decodificacion greedy es aceptable.
- Evaluacion de cuantizacion alternativa: la fila experimental con BFP8_B y cache BF16 reduce la DRAM a 7,702 GB con 10,23 tokens/s de decode, lo que permite comparar el compromiso memoria/velocidad en la misma tarjeta.
- Investigacion sobre arquitecturas delta-rule: al separar explicitamente las operaciones de host y las de dispositivo, el codigo sirve para estudiar el coste de las recurrencias frente a los bloques de atencion completa en 32 capas.

## Benchmarks y rendimiento

Mediciones medianas de cinco iteraciones en caliente sobre una tarjeta, con tiempos de pared sincronizados que incluyen trabajo de host y transferencias; se excluyen la primera invocacion y la carga de pesos. La entrada corta tiene 23 tokens y seis pasos de continuacion fijos; la de 128 tokens repite el patron de prompt y usa ocho pasos.

| Ruta | Prefill (tokens/s) | Decode (tokens/s) | ms/paso | DRAM cargada (GB) |
|---|---:|---:|---:|---:|
| BF16 anterior, corto | 70,57 | 7,13 | 140,32 | 8,410 |
| BF16 anterior con lecturas compactas, corto | 69,97 | 9,77 | 102,34 | 8,410 |
| BF16 release, corto | 109,77 | 10,39 | 96,23 | 8,410 |
| BFP8_B experimental y cache BF16, corto | 99,96 | 10,23 | 97,72 | 7,702 |
| BF16 anterior, 128 tokens | 114,01 | 6,61 | 151,25 | 8,410 |
| BF16 release, 128 tokens | 197,86 | 9,62 | 103,97 | 8,410 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible; unicamente se reporta la coincidencia de 76/76 decisiones greedy frente a la referencia en CPU.

## Requisitos de hardware

- GPU o acelerador: una tarjeta Tenstorrent Blackhole P150B, con asignaciones de simulador y vendor PCI verificados por la puerta de hardware del lanzador.
- VRAM/DRAM: 8,410 GB de DRAM del dispositivo tras la carga con BF16 (7,702 GB con la opcion BFP8_B y cache BF16). Los pesos BF16 descargados ocupan 9,079 GB en disco en dos shards.
- CPU: Python 3.10 o superior, cuatro hilos configurados con `OMP_NUM_THREADS=4`, `OPENBLAS_NUM_THREADS=1` y `TOKENIZERS_PARALLELISM=false`; dependencias NumPy, `tokenizers`, y `huggingface_hub` si se usa la cache del Hub.
- Software: entorno Linux TT-Metal con el par TT-NN 0.81.1 y PyTorch 2.11.0+cpu.
- No cabe en GPU de consumo: el port depende de TT-NN y la puerta de hardware rechaza configuraciones distintas de Blackhole.
- Opciones de despliegue: solo el lanzador propio del repositorio (`entry/launch.py`); no se soportan vLLM, llama.cpp, Ollama, TGI ni `AutoModel.from_pretrained`.
- Latencia y throughput: prefill de 109,77 tokens/s con entrada corta y 197,86 tokens/s con 128 tokens; decode de 10,39 y 9,62 tokens/s respectivamente, con 96,23 y 103,97 ms por paso. Un prefill separado alcanzo un maximo muestreado de 8,4 GB de DRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-P150 (este port) | 4B | No especificado; guardas de 1.024/128 tokens | 109,77 prefill y 10,39 decode tokens/s en P150B | Apache-2.0 | Hugging Face, sin checkpoint convertido |
| allenai/DR-Tulu2-4B | 4B | No disponible | No disponible | Apache-2.0 | Hugging Face (checkpoint BF16 fijado) |
| Alternativas CUDA de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion sustentada por la informacion es frente al modelo base: mismo peso y licencia, pero el port restringe el alcance a texto plano, batch 1 y decodificacion greedy, y excluye vision, herramientas y bucle de agente. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance funcional reducido: una unica tanda de texto plano con prefijo de razonamiento vacio; sin torre de vision, busqueda, recuperacion web ni bucle de agente.
- Guardas de longitud: 1.024 tokens de entrada y 128 de salida, impuestas por software, no por la ventana real del modelo; solo se midieron las longitudes indicadas.
- Decodificacion exclusivamente greedy: no hay muestreo, lo que limita la diversidad de respuestas.
- No compatible con `AutoModel.from_pretrained` ni con el widget de inferencia de Hugging Face.
- Rendimiento medido sobre secuencias fijas; no mide velocidad de escritura libre. La ultima fila experimental con BFP8_B fue mas lenta en la prueba corta.
- Sin fallback a TT-NN: cualquier operacion no cubierta provoca un error en lugar de degradar a CPU.
- Riesgo de alucinacion: no evaluado en la model card; las unicas comprobaciones son de coincidencia greedy, no de calidad factual.
- Sesgos e idiomas: no se documentan sesgos ni el conjunto de idiomas soportados.
- La licencia Apache-2.0 permite uso comercial del codigo y los pesos, pero el despliegue exige hardware Tenstorrent Blackhole y un entorno TT-Metal concreto, lo que restringe su portabilidad.
- El repositorio no incluye los pesos: el usuario debe descargar y verificar los 9,079 GB del checkpoint original y su tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/DR-Tulu2-4B-P150
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- Checkpoint fijado: https://huggingface.co/allenai/DR-Tulu2-4B/tree/bde87918a2252548660c1ed7cdb46bc87fc341d9
- TT ByteBridge: https://github.com/Topabaem05/tt-bytebridge
