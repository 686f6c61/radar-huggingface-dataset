# loom-draft/unsloth-medgemma-27b-text-it-loom

## Resumen

`loom-draft/unsloth-medgemma-27b-text-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `medgemma-27b-text-it-Q4_K_M.gguf` de Unsloth, derivado a su vez de MedGemma 27B Text IT de Google. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del GGUF original sin modificar, y lo que anade el repositorio es la infraestructura necesaria para ejecutarlo sobre GPUs AMD concretas mediante el runtime Loom.

El paquete esta generado con la herramienta `loom-port` (sin intervencion de un LLM en el bucle) y esta dirigido a dos aceleradores especificos: la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`, con 113.664 tokens de contexto por peticion y 4 peticiones concurrentes.

Su relevancia es acotada pero clara: demuestra la viabilidad de servir un modelo medico de 27B en cuantizacion Q4_K_M sobre hardware AMD consumer y profesional, sin CUDA ni llama.cpp, mediante kernels generados automaticamente. El repositorio tiene 0 descargas y 0 likes, y las mediciones de rendimiento y las puertas de correccion figuran como "no re-measured", por lo que debe considerarse material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de MedGemma 27B Text IT; el paquete Loom no la redefine) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 113.664 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (unico peso incluido) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en programas `.loom` (`weights.loom`) |
| Tamano del repo | 0,0 GB reportado por Hugging Face (inconsistente con un 27B Q4_K_M; dato no fiable) |
| Modelo base | unsloth/medgemma-27b-text-it-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones |
| Runtime | hrx-loom 0.2.0 (`loom-fetch`, `loom-serve`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo. Los pesos corresponden al GGUF `medgemma-27b-text-it-Q4_K_M.gguf` publicado por Unsloth, que a su vez es una conversion del checkpoint MedGemma 27B Text IT de Google, un modelo multimodal de la familia Gemma orientado a texto medico (la variante "text-it" es la de solo texto, instruction-tuned). La arquitectura subyacente es, por tanto, la del transformer de Gemma, aunque la model card del paquete Loom no detalla capas, dimensiones ni datos de entrenamiento.

La innovacion tecnica del paquete esta en la capa de ejecucion: `loom-port` genera programas `.loom` (kernels y grafo de inferencia) especificos para las arquitecturas AMD gfx1151 y gfx1201, y `loom-serve` los ejecuta con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de completaciones GPU (`completion_spin_ns=4294967295`). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y un `model.json.lock` con los hashes sha256 de los ficheros de origen. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y respuesta conversacional en dominio medico, heredadas de MedGemma 27B Text IT.
- Razonamiento sobre documentos largos: la configuracion admite 113.664 tokens de contexto por peticion.
- API compatible con OpenAI (`/v1/chat/completions`), lo que permite integrarlo con clientes existentes sin adaptadores.
- Concurrencia de 4 peticiones simultaneas verificable mediante la puerta `consistency`.
- Tool calling: no aplicable segun la model card.
- Modo de razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable en este paquete (aunque exista una puerta `vision` en el esquema, figura como no medida).
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".

## Casos de uso

- Servicio de preguntas y respuestas sobre literatura medica: con 113.664 tokens de contexto se pueden cargar guias clinicas o articulos completos y formular preguntas sobre ellos en una sola peticion, sin trocear el documento.
- Despliegue en estaciones de trabajo AMD sin CUDA: el paquete esta pensado para Strix Halo y Radeon AI PRO R9700, de modo que un equipo con GPU AMD puede servir un modelo de 27B mediante `loom-serve` sin depender de llama.cpp ni de drivers NVIDIA.
- Prototipado de asistentes clinicos internos: la API compatible con OpenAI permite conectar el modelo a frameworks de agentes o interfaces de chat existentes cambiando solo la URL base.
- Evaluacion comparativa de runtimes: al incluir puertas de correccion (`golden`, `compare`, `logits`, `sampling`) frente a una referencia de llama.cpp sobre el mismo GGUF, sirve para validar la fidelidad numerica de kernels generados en hardware AMD.
- Procesamiento por lotes de informes y resumenes: con 4 peticiones concurrentes y 4.096 tokens de salida maxima se pueden resumir o extraer entidades de informes clinicos en un pipeline interno.
- Docencia e investigacion en sistemas: el repositorio es un caso de estudio reproducible de generacion automatica de kernels y de empaquetado de modelos para aceleradores AMD, util en cursos de compiladores o de inferencia de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye secciones de rendimiento frente a llama.cpp para Strix Halo y Radeon AI PRO R9700, pero ambas indican que los resultados "no se han vuelto a medir" para este paquete. Todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran igualmente como no medidas, por lo que no hay evidencia registrada de fidelidad numerica ni de throughput.

## Requisitos de hardware

- VRAM estimada: un 27B en Q4_K_M ocupa aproximadamente 16-17 GB de pesos; con contexto de 113.664 tokens y cache KV, el consumo real supera esa cifra y depende de la configuracion del pool de memoria.
- GPU objetivo declaradas: AMD Radeon AI PRO R9700 (32 GB) y APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que comparte memoria del sistema con la GPU.
- GPU NVIDIA: no soportadas por este paquete; el runtime es especifico de AMD (ROCm/HRX).
- Cabe en GPU consumer: si, en el sentido de que Strix Halo es una APU de consumo profesional; en GPUs NVIDIA consumer no es desplegable con este paquete.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` con el preset `chat` (Strix Halo) o `chat-r9700` (R9700) y `loom-serve` con `--pool_backing=fixed --parameter_mode=preload`.
- Latencia y throughput: no disponibles; la model card no incluye mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| unsloth-medgemma-27b-text-it-loom (este) | 27B | 113.664 tokens | MIT | Loom sobre AMD gfx1151/gfx1201 | Paquete de despliegue, pesos sin modificar, sin benchmarks publicados |
| unsloth/medgemma-27b-text-it-GGUF (base) | 27B | no disponible en la informacion | MIT (segun este paquete) | llama.cpp y derivados | Checkpoint GGUF de origen; sirve de referencia en las puertas de correccion |
| MedGemma 27B Text IT (Google) | 27B | no disponible en la informacion | no disponible en la informacion | Pesos originales (Safetensors) | Modelo medico de origen, instruction-tuned, solo texto |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe usarse como sustituto del criterio clinico; no se documentan evaluaciones de seguridad ni de sesgo en este paquete.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un contexto donde una respuesta erronea puede tener consecuencias sanitarias.
- Cero evidencia de correccion registrada: todas las puertas de la model card figuran como no medidas, por lo que no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Cero descargas y cero likes: repositorio sin validacion por parte de la comunidad.
- El tamano reportado del repo (0,0 GB) es incompatible con un 27B en Q4_K_M, lo que sugiere que los ficheros de pesos no estan alojados en el repositorio o que la metricao no es fiable; conviene verificar antes de desplegar.
- Soporte limitado a dos aceleradores AMD concretos; no hay ruta para NVIDIA ni para otras GPUs AMD.
- Sin soporte de tool calling, thinking, decodificacion especulativa ni entrada multimodal en este paquete.
- Idiomas soportados no documentados; no se puede asumir un rendimiento homogeneo en castellano.
- El muestreo figura como "no determinado": el comportamiento de temperature, top_k y seed no esta verificado.
- Aunque la licencia declarada es MIT, conviene revisar los terminos del modelo base MedGemma de Google antes de un uso comercial, ya que la licencia del paquete no sustituye a la del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-medgemma-27b-text-it-loom
- Checkpoint base en Hugging Face: https://huggingface.co/unsloth/medgemma-27b-text-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
