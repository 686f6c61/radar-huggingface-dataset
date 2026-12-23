# etemiz/Muse-Glimmer-1.5-30B-uncensored-EXL3

## Resumen

Muse-Glimmer-1.5-30B-uncensored-EXL3 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal spellbreak/Muse-Glimmer-1.5-30B-uncensored, que a su vez es un merge LoRA "attention-only" sin censura (abliterated) del modelo base meta-models/Muse-Glimmer-1.5-30B. El modelo original tiene 30.000 millones de parametros y arquitectura de tipo conditional generation con torre de vision, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text).

El aporte de esta publicacion de etemiz es ofrecer cuatro niveles de cuantizacion EXL3 (6.0, 5.0, 4.0 y 3.0 bits por peso) listos para cargar directamente en ExLlamaV3 o TabbyAPI, reduciendo el peso en disco y en VRAM desde 24,04 GB (6.0bpw) hasta 14,60 GB (3.0bpw). Es relevante para quienes quieren ejecutar un modelo multimodal de 30B en GPUs de consumo (por ejemplo, una RTX 3090 de 24 GB) sin recurrir a infraestructura de datacenter, sacrificando algo de precision en los pesos.

La cuantizacion fue generada con exllamav3 1.7.4 sobre una RTX 3090, con la torre de vision cuantizada a 6 bits por peso y calibracion de 250 filas por 2.048 columnas. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conditional generation multimodal (texto + vision), `MuseGlimmerForConditionalGeneration`; merge LoRA attention-only sobre el modelo base |
| Parametros totales | 30B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 en 6.0, 5.0, 4.0 y 3.0 bits por peso (torre de vision a 6 bpw); ajustes `-hb 6 -mb 4 -vb 6 -cb mul1 --out_scales auto` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), safetensors por shards en ramas Git; 3 shards en 6.0/5.0/4.0bpw, 2 shards en 3.0bpw |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de 30B con torre de vision, empaquetado como `MuseGlimmerForConditionalGeneration`. La variante "uncensored" proviene de un merge LoRA de tipo attention-only aplicado sobre meta-models/Muse-Glimmer-1.5-30B, con la etiqueta "abliterated", una tecnica que modifica las matrices de atencion para reducir los rechazos del modelo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

Esta publicacion concreta no entrena el modelo, sino que lo cuantiza. La cuantizacion se realizo con exllamav3 1.7.4 en una RTX 3090 (24 GB), usando calibracion de 250 filas x 2.048 columnas, shards de 8.192 MB, y `quantization_config.avg_bits` en `config.json` para compatibilidad con el esquema de Hugging Face. Se verifico en CPU que los shards existen y que el indice resuelve los 3.596 tensores, y se hizo una prueba de humo en GPU con la rama 3.0bpw: carga en 25 s consumiendo 11,35 GiB de VRAM, con respuestas correctas a `17*23 -> 391` y "capital of Japan -> Tokyo".

## Capacidades

- Generacion de texto multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) y produce texto.
- Razonamiento y matematicas basicas verificadas en la prueba de humo (`17*23 -> 391`).
- Conocimiento factual general (capital de Japon -> Tokyo en la prueba).
- Comportamiento "uncensored"/abliterated: menor tendencia a rechazar peticiones, segun las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir una imagen y una pregunta en texto para describir, clasificar o extraer informacion, ejecutandose en una GPU de consumo gracias a las cuantizaciones EXL3 de 3 a 6 bits.
- Asistente multimodal en estacion de trabajo: con la rama 6.0bpw (24,04 GB) en una GPU de 24 GB o superior se obtiene la mayor fidelidad de pesos para tareas de vision y texto interactivas.
- Prototipado de pipelines image-text-to-text: la rama 3.0bpw (14,60 GB, 11,35 GiB de VRAM en carga) permite iterar rapidamente en una RTX 3090 o similar antes de pasar a una cuantizacion mayor.
- Despliegue con TabbyAPI: cada rama es un directorio de modelo ExLlamaV3/TabbyAPI directamente cargable (config, tokenizer, processor config, chat template, indice y shards), lo que simplifica servir el modelo como API compatible con OpenAI.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, sirve para estudiar el efecto de la modificacion de atencion sobre los rechazos y la calidad de las respuestas.
- Generacion de descripciones de imagenes para catalogos o accesibilidad: el modelo puede producir texto a partir de imagenes en un entorno local sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: las cuatro ramas permiten medir el impacto de 3, 4, 5 y 6 bits por peso en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es la prueba de humo en GPU con la rama 3.0bpw: carga en 25 s, 11,35 GiB de VRAM y aciertos en `17*23 -> 391` y "capital of Japan -> Tokyo".

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano en disco de cada rama, mas overhead de contexto y cache KV):
  - 6.0bpw: 24,04 GB de pesos; requiere GPU de 24 GB o mas solo si el contexto es muy corto, en la practica se recomienda 32 GB o superior.
  - 5.0bpw: 20,89 GB de pesos; apto para GPUs de 24 GB con contexto moderado.
  - 4.0bpw: 17,75 GB de pesos; comodo en GPUs de 24 GB.
  - 3.0bpw: 14,60 GB de pesos; medido en 11,35 GiB de VRAM en carga sobre RTX 3090.
- GPU recomendadas: RTX 3090/4090 (24 GB) para 3.0-5.0bpw; A100 40/80 GB o H100 para 6.0bpw y contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con las ramas 3.0 a 5.0bpw; la rama 6.0bpw queda al limite en 24 GB.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (formato nativo EXL3); no es compatible directamente con llama.cpp, Ollama ni vLLM al no estar en GGUF ni en safetensors estandar.
- Latencia y throughput estimados: no disponible; solo se reporta tiempo de carga de 25 s para 3.0bpw en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| etemiz/Muse-Glimmer-1.5-30B-uncensored-EXL3 | 30B | No disponible | EXL3 (4 ramas) | Apache-2.0 | Cuantizacion multimodal uncensored para ExLlamaV3 |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B | No disponible | safetensors (original) | Apache-2.0 (heredada) | Modelo base sin cuantizar del que deriva esta publicacion |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | safetensors | No disponible | Modelo original con censura estandar |
| Modelos multimodales 30B cuantizados en GGUF | ~30B | Variable | GGUF | Variable | Alternativa para llama.cpp/Ollama, no directamente comparable con EXL3 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: la modificacion de atencion reduce los rechazos, lo que incrementa el riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la prueba de humo es insuficiente para garantizar calidad.
- La cuantizacion EXL3 introduce perdida de precision respecto al modelo original; el impacto exacto en calidad no esta medido.
- Longitud de contexto, idiomas soportados y detalles de entrenamiento no disponibles, lo que dificulta evaluar su idoneidad para tareas multilingues o de contexto largo.
- Compatibilidad limitada: solo ExLlamaV3/TabbyAPI; no hay versiones GGUF, ni soporte directo en vLLM, TGI o llama.cpp.
- Los cuants estan en ramas Git y `main` solo contiene la model card; es necesario descargar la rama concreta.
- Licencia Apache-2.0 declarada, pero el modelo base y el modelo original tienen condiciones propias que conviene revisar antes de uso comercial.
- Publicacion con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/etemiz/Muse-Glimmer-1.5-30B-uncensored-EXL3
- Modelo base (sin cuantizar): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo original: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; URL no proporcionada)
- ExLlamaV3 / TabbyAPI: no se proporcionan enlaces en la informacion disponible.
