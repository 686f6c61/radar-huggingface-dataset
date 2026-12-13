# aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ

## Resumen

DeepSeek-V4.1-Flash-1017-Basalt-STQ es una cuantizacion empaquetada en formato `.basalt` del modelo DeepSeek-V4.1-Flash-1017, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por DeepSeek. El pack lo distribuye el usuario `aesoteric` bajo licencia MIT y esta pensado para servir el modelo en local sobre GPUs NVIDIA Hopper y Blackwell mediante el runtime `aesoteric-labs/basalt`. Se trata de una variante "uncensored": incorpora pesos densos ablacionados (abliteration `OBLITERATUS`) procedentes de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic` parcheados in-place.

El pack aplica cuantizacion STQ (Sushi Trellis Quant) a 2.14 bits por peso (bpw) en los expertos enrutados, combinada con una columna vertebral no experta en cuantizacion GGUF Q5_K y un "Engram" tambien Q5_K. El resultado es un unico fichero de aproximadamente 279 GiB (~299 GB) que, segun el autor, permite inferencia local en una sola GPU con pooling de KV unificado, vision, tool calling y APIs compatibles con OpenAI y Anthropic.

Su relevancia actual radica en que reduce un modelo MoE de gran tamano a un unico fichero servible en hardware de gama alta de consumo profesional (RTX PRO 6000, RTX 5090) o de datacenter (H200, B200), con contexto configurable de hasta 262.144 tokens en el ejemplo de servicio y soporte declarado de hasta 1M de contexto en la API del proveedor. No se dispone de informacion sobre el numero de parametros totales ni activos del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision, segun tags y model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, pero sin cifra publicada en la informacion) |
| Longitud de contexto | 262.144 tokens en el ejemplo de servicio (`--max-context 262144`); el proveedor anuncia hasta 1M en su API, pero el limite del pack local no se especifica |
| Tipos de cuantizacion | STQ (Sushi Trellis Quant) a 2.14 bpw en expertos enrutados; Q5_K en columna vertebral no experta y Engram; variantes STQ de 1,75 bpw y 2,75 bpw disponibles en el repo upstream |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (fichero unico, ~279 GiB / ~299 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek, segun indican los tags `moe` y `deepseek`. La model card no detalla el numero de capas, dimensiones ocultas, numero de expertos ni el total de tokens de entrenamiento, por lo que estos datos deben considerarse no disponibles. Tampoco se especifica si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion, ni la composicion de su dataset.

La innovacion tecnica de este pack reside en la cadena de cuantizacion y empaquetado. Los expertos enrutados se cuantizan con STQ (Sushi Trellis Quant) a 2.14 bpw, calibrado a partir de los packs `beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ` de 1,75 y 2,7 bpw. La columna vertebral no experta y el Engram usan Q5_K derivado del GGUF de Unsloth (Dynamic V3.1 UD-Q2_K_XL). Sobre esa base se parchean in-place los pesos densos ablacionados de `pqhaz/DeepSeek-V4.1-Flash-1017-heretic` (abliteration `OBLITERATUS`). El runtime `basalt` implementa pooling de KV unificado y soporte de KV en FP8 (`--kv fp8`), y permite servir el pack con APIs compatibles con OpenAI y Anthropic. El autor declara que el pack completo cabe en ~146 GiB combinados de VRAM y RAM de host sin spill a SSD.

## Capacidades

- Generacion de texto y razonamiento general, segun el pipeline `text-generation`.
- Capacidades de vision declaradas en la model card ("vision, tool calling").
- Soporte de tool calling / function calling.
- Servido mediante APIs compatibles con OpenAI (`/v1/chat/completions`) y con Anthropic Messages API.
- Contexto largo: ejemplo de servicio con `--max-context 262144` y pooling de KV unificado.
- Variante "uncensored": pesos densos ablacionados que reducen los rechazos del modelo base.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Modo thinking: no se menciona en la informacion disponible.

## Casos de uso

- Servicio local de asistente conversacional de contexto largo: el pack permite servir un MoE con ventana de 262.144 tokens en una sola GPU Hopper o Blackwell, adecuado para analisis de documentos extensos y conversaciones multi-turno prolongadas.
- Procesamiento de documentos con vision: al declarar soporte de vision, puede emplearse para extraer y razonar sobre contenido de imagenes y PDFs en pipelines locales sin salida a la nube.
- Automatizacion de agentes con tool calling: la API compatible con OpenAI permite integrarlo en frameworks de agentes que invocan funciones externas, con pooling de KV unificado para sesiones largas.
- Sustitucion de API en entornos con requisitos de privacidad: al ejecutarse en local con licencia MIT, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.
- Investigacion sobre alineacion y comportamiento: la variante abliterada permite estudiar respuestas sin los rechazos del modelo original, util para evaluaciones de robustez y sesgos.
- Despliegue en estaciones de trabajo con RTX PRO 6000 o RTX 5090: el autor indica que ~146 GiB de VRAM y RAM combinadas bastan, lo que habilita servir el modelo en hardware profesional de escritorio.
- Integracion en backends compatibles con Anthropic: la API Anthropic Messages permite conectar el pack a herramientas ya construidas para ese protocolo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica ~146 GiB combinados de VRAM y RAM de host para mantener todos los pesos activos sin spill a SSD. Ejemplos citados: 96 GiB de RTX PRO 6000 + 192+ GiB de RAM, o 141 GiB de H200 + 192+ GiB de RAM.
- GPU soportadas: NVIDIA Hopper `sm_90a` (H200) y Blackwell `sm_100a` (B200), `sm_120` (RTX PRO 6000 / RTX 5090) y `sm_121` (DGX/RTX Spark).
- GPU de consumo: si, en RTX 5090 y RTX PRO 6000, siempre que se combine con suficiente RAM de host.
- Almacenamiento: ~279 GiB (~299 GB) en SSD NVMe rapido.
- Despliegue: runtime `aesoteric-labs/basalt` (compilado con CMake y CUDA), servido con `bin/basalt serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Basalt-STQ (este) | no disponible (MoE) | 262.144 en ejemplo de servicio | STQ 2,14 bpw + Q5_K | MIT | Hugging Face, ~299 GB |
| florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt | no disponible (MoE) | no disponible | STQ 1,75 / 2,75 bpw | MIT | Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible (MoE) | no disponible | STQ 1,75 bpw | MIT | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible (MoE) | no disponible | GGUF (UD-Q2_K_XL) | MIT | Hugging Face |

Las alternativas listadas son variantes del mismo modelo base con distintas cuantizaciones y formatos; no se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base ni sobre el efecto de la abliteracion en la calidad o la seguridad de las respuestas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- La cuantizacion a 2,14 bpw en los expertos puede degradar la calidad respecto al modelo en precision completa; no se aportan metricas de perdida.
- El pack esta restringido a GPUs Hopper y Blackwell; no funciona en arquitecturas anteriores (Ampere, Ada) segun los requisitos declarados.
- Requiere compilar un runtime especifico (`aesoteric-labs/basalt`), lo que limita la portabilidad frente a formatos como GGUF o safetensors.
- La variante "uncensored" puede generar contenido no filtrado; debe evaluarse su idoneidad antes de usarla en produccion.
- Licencia MIT permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE` para la atribucion completa de los componentes upstream.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/aesoteric/DeepSeek-V4.1-Flash-1017-Basalt-STQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pack STQ upstream: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1017-STQ-Basalt
- Pesos ablacionados: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- STQ calibrado 1,75 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- STQ calibrado 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
- Repo Sushi: https://github.com/beamivalice/sushi
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Basalt (aesoteric-labs): https://github.com/aesoteric-labs/basalt
- Runtime Basalt (jesdga95): https://github.com/jesdga95/basalt
- API del proveedor: https://aesoteric.ai
