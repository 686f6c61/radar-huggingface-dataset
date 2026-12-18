# FahadAlAlawi/DeepSeek-V4.1-Flash-1214-Basalt-RTX40

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt-RTX40 es un empaquetado de pesos cuantizados del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario FahadAlAlawi para su uso con Basalt-RTX40, un motor de inferencia compatible con las GPU NVIDIA RTX 40-Series (arquitectura Ada) que expone una API compatible con OpenAI y Anthropic. No es un modelo entrenado desde cero, sino una distribución de inferencia que incluye tokenizer, tabla Engram, drafter DSpark y proyector de visión.

El paquete se ofrece en dos variantes: UD-IQ1_M (260 GB en un único fichero, con pesos cuantizados IQ1_M y tabla Engram IQ4_NL procedentes de los GGUF de Unsloth) y Native MXFP4 (511 GB repartidos en dos partes, que preserva los pesos originales de DeepSeek: expertos enrutados en MXFP4, proyecciones FP8 en MXFP8 y embedding/cabeza de salida en BF16). El modelo base es una arquitectura MoE con soporte de contexto declarado de hasta 1.048.576 tokens y capacidades multimodales mediante proyector de visión.

Su relevancia radica en que permite ejecutar un modelo MoE de gran escala en GPU de consumo RTX 40-Series repartiendo expertos entre VRAM y RAM del sistema, con decodificación especulativa mediante el drafter DSpark. El requisito crítico es disponer de más de 64 GB de RAM de sistema y almacenamiento suficiente para el pack elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; pesos en MXFP4/MXFP8/BF16 segun pack |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (segun configuracion y memoria disponible) |
| Tipos de cuantizacion | UD-IQ1_M (pesos IQ1_M, tabla Engram IQ4_NL) y Native MXFP4 (expertos MXFP4, proyecciones MXFP8, embedding/cabeza BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | .basalt (formato propio de Basalt-RTX40) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con expertos enrutados. En el pack Native MXFP4 se preservan los pesos originales de DeepSeek sin recuantizar: los expertos enrutados usan MXFP4, las proyecciones FP8 usan MXFP8 y el embedding y la cabeza de salida permanecen en BF16. El pack UD-IQ1_M mantiene los pesos cuantizados y la tabla Engram IQ4_NL de los GGUF de Unsloth, junto con el drafter de la release 1214 de DeepSeek y el proyector de visión BF16 de Unsloth.

El empaquetado incorpora componentes específicos para inferencia: tokenizer, tabla Engram (leída desde disco por defecto), drafter DSpark para decodificación especulativa (los tokens redactados se verifican contra la salida del modelo) y proyector de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base DeepSeek-V4.1-Flash-1214.
- Soporte multimodal de imagen mediante el proyector de visión incluido, sujeto a la configuración de visión soportada por la build de Basalt-RTX40.
- Decodificación especulativa con el drafter DSpark incluido en el pack.
- Contexto declarado de hasta 1.048.576 tokens, sujeto a memoria disponible y soporte del runtime.
- API compatible con OpenAI y Anthropic a través de Basalt-RTX40, lo que facilita la integración con clientes existentes.
- Soporte de tool calling, agentes y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE de gran escala en estaciones con GPU RTX 40-Series y más de 64 GB de RAM: el reparto de expertos entre VRAM y RAM del sistema permite ejecutar el modelo sin depender de clústeres multinodo.
- Sustitución de API en desarrollo y pruebas: Basalt-RTX40 expone una API compatible con OpenAI y Anthropic, de modo que aplicaciones existentes pueden apuntar al servidor local sin cambios en el código cliente.
- Generación de salida estructurada en pipelines de datos: la medición de referencia del pack UD-IQ1_M reporta 243,5 tokens/s en la fixture de structured output con 8.192 tokens generados, lo que lo hace adecuado para extracción y formateo de datos.
- Procesamiento de documentos largos: el contexto declarado de hasta 1.048.576 tokens permite analizar contratos, informes o bases de código extensas en una sola ventana, siempre que la memoria disponible lo permita.
- Análisis de imágenes con el proyector de visión incluido, en escenarios donde la build de Basalt-RTX40 soporte la configuración de visión.
- Despliegue de asistentes conversacionales locales: la medición de referencia en la fixture de conversación es de 92,4 tokens/s con 844 tokens generados, suficiente para interacción en tiempo real en la configuración de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor incluye mediciones de referencia de una única ejecución en frío con RTX 5090 (400 W), RTX 5060 Ti (180 W), 121 GiB de RAM, modo peer, KV en FP8, drafting por defecto y semilla 1, para el pack UD-IQ1_M:

| Fixture | Tokens generados | Tokens/s |
|---|---:|---:|
| Conversación | 844 | 92,4 |
| Salida estructurada | 8.192 | 243,5 |
| Prosa | 1.200 | 95,0 |

En esa configuración, cada capa colocó 37 expertos en la RTX 5090, 45 en la RTX 5060 Ti y 302 en RAM, sin lecturas de expertos desde disco. El propio autor advierte de que estas cifras no son benchmarks de Basalt-RTX40 ni representan el rendimiento medido en GPU RTX 40-Series.

## Requisitos de hardware

- RAM de sistema: más de 64 GB obligatorios según el autor; los sistemas con 64 GB o menos pueden no cargar el modelo.
- Almacenamiento: 260 GB para el pack UD-IQ1_M y 511 GB para el pack Native MXFP4 (tamaños en GB decimales); el repositorio completo ocupa 770,7 GB.
- VRAM: no disponible de forma exacta; depende del número de expertos colocados en GPU. En la prueba de referencia con dos GPU se colocaron 37 expertos por capa en una RTX 5090 y 45 en una RTX 5060 Ti, con 302 en RAM.
- GPU recomendadas: RTX 40-Series (Ada) por ser el objetivo de Basalt-RTX40; la prueba de referencia usó RTX 5090 y RTX 5060 Ti.
- Cabe en GPU de consumo: sí, en el sentido de que el diseño reparte expertos entre VRAM y RAM del sistema, pero requiere más de 64 GB de RAM y una o varias GPU RTX 40-Series.
- Opciones de despliegue: Basalt-RTX40 (servidor `bin/basalt serve`), con API compatible con OpenAI y Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato .basalt.
- Latencia y throughput: 92,4 tokens/s en conversación, 243,5 tokens/s en salida estructurada y 95,0 tokens/s en prosa, según la medición de referencia descrita arriba (no en RTX 40-Series).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Basalt-RTX40 | no disponible | hasta 1.048.576 tokens | 92,4-243,5 tokens/s en configuración de referencia (no RTX 40) | MIT | Hugging Face, formato .basalt |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | hasta 1.048.576 tokens | no disponible | MIT | Hugging Face |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato GGUF |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Requiere más de 64 GB de RAM de sistema; con 64 GB o menos puede fallar la carga.
- Los packs son extremadamente grandes (260 GB y 511 GB), por lo que hay que verificar espacio en disco antes de descargar.
- Las cifras de rendimiento publicadas proceden de una prueba con RTX 5090 y RTX 5060 Ti y no representan el rendimiento en RTX 40-Series.
- La compatibilidad real y el rendimiento dependen del pack, la configuración y los recursos de hardware disponibles.
- El soporte de visión depende de la build de Basalt-RTX40 y de su configuración de visión soportada.
- El límite de contexto usable depende de la memoria disponible y del soporte del runtime, no solo del máximo declarado.
- El formato .basalt es específico de Basalt-RTX40; no es directamente utilizable en vLLM, llama.cpp u otros motores sin conversión.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia MIT.
- La model card incluye comandos de descarga que apuntan al repositorio `jesdga/DeepSeek-V4.1-Flash-1214-Basalt`, distinto del ID de este repositorio; conviene verificar el origen de los ficheros antes de usarlos.

## Enlaces

- [Hugging Face: FahadAlAlawi/DeepSeek-V4.1-Flash-1214-Basalt-RTX40](https://huggingface.co/FahadAlAlawi/DeepSeek-V4.1-Flash-1214-Basalt-RTX40)
- [Repositorio GitHub de Basalt-RTX40](https://github.com/FahadAlAlawi/basalt-RTX40)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [GGUF de Unsloth: unsloth/DeepSeek-V4.1-Flash-1214-GGUF](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF)
