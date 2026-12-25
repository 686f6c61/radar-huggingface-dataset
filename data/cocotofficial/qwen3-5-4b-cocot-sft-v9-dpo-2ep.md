# cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep

## Resumen

Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep es un checkpoint afinado de forma completa (full-parameter) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario cocotofficial. El entrenamiento encadena dos fases: un SFT v9 de 4 epocas (140 pasos, 2.230 ejemplos, batch global 64, learning rate de 1e-5 con decaimiento coseno hasta 1e-6) seguido de un DPO de 2 epocas (30 pasos de optimizador, 60 prompts balanceados y 112 pares estrictos de preferencia, learning rate 1e-6, beta=0.1) con FSDP2 y parametros completos. El pipeline declarado es image-text-to-text, con etiquetas que apuntan a razonamiento espacial, CoCoT, SFT, DPO y Three.js.

El modelo esta pensado como checkpoint padre directo de la variante GSPO-CodeObjAdv-Step60 del mismo autor, dentro de una linea de trabajo orientada a razonamiento espacial y generacion de codigo Three.js en entornos conversacionales. Con 5.174.964.736 parametros en los metadatos del Hub (aproximadamente 5,17 mil millones, por encima de los 4B nominales del nombre) y un repositorio de 10,4 GB en safetensors, es un modelo de tamano medio que puede ejecutarse en GPU de consumo con cuantizacion adecuada. Su relevancia actual radica en que documenta una receta reproducible de SFT + DPO de parametros completos sobre Qwen3.5-4B, aunque el volumen de datos de preferencia (112 pares) y el numero de pasos (30) son muy reducidos, lo que limita las garantias de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el formato safetensors permite cuantizacion posterior a 8 bits, 4 bits y GGUF mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de la familia Qwen3.5. La model card no detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa; estos datos no estan disponibles en la informacion proporcionada. El pipeline declarado es image-text-to-text, lo que indica que el modelo base y el checkpoint aceptan entradas de imagen y texto, aunque la model card no especifica el codificador visual ni la resolucion de imagen soportada.

El entrenamiento se estructura en dos fases documentadas. La primera es un SFT v9 de 4 epocas y 140 pasos sobre el dataset cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9, con 2.230 ejemplos, batch global de 64 y learning rate de 1e-5 con decaimiento coseno hasta 1e-6. La segunda es un DPO de parametros completos con FSDP2, 2 epocas y 30 pasos de optimizador, sobre 60 prompts balanceados (30 de tipo mmsi-like y 30 de tipo hss-like) que generan 112 pares estrictos de preferencia, con learning rate de 1e-6 y beta=0.1, usando el formato de prompt de la version v9. No se menciona RLHF adicional, ni datos de composicion del corpus base, ni tecnicas de alineacion mas alla del DPO.

## Capacidades

- Generacion de texto y respuesta conversacional multi-turno, segun la etiqueta conversational y el pipeline image-text-to-text.
- Entrada de imagen y texto (image-text-to-text), con soporte de razonamiento espacial segun la etiqueta spatial-reasoning.
- Generacion de codigo orientado a Three.js, segun la etiqueta threejs y el dataset de entrenamiento SFT.
- Razonamiento de tipo cadena de pensamiento (CoCoT), segun el nombre del checkpoint y la etiqueta cocot; la model card no detalla el formato exacto de las etiquetas think.
- Afinado mediante SFT y DPO, lo que sugiere alineacion con preferencias en el dominio de los 60 prompts utilizados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Capacidades de audio: no disponible.

## Casos de uso

- Generacion de escenas Three.js a partir de descripcion textual: el modelo puede producir codigo JavaScript de Three.js para construir geometrias, materiales y camaras, aprovechando el entrenamiento SFT sobre el dataset threejs-sft-v9. Es adecuado porque el dominio de entrenamiento esta centrado en ese framework.
- Razonamiento espacial sobre imagenes: al ser image-text-to-text y estar etiquetado como spatial-reasoning, puede analizar relaciones espaciales entre objetos en una imagen y responder preguntas sobre posiciones, distancias o disposiciones. Util en prototipos de vision por computador asistida.
- Asistente conversacional de dominio tecnico: con la etiqueta conversational, puede gestionar dialogos multi-turno sobre codigo y escenas 3D; la longitud de contexto no esta documentada, por lo que el diseno debe validar el limite real antes de produccion.
- Evaluacion de recetas de alineacion: el checkpoint sirve como referencia reproducible de SFT + DPO de parametros completos sobre Qwen3.5-4B, util para investigadores que comparan metodos de preferencia con pocos datos (112 pares, 30 pasos).
- Punto de partida para afinado posterior: al ser checkpoint padre de la variante GSPO-CodeObjAdv-Step60, puede usarse como base para experimentos de RL con preferencias o para continuar el entrenamiento en el mismo dominio.
- Prototipado de pipelines multimodal en local: con 5,17 mil millones de parametros y licencia Apache 2.0, es viable desplegarlo en una GPU de consumo cuantizado a 8 o 4 bits para pruebas de concepto de entrada imagen-texto.
- Generacion de codigo asistida en entornos educativos: puede explicar y generar fragmentos de Three.js para docencia de graficos 3D, aunque requiere revision humana por el riesgo de alucinacion en APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10,3 GB solo para pesos (5,17 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 5,2 GB de pesos, con margen para activaciones; cabe en GPU de 8-12 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2,6 GB de pesos; cabe en GPU de 6-8 GB, con contexto reducido.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para fp16/bf16; RTX 3090/4080 para 8 bits; RTX 3060 12 GB o similar para 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en bf16, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp y Ollama si se convierte a GGUF; no se documenta soporte oficial para estas herramientas en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep | 5,17 mil millones (metadatos Hub) | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Checkpoint SFT + DPO de parametros completos sobre Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | ~4B nominales | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face | Modelo base sin afinado; referencia directa |
| cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60 | no disponible | no disponible | Apache 2.0 (segun el autor) | Hugging Face | Variante posterior con GSPO; hijo directo de este checkpoint |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El DPO se realizo con solo 60 prompts y 112 pares de preferencia en 30 pasos de optimizador; el riesgo de sobreajuste a ese conjunto reducido y de escasa generalizacion fuera del dominio es alto.
- El SFT se entreno con 2.230 ejemplos centrados en Three.js y razonamiento espacial; el rendimiento fuera de ese dominio no esta garantizado.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto; debe validarse empiricamente antes de usar en tareas de contexto largo.
- Riesgo de alucinacion en generacion de codigo Three.js y en respuestas sobre imagenes: no hay datos de evaluacion que lo acoten.
- Sesgos conocidos: no disponible; no se han publicado analisis de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-4B.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El nombre indica 4B pero los metadatos del Hub reportan 5.174.964.736 parametros; conviene verificar el conteo real antes de planificar recursos.
- No se documenta soporte de tool calling ni de agentes; no asumirlo en produccion sin pruebas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep
- Checkpoint hijo (GSPO-CodeObjAdv-Step60): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SFT v9: cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
