# jayyun98/Looped-Qwen4-35B-A3B-GGUF

## Resumen

Looped Qwen4-35B-A3B es una distribucion en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario jayyun98 (Synchopate) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un empaquetado que combina el backbone MaxQ original de Qwen con un adaptador denominado "Trained T2" que introduce una profundidad recurrente: las capas 12 a 27 se ejecutan dos veces compartiendo los pesos del backbone pero con caches independientes. El resultado es un modelo que, sin aumentar el numero de parametros, incrementa el computo efectivo por token.

El paquete esta pensado para inferencia local en CPU y Apple Silicon, con un unico fichero GGUF de 17,43 GB que incluye la tabla de n-gramas y un lanzador que aplica el adaptador aprendido. Es relevante para desarrolladores que quieren ejecutar un modelo de gran tamano en hardware de consumo sin GPU dedicada, a costa de una latencia mayor y de depender de un runtime especifico (llama-modchip v3.4.0) que no es el llama.cpp estandar.

La informacion publicada por el autor es escasa en cuanto a arquitectura detallada, datos de entrenamiento y evaluacion estandarizada; los unicos datos de rendimiento son pruebas internas sobre 16 prompts de reparacion de codigo en Python ejecutadas en un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen4) con bucle recurrente sobre capas 12-27 aplicado via adaptador; runtime llama-modchip |
| Parametros totales | 56.376.690.560 (56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere arquitectura MoE con ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF MaxQ (16 GB, un unico fichero AllInOne); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con licencia adicional del runtime llama-modchip) |
| Formato de pesos | GGUF (17,43 GB) + sidecar del adaptador Trained T2 |

## Arquitectura y entrenamiento

El backbone es Qwen4-35B-A3B en su conversion MaxQ, un transformer de Qwen con 56,4 mil millones de parametros totales. El nombre "A3B" sugiere una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parametros activos por token, aunque la model card no lo confirma explicitamente. Sobre este backbone, el autor aplica un adaptador "Trained T2" que hace que las capas 12 a 27 se ejecuten dos veces, compartiendo los pesos pero manteniendo caches KV independientes por pasada. Esto es una forma de profundidad recurrente que incrementa el computo sin anadir parametros.

El adaptador se distribuye como sidecar separado del GGUF principal: el fichero GGUF es el backbone MaxQ sin modificar, y el bucle aprendido se aplica mediante el lanzador incluido. El autor indica que abrir solo el GGUF en una aplicacion generica no aplica el adaptador Trained T2; es necesario usar el runtime llama-modchip v3.4.0 y el script de arranque proporcionado. No se detallan datos de entrenamiento del adaptador (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (la model card esta redactada en ingles y los ejemplos son prompts de codigo).
- Razonamiento y reparacion de codigo Python: el autor reporta pruebas sobre prompts de reparacion de codigo.
- Inferencia local en CPU (x86-64 con AVX2) y Apple Silicon, sin GPU dedicada.
- Chat en navegador mediante el lanzador incluido (servidor en 127.0.0.1:8080).
- Modo "thinking" desactivado por defecto en el lanzador; no se detalla si se puede reactivar.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reparacion de codigo Python en local: el modelo se ha evaluado sobre prompts de reparacion de codigo, por lo que puede usarse como asistente de correccion de errores en un flujo de desarrollo sin conexion a la nube, aprovechando que el paquete incluye todo lo necesario en un unico GGUF de 17,43 GB.
- Chat conversacional en portatil Apple Silicon: el lanzador arranca un servidor local en el navegador, adecuado para prototipado rapido y uso personal en un Mac con M-series, sin necesidad de GPU dedicada.
- Inferencia en servidores x86-64 sin GPU: al requerir solo AVX2 y glibc 2.30, puede desplegarse en contenedores Debian o Ubuntu en maquinas de CPU, util para entornos con restricciones de hardware.
- Experimentacion con profundidad recurrente: investigadores interesados en tecnicas de bucle de capas pueden comparar el adaptador Trained T2 con el modo "cold" (bucle sin entrenar) usando el flag `--cold` del lanzador.
- Evaluacion de eficiencia de tokens: el autor reporta que Trained T2 genera menos tokens que el modelo stock para el mismo numero de aciertos (798 frente a 2.050 en cuatro prompts), lo que puede interesar a quien optimice coste por respuesta en entornos CPU.
- Despliegue en entornos air-gapped: al ser un paquete autocontenido con verificacion de integridad (SHA-256 publicado), encaja en escenarios con conectividad limitada donde se descarga una vez y se ejecuta localmente.

## Benchmarks y rendimiento

Los unicos datos publicados son pruebas internas del autor sobre 16 prompts de CPU en un Apple M5 Pro con 10 hilos. No son benchmarks estandarizados (MMLU, HumanEval, GSM8K) y no se comparan con modelos de referencia de la industria.

| Prueba | Trained T2 | Stock | Titus v2.2 T2 |
|---|---|---|---|
| Prompts de reparacion Python (4) | 3/4 | 3/4 | no disponible |
| Tokens generados en esos 4 prompts | 798 | 2.050 | 901 |
| Puntuacion total (16 prompts CPU) | 9/16 | 9/16 | 10/16 |
| Tokens generados en los 16 prompts | 2.742 | 4.158 | no disponible |

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. El autor advierte que los recuentos de tokens no miden velocidad.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU; el paquete esta disenado para inferencia en CPU y Apple Silicon. Para GPU no se proporcionan estimaciones.
- GPU recomendadas: no disponible. El autor no menciona despliegue en GPU.
- CPU: x86-64 con AVX2 y glibc 2.30 o superior, o Apple Silicon (probado en M5 Pro con 10 hilos).
- Memoria RAM: no especificada; el fichero GGUF ocupa 17,43 GB, por lo que se necesita al menos esa cantidad mas el overhead del runtime y las caches.
- Cabe en GPU de consumo: no confirmado; el foco del paquete es CPU y Apple Silicon.
- Opciones de despliegue: llama-modchip v3.4.0 (runtime especifico), lanzador `qwen4-chat.sh` con servidor web local. No se menciona compatibilidad con vLLM, Ollama, llama.cpp estandar ni TGI.
- Latencia y throughput: no disponibles. El autor indica explicitamente que los recuentos de tokens no miden velocidad y que el rendimiento nativo en Linux no se midio en la prueba de humo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B (Trained T2) | 56,4 mil M totales | no disponible | 9/16 en 16 prompts CPU propios | Apache 2.0 | GGUF 17,43 GB |
| Shokou 3x Q4 (Looped Qwen4-35B-A3B) | mismo backbone | no disponible | sin comparacion directa publicada | no disponible | GGUF Q4_K_M 36,01 GB + cabeza MTP |
| Titus v2.2 T2 (variante del mismo backbone) | mismo backbone | no disponible | 10/16 en los mismos 16 prompts | no disponible | no disponible |

El autor senala que la comparacion con Shokou 3x Q4 es solo de tamano de descarga y que no existe una comparacion de calidad o throughput emparejada. No se dispone de comparaciones con modelos de otros fabricantes.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar (llama-modchip v3.4.0): el GGUF no funciona correctamente en aplicaciones genericas; sin el lanzador y el sidecar, el bucle aprendido no se aplica.
- Rendimiento medido unicamente en 16 prompts internos de CPU; no hay evaluacion estandarizada ni comparacion con modelos de referencia.
- El rendimiento nativo en Linux no se midio; la prueba en contenedor Debian x86-64 se hizo bajo emulacion.
- No se detallan datos de entrenamiento del adaptador, sesgos conocidos ni tasas de alucinacion.
- Idiomas soportados no declarados; la model card y los ejemplos estan en ingles.
- Longitud de contexto no especificada, lo que limita la planificacion de casos de uso con documentos largos.
- La licencia Apache 2.0 del modelo convive con una licencia separada del runtime llama-modchip, que debe revisarse para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El SHA-256 publicado permite verificar integridad, pero el autor no ofrece garantias sobre el adaptador sidecar mas alla de su propia exportacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF
- Descarga directa del GGUF: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-GGUF/resolve/main/Synchopate-Qwen4-35B-A3B-MaxQ-16GB-AllInOne.gguf
- Version MLX para Apple Silicon: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX
- Comparativa de adaptadores: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/ADAPTER_COMPARISON.md
- Metodologia y resultados de benchmarks: https://huggingface.co/jayyun98/Looped-Qwen4-35B-A3B-MLX/blob/main/docs/BENCHMARKS.md
- Runtime llama-modchip v3.4.0: https://github.com/Synchopate/llama-modchip/releases/tag/v3.4.0
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion MaxQ del backbone: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Variante Shokou 3x Q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
