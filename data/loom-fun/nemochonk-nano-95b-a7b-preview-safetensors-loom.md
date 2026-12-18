# loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom

## Resumen

NemoChonk-Nano-95B-A7B-Preview-safetensors-loom es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) publicado por el usuario loom-fun para ejecutar el checkpoint de safetensors sin modificar `mistralai/NemoChonk-Nano-95B-A7B-Preview` sobre hardware AMD, en concreto una APU Ryzen AI Max+ 395 "Strix Halo". No es un modelo entrenado desde cero: es un artefacto de empaquetado generado con el flujo `loom-skills` que incluye kernels compilados y una configuracion de servidor compatible con la API de OpenAI (`/v1/chat/completions`).

El modelo base es un MoE de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos (segun la nomenclatura A7B), multimodal de tipo image-text-to-text con un proyector de vision separado (`consolidated-00003-of-00004.safetensors`). El paquete declara una ventana de contexto de 1.048.576 tokens por peticion, modo de razonamiento siempre activo con niveles `low`, `high` y `max`, tool calling al estilo OpenAI y hasta 4 peticiones concurrentes.

Su relevancia es acotada pero especifica: permite ejecutar un modelo MoE grande con entrada de imagen en una APU AMD de consumo mediante el runtime `loom-serve` y el gestor Lemonade, sin depender de CUDA. El repositorio tiene 0 descargas y 0 likes, el tamano declarado es de 0.0 GB y la model card no incluye todavia resultados de rendimiento ni de correccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal image-text-to-text; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | ~7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | no disponible (el paquete sirve el checkpoint safetensors; la comparativa menciona un GGUF del mismo modelo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`consolidated-00001-of-00004.safetensors` como pesos principales y `consolidated-00003-of-00004.safetensors` como proyector de vision) y paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 8.192 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (amdgpu) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base (`mistralai/NemoChonk-Nano-95B-A7B-Preview`) mas alla de que se trata de un MoE multimodal con unos 95B parametros totales y unos 7B activos. No hay datos sobre numero de capas, dimension de atencion, numero de expertos, mecanismo de enrutamiento ni sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos o si se aplicaron tecnicas de RLHF o DPO.

El artefacto publicado por loom-fun es un paquete de ejecucion, no un entrenamiento nuevo: la model card indica que se genero sobre una APU Ryzen AI Max+ 395 con el flujo `loom-skills` a partir del checkpoint safetensors sin modificar. El paquete incluye kernels generados que pasan 34 de 34 pruebas unitarias frente a implementaciones de referencia (`kernel_tests`), y expone opciones de runtime como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). La decodificacion especulativa no aplica: no hay cabeza MTP en el GGUF de referencia ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo y etiquetas think internas.
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` con valores `low`, `high` y `max` (por defecto `high`).
- Entrada de imagen multimodal al estilo OpenAI (`image_url`), servida por el proyector `consolidated-00003-of-00004.safetensors`.
- Tool calling y function calling con esquema OpenAI (`tools` y `tool_calls`).
- Flujos de agente multi-turno con bucles de llamadas a herramientas (la model card define una puerta de validacion `agent` para estos bucles).
- Contexto muy largo: hasta 1.048.576 tokens por peticion, con hasta 8.192 tokens de salida.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) con hasta 4 peticiones concurrentes.
- Capacidades de audio y de muestreo: no determinadas segun la propia model card.
- Idiomas soportados: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto por peticion, el modelo puede mantener hilos largos con historial completo, documentos de producto y politicas adjuntas sin truncar, y responder por la API OpenAI que ya usan la mayoria de los backends de soporte.
- Procesamiento de documentos con imagen: al aceptar `image_url`, sirve para extraer y resumir informacion de capturas, facturas o formularios escaneados en un flujo image-text-to-text, con el proyector de vision incluido en el paquete.
- Agentes de automatizacion con herramientas: el soporte de `tools` y `tool_calls` permite construir bucles multi-turno que consultan APIs, bases de datos o sistemas internos; el nivel `reasoning_effort` ajusta el coste de razonamiento por paso (`low` para enrutado rapido, `high` o `max` para decisiones complejas).
- Analisis de codigo y repositorios extensos: el contexto de un millon de tokens permite cargar arboles de proyecto, parches y registros de CI en una sola peticion, util para revision de cambios o generacion de explicaciones sobre ficheros completos.
- Asistente local en estacion de trabajo AMD: al ejecutarse sobre una APU Strix Halo con `loom-serve` o Lemonade, encaja en entornos donde no hay GPU NVIDIA y se quiere inferencia privada sin salida a la nube.
- Procesamiento por lotes de preguntas sobre corpus largos: con 4 peticiones concurrentes y contexto de 1M, se pueden lanzar consultas paralelas sobre documentos extensos (informes, expedientes, manuales tecnicos) en un unico servidor local.
- Prototipado de aplicaciones multimodales: la compatibilidad con la API de OpenAI permite sustituir un endpoint en la nube por este servidor local sin reescribir el cliente, util para pruebas de integracion y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

La model card incluye una tabla de rendimiento frente a llama.cpp ROCm, pero todas las celdas de metricas estan sin medir (`—`) o no aplicables (`n/a`): decode tok/s con prompt corto, a 2k y a 32k de contexto; prefill tok/s para documentos de 1k, 2k, 8k, 16k y 32k; decode agregado con 4 flujos; y decodificacion especulativa. La metodologia indica comparacion contra llama.cpp ROCm con el mismo GGUF y el mismo runner DevLab, pero no se registraron ni el build de llama.cpp ni los argumentos del servidor, y el techo roofline no se calculo.

En cuanto a correccion, solo la puerta `kernel_tests` figura como superada (34/34). Las puertas `golden`, `compare`, `kl`, `vision` y `consistency` figuran como "sin evidencia", y `spec` como no aplicable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 95B parametros totales y ~7B activos, el peso en safetensors sin cuantizar no cabe en una GPU de consumo; el paquete esta pensado para la memoria unificada de una APU Ryzen AI Max+ 395 "Strix Halo", que comparte RAM y GPU.
- GPU recomendadas: el unico hardware validado en la model card es AMD Ryzen AI Max+ 395 (amdgpu, Strix Halo). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay evidencia de ejecucion en GPUs consumer NVIDIA; el runtime publicado es `loom-serve` sobre `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete desde Hugging Face, y Lemonade como gestor (`lemonade pull loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom`). La comparativa de la model card usa llama.cpp ROCm con un GGUF del mismo modelo, lo que sugiere que tambien es ejecutable fuera de Loom, aunque sin datos medidos.
- Latencia y throughput: no disponibles; la tabla de rendimiento esta vacia. Se mencionan opciones de runtime que afectan al rendimiento (`completion_spin_ns=4294967295` para espera activa y `--pool_backing=fixed` para reserva fija de memoria), pero sin cifras asociadas.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base en la informacion disponible, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base, mistralai) | 95B totales, ~7B activos (MoE) | no disponible en la informacion | no disponible en la informacion | safetensors | Checkpoint original; el paquete Loom lo referencia como `base_model` |
| NemoChonk-Nano-95B-A7B-Preview-safetensors-loom (este) | 95B totales, ~7B activos | 1.048.576 tokens | MIT | safetensors + paquete Loom | Enfocado a AMD Strix Halo; sin benchmarks publicados |
| llama.cpp ROCm con el GGUF del mismo modelo | 95B totales, ~7B activos | no disponible | no disponible | GGUF | Usado como referencia en la metodologia de la model card; sin cifras registradas |

No se dispone de datos de modelos comparables de otros fabricantes con los que contrastar parametros, contexto o rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no tiene evidencia de uso: 0 descargas, 0 likes, creado y actualizado en diciembre de 2026, y tamano de repo declarado de 0.0 GB, lo que sugiere que los pesos pueden no estar realmente alojados o que las metricas no se han actualizado.
- Las puertas de correccion `golden`, `compare`, `kl`, `vision` y `consistency` figuran como "sin evidencia": no hay validacion publicada frente a llama.cpp ni frente a la matematica exacta del modelo, lo que es un riesgo directo para uso en produccion.
- La tabla de rendimiento frente a llama.cpp esta completamente vacia: no hay datos de latencia ni throughput.
- La decodificacion especulativa no esta soportada (sin cabeza MTP en el GGUF de referencia y sin drafter publicado para este modelo).
- El soporte de audio y el comportamiento de muestreo estan marcados como "no determinados" en la propia model card.
- Los idiomas soportados no se declaran; no se puede asumir cobertura multilingue.
- El modo de razonamiento esta siempre activo, lo que incrementa el consumo de tokens de salida y la latencia frente a modelos sin modo pensamiento.
- El hardware objetivo es una APU AMD concreta (Ryzen AI Max+ 395); no hay evidencia de funcionamiento en GPUs NVIDIA ni en configuraciones multi-GPU.
- La licencia MIT del paquete aplica al empaquetado Loom; la licencia del checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview` no se detalla en la informacion disponible y debe verificarse antes de uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-safetensors-loom
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (gestor de servidores): https://lemonade-server.ai/docs/guide/install/
