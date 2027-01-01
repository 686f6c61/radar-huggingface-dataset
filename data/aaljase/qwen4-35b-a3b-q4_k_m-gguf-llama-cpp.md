# aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF-llama.cpp

## Resumen

Repositorio de cuantizacion GGUF de Qwen4-35B-A3B, un modelo multimodal de la familia Qwen4 de Alibaba (Qwen Team), en su variante MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo mantiene el usuario aaljase y no es un modelo propio: es un empaquetado de los shards oficiales publicados por unsloth, fusionados en un unico archivo Q4_K_M con `llama-gguf-split` para evitar los problemas de carga de los GGUF particionados en `llama-server`.

La cuantizacion emplea Unsloth Dynamic v3.5 (UD-Q4_K_M), lo que permite ejecutar la arquitectura hibrida Qwen4 (`qwen4exp`) en hardware de consumo con un peso de archivo de aproximadamente 35 GB. Incluye 20.000 millones adicionales de parametros de embedding n-gram, que explica el desajuste entre los 35B nominales y los 56.376.690.560 parametros atomicos reportados por el Hub.

Es relevante para desarrolladores porque, frente a las distribuciones fragmentadas, ofrece un unico `.gguf` que funciona directamente con `-hf` en `llama-server` y en Ollama, con soporte de contexto nativo de 1.048.576 tokens (sin dilatacion, segun la model card) y modo razonamiento configurable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (hibrida: Gated DeltaNet + Qwen Sparse Attention MoE) |
| Parametros totales | 35B (3B activos) + 20B de embedding n-gram; 56.376.690.560 en metadatos del Hub |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_M` (Unsloth Dynamic v3.5) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, archivo unico fusionado (`llama-gguf-split`) |

## Arquitectura y entrenamiento

`qwen4exp` combina capas de Gated DeltaNet (mecanismo de atencion lineal recurrente con estado delta) con atencion dispersa de Qwen y una mezcla de expertos que activa 3.000 millones de parametros de los 35.000 millones totales por token. La model card menciona ademas 20.000 millones de parametros de embedding n-gram, lo que sugiere un componente de memoria n-grama asociado al modelo base. Es una arquitectura multimodal y usa una vision projector externo (`mmproj`) para entradas de imagen y video, que no esta incluido en este `.gguf` y debe tomarse de `unsloth/Qwen4-35B-A3B-GGUF`.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO: la model card de este repositorio no los detalla, y pertenecen a la ficha del modelo base. La contribucion tecnica de este repositorio es exclusivamente operativa: fusionar los shards en un solo archivo para que `llama-server` los cargue sin incidencias.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles en la informacion proporcionada).
- Razonamiento con niveles configurables: `xhigh`, `high` (por defecto), `low` y `off`; las etiquetas think se activan como modo de razonamiento por defecto.
- Razonamiento con niveles configurables: `xhigh`, `high` (por defecto), `low` y `off`, controlados mediante parametros del servidor.
- Modalidad imagen-texto (pipeline `image-text-to-text`), siempre que se cargue el `mmproj` adecuado con la opcion `--mmproj` de `llama-server`.
- Entrada de video segun la propia model card, supeditada al mismo projector.
- Contexto extremadamente largo: 1.048.576 tokens nativos, una ventana muy por encima de los 128K de la generacion anterior.
- Uso en modo servidor compatible con endpoints estilo OpenAI (`endpoints_compatible` en los tags del repositorio).

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens nativos se pueden cargar libros completos, expedientes o transcripciones de audio de horas en una sola peticion y hacer preguntas sobre ellos sin fragmentar.
- Despliegue local con llama.cpp o Ollama: al ser un unico `.gguf` Q4_K_M, se puede arrancar con `llama-server -hf aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF-llama.cpp` o con `ollama run hf.co/...`, ideal para estaciones de trabajo sin orquestacion de shards.
- Asistente de razonamiento por niveles: usar `reasoning_effort=high` para tareas de analisis y `off` con `temperature=0.7` y `presence_penalty=1.5` para respuestas rapidas de baja latencia en el mismo despliegue.
- Procesamiento de imagenes y documentos escaneados: combinado con el `mmproj`, se puede usar como endpoint local de OCR y extraccion de tablas sin depender de APIs externas.
- Chat multi-turno con memoria larga: las capas hibras DeltaNet + atencion dispersa estan pensadas para reducir el coste de atencion en contextos muy largos, adecuado para agentes con historial extenso.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion dinamica de tercera generacion sobre el modelo base, es una referencia para medir la perdida de calidad frente a BF16 en tareas de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye tablas de evaluacion propias ni del modelo base.

## Requisos de hardware

- VRAM estimada para inferencia: el archivo cuantizado ocupa 35,2 GB en disco, de modo que se necesita al menos ~36 GB en GPU; con la ventana completa de 1.048.576 tokens la KV cache eleva mucho el requisito y obliga a repartir capas con `--n-gpu-layers` o a usar offload parcial.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; para contexto reducido, una RTX 4090 (24 GB) funciona solo con offload parcial a RAM.
- GPUs de consumo: cabe completo en configuraciones con 48 GB o mas (RTX A6000, RTX 6000 Ada, dos RTX 4090); en 24 GB o 32 GB no cabe completo en VRAM en Q4_K_M.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), Ollama, y servidores compatibles con GGUF; los formatos safetensors usan vLLM o TGI, pero para esta cuantizacion solo llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF-llama.cpp` | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache 2.0 | GGUF Q4_K_M archivo unico | Empaquetado de unsloth, 0 descargas |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache 2.0 | GGUF dividido en shards | Fuente oficial de la cuantizacion; incluye `mmproj` |
| `Qwen/Qwen4-35B-A3B` | 35B (3B activos) | 1.048.576 | Apache 2.0 | safetensors (BF16) | Modelo base sin cuantizar |

Las tres opciones comparten pesos y arquitectura; la diferencia practica es el formato y el empaquetado. Este repositorio es el mas conveniente para llama.cpp en un solo archivo, pero no incluye el projector visual.

## Limitaciones y advertencias

- Repositorio de terceros con 0 descargas y 1 like, publicado el 31 de diciembre de 2026: es un empaquetado sin auditoria ni validacion publica extensa en el momento de la redaccion.
- El `.gguf` solo contiene los pesos del modelo de lenguaje; sin el `mmproj` de `unsloth/Qwen4-35B-A3B-GGUF` no hay capacidades de imagen ni video.
- Al ser una cuantizacion Q4_K_M, cabe esperar perdida de precision frente al modelo base BF16, especialmente en razonamiento largo y en tareas de codigo; no hay benchmarks publicados que la cuantifiquen.
- Riesgo de alucinacion estandar en modelos generativos, agravado por la ventana de 1M tokens: conviene verificar citas y datos cuando el contexto es muy extenso.
- Sesgos: no disponibles en la informacion proporcionada; dependen del modelo base y de la composicion de su dataset, no documentada aqui.
- Idiomas: la model card no indica lista de idiomas, solo que el modelo es conversacional; la calidad multilingue no esta garantizada sin datos de la evaluacion del base.
- Licencia: el modelo base es Apache 2.0, pero conviene revisar los terminos del repositorio de unas horas atras si se usa en produccion.
- Requiere ~36 GB para cargar los pesos completos; en 24 GB de VRAM funciona solo con offload a RAM, con la penalizacion de latencia correspondiente.

## Enlaces

- [Hugging Face: aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF-llama.cpp](https://huggingface.co/aaljase/Qwen4-35B-A3B-Q4_K_M-GGUF-llama.cpp)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Cuantizacion de origen: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- [Blog de Qwen Team: Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b)
