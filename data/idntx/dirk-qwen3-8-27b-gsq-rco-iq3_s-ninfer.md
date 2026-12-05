# idntx/Dirk-Qwen3.8-27B-GSQ-RCO-IQ3_S-ninfer

## Resumen

Dirk-Qwen3.8-27B-GSQ-RCO-IQ3_S-ninfer es un artefacto de inferencia empaquetado para el motor NInfer v3, derivado del modelo base Qwen3.8-27B (Qwen/Qwen3.8-27B) y convertido desde una cuantizacion GGUF intermedia (peculiar-ragdoll/Dirk-Qwen3.8-27B-GGUF). No es un checkpoint en formato GGUF, SafeTensors ni Transformers: es un contenedor propietario `.ninfer` que solo puede cargarse con el motor NInfer sobre GPUs NVIDIA CUDA. El autor del empaquetado es idntx.

El modelo subyacente emplea la arquitectura `Qwen3_5ForCausalLM`, un transformer de 64 capas con un diseno de atencion mixta: una de cada cuatro capas usa atencion completa y el resto atencion lineal, lo que reduce el coste de atencion en contextos largos. El artefacto incluye tambien una cabeza MTP (multi-token prediction) para decodificacion especulativa, lo que permite acelerar la generacion mediante draft tokens. El modelo base se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha es practica: demuestra un flujo de despliegue de un modelo de 27B en una GPU de consumo (RTX 5070 Ti de 16 GB) mediante cuantizacion agresiva IQ3_S combinada con atencion lineal y especulacion MTP. El tamano del artefacto es de 12,1 GB, y las estadisticas de sesion reportadas por el autor muestran un uso real en tareas con tool calling sobre Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer con atencion mixta: 1 de cada 4 capas full attention, resto linear attention) |
| Parametros totales | no disponible (el modelo base se denomina 27B; el recuento exacto no se detalla) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262144 posiciones maximas en configuracion; el ejemplo de lanzamiento limita a 65000 tokens |
| Tipos de cuantizacion | IQ3_S como cuantizacion principal (mezcla de bloques GGUF: iq1_m, iq2_s, iq2_xs, iq2_xxs, iq3_s, iq3_xxs, iq4_xs, q2_k, q4_k, q6_k, mas bf16 y fp32 en tensores no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (artefacto propietario del motor NInfer, no GGUF ni SafeTensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 64 capas con hidden size 5120, 24 cabezas de atencion y 4 cabezas KV (GQA), dimension de cabeza 256 e intermediate size 17408. La innovacion arquitectonica principal es la atencion mixta: cada cuarta capa emplea atencion completa, mientras que las restantes usan atencion lineal con 16 cabezas de clave (dimension 128) y 48 cabezas de valor (dimension 128), con kernel de convolucion lineal de dimension 4. Emplea RoPE con theta 10.000.000, factor de rotacion parcial 0.25 y secciones MRoPE `[11, 11, 10]`, lo que sugiere soporte multimodal en el modelo original (aunque el proyector de vision no esta incluido en este artefacto).

El artefacto incorpora una cabeza MTP (`Qwen3_5MTP`) para decodificacion especulativa, con 3 draft tokens configurados en el ejemplo de lanzamiento. La conversion desde GGUF preserva los bloques cuantizados sin recuantizar: NInfer almacena los payloads GGUF y realiza la multiplicacion de matrices cuantizada en tiempo de ejecucion, con activaciones cuantizadas a q8_1 BF16 y acumulacion en FP32. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva mediante el componente `Qwen3_5ForCausalLM`.
- Tool calling: las estadisticas de sesion reportadas incluyen 24 llamadas a herramientas en 25 peticiones completadas, con recuperacion de markup de herramientas.
- Decodificacion especulativa mediante cabeza MTP, con configuracion de draft tokens (3 en el ejemplo).
- Soporte de contexto largo: hasta 262144 posiciones en configuracion, limitado a 65000 en el ejemplo de lanzamiento.
- Gestion de cache de prefijo: las estadisticas muestran una tasa de acierto de cache ponderada por tokens del 82,3% (837.446 tokens cacheados de 1.018.133 de prompt).
- Capacidades multilingues: no disponible.
- Vision: el proyector de vision del GGUF original no esta incluido, por lo que este artefacto es solo texto.
- Etiquetas think: no se mencionan en la informacion disponible; no se confirma modo de razonamiento explicito.

## Casos de uso

- Asistente de codigo con tool calling en local: el modelo puede emitir llamadas a herramientas (24 en la sesion reportada) e integrarse en flujos de edicion de codigo, ejecucion de tests y consultas a repositorios, aprovechando la cuantizacion IQ3_S para caber en 16 GB de VRAM.
- Agente conversacional multi-turno con cache de prefijo: la tasa de acierto de cache del 82,3% en prompts largos permite mantener conversaciones extensas con coste reducido de reprocesamiento, adecuado para atencion al cliente o asistentes de documentacion.
- Procesamiento de documentos largos: con contexto configurable de hasta 65000 tokens, puede resumir o extraer informacion de contratos, informes o codebases completas en una sola pasada.
- Automatizacion de tareas de escritorio en Windows: el ejemplo de lanzamiento usa `ninfer-serve.exe` en Windows 10 con una RTX 5070 Ti, lo que lo hace apto para agentes locales que controlan herramientas del sistema mediante API compatible con OpenAI.
- Prototipado de pipelines de agentes con especulacion: la cabeza MTP con 3 draft tokens permite medir el impacto de la decodificacion especulativa en latencia (TTFT mediana de 0,595 s, latencia total mediana de 10,9 s) antes de escalar a produccion.
- Evaluacion de cuantizaciones agresivas: util para investigadores que comparan IQ3_S frente a otras cuantizaciones en terminos de calidad y velocidad en GPUs de consumo, dado que el artefacto preserva los bloques GGUF sin recuantizar.
- Despliegue de un modelo de 27B en hardware de gama consumer: el artefacto de 12,1 GB demuestra la viabilidad de ejecutar modelos de esta escala en GPUs de 16 GB con atencion lineal y KV cache comprimida (`rk4v4-e8`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta estadisticas de una sesion interactiva real, no un benchmark sintetico:

| Metrica | Observado |
|---|---|
| Peticiones completadas | 25 |
| Peticiones rechazadas | 2 (context length exceeded) |
| Tokens de prompt | 1.018.133 |
| Tokens de salida | 51.971 |
| Tokens de prompt cacheados | 837.446 |
| Tokens de prompt no cacheados | 180.687 |
| Tasa de acierto de cache (ponderada por tokens) | 82,3% |
| TTFT | media 4,43 s; mediana 0,595 s; rango 0,152–33,1 s |
| Latencia total por peticion | media 22,29 s; mediana 10,9 s; rango 0,531–79,2 s |
| Latencia de cola | media 21,5 ms; rango 13,3–33,3 ms |
| Llamadas a herramientas | 24 |
| Avisos de recuperacion de markup | 1 |

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 12,1 GB en disco; con KV cache (`rk4v4-e8`), headroom de 300 MiB y tail de 1024 tokens en f16, el ejemplo esta disenado para una GPU de 16 GB.
- GPU recomendadas: NVIDIA RTX 5070 Ti 16 GB (configuracion reportada); previsiblemente compatible con RTX 4080/4090, RTX 5080/5090 y GPUs profesionales A100/H100 por mayor margen de VRAM, aunque no se confirma en la informacion.
- Cabe en GPU de consumo: si, segun el ejemplo de lanzamiento en RTX 5070 Ti de 16 GB.
- Opciones de despliegue: exclusivamente el motor NInfer (`ninfer-serve.exe`), con API compatible con OpenAI. No es compatible con llama.cpp, Transformers, Ollama, vLLM ni TGI.
- Latencia y throughput: TTFT mediana de 0,595 s y latencia total mediana de 10,9 s por peticion en la sesion reportada; no se proporciona throughput en tokens por segundo.
- Sistema operativo: el ejemplo usa Windows 10; no se confirma soporte Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Dirk-Qwen3.8-27B-GSQ-RCO-IQ3_S-ninfer | ~27B (no confirmado) | 262144 (config.) / 65000 (ejemplo) | `.ninfer` | Apache 2.0 | Solo NInfer |
| Qwen/Qwen3.8-27B (base) | ~27B (no confirmado) | 262144 (config.) | Safetensors (presumible) | Apache 2.0 | Transformers, vLLM, etc. |
| peculiar-ragdoll/Dirk-Qwen3.8-27B-GGUF | ~27B (no confirmado) | no disponible | GGUF | Apache 2.0 | llama.cpp y derivados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al GGUF de origen es el formato contenedor y la inclusion de la cabeza MTP en un artefacto optimizado para NInfer; frente al modelo base, la cuantizacion IQ3_S reduce el peso a 12,1 GB a costa de posible perdida de calidad no cuantificada.

## Limitaciones y advertencias

- El artefacto solo funciona con el motor NInfer; no es cargable por llama.cpp, Transformers, Ollama, vLLM ni TGI, lo que limita la portabilidad y ata el despliegue a un runtime concreto.
- La cuantizacion IQ3_S es agresiva (mezcla de bloques de 1 a 6 bits); no se han publicado evaluaciones de la perdida de calidad frente al modelo en bf16.
- El proyector de vision del GGUF original no esta incluido: el artefacto es solo texto, aunque la configuracion MRoPE sugiere capacidades multimodales en el modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- La licencia Apache 2.0 del modelo base se mantiene, pero el formato `.ninfer` y el motor NInfer pueden tener condiciones propias no detalladas en la informacion.
- Las estadisticas de rendimiento provienen de una unica sesion en Windows 10 con una RTX 5070 Ti; no son reproducibles ni representativas de cargas de produccion.
- Se reportaron 2 peticiones rechazadas por exceso de longitud de contexto y 1 aviso de recuperacion de markup de herramientas, lo que indica fragilidad en el formateo de tool calls bajo carga.
- El contexto maximo practico en el ejemplo se limita a 65000 tokens, muy por debajo de las 262144 posiciones de la configuracion, por restricciones de VRAM.
- No hay informacion sobre el dataset de entrenamiento, alineamiento (RLHF/DPO) ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/idntx/Dirk-Qwen3.8-27B-GSQ-RCO-IQ3_S-ninfer
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF de origen: https://huggingface.co/peculiar-ragdoll/Dirk-Qwen3.8-27B-GGUF
- Binarios y quickstart para Windows/RTX 5070 Ti: https://huggingface.co/idntx/ninfer-qwen3.8-27b-win-5070ti-precision-tail
- Repositorio del motor NInfer (build de referencia): https://github.com/qwased/ninfer-16g-5070ti-qwen3.8-27b-gsq-rco-precision-tail/
