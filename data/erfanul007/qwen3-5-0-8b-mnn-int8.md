# erfanul007/Qwen3.5-0.8B-MNN-int8

## Resumen

Qwen3.5-0.8B-MNN-int8 es una conversion no oficial del modelo Qwen/Qwen3.5-0.8B al formato MNN de Alibaba, cuantizada en 8 bits, realizada por el usuario erfanul007. El objetivo es ejecutar inferencia multimodal (texto e imagen) en la CPU de un telefono movil, evitando la necesidad de GPU o de frameworks de escritorio. El artefacto ha sido generado con `llmexport.py` de MNN 3.6.2 y no cuenta con entrenamiento adicional ni modificaciones de arquitectura respecto al checkpoint original.

El modelo mantiene la tarea image-text-to-text del modelo base: recibe imagenes y prompts de texto y genera respuestas textuales. Con un peso total de aproximadamente 872,7 MB (de los cuales unos 799 MB corresponden a los pesos cuantizados del modelo de lenguaje y 63 MB al codificador visual, este ultimo cuantizado a 4 bits), el paquete es lo bastante compacto para distribuirse en aplicaciones moviles. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion muy reciente (creada el 24 de diciembre de 2026).

Su relevancia practica radica en que permite disponer de un modelo multimodal de menos de mil millones de parametros ejecutandose en CPU de movil con MNN-LLM 3.6.2, manteniendo un comportamiento cercano al modelo BF16 original segun las pruebas del autor (coincidencia de respuesta en 89 y 90 de 100 preguntas de tinyMMLU, y 10 de 10 en preguntas sobre imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal del tipo Qwen3.5-0.8B (lenguaje y vision) convertido a MNN; detalles de arquitectura interna (transformer, MoE, etc.) no disponibles en la informacion proporcionada |
| Parametros totales | 0,8B nominalmente (según el nombre del modelo base); el repositorio almacena 799.358.346 bytes de pesos cuantizados del modelo de lenguaje y 63.101.558 bytes del codificador visual |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en bloques de 64 para el modelo de lenguaje (HQQ); 4 bits para el codificador visual; capa de salida cuantizada compartida con los embeddings |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MNN (`llm.mnn`, `llm.mnn.weight`, `visual.mnn`, `visual.mnn.weight`, `tokenizer.mtok`, `config.json`, `llm_config.json`); no es Transformers, GGUF ni ONNX |

## Arquitectura y entrenamiento

El artefacto es una conversion del checkpoint Qwen/Qwen3.5-0.8B en la revision `2fc06364715b967f1860aea9cf38778875588b17`, generada con `llmexport.py` de alibaba/MNN 3.6.2 (commit `7e3c6fb5225d3ccf22807ee641332669df34650d`) y el paquete Python MNN 3.6.2. Los pesos del modelo de lenguaje se han cuantizado a 8 bits en bloques de 64 con HQQ (`--quant_bit 8 --quant_block 64 --hqq`), mientras que el codificador visual se ha cuantizado a 4 bits, que es el valor por defecto del exportador para esta familia de modelos.

No se ha realizado entrenamiento adicional ni ajuste fino. El tokenizador y la plantilla de chat se han convertido a formatos propios de MNN (`tokenizer.mtok` y `llm_config.json`). La capa de salida cuantizada comparte pesos con los embeddings. El repositorio incluido ocupa 872.683.488 bytes en total y contiene 7 ficheros con sus hashes SHA-256 publicados. Todos los detalles finos de arquitectura del modelo original (atencion, mecanismos de posicionamiento, numero de capas, dimensiones) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto a partir de prompts conversacionales, respetando la plantilla de chat convertida a MNN.
- Comprension de imagenes y respuesta en texto (pipeline image-text-to-text), con preguntas sobre imagenes verificadas hasta 589.824 pixeles (768 × 768).
- Razonamiento conversacional multi-turno en el sentido que proporcione la plantilla de chat del modelo base.
- Modo "thinking" configurable (las pruebas del autor desactivan el modo thinking con greedy decoding; la plantilla incluye soporte para etiquetas think).
- Ejecucion en CPU de telefonos moviles mediante MNN-LLM 3.6.2.
- No se documentan capacidades de tool calling, function calling ni comportamiento agente en la informacion disponible.
- No se documenta soporte de audio, video (explicitamente no probado) ni otros idiomas distintos de los que herede el modelo base (no disponibles en la ficha).

## Casos de uso

- Asistente visual movil offline: integrar el modelo en una aplicacion Android/iOS via MNN-LLM para responder preguntas sobre fotos tomadas por el usuario sin enviar datos a la nube. Es adecuado porque los pesos ocupan ~873 MB y se ejecuta en CPU del telefono.
- Clasificacion y descripcion de imagenes en campo: operarios que fotografian equipos o documentos y reciben un resumen textual, sin conectividad y con una imagen de hasta 768 × 768 pixeles.
- Accesibilidad en dispositivos: generacion de descripciones breves de imagenes para usuarios con discapacidad visual, aprovechando el bajo coste de inferencia en CPU movil.
- Chat de texto ligero en aplicaciones moviles: con 0,8B de parametros y cuantizacion de 8 bits, el modelo puede servir para dialogos cortos y tareas simples de comprension de texto sin coste de servidor.
- Prototipado de flujos multimodales en entornos sin GPU: investigadores que quieran probar la interaccion imagen-texto en hardware modesto pueden cargar estos ficheros con MNN 3.6.2.
- Verificacion de integracion MNN-LLM: como referencia practica para equipos que necesiten comprobar el pipeline `llmexport.py` de MNN 3.6.2 sobre un modelo multimodal pequeno antes de exportar modelos mayores.
- Extraccion rapida de informacion de capturas o fotos de baja resolucion: lectura de formularios o etiquetas simple, siempre que no requiera OCR preciso y asumiendo el riesgo de alucinacion propio del tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. El autor unicamente publica una prueba de fidelidad de la conversion: sobre 100 preguntas de tinyMMLU, ejecutando en CPU, decoding greedy y thinking desactivado, el modelo cuantizado obtuvo 44 aciertos en Google Tensor G3 y 43 en Apple A13, frente a 42 del modelo BF16 sin cuantizar. Coincidio con el BF16 en 89 y 90 respuestas respectivamente, y en 10 de 10 preguntas cortas sobre imagenes.

| Prueba | Google Tensor G3 | Apple A13 | BF16 de referencia |
|---|---|---|---|
| tinyMMLU (100 preguntas, CPU, greedy, thinking off) | 44 | 43 | 42 |
| Coincidencia con BF16 (de 100) | 89 | 90 | — |
| Preguntas cortas sobre imagenes (de 10) | 10 | 10 | — |

El propio autor indica que estas cifras comprueban que la conversion preservo el comportamiento, no un resultado de benchmark.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete completo ocupa 872.683.488 bytes (~0,87 GB); se necesita al menos esa cantidad de memoria libre adicional para pesos, mas las activaciones y KV cache del contexto (no cuantificadas en esta informacion).
- GPU recomendadas: no aplica; el artefacto esta pensado y probado unicamente en CPU. No se ha verificado su uso en GPU.
- Cabida en consumer GPU: no planteado para GPU; los tensores estan en formato MNN, no en safetensors ni GGUF.
- Despliegue: MNN-LLM 3.6.2 es el unico runtime documentado. No es compatible con vLLM, llama.cpp, Ollama, TGI ni las cargadoras habituales de Transformers, GGUF u ONNX.
- Plataformas probadas: CPU de Google Tensor G3 (Android) y Apple A13; otras versiones de MNN no han sido probadas.
- Latencia y throughput: no disponibles en bytes ni tokens por segundo; no se publican mediciones.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos frente a otros modelos. La unica referencia es el propio modelo base:

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MNN-int8 (este) | 0,8B nominales | MNN | 8 bits (LM) + 4 bits (vision) | Apache 2.0 | Hugging Face, ~873 MB |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B nominales | Checkpoint original Qwen | BF16 | Apache 2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion no oficial y no cuenta con el aval del equipo de Qwen; los errores derivados del exportador MNN son responsabilidad del autor de la conversion.
- Formato incompatible con Transformers, GGUF y ONNX; solo funciona con MNN-LLM 3.6.2, version que no se ha probado frente a otras de MNN.
- Las pruebas de vision se han limitado a imagenes de hasta 589.824 pixeles (768 × 768); el comportamiento con resoluciones mayores no esta verificado.
- La entrada de video no se ha probado.
- Solo se ha validado en CPU de dos telefonos (Google Tensor G3 y Apple A13); no hay datos de GPU.
- Modelo pequeno (0,8B): el autor advierte que puede afirmar hechos incorrectos con confianza (riesgo de alucinacion), ademas de los sesgos y limitaciones que herede del modelo base Qwen3.5-0.8B.
- Los ficheros de configuracion contienen los valores de muestreo por defecto del exportador; debe configurarse manualmente el muestreo deseado.
- El codificador visual esta cuantizado a 4 bits, lo que puede degradar la calidad de comprension visual frente al BF16.
- Los idiomas soportados no estan declarados en la ficha del artefacto; deben heredarse del modelo base.
- Licencia Apache 2.0, igual que el modelo base; no consta restriccion comercial adicional en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/erfanul007/Qwen3.5-0.8B-MNN-int8
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del checkpoint fuente: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/LICENSE
- Repositorio MNN (Alibaba): https://github.com/alibaba/MNN
- Commit del exportador: https://github.com/alibaba/MNN/commit/7e3c6fb5225d3ccf22807ee641332669df34650d
