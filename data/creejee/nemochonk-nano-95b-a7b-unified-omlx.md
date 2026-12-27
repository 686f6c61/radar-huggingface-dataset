# CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX

## Resumen
NemoChonk-Nano-95B-A7B Unified-oMLX es un repositorio de cuantizaciones en formato MLX (oMLX) para Apple Silicon derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. El nombre indica una arquitectura de mezcla de expertos (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos. Esta pensado para ejecutar el modelo en Macs con memoria unificada, algo que en su formato original seria inviable en dichos equipos.

El repo consolida nueve builds MLX oQ*e con decodificacion especulativa mediante MTP (multi-token prediction), distribuidos en dos pistas: Derisked, con alineacion de seguridad de Mistral y una modificacion de razonamiento denominada Concise v2, y Heretic-Uncensored, orientada a investigacion de seguridad y red-teaming. Ocupa 253 GB en el repositorio, pero HuggingFace Xet deduplica automaticamente los shards identicos entre pistas.

Su relevancia actual es practica: permitir a usuarios de Apple Silicon ejecutar un modelo de 95B MoE con cuantizaciones de 2 a 4 bits con MTP, con instrucciones explicitas de descarga selectiva para no clonar el repositorio completo. No hay benchmarks publicados, descargas registradas ni informacion de idiomas en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferido del sufijo A7B y referencia a 56 expertos MoE); detalles exactos no disponibles |
| Parametros totales | 95.000 millones (segun el nombre del modelo) |
| Parametros activos | Aproximadamente 7.000 millones (segun sufijo A7B) |
| Longitud de contexto | No disponible (se menciona un presupuesto de 4K en la evaluacion de Concise v2) |
| Tipos de cuantizacion | MLX oQ2e, oQ2.5e (solo Derisked), oQ3e, oQ3.5e, oQ4e con MTP |
| Idiomas soportados | No disponibles (la pista Derisked menciona uso multilingue como caso de uso) |
| Licencia | mistral-5-ecosystem-open-weight-license (declarada como "other" con nombre y enlace al fichero LICENSE.md) |
| Formato de pesos | safetensors (shards de MLX, libreria mlx) |

## Arquitectura y entrenamiento
El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE de 95B parametros totales con unos 7B activos. El repositorio indica que las modificaciones realizadas en las pistas no tocan ningun experto MoE (0/56 expertos modificados), de modo que las ediciones de comportamiento se aplican sobre el tronco denso. Las cuantizaciones incluyen MTP (multi-token prediction) como mecanismo de decodificacion especulativa que acelera la generacion.

Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se describen dos modificaciones del autor: "Concise v2" (beta*=1.00), que reduce las iteraciones de razonamiento entre un 45 % y un 54 % (etiquetas think) y mejora la tasa de finalizacion con presupuesto de 4K tokens; y "Arm H4", un ajuste del tronco denso orientado a reducir falsos rechazos en la pista Heretic-Uncensored. El origen del modelo y el proceso de destilacion del nombre NemoChonk no estan documentados en la ficha.

## Capacidades
- Generacion de texto, razonamiento y codigo (segun los casos de uso declarados para la pista Derisked).
- Matematicas y uso multilingue (mencionados como casos de uso declarados).
- Capacidad de razonamiento con etiquetas think, modificada por Concise v2 para producir cadenas mas cortas.
- Decodificacion especulativa mediante MTP (multi-token prediction).
- Operacion en Apple Silicon mediante MLX y el servidor oMLX (CLI mlx_lm y omlx serve).
- Pista Heretic-Uncensored con menor tasa de falsos rechazos para prompts sensibles.
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso
- Desarrollo en Mac de escritorio: ejecutar el modelo con mlx_lm o omlx serve usando cuantizacion oQ3.5e (54,24 GB) en un Mac con 64 GB de memoria unificada, apropiado porque el formato MLX y MTP reducen huella y latencia respecto a pesos en BF16.
- Asistente de codigo local: la pista Derisked declara el codigo como caso de uso principal; la cuantizacion oQ4e (58,47 GB) en Macs de 96-128 GB preserva mayor precision para tareas de programacion.
- Uso general en equipos con 48 GB de memoria unified: la tier oQ2e (38,74 GB) permite cargar el modelo en Macs de 48 GB, aunque con menor calidad de cuantizacion.
- Investigacion de seguridad y red-teaming: la pista Heretic-Uncensored, con el ajuste Arm H4, esta orientada a prompts sensibles y evaluacion de falsos rechazos en escenarios controlados.
- Escritura creativa con menos negativas: la pista Heretic-Uncensored puede usarse para generacion creativa que en modelos alineados activaria rechazos, siempre dentro de los terminos de la licencia.
- Servidor local HTTP: omlx serve expone una API en localhost para integrar el modelo en herramientas que consuman una API local, apuntando --model-dir a la carpeta padre de la pista y seleccionando la tier en la interfaz o peticion.
- Evaluacion comparativa de razonamiento conciso: el uso de Concise v2 con presupuesto de 4K permite medir finalizacion y longitud de cadenas de razonamiento respecto al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva de la ficha es la reduccion de longitud de las iteraciones de razonamiento entre un 45 % y un 54 % con Concise v2 y la mejora de finalizacion con presupuesto de 4K, sin valores numericos de precision.

## Requisitos de hardware
- Inferencia en Apple Silicon con memoria unificada segun la guia del repo: 48 GB para oQ2e (38,74 GB) o oQ2.5e (42,37 GB, solo Derisked); 64 GB para oQ3e (50,02 GB) u oQ3.5e (54,24 GB, recomendada); 96-128 GB o mas para oQ4e (58,47 GB).
- El repositorio no contempla GPU NVIDIA para esta variante; para NVIDIA Blackwell existe un repo separado (Unified-Basalt) y para llama.cpp/Ollama/LM Studio existe Unified-GGUF.
- No cabe en GPUs de consumo con 24 GB en su formato MLX original; el repo no ofrece cuantizaciones por debajo de oQ2e en MLX.
- Despliegue: omlx serve (con --model-dir a la carpeta padre de la pista) y mlx_lm.generate (con --model a la carpeta de la tier). La libreria declarada es mlx.
- Latencia y throughput: no disponibles; el uso de MTP implica decodificacion especulativa pero no se publican cifras.
- Descarga selectiva obligatoria: hf download con --include "Derisked/oQ3.5e-mtp/*" y --local-dir; no se recomienda git clone ni hf download sin filtro por el tamano del repo (253 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B Unified-oMLX (este) | 95B totales / ~7B activos | No disponible | Sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | MLX para Apple Silicon; variantes GGUF, Strata y Basalt en repos separados |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | Sin datos en la ficha | No disponible en la informacion proporcionada | Modelo base de Hugging Face |
| CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF | Mismo base | No disponible | Sin datos | No disponible en la informacion proporcionada | GGUF para llama.cpp, LM Studio, Ollama |

No se dispone de datos suficientes para comparar con otros modelos de 95B MoE o con alternativas MLX de terceros.

## Limitaciones y advertencias
- Calidad reducida por cuantizacion: las tiers oQ2e y oQ2.5e comprimen a cerca de 2 bits, lo que puede degradar precision, coherencia y adherencia a instrucciones.
- La pista Heretic-Uncensored reduce falsos rechazos; implica mayor probabilidad de generar contenido sensible y no debe desplegarse en entornos de produccion sin filtros adicionales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Idiomas soportados no declarados; el soporte multilingue es una mencion de caso de uso y no una garantia.
- Contexto efectivo no documentado; el presupuesto de 4K mencionado corresponde a la evaluacion de Concise v2, no a una especificacion oficial de longitud de contexto.
- Licencia mistral-5-ecosystem-open-weight-license: es una licencia "other" con terminos propios en LICENSE.md; deben revisarse las clausulas de uso comercial, atribucion y redistribucion antes de desplegar.
- Uso exclusivo de Apple Silicon con memoria unificada; no es directamente desplegable en vLLM, TGI o GPUs NVIDIA sin recurrir a los repos GGUF o Basalt.
- El repositorio contiene nueve builds en dos pistas; descargar sin filtro implica cientos de GB. oMLX y mlx-lm usan rutas distintas (carpeta padre frente a carpeta hoja), lo que provoca errores si se confunden.
- No hay resultados de benchmarks, descargas ni likes registrados; el modelo es reciente (creado el 26 de diciembre de 2026) y sin validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-GGUF
- Variante Strata: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Strata
- Variante Basalt: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-Basalt
- Licencia: https://huggingface.co/CreeJee/NemoChonk-Nano-95B-A7B-Unified-oMLX/blob/main/LICENSE.md
