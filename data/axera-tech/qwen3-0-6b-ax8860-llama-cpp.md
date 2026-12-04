# AXERA-TECH/Qwen3-0.6B-AX8860-llama.cpp

## Resumen

Qwen3-0.6B-AX8860-llama.cpp es una distribucion empaquetada del modelo Qwen3-0.6B de Alibaba Qwen, adaptada por AXERA-TECH para ejecutarse sobre la NPU de cuatro nucleos del SoC AX8860 mediante una bifurcacion de llama.cpp. No se trata de un modelo nuevo, sino de una compilacion con kernels precompilados (axmodel) y pesos cuantizados en NVFP4 pensada para inferencia en placa embebida, no en GPU de escritorio. El paquete incluye binarios aarch64 (`llama-server`, `llama-cli`, `llama-completion`, `llama-perplexity`, `llama-bench`), scripts de ejecucion y de benchmark, y la plantilla de chat.

El modelo base Qwen3-0.6B es un transformer denso de 28 capas y unos 752 millones de parametros, con licencia Apache 2.0. Esta version mantiene esa licencia y anade el soporte hardware especifico de AXERA. La relevancia actual radica en que demuestra la viabilidad de servir un LLM conversacional en un SoC de inferencia de bajo consumo con decodificacion de aproximadamente 170 token/s en prompt corto, lo que abre la puerta a asistentes locales en dispositivos de borde sin GPU dedicada.

La ficha se centra en lo que el autor documenta; los datos no publicados en la model card se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 28 capas, texto unicamente |
| Parametros totales | 751.632.581 (segun safetensors del modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 9216 celdas por defecto (configurable con `CTX=<n>`) |
| Tipos de cuantizacion | NVFP4 (pesos del modelo de lenguaje, 484 MB) |
| Idiomas soportados | no disponible (la model card no detalla idiomas; el modelo base Qwen3 es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen306b-nvfp4.gguf`) + kernels axmodel en `kernels/` |
| Tamano del repo | 0.6 GB |
| Hardware objetivo | NPU de 4 nucleos del SoC AX8860 (aarch64) |
| Runtime requerido | `/opt/lib` del SDK AX8860 (medido en V0.9.0) |
| Commits de llama.cpp | indicado en `BIN_COMMIT` (fork ZHEQIUSHUI/llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 28 capas basado en Qwen3-0.6B. La adaptacion de AXERA no modifica la arquitectura del modelo, sino que sustituye el camino de computo por kernels optimizados para la NPU: un kernel de prefill con 256 filas fijas y un kernel de decode de 1 fila, ambos distribuidos sobre los cuatro nucleos del AX8860. Los pesos del modelo de lenguaje se almacenan en NVFP4 (formato de 4 bits con escalas por bloque), lo que reduce el peso a 484 MB.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF/DPO). Esos datos corresponden a la model card original de Qwen3-0.6B, no incluida aqui. La innovacion tecnica destacable de este paquete es el despliegue de un LLM conversacional completo sobre NPU de borde con llama.cpp, incluyendo servidor compatible con la API de OpenAI y benchmark reproducible (`bench.sh`).

## Capacidades

- Generacion de texto y conversacion multi-turno (modelo conversacional, plantilla `chat_template.jinja`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.
- Capacidad multilingue del modelo base Qwen3 (no detallada en esta model card).
- Servidor compatible con la API de OpenAI (`llama-server`), util para integrarse con clientes existentes.
- Modo de completado de linea de comandos (`llama-completion`) y CLI interactiva (`llama-cli`).
- Evaluacion de perplejidad (`llama-perplexity`) con muestra en chino (`ppl_zh.txt`).
- Benchmark integrado (`llama-bench`, `bench.sh`).
- No incluye vision: es un modelo de texto puro, sin codificador visual.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta model card.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo se sirve con `llama-server` sobre la NPU del AX8860 y atiende peticiones compatibles con la API de OpenAI, adecuado para cajas inteligentes, terminales o equipos industriales sin GPU.
- Completado de comandos en terminal: `llama-completion` permite autocompletar lineas de comandos en un entorno aarch64 con latencia de primer token de 25,1 ms en prompt corto.
- Atencion al cliente local: conversaciones multi-turno con hasta 9216 celdas de contexto, sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de documentos cortos: con prefill de 7832,5 token/s en prompt de 1592 tokens, es viable resumir o clasificar textos de extension moderada en placa.
- Prototipado y validacion de despliegues en NPU: el paquete incluye scripts de benchmark y verificacion (`SHA256SUMS`), lo que facilita medir rendimiento antes de integrar en producto.
- Educacion e investigacion en sistemas embebidos: permite estudiar el comportamiento de un LLM cuantizado a 4 bits sobre acelerador dedicado con metricas reproducibles (decode de 127,5 a 169,7 token/s).
- Servicio de inferencia monousuario: con `-np 1` recomendado, encaja en escenarios de un unico usuario concurrente donde prima la eficiencia energetica sobre el throughput agregado.

## Benchmarks y rendimiento

Datos medidos por el autor con `sh bench.sh` en la misma placa AX8860, decodificacion greedy, `-b 256 -ub 256`, contexto de 9216 celdas:

| Metrica | Valor |
|---|---|
| Carga del servidor | 4 s |
| Primer token, prompt corto (14 tokens de prefill) | 25,1 ms |
| Prefill, prompt largo (1592 tokens) | 203,3 ms (7832,5 token/s) |
| Decode, prompt corto | 169,7 token/s |
| Decode, prompt largo | 127,5 token/s |
| Ocupacion de CMM | 1638 MB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC AXERA AX8860 con NPU de cuatro nucleos; el paquete no esta pensado para GPU de escritorio.
- Runtime: librerias de placa en `/opt/lib` del SDK AX8860 (numeros medidos en SDK V0.9.0).
- Memoria: ocupacion de CMM de 1638 MB para el modelo y kernels; el peso GGUF es de 484 MB.
- Arquitectura de binarios: aarch64, enlazados estaticamente contra las librerias de sistema de la placa.
- No cabe en GPU de consumo convencional como RTX 4090 porque los kernels son especificos de la NPU AX8860; no se documenta una ruta de ejecucion en GPU.
- Opciones de despliegue: `run.sh -s 18700` para servidor compatible con OpenAI, `run.sh "prompt" 128` para generacion puntual, `bench.sh` para benchmark.
- Concurrencia: se recomienda `-np 1`, ya que una sola peticion ocupa los cuatro nucleos NPU.
- Latencia y throughput: ver tabla de benchmarks (25,1 ms al primer token en prompt corto; 127,5-169,7 token/s de decode).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-AX8860-llama.cpp (este) | 752 M | 9216 celdas | Apache 2.0 | NPU AX8860 | NVFP4, llama.cpp, servidor OpenAI |
| Qwen/Qwen3-0.6B (base) | 752 M | no disponible en esta ficha | Apache 2.0 | GPU/CPU generica | Pesos originales, sin kernels AX8860 |
| Otras distribuciones de Qwen3-0.6B en GGUF | 752 M | segun configuracion | Apache 2.0 | CPU/GPU | No verificadas en la informacion disponible |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del hardware AX8860 y del SDK V0.9.0; los binarios no son portables a otras plataformas.
- Prefill con kernel fijo de 256 filas: hay que mantener `-b 256 -ub 256`; lotes mayores se reenvian por paginacion desde el host.
- Contexto limitado a 9216 celdas por defecto; ampliarlo depende de la asignacion de KV de llama.cpp y de la memoria disponible.
- Concurrencia practicamente nula: los cuatro nucleos NPU los consume una sola peticion, por lo que el throughput agregado es bajo.
- Modelo de 0,6 B: menor calidad de razonamiento y mayor riesgo de alucinacion que modelos de mayor tamano; no apto para tareas que exijan alta precision factual sin verificacion.
- Cuantizacion NVFP4: posible perdida de calidad frente a los pesos originales en precision completa; no se publican metricas de degradacion.
- Sesgos: no documentados en esta model card; heredados del corpus de entrenamiento del modelo base Qwen3.
- Idiomas: no se detalla la cobertura en esta distribucion; conviene validar el idioma objetivo antes de produccion.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso en producto depende ademas de las condiciones del SDK y del hardware AXERA.
- Los scripts descargados de Hugging Face pueden perder permisos de ejecucion; deben invocarse con `sh`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-0.6B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Fork de llama.cpp usado: https://github.com/ZHEQIUSHUI/llama.cpp
- AXERA-TECH (web corporativa): https://axera-tech.com/en
- Producto M57 de AXERA: https://www.axera-tech.com/en/product/2826.html
