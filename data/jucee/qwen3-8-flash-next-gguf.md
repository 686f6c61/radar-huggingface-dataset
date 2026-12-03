# jucee/Qwen3.8-Flash-Next-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de gran escala desarrollado por Qwen (Alibaba) y distribuido en este repositorio como cuantizacion GGUF por el usuario jucee, orientada especificamente a la ejecucion en Apple Silicon mediante la aplicacion Jucee. El modelo base cuenta con 187.604.114.048 parametros (aproximadamente 187,6 mil millones), lo que lo situa en la categoria de modelos densos de gran tamano, y se distribuye bajo la licencia Qwen Community License 1.0.

Este repositorio concreto no contiene los pesos originales en safetensors, sino conversiones GGUF en dos niveles de cuantizacion (Q4 y Q2) que permiten ejecutar el modelo en equipos con memoria unificada de 64 a 128 GB o superior, algo impensable con los pesos en precision completa. La propuesta de valor es clara: hacer accesible un modelo de casi 190 mil millones de parametros en hardware de consumo Apple (Mac Studio, MacBook Pro con chip M5) mediante tecnicas de cuantizacion agresiva, decodificacion especulativa MTP integrada y, opcionalmente, clustering por Thunderbolt 5 RDMA.

La relevancia actual del repositorio radica en que demuestra un flujo de despliegue local de modelos frontera en macOS, con benchmarks medidos y comparaciones directas frente a exo, otra solucion de inferencia distribuida. Incluye ademas un sidecar de vision (mmproj en Q8_0), lo que indica capacidades multimodales en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no especificados en la informacion) |
| Parametros totales | 187.604.114.048 (~187,6 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks cubren hasta 32K tokens) |
| Tipos de cuantizacion | Q4 (Fresh), Q2 (Squeezed), mmproj Q8_0 para vision |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen/Qwen3.8-Flash-Next: no se especifica si es un transformer denso, un modelo con mezcla de expertos (MoE) o una arquitectura hibrida. El dato de parametros totales (187,6 B) corresponde a los pesos en safetensors del modelo original, pero no se desglosa en parametros activos, lo que impide confirmar si se trata de un modelo denso o disperso. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras).

La innovacion tecnica documentada en este repositorio se centra en el plano de la inferencia, no en el entrenamiento: las conversiones GGUF de antirez y ggml-org, el uso de decodificacion especulativa MTP (multi-token prediction) integrada en Jucee, y la capacidad de repartir la inferencia entre varios Mac mediante Thunderbolt 5 RDMA. El sidecar de vision en Q8_0 sugiere que el modelo base incorpora un codificador visual, aunque sus caracteristicas no se detallan.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el repositorio).
- Procesamiento de vision: el repositorio incluye un sidecar `mmproj-Qwen3.8-Flash-Next-Q8_0.gguf` de 0,6 GiB, lo que habilita entrada de imagenes.
- Decodificacion especulativa MTP integrada en el runtime Jucee, que acelera la generacion.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs compatibles con OpenAI u otros esquemas.
- Ejecucion distribuida en cluster de Mac via Thunderbolt 5 RDMA (co-prefill).
- Soporte de contexto largo: los benchmarks miden rendimiento hasta 32K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno en un Mac Studio o MacBook Pro con 64-128 GB de memoria unificada, sin enviar datos a la nube, gracias a las cuantizaciones Q2 y Q4 que reducen los pesos residentes a 41,7 y 69,7 GiB respectivamente.
- Analisis de documentos e imagenes en escritorio: con el sidecar de vision Q8_0, se puede emplear para tareas de comprension de capturas, diagramas o documentos escaneados dentro de un flujo de trabajo local en macOS.
- Procesamiento de contexto largo en una sola maquina: los benchmarks a 16K y 32K tokens (121,6 tok/s en decodificacion a 16K en Mac Studio) lo hacen adecuado para resumir o consultar documentos extensos sin truncar.
- Inferencia distribuida en laboratorio o pequeno equipo: mediante Thunderbolt 5 RDMA y Jucee, varios Mac pueden cooperar para servir el modelo con mayor throughput (5.323 tok/s de prefill a 32K en modo co-prefill), util para prototipos de investigacion que no disponen de GPUs de datacenter.
- Desarrollo y pruebas de aplicaciones de IA en macOS: al ser compatible con endpoints, se puede usar como backend local para probar integraciones de agentes o pipelines antes de desplegar en la nube.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Jucee frente a exo en escenarios de contexto variable (4K, 16K, 32K) y validar estrategias de cuantizacion agresiva en hardware Apple.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Jucee v0.1.0 (Q4, MTP integrado) con exo 0.3.70 en Mac Studio (M5 Ultra, 256 GB) y MacBook Pro (M5 Max, 128 GB), con cache KV en frio y 128 tokens de salida.

| Modo / Prompt | Jucee v0.1.0 | Comparacion (exo 0.3.70) |
|---|---|---|
| TB5 Co-Prefill · 32K | 5.323 tok/s prefill · 108,7 tok/s decodificacion (3,3x prefill) | 1.620 tok/s prefill · 38,8 tok/s decodificacion |
| 1x Mac Studio · 16K | 121,6 tok/s decodificacion · 4.864 tok/s prefill (2,8x) | 43,5 tok/s decodificacion · 2.693 tok/s prefill |
| 1x MacBook Pro (128 GB) · 4K / 16K / 32K | 80,5 / 73,2 / 65,2 tok/s decodificacion · 1.822 / 1.796 / 1.769 tok/s prefill | Cabe en RAM en MacBook Pro de 128 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria residente de pesos: 69,7 GiB con Q4 (Fresh) y 41,7 GiB con Q2 (Squeezed). Adicionalmente, el repositorio ocupa 95,4 GiB en disco en n-gramas y 165 GiB / 137 GiB respectivamente para los ficheros GGUF.
- Mac con memoria unificada: Q4 requiere un Mac de 96 o 128 GB o superior; Q2 funciona en un Mac de 64 GB o superior.
- GPU recomendadas: chips Apple M5 Ultra (Mac Studio, 256 GB) y M5 Max (MacBook Pro, 128 GB) segun los benchmarks publicados. No se proporcionan datos para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Apple Silicon de gama alta (M5 Max/Ultra). No se documenta compatibilidad con RTX 4090 u otras GPUs de consumo por VRAM insuficiente (69,7 GiB en Q4 excede los 24 GB de una RTX 4090).
- Opciones de despliegue: Jucee (aplicacion macOS, Apache 2.0), con soporte de decodificacion especulativa MTP y clustering Thunderbolt 5 RDMA. El formato GGUF es compatible con llama.cpp y derivados, aunque los benchmarks solo se han validado con Jucee y exo.
- Latencia y throughput: 121,6 tok/s de decodificacion en Mac Studio a 16K; 80,5 / 73,2 / 65,2 tok/s en MacBook Pro a 4K / 16K / 32K; 108,7 tok/s en co-prefill TB5 a 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (este repo, GGUF) | 187,6 B | no disponible (benchmarks hasta 32K) | Qwen Community License 1.0 | GGUF Q4/Q2 + mmproj Q8_0 | Optimizado para Apple Silicon via Jucee |
| Qwen/Qwen3.8-Flash-Next (original) | 187,6 B | no disponible | Qwen Community License 1.0 | safetensors | Pesos completos, requiere hardware de datacenter |
| antirez/qwen3.8-flash-next-gguf | 187,6 B | no disponible | Qwen Community License 1.0 | GGUF | Conversion original espejada por este repo |
| ggml-org/Qwen3.8-Flash-Next-GGUF | 187,6 B | no disponible | Qwen Community License 1.0 | GGUF + mmproj | Conversion de referencia de ggml-org |

No se dispone de datos de rendimiento comparativo con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q2 es muy agresiva: reduce los pesos a 41,7 GiB, lo que previsiblemente degrada la calidad frente a Q4, aunque no se publican metricas de perplexity o calidad en la informacion disponible.
- El repositorio no documenta los idiomas soportados ni el comportamiento multilingue, por lo que no se puede garantizar calidad fuera del ingles o el chino sin evaluacion previa.
- No se detallan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- La licencia Qwen Community License 1.0 impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- El rendimiento medido corresponde exclusivamente a Apple Silicon con Jucee y exo; no hay datos de latencia o throughput en GPUs NVIDIA, AMD o en CPU.
- El modelo requiere hardware de gama alta (Mac de 64 GB minimo en Q2, 96-128 GB en Q4), lo que limita su adopcion a equipos relativamente recientes.
- La fecha de creacion del repositorio (2026-11-25) y la del modelo base deben verificarse, ya que la informacion procede de la model card y puede contener datos no contrastados.
- El sidecar de vision Q8_0 (0,6 GiB) asume que el modelo base es multimodal, pero no se documentan las capacidades visuales concretas ni su calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jucee/Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Conversion original (antirez): https://huggingface.co/antirez/qwen3.8-flash-next-gguf
- Conversion de referencia (ggml-org): https://huggingface.co/ggml-org/Qwen3.8-Flash-Next-GGUF
- Aplicacion Jucee: https://jucee.ai
- Releases de Jucee (DMG): https://github.com/bitnautlabs/jucee/releases/latest
- Codigo fuente de Jucee: https://github.com/bitnautlabs/jucee
