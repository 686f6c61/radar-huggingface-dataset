# AEUPH/jinxai-qwen3-8b-nc5-unclamped-edge

## Resumen

`AEUPH/jinxai-qwen3-8b-nc5-unclamped-edge` es una variante cuantizada del modelo `Qwen/Qwen3-8B` de Alibaba Qwen, publicada por el usuario AEUPH bajo el paraguas de un proyecto llamado JINXAI NEXUS. El autor describe una reconstruccion del modelo base mediante una tecnica propia denominada NC5-UE (Null-Core 5 con bordes sin recortar), que combina un nucleo nulo implicito del 92 % de los pesos con fronteras en FP16 sin limitar para conservar pesos atipicos (outliers) de atencion.

El resultado declarado es un checkpoint de 4,39 GB frente a los 15,26 GB originales (3,47 veces mas pequeno), con 252 capas lineales cuantizadas a 2,562 bits efectivos por peso y una retencion del 100 % de los super-pesos atipicos. El modelo se presenta orientado a edge AI y a su transmision mediante un protocolo MCP propio del autor.

La relevancia practica es limitada: se trata de un experimento de cuantizacion no convencional con metricas de fidelidad moderadas (similitud coseno media de 0,635 y RMSE de 0,0205 frente al original), sin benchmarks de tareas publicados y con una infraestructura de despliegue ligada a servicios externos del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B con cuantizacion NC5-UE (nucleo nulo + bordes FP16 sin recortar) |
| Parametros totales | 8B (heredados del modelo base Qwen/Qwen3-8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la ficha no lo confirma) |
| Tipos de cuantizacion | NC5-UE a 2,562 bits efectivos por peso en 252 capas lineales; bordes en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 4,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer denso de 8.000 millones de parametros. Sobre ese checkpoint, el autor aplica una transformacion de cuantizacion propietaria llamada NC5-UE (Sparse Boundary Routing Architecture), que segun la model card funciona asi: el 92 % del interior de cada fila se colapsa en un "nucleo nulo" implicito (`0/0/0/0/0`) que se representa como operaciones de salto (skip-ops) y no se transmite por el cable MCP; el 8 % restante de cada fila se mantiene en FP16 sin recortar para preservar pesos atipicos y picos de atencion.

Se aplican dos salvaguardas declaradas: un gobernador de densidad de borde por fila limitado al 10 % (para evitar divergencia de warp) y un techo suave de outliers solo por encima de |x| > 1e4 para evitar desbordamientos a Inf/NaN. No se menciona ningun entrenamiento adicional, ajuste fino, RLHF ni DPO: se trata de una reconstruccion post-entrenamiento del checkpoint base, realizada segun el autor sobre una GPU NVIDIA A16 en Vultr.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3-8B, aunque degradados por la cuantizacion agresiva a 2,562 bits efectivos.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante concreta.
- Capacidades de agente y razonamiento multi-paso: no confirmadas; el autor menciona integracion con su propio protocolo MCP 2.0 (72 herramientas en vivo) para enrutar deltas dispersos.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo de pensamiento (etiquetas think): no confirmado en la model card de esta variante.
- Vision y audio: no soportados.

## Casos de uso

- Despliegue en dispositivos edge con memoria limitada: el checkpoint ocupa 4,39 GB frente a 15,26 GB del original, lo que permite cargarlo en GPUs de consumo con 8 GB de VRAM o en placas embebidas con suficiente memoria unificada, a costa de una fidelidad reducida frente al modelo base.
- Experimentacion en tecnicas de cuantizacion extrema: util como referencia reproducible (SHA-256 publicado) para investigar el efecto de colapsar el 92 % de los pesos y preservar solo outliers en FP16.
- Integracion con el ecosistema JINXAI MCP 2.0: el autor ofrece un portal MCP con 72 herramientas y un estimador de descarga para ComfyUI, pensado para enrutar deltas dispersos hacia nodos remotos.
- Prototipado de asistentes conversacionales de bajo coste: el pipeline es `text-generation` y la licencia Apache 2.0 permite uso comercial, aunque la calidad real no esta respaldada por benchmarks.
- Evaluacion comparativa de fidelidad de cuantizacion: las metricas publicadas (similitud coseno 0,635, RMSE 0,0205) sirven como linea base para comparar con otras tecnicas como GPTQ, AWQ o GGUF Q4.
- Pruebas de concepto en entornos sin GPU dedicada: al reducir el peso a menos de 5 GB, es viable ejecutarlo en CPU con bibliotecas que carguen safetensors, siempre que se acepte una latencia alta y una calidad degradada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son de fidelidad frente al modelo base:

| Metrica | Valor |
|---|---|
| Tamano del modelo base | 15,26 GB |
| Tamano NC5-UE | 4,39 GB (3,47x menor) |
| Capas lineales cuantizadas | 252 tensores a 2,562 bits/weight efectivos |
| Retencion de outliers | 100,00 % |
| Similitud coseno media | 0,635163 |
| RMSE medio | 0,020511 |
| SHA-256 | cff35429421c30d3a8b5ef64676094fb52e4f455cd8554270b7bcb8d017a0d76 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB en FP16 de los bordes mas overhead de activaciones, dado un checkpoint de 4,39 GB (cifra no confirmada por el autor).
- GPU recomendadas: el autor cita una NVIDIA A16 para la reconstruccion; para inferencia, cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente.
- Compatibilidad con GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en tarjetas de 8 GB el margen es ajustado.
- Opciones de despliegue: el formato es safetensors, por lo que encaja con vLLM, TGI o transformers; no se menciona compatibilidad con llama.cpp, GGUF ni Ollama. El autor ofrece un portal MCP 2.0 y un estimador de descarga para ComfyUI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| AEUPH/jinxai-qwen3-8b-nc5-unclamped-edge | 8B | No disponible | 4,39 GB | Apache 2.0 | Cuantizacion NC5-UE a 2,562 bits efectivos; similitud coseno 0,635 con el base |
| Qwen/Qwen3-8B (original) | 8B | No disponible en esta ficha | 15,26 GB | Apache 2.0 | Modelo base sin cuantizar; calidad de referencia |
| Cuantizaciones GGUF Q4 de Qwen3-8B | 8B | Igual que el base | ~4,5-5 GB | Apache 2.0 | Tecnica estandar y ampliamente soportada en llama.cpp y Ollama |
| Cuantizaciones AWQ/GPTQ 4-bit de Qwen3-8B | 8B | Igual que el base | ~4-5 GB | Apache 2.0 | Estandar industrial con soporte en vLLM y TGI |

## Limitaciones y advertencias

- La similitud coseno media de 0,635 frente al modelo base indica una divergencia sustancial de representaciones; la calidad de generacion puede degradarse de forma notable respecto a Qwen3-8B.
- No hay benchmarks de tareas publicados, por lo que no se puede verificar el rendimiento real en codigo, matematicas o razonamiento.
- La tecnica NC5-UE es propietaria y no esta documentada fuera de la model card; el codigo de reconstruccion no se enlaza en la informacion disponible.
- El despliegue recomendado por el autor depende de servicios externos (portal MCP, wiki de GitHub, subreddit) cuya disponibilidad y mantenimiento no estan garantizados.
- El campo de idiomas no esta informado; el soporte multilingue del modelo base puede no conservarse tras la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones independientes hace arriesgado su uso en produccion sin validacion previa.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan los del modelo base con posible amplificacion por la cuantizacion.
- El repositorio tiene 96 descargas y 0 likes, sin evidencia de adopcion o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEUPH/jinxai-qwen3-8b-nc5-unclamped-edge
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Portal MCP 2.0: https://mcp.dubwarz.live/
- Estimador de descarga para ComfyUI: https://mcp.dubwarz.live/comfy-estimator
- Wiki tecnica: https://github.com/aeuphoraex/jinxai-nexus-mcp/wiki
- Comunidad oficial: https://www.reddit.com/r/dubwarz/
