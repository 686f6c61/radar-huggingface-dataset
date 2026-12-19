# joaoalvarenga/Muse-Glimmer-1.5-30B-5bit-mlx

## Resumen

Muse-Glimmer-1.5-30B-5bit-mlx es una conversion cuantizada a 5 bits en formato MLX del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario joaoalvarenga. Se trata de un modelo de tipo image-text-to-text (entrada de texto e imagen, salida de texto) orientado a tareas agenticas, con un encoder de percepcion visual dedicado y un transformer causal denso de aproximadamente 29,6 mil millones de parametros. La cuantizacion es afin con tamano de grupo 64 y se ha generado con la libreria mlx-vlm.

El modelo base pertenece a la familia Muse Glimmer de Meta Superintelligence Lab, disenada para ejecucion local en hardware de consumo, con soporte de razonamiento multi-paso, uso fiable de herramientas, recuperacion ante fallos y comprension multimodal. La version 1.5 mantiene la arquitectura de la familia y amplia el contexto a 131.072 tokens o mas.

Esta ficha describe la conversion MLX de 5 bits, cuyo repositorio ocupa 23,0 GB. La model card advierte explicitamente de que los benchmarks publicados para el modelo original no miden esta conversion cuantizada, por lo que los datos de rendimiento deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el encoder de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens o mas |
| Tipos de cuantizacion | 5 bits, cuantizacion afin con group size 64 (MLX) |
| Idiomas soportados | Mas de 100 idiomas segun la model card del modelo base; no se detallan en la conversion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimension oculta de 6656, atencion con patron repetido [Local, Local, Local, Global], ventana deslizante de 2048 tokens, atencion con compuerta (gated attention) y atencion de cabezas Q/KV de 32/2 (GQA con ratio 16:1), dimension de cabeza 128. La FFN es de tipo SwiGLU con dimension intermedia de 19.968. La codificacion posicional usa RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario tiene 202.048 entradas (200.000 tokens BPE mas 2.048 tokens especiales).

El encoder de percepcion es un ViT-G/14 de ~1,8B de parametros, 50 capas, anchura 1536 y patch size 14, con un maximo de 4096 tokens visuales por imagen. El modelo se destila de Muse Spark y se entrena con datos multimodales de fuentes publicas, datos de terceros y datos de productos de Meta, con corte de conocimiento el 4 de enero de 2026. La model card menciona decodificacion especulativa mediante un modelo drafter basado en DFlash, que predice bloques de 16 tokens por pasada y permite verificar propuestas en paralelo, asi como un modo de esfuerzo de razonamiento controlable. No se detallan cifras de tokens de entrenamiento ni si se emplearon RLHF o DPO.

La conversion MLX de 5 bits aplica cuantizacion afin con group size 64 sobre los pesos del modelo base. La model card del modelo original valida que la compresion a ~4 bits introduce una degradacion minima en tareas agenticas (0,2% con K-Quant-Dynamic y 1,0% con K-Quant-17GB sobre 15 benchmarks), pero esos datos corresponden a las cuantizaciones oficiales, no a esta conversion MLX de 5 bits.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos.
- Comprension multimodal: entrada intercalada de texto e imagen (capturas de pantalla, graficos, documentos), con salida solo de texto.
- Uso de herramientas (tool calling / function calling) con esquemas precisos en flujos extensos.
- Capacidades agenticas: finalizacion de tareas de extremo a extremo, escritura y depuracion de codigo, resolucion de peticiones multi-turno.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de orquestacion agentica como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Multilingue: entrenado con datos de mas de 100 idiomas.
- Decodificacion especulativa mediante drafter DFlash para acelerar la generacion.

## Casos de uso

- Agente autonomo de busqueda y sintesis: el modelo puede ejecutar tareas completas de DeepSearch QA, encadenando llamadas a herramientas de busqueda y razonamiento multi-paso gracias a su contexto de 131.072+ tokens.
- Automatizacion de desarrollo de software: integrado en scaffolds tipo SWE-Bench, puede escribir y depurar codigo, interpretar errores de compilacion y reintentar correcciones dentro de un pipeline de integracion continua.
- Atencion al cliente multimodal: gestiona conversaciones multi-turno con contexto largo e incorpora capturas de pantalla o documentos enviados por el usuario para resolver incidencias.
- Analisis de documentos y graficos: el encoder ViT-G/14 permite interpretar tablas, diagramas y capturas junto al texto de la conversacion, util en tareas de extraccion y resumen.
- Orquestacion de herramientas en flujos empresariales: su soporte de function calling con esquemas precisos lo hace adecuado para agentes que invocan APIs internas de forma secuencial.
- Ejecucion local sin nube: al estar optimizado para hardware de consumo y disponible en cuantizacion de 5 bits, permite desplegar agentes en portatiles o estaciones con Apple Silicon sin conexion a red.
- Recuperacion ante errores en produccion: su capacidad de diagnosticar fallos de herramientas y reintentar reduce la necesidad de supervision humana en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no incluye cifras concretas, y advierte de que los benchmarks del modelo original no miden esta conversion MLX de 5 bits.

## Requisitos de hardware

- El repositorio de la conversion ocupa 23,0 GB en disco, lo que da una referencia del espacio necesario para los pesos en 5 bits.
- La model card del modelo original indica que las cuantizaciones oficiales de ~4 bits caben en un envelope de 24 GB o 32 GB de VRAM, dejando espacio para la cache KV, el encoder de percepcion y el drafter. Para esta conversion de 5 bits no se proporcionan cifras de VRAM.
- GPU recomendadas: no disponible para esta conversion. El modelo base apunta a hardware de consumo con 24 GB o 32 GB (por ejemplo, Apple Silicon de gama alta o GPUs de consumo con esa capacidad).
- Opciones de despliegue: libreria MLX mediante mlx-vlm (comando mlx_vlm.generate). No se indica soporte de vLLM, llama.cpp, Ollama o TGI para esta conversion.
- Latencia y throughput: no disponibles. El modelo base incorpora decodificacion especulativa con drafter DFlash para acelerar la generacion, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo original y no miden esta conversion MLX de 5 bits; el rendimiento real de la version cuantizada puede diferir.
- La cuantizacion a 5 bits puede introducir degradacion de calidad, aunque la model card del modelo base reporta degradaciones minimas para sus cuantizaciones oficiales de ~4 bits.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas para esta conversion.
- Idiomas soportados: la model card del modelo base indica mas de 100 idiomas, pero no se detalla el nivel de calidad por idioma ni se confirma para la conversion.
- La salida es solo de texto; el modelo no genera imagenes.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia y las obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 19 de diciembre de 2026; se trata de una conversion reciente sin validacion comunitaria conocida.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- La model card del modelo base menciona un corte de conocimiento el 4 de enero de 2026; la informacion sobre eventos posteriores puede ser incompleta.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-5bit-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base anterior citado en la model card: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
