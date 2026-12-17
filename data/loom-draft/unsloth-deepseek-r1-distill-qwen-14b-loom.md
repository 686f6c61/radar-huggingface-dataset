# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom` es un paquete de ejecucion para la plataforma AMD Loom (herramienta de ROCm/hrx-system) que empaqueta el checkpoint GGUF `unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF` en su variante cuantizada Q4_K_M. No es un modelo nuevo: es una distribucion generada automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) que traduce los pesos GGUF a programas `.loom` y un archivo `model.json` para su despliegue en GPU AMD, especificamente orientado a Strix Halo (gfx1151).

El modelo subyacente es el destilado de DeepSeek-R1 sobre Qwen-14B, desarrollado por DeepSeek y reempaquetado por Unsloth, con 14.000 millones de parametros y una ventana de contexto configurada en 40.960 tokens por peticion. Su relevancia radica en que demuestra el flujo de portabilidad de modelos GGUF a un runtime alternativo a llama.cpp sobre hardware AMD, con API compatible con OpenAI y verificaciones de correctitud por etapas.

El paquete se publica bajo licencia MIT, con soporte de un unico request concurrente y un limite de 4.096 tokens de salida por defecto. Las mediciones de rendimiento y las puertas de correctitud en Strix Halo aun no se han vuelto a medir, por lo que el estado de calidad es preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de DeepSeek-R1 sobre Qwen-14B) |
| Parametros totales | 14.000 millones (14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado en programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Plataforma objetivo | AMD Loom (hrx-loom 0.3.0, Strix Halo gfx1151) |

## Arquitectura y entrenamiento

El modelo base es `DeepSeek-R1-Distill-Qwen-14B`, un destilado de DeepSeek-R1 sobre la arquitectura Qwen-14B. Se trata de un transformer denso de 14.000 millones de parametros, sin mezcla de expertos. El proceso de destilacion transfiere las capacidades de razonamiento del modelo R1 (originalmente de mayor tamano) a un modelo de 14B, lo que produce un modelo con modo de razonamiento (etiquetas think) y buen desempeno en tareas de matematicas y codigo.

El entrenamiento subyacente, la composicion del dataset y el uso de RLHF o DPO no estan documentados en la informacion disponible de este paquete. El paquete `loom` en si no modifica los pesos: la model card indica explicitamente "unmodified GGUF checkpoint" y que los programas `.loom` se generaron con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports de runtime.

La innovacion tecnica del paquete es el propio pipeline de generacion: `loom-port` compila el GGUF a programas `.loom` y un `model.json` con verificacion de sha256 de los archivos fuente. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion. No se documenta decodificacion especulativa (marcada como "not applicable"), ni atencion lineal, ni otras optimizaciones de arquitectura.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo de pensamiento heredados del destilado de DeepSeek-R1 (etiquetas think). La model card marca "reasoning / thinking" como "not applicable" en la tabla de features del runtime, por lo que el soporte efectivo del modo thinking en este paquete no esta confirmado.
- Tool calling / function calling: la model card lo marca como "not applicable".
- Agentes y razonamiento multi-paso: no soportado de forma nativa en este paquete (la puerta `agent` figura como "not yet re-measured").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no soportada ("not applicable").
- Audio: no soportado ("not applicable").
- Contexto largo: hasta 40.960 tokens por peticion, con 4.096 tokens de salida maxima.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Asistente de razonamiento en local sobre GPU AMD: el modelo puede ejecutarse con `loom-serve` o Lemonade en hardware Strix Halo para tareas de razonamiento y matematicas sin depender de servicios en la nube, aprovechando el contexto de 40.960 tokens para documentos largos.
- Procesamiento de documentos extensos: con 40.960 tokens de contexto, es adecuado para resumir o analizar contratos, informes tecnicos o articulos largos en una sola peticion, siempre que el caso no requiera concurrencia.
- Generacion y explicacion de codigo asistida: al heredar el destilado de R1 sobre Qwen-14B, el modelo mantiene capacidades de codigo y explicacion paso a paso, util en entornos de desarrollo con GPU AMD donde se quiera evitar la nube.
- Evaluacion de portabilidad de runtimes: este paquete sirve como banco de pruebas para comparar el runtime Loom frente a llama.cpp sobre el mismo GGUF, mediante las puertas de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`).
- Prototipado de API OpenAI-compatible en entornos locales: al exponer `/v1/chat/completions`, permite integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Investigacion en cuantizacion y despliegue en iGPU: el caso Q4_K_M sobre Strix Halo (gfx1151) es relevante para estudiar el rendimiento de modelos de 14B en GPUs integradas con memoria unificada.
- Educacion y demostraciones offline: el despliegue con `loom-fetch` y `loom-serve` permite montar un entorno reproducible sin conexion para ensenar destilacion y razonamiento en modelos de 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni comparativas frente a llama.cpp en esta publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Para un modelo de 14B en Q4_K_M, la estimacion habitual ronda los 8-10 GB de pesos, mas overhead de contexto; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU recomendadas: el paquete esta orientado a AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada. No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en GPUs con al menos ~10-12 GB de memoria disponible, aunque el soporte documentado es exclusivamente AMD via Loom/ROCm.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port), Lemonade (`lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom`) y `loom-fetch`. La model card advierte que la version publicada hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles (mediciones no realizadas). La opcion `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU y consume CPU mientras hay trabajo en vuelo; la model card indica que las mediciones de rendimiento usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom` | 14B | 40.960 | MIT | GGUF Q4_K_M empaquetado en `.loom` (Loom/ROCm) | Paquete experimental, sin mediciones en Strix Halo |
| `unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF` | 14B | no disponible en la informacion | MIT (heredada) | GGUF | Checkpoint fuente sin empaquetar; ejecutable con llama.cpp |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-14B` | 14B | 128K (segun documentacion habitual de Qwen) | MIT | safetensors | Modelo original de DeepSeek; requiere runtime estandar |

La comparativa con otros modelos de la misma categoria (por ejemplo, destilados de R1 sobre Llama o variantes de Qwen-14B) no esta disponible en la informacion proporcionada. La diferencia principal del paquete `loom` frente al GGUF de Unsloth es el runtime (Loom sobre ROCm en lugar de llama.cpp) y el empaquetado, no los pesos ni la arquitectura.

## Limitaciones y advertencias

- Estado preliminar: la model card se etiqueta como "Draft runtime" y advierte que hrx-loom 0.3.0 y Lemonade no pueden servir los programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin mediciones de calidad ni rendimiento: todas las puertas de correctitud y las mediciones en Strix Halo estan pendientes de re-medicion, por lo que no hay evidencia publicada de fidelidad frente a llama.cpp.
- Concurrencia limitada: 1 peticion concurrente, lo que descarta su uso como servidor multiusuario sin escalado adicional.
- Sin tool calling, vision, audio ni decodificacion especulativa: la model card marca estas capacidades como "not applicable".
- Modo de razonamiento no confirmado en el runtime: aunque el modelo base tiene etiquetas think, la tabla de features del paquete marca reasoning/thinking como "not applicable".
- Riesgo de alucinacion: no documentado en la informacion disponible, pero es un riesgo inherente a los modelos de 14B destilados en tareas de razonamiento abierto.
- Sesgos conocidos: no documentados.
- Idioma: no se especifican idiomas soportados; el modelo base Qwen tiene cobertura multilingue, pero el paquete no lo declara.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint fuente y del runtime Loom.
- Dependencia de hardware AMD: el paquete esta orientado a ROCm y Strix Halo; no hay soporte documentado para NVIDIA.
- Sin pipeline declarado en Hugging Face y con 0 descargas y 0 likes en el momento de la consulta, lo que indica un artefacto muy reciente y sin validacion comunitaria.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-14B-loom
- Checkpoint fuente (Unsloth GGUF): https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
