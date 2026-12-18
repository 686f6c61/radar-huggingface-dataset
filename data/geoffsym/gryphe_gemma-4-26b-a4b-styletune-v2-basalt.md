# geoffsym/Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt

## Resumen

Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt es un paquete de pesos cuantizados en formato Basalt del modelo Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un fine-tune de google/gemma-4-26B-A4B-it. Lo publica el usuario geoffsym y sigue la misma receta de conversion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, torre de vision en BF16 y un drafter google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa.

El modelo base es un transformer MoE multimodal (image-text-to-text) de 26.000 millones de parametros totales con 4.000 millones activos por token, orientado a generacion de texto e imagenes con contexto largo. Su relevancia practica esta en que el pack ocupa 17,16 GiB y, segun las mediciones del autor, permite servir una ventana de 262.144 tokens en una GPU consumer de 16 GB (RTX 5060 Ti) con 107,2 tokens/s de decodificacion.

La ficha describe el pack cuantizado, no el modelo original: los pesos en BF16 del fine-tune no se distribuyen en este repositorio, y el uso requiere el motor Basalt 0.6.0 o superior sobre NVIDIA Blackwell (sm_120).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (configuracion maxima en el ejemplo de servicio) |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; FP8 en atencion, MLP y cabeza; BF16 en torre de vision; KV cache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), pack de 18.425.224.687 bytes (17,16 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-26B-A4B-it, un transformer de mezcla de expertos con 26B de parametros totales y 4B activos, con capacidad multimodal de entrada (imagen y texto). Sobre esa base, Gryphe aplica un fine-tune de estilo (StyleTune V2), y geoffsym convierte el resultado a un pack Basalt que preserva la torre de vision en BF16 y cuantiza el resto: NVFP4 para los expertos enrutados y FP8 para atencion, MLP y cabeza de salida.

El pack incorpora el drafter google/gemma-4-26B-A4B-it-assistant para decodificacion especulativa, con una tasa de aceptacion del 57,0% medida por el autor. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si el fine-tune empleo RLHF o DPO; la model card no los detalla.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 26B totales y 4B activos.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`, torre de vision en BF16).
- Contexto largo de hasta 262.144 tokens con KV cache en fp16.
- Decodificacion especulativa mediante drafter assistant incluido en el pack.
- Capacidades de codigo, matematicas y tool calling: no disponible en la informacion proporcionada (heredadas del modelo base Gemma 4, pero no verificadas en esta ficha).
- Idiomas: no disponible.

## Casos de uso

- Atencion al cliente con historial largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a la ventana de 262.144 tokens, con KV en fp16 y solo 11,41 GiB de VRAM en una GPU de 16 GB.
- Analisis de imagenes en produccion: al conservar la torre de vision en BF16, admite pipeline image-text-to-text para descripcion, extraccion de informacion de capturas o documentos escaneados.
- Asistente de escritura con estilo afinado: el fine-tune StyleTune V2 esta orientado a control de estilo de prosa, util en generacion de contenido editorial con voz consistente.
- Servicio local en GPU consumer: con decodificacion de 107,2 tokens/s en RTX 5060 Ti 16 GB, es viable como backend de un asistente personal o de un prototipo de producto sin infraestructura de datacenter.
- Procesamiento de documentos largos: resumenes, preguntas y respuestas sobre contratos o informes de cientos de miles de tokens en una sola pasada de contexto.
- Evaluacion e investigacion de cuantizacion NVFP4/FP8: el pack sirve como referencia reproducible (build documentado, SHA-256 y configuracion de servicio) para estudiar el impacto de la cuantizacion en modelos MoE multimodales.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 1703,9 | 107,2 | 57,0% | 11,41 | 11,06 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB medidos con contexto de 262.144 tokens, KV fp16 y `--vram-reserve-mib 1024`.
- RAM del sistema: 11,06 GiB medidos en el mismo escenario.
- GPU recomendadas: NVIDIA Blackwell (sm_120) por requisito del motor Basalt 0.6.0+; el autor valida con RTX 5060 Ti 16 GB.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 16 GB o mas (RTX 5060 Ti 16 GB validada).
- Opciones de despliegue: `basalt-inference serve` (Basalt 0.6.0+). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: prefill de 1703,9 t/s y decode de 107,2 t/s a profundidad de prompt 2.048 y contexto 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt | 26B totales / 4B activos | 262.144 | Basalt (NVFP4/FP8/BF16) | Apache 2.0 | Pack cuantizado para Basalt en Blackwell |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B / 4B | no disponible | safetensors (modelo base) | Apache 2.0 | Fine-tune de estilo en precision original |
| google/gemma-4-26B-A4B-it | 26B / 4B | no disponible | safetensors | Apache 2.0 | Modelo instruct multimodal original |
| jesdga/Gemma-4-Basalt | 26B / 4B | no disponible | Basalt | no disponible | Misma receta de conversion, sin StyleTune |

## Limitaciones y advertencias

- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.6.0+; no funciona en GPUs anteriores ni en motores de inferencia habituales.
- Formato propietario: los pesos solo son utilizables con Basalt; no hay conversion documentada a GGUF ni safetensors.
- Calidad no verificada: no hay benchmarks de exactitud publicados para este pack ni para el fine-tune; el rendimiento medido es solo de velocidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben asumirse los del modelo base Gemma 4.
- Idiomas: no disponible; no se confirma cobertura multilingue en esta ficha.
- Trazabilidad: el pack se publica bajo el usuario geoffsym sin likes ni validacion de la comunidad (367 descargas); conviene verificar el SHA-256 antes de desplegar.
- Licencia Apache 2.0 declarada, coincidente con el modelo base y el fine-tune; no se indican restricciones adicionales de uso comercial.

## Enlaces

- https://huggingface.co/geoffsym/Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt
- https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- https://huggingface.co/google/gemma-4-26B-A4B-it
- https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- https://huggingface.co/jesdga/Gemma-4-Basalt
- https://github.com/jesdga95/basalt
- https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
