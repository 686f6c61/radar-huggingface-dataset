# geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt

## Resumen

Este pack de Basalt redistribuye el modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un fine-tune «sin censura» del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview publicado por Mistral. Se trata de un transformer de tipo Mixture of Experts (MoE) multimodal con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token, capaz de procesar entradas de imagen y texto y de generar texto. La tarjeta no detalla la composición del dataset del fine-tune ni las técnicas de alineamiento aplicadas.

El autor (geoffsym) lo empaqueta en formato propietario de Basalt con expertos enrutados cuantizados en MXFP4, proyecciones densas y cabeza de salida en MXFP8, torre de visión Pixtral en BF16 y un drafter MTP nativo para decodificación especulativa. El pack pesa 55,15 GiB (59.214.119.864 bytes) y está pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) con Basalt 0.9.0 o superior. Con 2.221 descargas desde el 20 de diciembre de 2026, es relevante porque permite servir un MoE de 95B y 128K de contexto en una GPU de consumo de 16 GB gracias a la compresión MXFP4 de los expertos y al offload de pesos a RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con torre de visión Pixtral y drafter MTP nativo |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (A7B, según el nombre del modelo) |
| Longitud de contexto | 131.072 tokens (1.000 tokens = 1K) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones densas, atención y cabeza de salida), BF16 (torre de visión); KV cache en FP8 opcional |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Pack propietario `.basalt` (basalto/Basalt 0.9.0+) |
| Tamaño del pack | 55,15 GiB (59.214.119.864 bytes), repo de 59,2 GB |
| Pipeline | image-text-to-text (visión y texto) |
| Librería | basalt |
| Modelo base | OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Hardware requerido | NVIDIA Blackwell (sm_120), Basalt 0.9.0+ |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NemoChonk-Nano de Mistral, un MoE con 95B de parámetros totales y 7B activos, complementado con una torre de visión Pixtral para entradas imagen-texto. El pack de Basalt preserva los expertos enrutados en formato MXFP4 de forma bit-exact respecto al checkpoint original, mantiene las proyecciones densas, las proyecciones de atención y la cabeza de salida en MXFP8, deja la torre de visión en BF16 e incluye un drafter MTP nativo que permite decodificación especulativa con una tasa de aceptación del 38% medido. No se especifica la dimensión de las cabezas de atención, el número de expertos, cuántos se activan por token ni el número de capas en la información disponible.

Sobre el entrenamiento no hay datos: la tarjeta no indica número de tokens, composición del dataset, ni si hubo RLHF, DPO o filtrado de seguridad. El pack es una cuantización/redistribución del fine-tune sin censura de OpenUncensored, que probablemente eliminó o relajó los mecanismos de rechazo del modelo base, pero la metodología exacta de ese fine-tune no está documentada en la información proporcionada.

## Capacidades

- Generación de texto multimodal: acepta prompts de texto e imagen (pipeline image-text-to-text) y produce texto.
- Razonamiento y conversación multi-turno con ventana de hasta 131.072 tokens.
- Soporte de decodificación especulativa mediante el drafter MTP nativo (38% de aceptación medido).
- Capacidad de visión vía torre Pixtral, con gestión dinámica de la imagen (`--vision dynamic`).
- Comportamiento «sin censura»: el fine-tune de OpenUncensored libera restricciones de contenido del modelo base.
- Tool calling y function calling: no disponible (no se documenta en la información).
- Agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Thinking mode, audio u otras modalidades: no disponible; solo texto e imagen.
- Idiomas: no disponible.

## Casos de uso

- Servicio local de un MoE de 95B en una GPU de 16 GB: gracias a la cuantización MXFP4 de los expertos y al offload a RAM (51,85 GiB), un único RTX 5060 Ti 16 GB puede servirlo a 51,9 tokens/s y 1.175 tokens/s de prefill, útil para laboratorios y desarrollo individual.
- Atención al cliente automatizada con contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos o inyectar manuales completos sin truncar, aunque la latencia y el uso de memoria crecen con la longitud.
- Análisis de documentos escaneados y capturas: la torre de visión Pixtral permite extraer información de imágenes junto a texto en un único pipeline.
- Asistente de escritura libre de rechazos: el fine-tune «sin censura» encaja en aplicaciones editoriales, de ficción o de redacción creativa donde los modelos alineados aplican restricciones de contenido.
- Generación de código asistida en entornos de desarrollo: un modelo de 95B con 7B activos ofrece calidad equivalente a modelos densos mucho mayores por token, y puede integrarse en un servidor local On-prem.
- Investigación sobre alineamiento y jailbreaks: sirve como referencia para estudiar cómo difieren las respuestas de un fine-tune sin alineamiento frente al modelo base de Mistral.
- Prototipado de aplicaciones multimodales en entornos sin conexión: el despliegue local con Basalt evita el envío de datos a la nube en sectores con requisitos de privacidad.
- Evaluación de cómo el offload de expertos en RAM afecta al throughput: útil para ingeniería de sistemas que optimiza servidores de inferencia heterogéneos.

## Benchmarks y rendimiento

La tarjeta únicamente publica un benchmark de rendimiento en serving (no de calidad). Medido en RTX 5060 Ti 16 GB, 64 GB DDR4, headless, con Basalt 0.10.0.253.ge77f16cd9:

| Contexto | KV | Profundidad del prompt | Prefill (t/s) | Decodificacion (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 131.072 | fp8 | 16.384 | 1.175,6 | 51,9 | 38,0 % | 13,18 | 51,85 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,18 GiB con contexto 131.072, KV cache fp8 y `--vision dynamic` en el benchmark publicado; el pack ocupa 55,15 GiB en disco y requiere offload de ~51,85 GiB en RAM.
- GPU recomendadas: NVIDIA con arquitectura Blackwell (sm_120) por requisito del backend Basalt; el único dato de rendimiento publicado es en RTX 5060 Ti 16 GB.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB, siempre que el sistema tenga al menos 64 GB de RAM para alojar los expertos.
- Opciones de despliegue: exclusivamente el motor Basalt (`basalt-inference serve`), versión 0.9.0 o superior; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1.175,6 tokens/s prefill y 51,9 tokens/s decode (con 38% de aceptación del drafter) con contexto 131.072 y KV fp8, según tabla publicada.
- Configuración de servicio de ejemplo de la tarjeta: `--max-context 131072 --kv fp8 --vision dynamic --vram-reserve-mib 1024`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Rendimiento publicado | Formato |
|---|---|---|---|---|---|---|
| Este pack (geoffsym/OpenUncensored NemoChonk Nano 95B A7B Basalt) | MoE multimodal + Pixtral | 95B totales / 7B activos | 131.072 | mistral-5-ecosystem-open-weight-license | 51,9 t/s decode en RTX 5060 Ti 16 GB | `.basalt` |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | MoE multimodal | 95B / 7B activos | No disponible | Misma licencia | No disponible | No disponible (checkpoint original) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | MoE multimodal | 95B / 7B activos | No disponible | Licencia Mistral no disponible en esta ficha | No disponible | No disponible |
| jesdga/Mistral-5-Nano-Basalt | MoE multimodal con la misma receta Basalt | No disponible | No disponible | No disponible | No disponible | `.basalt` |

## Limitaciones y advertencias

- Modelo «sin censura»: la relajación de alineamiento implica mayor probabilidad de respuestas ofensivas, inseguras o no profesionales; no es adecuado en productos orientados al público sin filtros posteriores propios.
- Riesgo de alucinación: no hay benchmarks de calidad que cuantifiquen la fiabilidad; las pruebas solo cubren throughput.
- Limitaciones de contexto y derivas: aunque soporta 131.072 tokens, el rendimiento (51,9 t/s) fue medido en ese nivel y la precisión a contextos largos no está verificada.
- Idiomas: no se documenta el conjunto de idiomas soportados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es «other» y puede imponer condiciones específicas de uso comercial, redistribución y atribución; el pack redistribuye pesos de un modelo base de Mistral y debe cumplirse dicha licencia íntegramente.
- Dependencia de hardware muy específica: requiere GPUs NVIDIA Blackwell (sm_120) y Basalt 0.9.0+; no puede ejecutarse en Ampere, Ada ni en CPUs.
- Un solo motor de ejecución: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- RAM fuera de GPU: el 80 % de los pesos (~51,85 GiB) reside en RAM del sistema; la latencia depende en gran medida del ancho de banda DDR y de la velocidad de PCIe.
- El fine-tune no está acompañado de una model card que detalle el dataset ni las técnicas de desalineamiento; no hay consecución verificable de hits de seguridad.
- El propio autor advierte que es un pack para Basalt y que el hardware requerido es Blackwell; cualquier uso en otra configuración no está respaldado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt
- Modelo base del pack: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de modelos Mistral 5 Nano de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Licencia en el repo: https://huggingface.co/geoffsym/OpenUncensored_NemoChonk-Nano-95B-A7B-Uncensored-basalt/blob/main/LICENSE.md
- Artículo de investigación o demo: no disponible
