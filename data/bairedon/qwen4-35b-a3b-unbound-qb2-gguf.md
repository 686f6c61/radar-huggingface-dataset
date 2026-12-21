# BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-QB2-GGUF es una cuantización GGUF de tipo QB2-NVFP4 del modelo Qwen4-35B-A3B-Unbound (v1.3, revisión 95b2c526), un fine-tune sin censura de Qwen/Qwen4-35B-A3B publicado por nokeep. La cuantización la firma el usuario BaireDon y está pensada para ejecutarse en una GPU de 16-24 GB junto con memoria del sistema, empleando un formato NVFP4 de 4 bits empaquetado en dos ficheros (20,72 GB y 14,08 GB, 34,80 GB en total).

El modelo base es un transformer MoE con 35 mil millones de parámetros totales, de los cuales 3 mil millones están activos por token (de ahí el sufijo A3B), y con soporte multimodal image-text-to-text, gracias a un codificador visual y proyector incluidos como `mmproj-Q8_0.gguf` (0,61 GB). El repositorio añade además un bloque MTP (multi-token prediction) para decodificación especulativa y un fichero de perfiles de uso de expertos para PolyStrata.

Su relevancia actual radica en que permite ejecutar un MoE multimodal de 35B en GPUs de consumo mediante cuantización de 4 bits con pérdida de calidad medida (KLD 0,069-0,065 frente al BF16 original) y velocidades de 145,4 tok/s en una RTX 5060 Ti de 16 GB con decodificación especulativa. La contrapartida es que el fine-tune elimina las capas de seguridad del modelo original, por lo que no debe exponerse directamente a usuarios finales sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con soporte multimodal y bloque MTP |
| Parametros totales | 35B (55.518.096.512 pesos en metadatos del Hub) |
| Parametros activos | 3B (sufijo A3B) |
| Longitud de contexto | 38.836 tokens (configurado en el ejemplo de ejecución de PolyStrata) |
| Tipos de cuantizacion | QB2-NVFP4 (4 bits NVFP4), MTP en QB2-4Q, proyector visual en Q8_0 |
| Idiomas soportados | No disponible en la ficha; la evaluación de velocidad restringe salida a coreano, inglés y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos partes: 20,72 GB + 14,08 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con mezcla de expertos (MoE): 35B parámetros totales con 3B activos por token, lo que reduce el coste de inferencia respecto a un denso de tamaño equivalente. Incorpora además un bloque MTP (multi-token prediction) de 0,52 GB (`MTP/mtp-Qwen4-35B-A3B-QB2-4Q.gguf`) que actúa como modelo borrador para decodificación especulativa, y un codificador visual con proyector (`mmproj-Q8_0.gguf`) que habilita la entrada de imágenes (pipeline image-text-to-text).

La cuantización se realizó a partir de los pesos BF16 de nokeep sin modificar nada más, según indica la model card. El fine-tune de nokeep sobre Qwen4-35B-A3B elimina las capas de seguridad del modelo original: el autor advierte que el modelo sigue instrucciones dañinas que el Qwen4-35B-A3B estándar rechaza. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune. La cuantización QB2-NVFP4 se compara contra el BF16 original con métricas de divergencia: KLD de 0,069 en texto real y 0,065 en texto generado por el modelo, con coincidencia top-1 del 87,4% y 93,4% respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) activable; las etiquetas think aparecen en la configuración de ejecución.
- Razonamiento matemático y de problemas científicos: la evaluación de velocidad usa como prompt la explicación del problema de Navier-Stokes.
- Capacidad multimodal image-text-to-text mediante el codificador visual `mmproj-Q8_0.gguf`.
- Soporte de tool calling y function calling: los conjuntos de evaluación de calidad incluyen textos de uso de herramientas.
- Capacidades multilingües: la evaluación de velocidad restringe la salida a coreano, inglés y ruso mediante un fichero de vocabulario (`vocab/ko-en-ru.ids.txt`), lo que indica soporte para estos idiomas.
- Decodificación especulativa mediante el bloque MTP, con tasa de aceptación de 0,52-0,54.
- Seguimiento de instrucciones evaluado con IFEval (56,0% de aciertos en 50 prompts con comprobación estricta).
- Perfilado de expertos para PolyStrata (`--expert-profile`) que permite optimizar el enrutamiento de expertos.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 38.836 tokens de contexto, suficiente para hilos largos con historial de cliente e imágenes adjuntas (capturas, documentos) gracias al codificador visual.
- Generación de código en producción: el soporte de tool calling y function calling permite integrarlo en pipelines de CI/CD para generar parches, escribir tests o invocar herramientas externas de forma estructurada.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas de pantalla, diagramas o documentos escaneados combinándola con razonamiento textual.
- Asistentes de razonamiento científico: el modo thinking y el rendimiento en problemas como Navier-Stokes lo hacen adecuado para tutores o asistentes de investigación que explican derivaciones paso a paso.
- Despliegue en estación de trabajo con GPU de consumo: con 34,8 GB de pesos en dos ficheros y 145,4 tok/s en una RTX 5060 Ti de 16 GB, es viable ejecutarlo localmente para tareas de desarrollo sin infraestructura de servidor.
- Evaluación de modelos sin censura: investigadores que estudian el comportamiento de modelos sin capas de seguridad pueden usar este fine-tune como referencia, siempre con moderación externa.
- Generación de datos sintéticos multilingües: el soporte coreano-inglés-ruso y el modo thinking permiten generar corpus de entrenamiento o evaluación en esos idiomas.
- Chatbot interno con decodificación especulativa: el bloque MTP y PolyStrata ofrecen latencia reducida para aplicaciones interactivas donde el throughput importa.

## Benchmarks y rendimiento

Calidad de cuantización frente al BF16 original (texto real, 32 × 1.024 tokens):

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 0,069 | 87,4% | 86,4% | 87,0% |
| QB2-NVFP4 | 0,080 | 87,0% | 85,3% | 85,8% |

Calidad de cuantización frente al BF16 original (texto generado por el modelo, 40 respuestas de hasta 1.024 tokens):

| Modelo | KLD | Top-1 | Top-5 | Top-10 |
|---|---|---|---|---|
| Unbound QB2-NVFP4 | 0,065 | 93,4% | 88,0% | 88,0% |
| QB2-NVFP4 | 0,078 | 92,9% | 86,6% | 86,5% |

Velocidad en RTX 5060 Ti 16 GB con PolyStrata, MTP activado, tres semillas (pregunta en coreano sobre Navier-Stokes):

| Modelo | Media tok/s | Semillas 1/2/3 | Aceptación MTP |
|---|---|---|---|
| Unbound QB2-NVFP4 | 145,4 | 142,5 / 146,8 / 146,9 | 0,52 |
| QB2-NVFP4 | 146,5 | 144,0 / 147,8 / 147,8 | 0,54 |

IFEval (50 prompts, tres ejecuciones, comprobación estricta de lm_eval):

| Modelo | Correctas | Ejecuciones 1/2/3 (de 50) | Tokens medios |
|---|---|---|---|
| Unbound QB2-NVFP4 | 56,0% | 30 / 28 / 26 | 1.183 |
| QB2-NVFP4 | 58,0% | 27 / 28 / 32 | 1.680 |

La diferencia de 3 respuestas de 150 está dentro de la dispersión entre ejecuciones. El modelo Unbound produce respuestas más cortas y piensa menos (514 tokens de pensamiento de media). Como referencia adicional, el pack Basalt-Ampere con RiT-MTP alcanzó 232,8 tok/s en tres respuestas de chat en coreano sobre una RTX 3090.

## Requisitos de hardware

- VRAM estimada: los pesos QB2-NVFP4 ocupan 34,80 GB, de modo que en una GPU de 16-24 GB parte de los pesos reside en memoria del sistema; el autor indica que está diseñado para una GPU de 16-24 GB más RAM del sistema.
- Ficheros auxiliares: MTP 0,52 GB y proyector visual 0,61 GB, que pueden cargarse en VRAM junto con los pesos.
- GPU recomendadas: RTX 5060 Ti 16 GB (medida en la model card), RTX 3090 (con el pack Basalt-Ampere y RiT-MTP), GPUs de 24 GB como RTX 4090 o A100/H100 para alojar más pesos en VRAM.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y superiores, con offload a RAM del sistema.
- Opciones de despliegue: PolyStrata (rama qwen4-up, con soporte de MTP y perfilado de expertos) y llama.cpp (los GGUF se ejecutan de forma independiente en llama.cpp). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 145,4 tok/s de media en RTX 5060 Ti 16 GB con PolyStrata, MTP activado y muestreo (temperatura 0,7, top_p 0,8, top_k 20); 232,8 tok/s en RTX 3090 con el pack Basalt-Ampere.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unbound QB2-NVFP4 (este) | 35B (3B activos) | 38.836 | KLD 0,069 / 0,065 | Apache 2.0 | GGUF, 34,80 GB |
| QB2-NVFP4 (Qwen4-35B-A3B) | 35B (3B activos) | 38.836 | KLD 0,080 / 0,078 | Apache 2.0 | GGUF, 34,80 GB |
| Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | Referencia BF16 | Apache 2.0 | Safetensors BF16 |
| Basalt-Ampere (pack Unbound) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Formato .basalt |

La comparativa directa más relevante es con QB2-NVFP4 del mismo autor: misma arquitectura y tamaño, pero el Unbound tiene KLD ligeramente mejor (0,069 frente a 0,080) y velocidad prácticamente idéntica (145,4 frente a 146,5 tok/s). Frente a Qwen4-35B-A3B original, la diferencia clave es la eliminación de capas de seguridad en el fine-tune de nokeep. El pack Basalt-Ampere ofrece mayor velocidad (232,8 tok/s) pero en un formato propietario .basalt que requiere RiT-MTP y no es GGUF estándar.

## Limitaciones y advertencias

- El modelo es un fine-tune sin censura que sigue instrucciones dañinas que Qwen4-35B-A3B rechaza, y no añade ninguna capa de seguridad de vuelta. No debe exponerse directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el modelo es un MoE de 35B con 3B activos y el modo thinking puede aumentar el coste computacional sin garantizar exactitud.
- La cuantización NVFP4 de 4 bits introduce pérdida medible: KLD de 0,069-0,065 frente al BF16, con coincidencia top-1 del 87,4-93,4%. Para tareas sensibles a la precisión conviene usar el BF16 original.
- El contexto máximo documentado es 38.836 tokens; no se dispone de información sobre el contexto nativo del modelo base.
- Idiomas: solo se documenta soporte para coreano, inglés y ruso en las evaluaciones; el soporte multilingüe general no está especificado.
- La licencia Apache 2.0 cubre los pesos cuantizados, pero el fine-tune de nokeep incluye un NOTICE que debe conservarse; el uso comercial del modelo sin censura puede conllevar responsabilidad legal según la jurisdicción.
- El formato GGUF de dos partes requiere descargar ambos ficheros y cargar la parte 1; la carga parcial en GPU de 16 GB implica offload a RAM con la consiguiente penalización de latencia.
- El soporte de decodificación especulativa con MTP solo está documentado en PolyStrata; en llama.cpp el bloque MTP puede no aprovecharse.
- El rendimiento medido (145,4 tok/s) corresponde a una RTX 5060 Ti 16 GB con PolyStrata y configuración específica; en otros backends o configuraciones el throughput puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF
- Modelo base (fine-tune sin censura): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QB2-NVFP4 de referencia: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF
- Guía de configuración PolyStrata: https://huggingface.co/BaireDon/Qwen4-35B-A3B-QB2-GGUF/blob/main/bench/polystrata-details.md
- Pack Basalt-Ampere con RiT-MTP: https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt
- Proyecto RiT-MTP: https://github.com/yunjingyu/RiT-MTP
- Guía de compilación de RiT-MTP: https://github.com/yunjingyu/RiT-MTP/blob/main/BUILD.md
- PolyStrata (rama qwen4-up): https://github.com/yunjingyu/PolyStrata/tree/qwen4-up
- Resultados de calidad (CSV): https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/blob/main/bench/quality.csv
- Resultados de chat en coreano (CSV): https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/blob/main/bench/polystrata/chat-results.csv
- Resultados IFEval (JSONL): https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-GGUF/blob/main/bench/polystrata/ifeval50-x3-graded-unbound.jsonl
- Benchmarks RiT-MTP en RTX 3090 (CSV): https://huggingface.co/BaireDon/Qwen4-35B-A3B-Unbound-QB2-Basalt/blob/main/bench/rit-mtp.csv
