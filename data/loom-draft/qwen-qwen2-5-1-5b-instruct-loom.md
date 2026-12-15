# loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF no modificado `Qwen/Qwen2.5-1.5B-Instruct-GGUF` en cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y su proposito no es ofrecer un modelo nuevo, sino empaquetar Qwen2.5-1.5B-Instruct para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), con especial atencion al chip Strix Halo (gfx1151).

El paquete se genero con `loom-port` (commit `40c6eb6cf9`) sin intervencion de un LLM en el bucle, y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`. Es relevante ahora porque permite ejecutar un modelo instructivo de 1.5B parametros en hardware AMD integrado mediante un runtime alternativo a llama.cpp, aunque el propio autor advierte de que se trata de un runtime en estado draft y de que las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

Al tratarse de un envoltorio de despliegue, las capacidades reales del modelo son las de Qwen2.5-1.5B-Instruct: un transformer denso de 1.5B parametros con ventana de contexto de 32.768 tokens, licencia MIT y soporte multilingue heredado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct); empaquetado como programas Loom |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados de Qwen2.5, multilingue) |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (paquete Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | loom-serve (hrx-loom 0.3.0; requiere build desde el commit de loom-port) |
| Backend | AMD ROCm / hrx-system, dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parametros desarrollado por Alibaba Qwen. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen y no se reproducen aqui.

Lo especifico de este repositorio es el empaquetado: `loom-port` traduce el GGUF `qwen2.5-1.5b-instruct-q4_k_m.gguf` (checkpoint `91cad51`) a un conjunto de programas `.loom` y a un fichero `weights.loom`, acompanados de `tokenizer.json`, `llm_config.json`, `model.json` y `info.json`. El paquete no modifica los pesos del modelo; solo cambia el formato de ejecucion. El runtime `loom-serve` se compila contra ROCm/hrx-system y soporta opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son las empleadas en las mediciones del autor.

## Capacidades

- Generacion de texto conversacional e instructiva en el estilo de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de un solo turno o multi-turno.
- Generacion de codigo y matematicas a nivel de modelo de 1.5B (capacidad limitada por el tamano).
- Soporte multilingue heredado del modelo base (no se detalla la lista de idiomas en la informacion disponible).
- API compatible con OpenAI mediante `loom-serve` (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion.
- Tool calling: estado "no determinado" en la model card del paquete.
- Sampling (temperature, top_k, seed): estado "no determinado".
- Razonamiento con etiquetas think: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen o audio: no aplicable.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD integrada: el modelo se sirve con `loom-serve` sobre `amdgpu://` y responde a peticiones OpenAI-style, adecuado para prototipos de chat en Strix Halo sin depender de CUDA.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, entre otras) que permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos de hasta 32.768 tokens: resumenes, extraccion de informacion y preguntas sobre textos extensos en una unica peticion.
- Generacion de codigo asistida en entornos de desarrollo con GPU AMD: el modelo puede completar funciones y explicar codigo, aunque su tamano de 1.5B limita la complejidad de las tareas.
- Clasificacion y etiquetado de texto por lotes: al ser un modelo pequeno y cuantizado en Q4_K_M, es viable ejecutarlo en hardware modesto para tareas de extraccion de entidades o categorizacion.
- Base para fine-tuning o destilacion: al estar bajo licencia MIT y en formato GGUF/Loom, puede usarse como punto de partida para ajustes especificos o como referencia de comparacion en experimentos de cuantizacion.
- Integracion en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom`, lo que facilita su despliegue en flujos de trabajo que ya usan ese gestor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "no se han vuelto a medir" y que las puertas de correccion aparecen como "not yet re-measured". Tampoco se incluyen resultados de MMLU, HumanEval, GSM8K ni comparativas numericas frente a llama.cpp en este repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del modelo (1.5B en Q4_K_M) es del orden de 1-2 GB de pesos, pero el paquete no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no se documenta; el runtime Loom esta orientado a ROCm/hrx-system y no se mencionan GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (con `hrx-loom[hf]==0.3.0` o build desde el commit `40c6eb6cf9` de loom-port) y Lemonade (`lemonade pull`).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (GGUF) | 1.5B | 32.768 | MIT | Hugging Face (Qwen) | Modelo base sin empaquetar; ejecutable con llama.cpp, Ollama, vLLM, etc. |
| Qwen-Qwen2.5-1.5B-Instruct-loom (este) | 1.5B | 32.768 | MIT | Hugging Face (loom-draft) | Mismos pesos; empaquetado para Loom/ROCm; runtime draft |
| Llama 3.2 1B Instruct | 1.2B | 128.000 | Llama 3.2 Community License | Hugging Face (Meta) | Alternativa de tamano similar; licencia no MIT |
| Gemma 2 2B Instruct | 2.6B | 8.192 | Gemma Terms of Use | Hugging Face (Google) | Mayor tamano y contexto menor; licencia con restricciones |

La comparativa se limita a datos de catalogo; no hay resultados de benchmarks en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- Runtime en estado draft: la model card advierte de que los programas se generaron con loom-port `40c6eb6cf9` y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Mediciones y puertas de correccion sin actualizar: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion.
- Tool calling y sampling sin determinar: la model card marca ambas funciones como "not determined".
- Concurrencia limitada a 1 peticion, lo que restringe su uso en produccion con trafico simultaneo.
- Capacidades del modelo base: al ser un modelo de 1.5B parametros, su razonamiento, codigo y matematicas son limitados en comparacion con modelos de mayor tamano; riesgo de alucinacion en tareas complejas.
- Idiomas: la lista de idiomas soportados no se detalla en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuyas condiciones no se detallan aqui.
- Sin datos de sesgos conocidos en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-1.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
