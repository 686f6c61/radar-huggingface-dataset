# ggufvault/Lumine2-i1-GGUF

## Resumen

Lumine2-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Lumine2, un modelo de 9.650 millones de parametros desarrollado por LumineResearch a partir de la linea Qwen3.5-9B. La version aqui descrita ha sido generada por ggufvault mediante cuantizacion ponderada con matriz de importancia (imatrix), lo que permite ejecutar el modelo en hardware de consumo con llama.cpp, Ollama, LM Studio o Jan sin necesidad de GPUs de datacenter.

El modelo esta orientado a tareas de agente generalista y game-agent, con soporte para control de teclado y raton, capacidades multimodales (imagen y video, segun la plantilla de chat) y modo de razonamiento (thinking). Su relevancia actual radica en que ofrece un modelo de casi 10.000 millones de parametros con licencia Apache 2.0, contexto conversacional y soporte de tool calling en un formato listo para despliegue local.

La ficha cubre la variante i1-GGUF con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M; las cuantizaciones K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (linea Qwen3.5-9B, segun la model card) |
| Parametros totales | 9.197.093.888 (metadatos del Hub) / 9,65B (model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); K-quants en repo separado |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Lumine2 se construye sobre la arquitectura de la familia Qwen3.5-9B, un transformer denso de 9.650 millones de parametros. La model card no detalla la composicion del dataset de preentrenamiento ni si se aplicaron fases de RLHF o DPO; unicamente referencia el dataset LumineResearch/Lumine2-data como material de entrenamiento del modelo base. La plantilla de chat indica que el checkpoint se entreno con `add_non_thinking_prefix=False`, es decir, sin prefijo implicito de razonamiento, y que la plantilla soporta contenido multimodal (imagen y video) mediante tokens especiales de vision.

La innovacion tecnica destacable de esta variante es el proceso de cuantizacion: ggufvault aplica cuantizacion ponderada con matriz de importancia (imatrix) usando el corpus `bartowski_v6`, una mezcla estratificada de chat multiturno, tool calling, matematicas con cadena de pensamiento y codigo. El fichero `imatrix.dat` se incluye en el repositorio, con 40 chunks de 512 tokens (aproximadamente 20.480 tokens de calibracion). Se emplea proteccion de tensores (`sota_protect`) para preservar las capas mas sensibles en las cuantizaciones agresivas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking (la plantilla de chat esta preparada para ello).
- Tool calling y function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades de agente generalista y game-agent, con control de teclado y raton.
- Capacidades multimodales: la plantilla de chat contempla imagenes y video mediante tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>` y equivalentes para video.
- Operacion en tiempo real (etiqueta `real-time` en los tags del repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Agente de juego automatizado: el modelo esta etiquetado como game-agent y keyboard-and-mouse, por lo que puede integrarse en pipelines que traducen observaciones de pantalla en acciones de teclado y raton, con la latencia reducida que ofrecen las cuantizaciones IQ4.
- Asistente conversacional local multilingue: con soporte de ingles y chino y plantilla ChatML, es adecuado para desplegar un chatbot en Ollama o LM Studio en estaciones de trabajo sin GPU de datacenter.
- Automatizacion de tool calling en flujos internos: el formato `<tool_call>` con JSON permite conectar el modelo a APIs internas (calendario, CRM, busqueda) mediante function calling estandar.
- Generacion y revision de codigo en local: la calibracion imatrix incluye codigo Python y chain-of-thought matematico, lo que mejora la fidelidad en tareas de programacion respecto a cuantizaciones sin imatrix.
- Analisis de capturas de pantalla o video en tiempo real: la plantilla multimodal permite pasar imagenes o video al modelo para tareas de descripcion, extraccion de informacion o control de interfaz.
- Prototipado de agentes multi-paso: el modo thinking y el soporte de tool calling permiten construir bucles de razonamiento y accion en entornos de investigacion con hardware modesto.
- Despliegue en edge o portatiles: la cuantizacion IQ3_M reduce el peso del modelo hasta aproximadamente 4-5 GB, lo que permite ejecutarlo en equipos con 8 GB de RAM o VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo describe el corpus de calibracion y el metodo de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB para IQ4_NL/IQ4_XS y 4-5 GB para IQ3_M, segun el tamano del repo (27,2 GB totales para todas las variantes) y el numero de parametros (9,65B).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con 8 GB o mas puede ejecutar las variantes IQ4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para IQ4_XS/IQ4_NL, y en 6 GB para IQ3_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con soporte de `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lumine2-i1-GGUF | 9,65B | No disponible | Apache 2.0 | GGUF en HF |
| Qwen3.5-9B (modelo upstream) | 9B | No disponible | Apache 2.0 (segun lineage) | Pesos originales en HF |
| Lumine2-GGUF (K-quants) | 9,65B | No disponible | Apache 2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la diferencia principal entre Lumine2-i1-GGUF y Lumine2-GGUF es el metodo de cuantizacion (imatrix frente a K-quants estaticos).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado principalmente en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como modelo generativo de 9,65B, presenta riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto: la longitud de contexto no esta indicada en la informacion disponible; conviene verificarla en el modelo base antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base LumineResearch/Lumine2 y del upstream Qwen3.5-9B.
- Caveats para produccion: las cuantizaciones IQ3_M pueden degradar la calidad en tareas de razonamiento y codigo; para produccion se recomienda IQ4_XS o IQ4_NL, o las K-quants del repositorio separado. La plantilla de chat requiere `--jinja` en llama.cpp para funcionar correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Lumine2-i1-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Upstream Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de K-quants: https://huggingface.co/ggufvault/Lumine2-GGUF
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Lumine2-i1-GGUF/resolve/main/imatrix.dat
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
