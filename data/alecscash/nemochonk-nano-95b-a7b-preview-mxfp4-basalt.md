# alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt

## Resumen

NemoChonk Nano 95B A7B Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral AI, con 95.200 millones de parametros totales y aproximadamente 6.700 millones activos por token. Acepta entradas de texto e imagen y produce texto, lo que lo situa en la categoria image-text-to-text. Su arquitectura y nomenclatura corresponden a la generacion mistral5 de Mistral AI, con cuantizacion MXFP4 en los expertos.

La ficha que nos ocupa no es el checkpoint original, sino un pack convertido de forma independiente por el usuario `alecscash` al formato `.basalt`, disenado para el motor de inferencia Basalt sobre GPU NVIDIA Blackwell. La conversion preserva los valores MXFP4 de los expertos y convierte las proyecciones soportadas a MXFP8. El archivo resultante ocupa 55,147 GiB (59.214.119.836 bytes) y no es compatible con GGUF ni con Transformers.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B con solo 6,7B de parametros activos en hardware Blackwell mediante un runtime especializado, reduciendo los requisitos de VRAM frente a una inferencia densa equivalente. No obstante, el ecosistema Basalt es incipiente y la licencia del modelo base impone restricciones comerciales que deben revisarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), generacion mistral5; multimodal texto+imagen |
| Parametros totales | 95,2B |
| Parametros activos | ~6,7B por token |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de ejecucion usa `--max-context 32768`, sujeto a VRAM y RAM del sistema |
| Tipos de cuantizacion | MXFP4 (expertos), MXFP8 (proyecciones soportadas), KV cache int8 en el ejemplo de ejecucion |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (terminos comerciales distintos de MIT) |
| Formato de pesos | Basalt model file v2 (`.basalt`); no es GGUF ni checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 95,2B de parametros totales y unos 6,7B activos por token, lo que implica un enrutamiento disperso que activa solo una fraccion de los expertos en cada paso. Incluye un encoder de imagen para el procesamiento multimodal y una capa MTP (multi-token prediction) que actua como draft layer, lo que sugiere soporte de decodificacion especulativa en el runtime. Los pesos de los expertos se distribuyen en MXFP4, un formato de coma flotante de 4 bits con exponente compartido, y las proyecciones soportadas se convierten a MXFP8 en el pack Basalt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion realizada por `alecscash` no implica entrenamiento adicional: se limita a transformar el checkpoint SafeTensors original (cuatro shards `consolidated-*.safetensors`, `params.json` y `tekken.json`) al formato `.basalt` mediante Basalt v0.10.0 `tools/convert/convert.py --workers 16`. La verificacion con `--verify` comprueba SHA-256 de cada seccion y compara los 1.048 tensores GGUF frente a los cuatro shards de origen, pero no constituye una evaluacion de calidad ni de velocidad.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo mistral5, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Procesamiento multimodal: el pack incluye el encoder de imagen y el ejemplo de ejecucion usa `--vision dynamic`.
- Decodificacion especulativa potencial gracias a la capa MTP incluida en el pack.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en estaciones de trabajo con GPU Blackwell: el pack permite cargar el modelo en Basalt v0.10.0 con KV cache int8 y contexto de 32.768 tokens, aprovechando que solo se activan ~6,7B parametros por token para reducir el coste computacional por paso.
- Procesamiento de documentos con imagenes: al aceptar entradas de texto e imagen, el modelo puede extraer informacion de capturas, diagramas o paginas escaneadas combinadas con instrucciones textuales, usando el encoder de imagen incluido en el pack.
- Asistentes tecnicos con contexto medio (hasta 32.768 tokens en la configuracion de ejemplo): adecuado para conversaciones multi-turno o analisis de documentos de extension moderada, siempre que la VRAM y la RAM del sistema lo permitan.
- Experimentacion con decodificacion especulativa: la capa MTP incluida permite probar tecnicas de speculative decoding en el runtime Basalt para mejorar el throughput en generacion autoregresiva.
- Evaluacion comparativa de cuantizacion MXFP4 frente a MXFP8: el pack conserva los expertos en MXFP4 y convierte proyecciones a MXFP8, lo que facilita estudios de precision y rendimiento en hardware Blackwell.
- Prototipado de pipelines multimodales en investigación: al ser un pack no oficial con verificacion de conversion documentada, sirve como base reproducible para experimentos que requieran un MoE multimodal de gran tamano en un unico fichero de 55,147 GiB.
- Servicio de inferencia via `basalt.exe serve`: el runtime expone un servidor local con parametros de contexto y vision, util para integrar el modelo en herramientas internas de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La verificacion `convert.py --verify` documentada confirma la integridad de la conversion (SHA-256 de cada seccion y comparacion de los 1.048 tensores GGUF frente a los shards de origen), pero no aporta metricas de calidad ni de velocidad. Para evaluaciones del modelo original, la model card remite a la ficha de Mistral AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El pack ocupa 55,147 GiB en disco; los expertos que no caben en VRAM requieren RAM del sistema suficiente, segun indica la model card.
- GPU recomendadas: NVIDIA Blackwell con VRAM y RAM del sistema suficientes para alojar los expertos no residentes en VRAM.
- Compatibilidad con GPU de consumo: no disponible; el runtime Basalt esta disenado especificamente para NVIDIA Blackwell.
- Opciones de despliegue: Basalt v0.10.0 o superior (v0.9.0 minimo, aunque v0.8.0 no puede cargar el pack por falta de adaptador `mistral5`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato `.basalt`.
- Ejemplo de ejecucion: `basalt.exe serve models\NemoChonk-Nano-95B-A7B-Preview-MXFP4.basalt --kv int8 --max-context 32768 --vision dynamic`. La model card advierte que este comando es un punto de partida y no un perfil de rendimiento medido.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview (original, Mistral AI) | 95,2B | ~6,7B | No disponible | Mistral 5 Ecosystem Open-Weight License | SafeTensors (checkpoint oficial) |
| NemoChonk Nano 95B A7B Preview MXFP4 Basalt (este pack) | 95,2B | ~6,7B | Hasta 32.768 en ejemplo de ejecucion | Mistral 5 Ecosystem Open-Weight License | `.basalt` v2, 55,147 GiB, runtime Basalt sobre Blackwell |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos comparables de Mistral AI ni de terceros con los que contrastar parametros, contexto o rendimiento de forma fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de lenguaje generativo, existe riesgo inherente, pero no se documentan tasas ni evaluaciones.
- Limitaciones de contexto o idioma: el contexto maximo depende de VRAM, RAM del sistema y ajustes del runtime; el ejemplo usa 32.768 tokens. Los idiomas soportados no estan documentados.
- Restricciones de licencia: los pesos permanecen bajo la Mistral 5 Ecosystem Open-Weight License, cuyos terminos comerciales difieren de MIT. Debe leerse el archivo `LICENSE` incluido antes de distribuir el modelo u ofrecerlo como servicio.
- Compatibilidad de runtime: el pack no es GGUF ni checkpoint de Transformers; requiere Basalt v0.10.0 (recomendado) o al menos v0.9.0. Basalt v0.8.0 no puede cargarlo por falta de adaptador `mistral5`.
- Caracter no oficial: este repositorio no es una publicacion oficial de Mistral AI ni de Basalt; la conversion la realizo `alecscash` de forma independiente y no implica entrenamiento adicional.
- Verificacion limitada: la comprobacion SHA-256 y la comparacion de tensores validan la integridad de la conversion, no la calidad ni el rendimiento del modelo.
- Hardware restringido: el runtime esta orientado a NVIDIA Blackwell; no se documenta soporte para otras arquitecturas de GPU.
- Advertencia de la model card: el comando de ejecucion mostrado es un punto de partida y no un perfil de rendimiento medido.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/alecscash/NemoChonk-Nano-95B-A7B-Preview-MXFP4-Basalt
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de conversion para mistral5: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Release Basalt v0.10.0: https://github.com/jesdga95/basalt/releases/tag/v0.10.0
