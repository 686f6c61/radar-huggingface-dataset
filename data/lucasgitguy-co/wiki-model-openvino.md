# Lucasgitguy-co/wiki-model-OpenVINO

## Resumen

wiki-model OpenVINO es la version en formato OpenVINO IR (Intermediate Representation) de wiki-model, un modelo de generacion de texto de 135 millones de parametros desarrollado por Lucasgitguy-co. El modelo base fue entrenado sobre datos derivados de Wikipedia estructurada y conjuntos de hechos (Lucasgitguy-co/wiki-model-facts, wikimedia/structured-wikipedia, Bulutthecat/FactfulDataset), lo que lo orienta a tareas de recuperacion y generacion de conocimiento factual en ingles.

Esta variante ha sido exportada con optimum-intel y comprimida a int8 mediante NNCF con la herramienta lvw-calibrate, lo que permite ejecutarla en CPU, GPU y NPU de Intel, asi como en CPU de Apple Silicon, sin necesidad de GPU dedicada. El repositorio ocupa aproximadamente 0,1 GB, con la carpeta int8 de 137 MiB.

Su relevancia actual reside en que demuestra un flujo completo de cuantizacion y evaluacion reproducible (divergencia KL frente al modelo BF16, tasa de coincidencia del token mas probable y velocidad) para un modelo pequeno que cabe en hardware de consumo y en dispositivos con NPU. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal para generacion de texto (detalles de capas y atencion no disponibles) |
| Parametros totales | 135 millones (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa fragmentos de 512 tokens; rope_theta configurado a 100.000 en el modelo base) |
| Tipos de cuantizacion | int8 (pesos int8, carpeta `int8/`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel y comprimido con NNCF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones de atencion, tipo de normalizacion ni funcion de activacion). Se trata de un modelo causal de generacion de texto de 135 millones de parametros, con `rope_theta` de 100.000, lo que sugiere el uso de codificacion posicional rotatoria (RoPE). La model card no indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos de entrenamiento declarados son tres conjuntos: `Lucasgitguy-co/wiki-model-facts`, `wikimedia/structured-wikipedia` y `Bulutthecat/FactfulDataset`, todos orientados a contenido enciclopedico y factual. La variante OpenVINO se obtiene exportando el modelo base a IR con optimum-intel y aplicando cuantizacion int8 con NNCF mediante lvw-calibrate. El repositorio incluye en `calibration/` el conjunto de calibracion, el conjunto de retencion (held-out), los resultados y los comandos para los cuantizados GGUF dinamicos; en `training/` se documenta el entrenamiento y el procedimiento de ajuste fino.

## Capacidades

- Generacion de texto en ingles orientada a contenido factual y enciclopedico.
- Respuesta a preguntas sobre hechos derivados de Wikipedia estructurada.
- Ejecucion en dispositivos Intel (CPU, GPU, NPU) y CPU de Apple Silicon mediante OpenVINO.
- Inferencia con cuantizacion int8 que reduce el tamano del modelo a 137 MiB conservando una divergencia KL media de 0,0060 frente al modelo BF16.
- Integracion con el ecosistema Hugging Face Transformers a traves de `optimum.intel.OVModelForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio, modo thinking ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Generacion de resumenes y articulos breves en ingles sobre entidades de Wikipedia: el modelo esta entrenado sobre Wikipedia estructurada y FactfulDataset, por lo que es adecuado para producir textos descriptivos de entidades con vocabulario enciclopedico.
- Sistema de preguntas y respuestas factuales embebido en portales documentales: al pesar 137 MiB en int8 y ejecutarse en CPU Intel, puede desplegarse junto al servidor de aplicaciones sin GPU.
- Prototipado rapido en portatiles con CPU de Apple Silicon: la variante OpenVINO alcanza 118,1 tokens/s en un Apple M4 de 16 GB en modo greedy, suficiente para pruebas interactivas.
- Inferencia en edge y dispositivos con NPU Intel: el formato OpenVINO IR permite desplegar el modelo en equipos sin GPU dedicada para tareas de generacion de texto auxiliar.
- Evaluacion y estudio de tecnicas de cuantizacion: el repositorio incluye conjunto de calibracion, held-out, resultados de KLD y scripts reproducibles (lm_kld.py), lo que lo convierte en un banco de pruebas para comparar int8 frente a MLX 8bit, MLX 4bit y GGUF.
- Generacion de texto auxiliar en pipelines de documentacion tecnica en ingles: el modelo puede completar descripciones de entidades o resumir fichas estructuradas con baja latencia en CPU.
- Base para ajuste fino ligero: la carpeta `training/` documenta como reentrenar o ajustar el modelo, util para adaptarlo a dominios factuales especificos con recursos limitados.

## Benchmarks y rendimiento

La model card publica una comparativa de cuantizacion frente al modelo BF16 (commit `e3419ae`, ejecutado en PyTorch) sobre el texto de retencion `calibration/heldout.txt`: 32 fragmentos de 512 tokens, puntuando la segunda mitad de cada uno (8.160 tokens). La velocidad se mide con 128 tokens nuevos en modo greedy en un Apple M4 con 16 GB (MLX en GPU, OpenVINO en CPU).

| Variante | KLD media | Percentil 99 | Mismo token top | tok/s |
|---|---:|---:|---:|---:|
| MLX 8bit | 0,0041 | 0,021 | 96,6% | 302,6 |
| MLX 4bit | 0,4040 | 1,754 | 67,7% | 329,8 |
| OpenVINO int8 (CPU) (este repo) | 0,0060 | 0,033 | 95,3% | 118,1 |

Como referencia, la tabla GGUF medida sobre el mismo texto con llama.cpp reporta Q4_K_M con KLD 0,0509 en modo plano y 0,0154 en modo dinamico. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU Intel el modelo int8 ocupa 137 MiB de pesos, por lo que el consumo de memoria es inferior a 1 GB incluyendo activaciones y buffers.
- GPU recomendadas: no se especifican modelos concretos; la model card indica ejecucion en CPU, GPU y NPU de Intel, y en CPU de Apple Silicon.
- Cabe en GPU de consumo: si, dado el tamano de 137 MiB en int8; tambien cabe en CPU y NPU sin GPU dedicada.
- Opciones de despliegue: OpenVINO Runtime a traves de `optimum.intel.OVModelForCausalLM`; el modelo base dispone tambien de variantes GGUF (llama.cpp) y MLX.
- Latencia y throughput estimados: 118,1 tokens/s en OpenVINO int8 sobre CPU de Apple M4 con 16 GB, con 128 tokens nuevos en modo greedy; no se publican datos de latencia en hardware Intel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KLD vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiki-model OpenVINO int8 (este repo) | 135M | No disponible | 0,0060 (media) | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| wiki-model MLX 8bit | 135M | No disponible | 0,0041 (media) | Apache 2.0 (modelo base) | Hugging Face, formato MLX |
| wiki-model MLX 4bit | 135M | No disponible | 0,4040 (media) | Apache 2.0 (modelo base) | Hugging Face, formato MLX |
| wiki-model GGUF Q4_K_M | 135M | No disponible | 0,0509 plano / 0,0154 dinamico | Apache 2.0 (modelo base) | Hugging Face, formato GGUF |

No se dispone de informacion sobre modelos comparables de otros autores de tamano y proposito similares en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no hay soporte documentado para otros idiomas.
- Modelo de 135 millones de parametros: la cuantizacion a 4 bits degrada gravemente la calidad (KLD media 0,4040 y solo 67,7% de coincidencia del token top en MLX 4bit), por lo que se recomienda int8 o superior.
- Riesgo de alucinacion factual: al ser un modelo pequeno entrenado sobre datos enciclopedicos, puede generar afirmaciones incorrectas; conviene validar las salidas en aplicaciones sensibles.
- La longitud de contexto no esta documentada; las evaluaciones usan fragmentos de 512 tokens, por lo que no hay garantias de comportamiento estable con contextos mas largos.
- La model card advierte de un error previo en los archivos MLX (falta de `rope_theta` de nivel superior, que provocaba el uso de 10.000 en lugar de 100.000 y desviaciones en las respuestas); los numeros publicados corresponden a los archivos corregidos el 2026-12-08.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no se detallan condiciones adicionales de los datasets de entrenamiento.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos que requieran esas funciones.
- El repositorio tiene 43 descargas y 0 likes, sin validacion comunitaria amplia; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-OpenVINO
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model
- Variante GGUF: https://huggingface.co/Lucasgitguy-co/wiki-model-GGUF
- Herramienta de calibracion lvw-calibrate: https://github.com/Gitguy268/lvw-calibrate
- Script de evaluacion lm_kld.py: https://github.com/Gitguy268/lvw-clone/tree/main/bench-sweep
- Dataset Lucasgitguy-co/wiki-model-facts: https://huggingface.co/datasets/Lucasgitguy-co/wiki-model-facts
- Dataset wikimedia/structured-wikipedia: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Dataset Bulutthecat/FactfulDataset: https://huggingface.co/datasets/Bulutthecat/FactfulDataset
