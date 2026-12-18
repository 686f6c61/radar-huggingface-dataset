# jesdga/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete de pesos cuantizados del modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario jesdga y empaquetado específicamente para Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. El repositorio no contiene un modelo nuevo, sino dos packs de cuantización (UD-IQ1_M de 260 GB y MXFP4 nativo de 511 GB) junto con el tokenizador, la tabla Engram, el drafter DSpark y el proyector de visión.

Se trata de un modelo de arquitectura MoE (Mixture of Experts) con enrutado de expertos entre VRAM y RAM del sistema, lo que permite ejecutar un modelo de escala muy superior a la VRAM disponible en tarjetas de consumo. El pack UD-IQ1_M, derivado de los GGUF de Unsloth, reduce el peso total a 260 GB y, con decodificación especulativa activada por defecto (drafter DSpark), alcanza tasas de decodificación de entre 92 y 243 tokens/s en una configuración de dos tarjetas (RTX 5090 + RTX 5060 Ti) con 121 GiB de RAM y modo peer.

Su relevancia radica en que demuestra la viabilidad de servir un modelo MoE de gran tamaño con contexto de hasta 1.048.576 tokens en hardware Blackwell de consumo, con licencia MIT tanto para el modelo como para el motor, y con soporte de visión dinámica integrada en el propio motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con enrutado de expertos entre VRAM y RAM; proyector de visión y drafter DSpark incluidos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ1_M (260 GB, pesos IQ1_M + tabla Engram IQ4_NL) y MXFP4 nativo (511 GB: expertos MXFP4, proyecciones MXFP8, embedding y cabeza BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (formato propio del motor Basalt; el pack MXFP4 se reparte en dos ficheros) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE. Los pesos del pack MXFP4 nativo preservan sin recuantizar la distribución original de DeepSeek: los expertos enrutados usan MXFP4, las proyecciones FP8 usan MXFP8 y el embedding y la cabeza de salida usan BF16. El pack UD-IQ1_M parte de los GGUF de Unsloth y mantiene los pesos cuantizados IQ1_M junto con una tabla Engram en IQ4_NL; el drafter DSpark proviene del release 1214 de DeepSeek y el proyector de visión en BF16 proviene de Unsloth.

La innovación técnica principal no está en el entrenamiento, que corresponde al modelo base de DeepSeek (no se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación como RLHF o DPO), sino en el empaquetado y el motor de ejecución: Basalt coloca los expertos enrutados por capas entre una o dos GPU y la RAM del sistema (en las mediciones del autor, cada capa reparte 37 expertos en la RTX 5090, 45 en la RTX 5060 Ti y 302 en RAM, sin lecturas de expertos desde disco). Además, incorpora decodificación especulativa con el drafter DSpark, cuyos tokens se verifican antes de emitirse, de modo que la salida es la del propio modelo; `--spec 0` desactiva el borrador. El motor lee del propio fichero el formato de chat, la sintaxis de tool-call y el interruptor de modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento: el motor lee del fichero el interruptor de modo de razonamiento (etiquetas think) y la sintaxis de tool-calls.
- Soporte de visión: imágenes con `--vision dynamic`, codificadas dentro del motor mediante el proyector incluido en el pack.
- Contexto largo: ventana configurable de hasta 1.048.576 tokens.
- Tool calling / function calling: sintaxis leída del propio fichero del modelo.
- Agentes y razonamiento multi-paso: el modo de razonamiento y el soporte de tool-calls permiten flujos encadenados.
- Decodificación especulativa integrada (DSpark) con verificación de tokens.
- Compatibilidad de API con OpenAI y Anthropic a través del servidor `basalt serve`.
- Capacidades multilingües: no disponible (la model card no declara idiomas).
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de código local con contexto largo: con hasta 1.048.576 tokens de ventana, el modelo puede mantener en contexto un repositorio completo y varias iteraciones de un parche, usando tool-calls para leer y escribir ficheros. La tasa de 243,5 tokens/s medida en el fixture de salida estructurada lo hace apto para generación de código y JSON estructurado.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso y salida estructurada para enrutado o extracción de entidades, servida a través de la API compatible con OpenAI para no reescribir el cliente.
- Procesamiento de documentos con imágenes: el modo `--vision dynamic` permite pasar páginas escaneadas o capturas y obtener texto o datos estructurados sin un pipeline de OCR separado.
- Agente autónomo con herramientas: el soporte de tool-calls y del modo de razonamiento habilita bucles de planificación-ejecución sobre APIs internas, con el drafter DSpark manteniendo el throughput en respuestas largas.
- Generación de salida estructurada a gran volumen: el fixture de 8.192 tokens generados a 243,5 tokens/s indica buen comportamiento en tareas de formato fijo (JSON, XML, plantillas), adecuado para pipelines de extracción masiva.
- Investigación y evaluación de cuantizaciones: el repositorio ofrece dos packs (IQ1_M y MXFP4 nativo) sobre el mismo modelo base, lo que permite comparar calidad y rendimiento entre cuantización agresiva y pesos nativos en el mismo motor.
- Despliegue local en estación de trabajo con dos GPU Blackwell: el modo peer reparte expertos entre dos tarjetas y usa RAM para el resto, permitiendo servir el modelo sin clúster ni GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de decodificación del pack UD-IQ1_M con `basalt-bench`, en frío, sobre RTX 5090 (400 W) + RTX 5060 Ti (180 W), 121 GiB de RAM, modo peer, KV en FP8, drafting por defecto y semilla 1:

| Fixture | Tokens generados | Tokens/s |
|---|---:|---:|
| Conversación | 844 | 92,4 |
| Salida estructurada | 8.192 | 243,5 |
| Prosa | 1.200 | 95,0 |

En esa configuración, cada capa colocó 37 expertos en la RTX 5090, 45 en la RTX 5060 Ti y 302 en RAM, sin lecturas de expertos desde disco. No hay mediciones publicadas para el pack MXFP4 nativo.

## Requisitos de hardware

- VRAM: el pack UD-IQ1_M ocupa 260 GB en disco y el MXFP4 nativo 511 GB; ninguno cabe íntegro en VRAM de consumo. El motor reparte expertos entre VRAM y RAM del sistema, por lo que la VRAM necesaria depende de cuántos expertos por capa se coloquen en GPU.
- Configuración medida por el autor: una RTX 5090 (400 W) como GPU principal y una RTX 5060 Ti (180 W) como peer, con 121 GiB de RAM del sistema y modo `--gpu 0,1 --gpu-mode peer`.
- GPU objetivo: NVIDIA Blackwell (sm_120). El motor está diseñado para ejecutarse en una tarjeta Blackwell y, opcionalmente, una segunda como nivel peer de expertos.
- RAM del sistema: 121 GiB en la prueba publicada, con todos los expertos enrutados cabiendo entre VRAM y RAM.
- Despliegue: motor Basalt (`bin/basalt serve`), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: 92,4 tokens/s en conversación, 243,5 tokens/s en salida estructurada y 95,0 tokens/s en prosa, según la medición citada.
- Requisito de versión: el pack MXFP4 nativo exige Basalt 0.8.0 o posterior.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (ni parámetros totales/activos del modelo base ni benchmarks de calidad). La única comparación posible dentro del propio repositorio es entre sus dos packs:

| Pack | Tamano | Peso de expertos | Requisito | Notas |
|---|---:|---|---|---|
| UD-IQ1_M | 260 GB | IQ1_M + Engram IQ4_NL | Basalt | Un solo fichero; drafter DSpark de DeepSeek; proyector BF16 de Unsloth |
| MXFP4 nativo | 511 GB | MXFP4 (proyecciones MXFP8, embedding/cabeza BF16) | Basalt 0.8.0+ | Dos ficheros; sin recuantización de los pesos de DeepSeek |

## Limitaciones y advertencias

- El repositorio es una cuantización/empaquetado de un modelo de terceros (DeepSeek), no un modelo entrenado por el autor; la calidad final depende del modelo base y del nivel de cuantización.
- El pack UD-IQ1_M usa cuantización IQ1_M, extremadamente agresiva; es esperable degradación de calidad frente al pack MXFP4 nativo, aunque no se publican evaluaciones comparativas.
- El formato `.basalt` y el motor Basalt son específicos: no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Requiere GPU NVIDIA Blackwell (sm_120); no se menciona soporte para arquitecturas anteriores ni para GPU AMD.
- El pack MXFP4 nativo necesita Basalt 0.8.0 o posterior y mantener ambos ficheros en el mismo directorio, abriendo la parte 1.
- El rendimiento publicado (92-243 tokens/s) corresponde a una configuración concreta de dos GPU y 121 GiB de RAM; con menos RAM o una sola tarjeta el rendimiento puede degradarse al aumentar los expertos en RAM.
- No se declaran idiomas soportados ni datos de sesgo o alucinación en la información disponible.
- Licencia MIT tanto para el modelo como para el motor, sin restricciones comerciales declaradas; aun así, conviene verificar la licencia del modelo base de DeepSeek en su repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth (origen de los pesos UD-IQ1_M y del proyector BF16): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación de DeepSeek-V4.1 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/deepseek41.md
- Documentación de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web de Basalt: https://basaltllm.com
- Strata (proyecto del que Basalt es fork): https://github.com/Niko1221/Strata
