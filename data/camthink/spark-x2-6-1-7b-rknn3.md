# CamThink/Spark-X2.6-1.7B-RKNN3

## Resumen

Spark-X2.6-1.7B-RKNN3 es un paquete de pesos pre-cuantizados del modelo Spark-X2.6-1.7B, publicado por CamThink y empaquetado específicamente para su ejecución sobre aceleradores NPU de Rockchip (RK1828 y RK3572) mediante el runtime NeoMind. No se trata de un modelo nuevo, sino de una distribución optimizada de un modelo conversacional de 1.700 millones de parámetros, cuantizado en formato w4a16 y con una ventana de contexto declarada de 65.536 tokens.

El interés de esta publicación reside en su orientación al despliegue en el borde (edge): los formatos rknn3 y los ficheros de pesos asociados permiten ejecutar inferencia de un LLM de tamaño medio directamente sobre hardware Rockchip con NPU integrada, sin necesidad de GPU dedicada. Esto lo hace relevante para integradores que construyen dispositivos empotrados, pasarelas locales o soluciones de IA on-device con requisitos de privacidad y bajo consumo.

La información pública disponible es escasa: la model card se limita a describir el empaquetado, los ficheros incluidos y los parámetros de muestreo recomendados, sin detallar la arquitectura interna del modelo base, los datos de entrenamiento ni resultados de benchmarks. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Spark-X2.6-1.7B; transformer conversacional segun tags) |
| Parametros totales | 1.700 millones (1.7B, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (default_ctx: 65536) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | rknn3 (ficheros .rknn, .weight), tokenizer en GGUF, embeddings en .bin, rope en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base Spark-X2.6-1.7B: la model card no describe si emplea un transformer denso convencional, atencion lineal u otra variante, ni detalla el numero de capas, dimensiones ocultas o cabezas de atencion. Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas del modelo original.

Lo que si documenta la model card es el proceso de empaquetado: el modelo ha sido convertido a formato RKNN3 para su ejecucion en la NPU de los SoC Rockchip RK1828 y RK3572, con cuantizacion w4a16 y una ventana de contexto de 65.536 tokens. El paquete incluye el grafo compilado (.rknn), los pesos cuantizados (.weight), el tokenizer en GGUF, una matriz de embeddings en formato binario y los parametros de RoPE en safetensors. El runtime necesario es neomind-rkllm-server en version 0.2.0 o superior.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" y los parametros de muestreo recomendados (temperature 0.6, top_p 0.85, top_k 20) indican un uso orientado a dialogo multi-turno.
- Ventana de contexto larga: 65.536 tokens declarados, adecuada para conversaciones extensas o documentos de entrada de tamano medio.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere exposicion mediante una API compatible con endpoints estandar del runtime NeoMind.
- Ejecucion en NPU Rockchip: disenado para RK1828 y RK3572, lo que habilita inferencia on-device.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.

## Casos de uso

- Asistentes conversacionales on-device: el modelo puede gestionar dialogos multi-turno en dispositivos con NPU Rockchip RK1828 o RK3572, con contexto de hasta 65.536 tokens, sin depender de la nube y manteniendo los datos en local.
- Pasarelas de IA en el borde: integracion en gateways industriales o domesticos que necesitan un LLM local para interpretar comandos en lenguaje natural y responder con baja latencia, aprovechando la cuantizacion w4a16 para reducir el consumo de memoria.
- Procesamiento de documentos locales: con 65.536 tokens de contexto, el modelo puede resumir o extraer informacion de contratos, manuales o informes almacenados en el propio dispositivo, sin enviar datos a terceros.
- Automatizacion de atencion al cliente en kioscos o terminales: despliegue en hardware empotrado con NPU para responder consultas frecuentes y derivar casos complejos, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Prototipado de productos de IA empotrada: gracias al paquete pre-cuantizado y al runtime NeoMind, un equipo puede validar rapidamente una idea de producto conversacional sobre hardware Rockchip sin pasar por un proceso de conversion y calibracion propio.
- Educacion e investigacion en edge AI: util como referencia para estudiar el rendimiento de un LLM de 1.7B cuantizado a w4a16 sobre NPU Rockchip, comparando latencia y calidad frente a despliegues en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el paquete esta disenado para ejecutarse en la NPU de los SoC Rockchip RK1828 y RK3572; no se especifica el consumo de memoria NPU requerido. El fichero de pesos ocupa aproximadamente 1,09 GB y el de embeddings 512 MB, lo que da una idea del pie de memoria del modelo cuantizado.
- GPU dedicadas: no aplica; el formato rknn3 no es compatible con CUDA ni con GPUs convencionales.
- GPU de consumo: no aplica para este paquete. Para ejecutar el modelo base en GPU seria necesario un formato distinto (por ejemplo, GGUF o safetensors), no incluido en este repositorio.
- Opciones de despliegue: neomind-rkllm-server version 0.2.0 o superior sobre hosts Rockchip RK1828 o RK3572. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa: no se conocen los resultados del modelo base Spark-X2.6-1.7B ni sus caracteristicas tecnicas detalladas. Como referencia de categoria, se citan modelos de tamano similar, aunque la comparacion es orientativa y no se basa en datos de rendimiento publicados para Spark-X2.6.

| Modelo | Parametros | Contexto | Licencia | Formato de despliegue |
|---|---|---|---|---|
| Spark-X2.6-1.7B-RKNN3 | 1.7B | 65.536 | Apache 2.0 | rknn3 (NPU Rockchip) |
| Qwen2.5-1.5B | 1.5B | 32.768 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B | 1B | 128.000 | Llama 3.2 Community | safetensors, GGUF |
| SmolLM2-1.7B | 1.7B | 8.192 | Apache 2.0 | safetensors, GGUF |

## Limitaciones y advertencias

- Informacion tecnica muy limitada: la model card no detalla arquitectura, datos de entrenamiento, idiomas ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Restriccion de hardware: el paquete solo es ejecutable en NPU Rockchip RK1828 y RK3572 con el runtime NeoMind; no sirve para GPUs, CPUs convencionales ni otros aceleradores.
- Riesgo de alucinacion: no se documenta ningun mecanismo de mitigacion ni evaluacion de fidelidad; como todo LLM de 1.7B, es propenso a generar informacion incorrecta.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre la composicion del corpus de entrenamiento del modelo base.
- Idiomas: no se declara lista de idiomas soportados; no se puede asumir un rendimiento multilingue sin verificacion.
- Contexto: aunque se declaran 65.536 tokens, no se documenta la calidad del modelo en contextos largos ni si el rendimiento se degrada con la distancia.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y del runtime NeoMind por separado.
- Madurez: el repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado recientemente; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CamThink/Spark-X2.6-1.7B-RKNN3
- Runtime NeoMind (repositorio): https://github.com/camthink-ai/NeoMind-Runtimes
