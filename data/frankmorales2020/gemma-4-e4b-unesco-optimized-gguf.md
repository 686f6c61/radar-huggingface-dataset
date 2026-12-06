# frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF

## Resumen

Gemma-4-e4b-unesco-optimized-GGUF es una conversión al formato GGUF del checkpoint `frankmorales2020/gemma-4-e4b-unesco-optimized`, un ajuste fino del modelo multimodal Gemma 4 orientado al dominio del patrimonio mundial de la UNESCO. El autor, frankmorales2020, publica tanto los pesos originales en 4 bits NF4 como esta versión cuantizada lista para ejecutarse con llama.cpp, Ollama, LM Studio y llama-cpp-python. El modelo resuelve el problema de desplegar un modelo de imagen-texto de aproximadamente 7.500 millones de parámetros en hardware de consumo, incluyendo equipos Apple Silicon con 8 GB de memoria unificada.

La relevancia de esta ficha radica en que el pipeline declarado es `image-text-to-text`: incorpora un codificador visual separado (`mmproj`) que debe cargarse junto al modelo de texto para aceptar entradas de imagen. El repositorio ocupa 21,4 GB e incluye tres artefactos: una cuantización Q4_K_M de 4,97 GB, el proyector multimodal en F16 de 0,92 GB y una versión F16 completa de 14,02 GB. La licencia es la Gemma License, con las restricciones que ello implica para uso comercial.

Conviene señalar desde el principio una advertencia técnica importante: el checkpoint de origen ya estaba almacenado en 4 bits NF4, de modo que la conversión a F16 no recupera la precisión original, sino que reproduce el estado cuantizado publicado. Esto condiciona las expectativas de calidad respecto a un Gemma 4 nativo en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), base Gemma 4; detalles internos no disponibles |
| Parametros totales | 7.518.069.290 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens recomendados en la documentacion; contexto nativo maximo no disponible |
| Tipos de cuantizacion | Q4_K_M (4,97 GB) y F16 (14,02 GB); proyector visual en F16 (0,92 GB) |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | Gemma License |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante multimodal, con un codificador visual separado que se distribuye como archivo `mmproj` en F16 y que debe cargarse junto al modelo de texto para habilitar la entrada de imágenes. El proceso de conversión documentado es el siguiente: el checkpoint original en bitsandbytes 4-bit NF4 se dequantiza tensor a tensor a bf16, se convierte con `convert_hf_to_gguf.py` de llama.cpp (generando F16 y mmproj) y finalmente se cuantiza con `llama-quantize` a Q4_K_M. El autor advierte explícitamente de que, al partir de un origen ya cuantizado a 4 bits, la versión F16 iguala al modelo publicado y no restaura los pesos originales de precisión completa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se aplicaron técnicas de RLHF o DPO. El sufijo "unesco" y los ejemplos de la model card (lista del Patrimonio Mundial, sitios en Canadá, años de inscripción) sugieren un ajuste orientado a ese dominio, pero la model card no detalla el corpus empleado. Tampoco se documentan innovaciones arquitectónicas específicas más allá de las propias de Gemma 4.

## Capacidades

- Generación de texto conversacional multi-turno, con gestión de historial en el ejemplo de código incluido.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`), siempre que se cargue el archivo `mmproj` correspondiente.
- Conocimiento especializado en patrimonio mundial de la UNESCO: funcionamiento de la lista, criterios de inscripción, ejemplos por país y años de inscripción.
- Respuesta condicionada a un fichero de grounding externo (CSV de sitios) mediante instrucciones de sistema, con instrucción explícita de no inventar años cuando no se conoce el dato.
- Integración con llama.cpp, Ollama, LM Studio y llama-cpp-python.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Asistente divulgativo sobre patrimonio UNESCO: el modelo responde preguntas generales sobre cómo funciona la Lista del Patrimonio Mundial y ofrece ejemplos por país, aprovechando el ajuste fino de dominio para un tono y vocabulario adecuados.
- Consulta con grounding sobre un catálogo local de sitios: cargando un CSV de sitios (por ejemplo, `whc-sites.csv`) e inyectándolo en el mensaje de sistema, el modelo responde solo a partir de las entradas proporcionadas, lo que reduce alucinaciones sobre años y nombres oficiales.
- Despliegue local en portátil de 8 GB: la cuantización Q4_K_M (4,97 GB) cabe en la memoria unificada de un Mac con 8 GB y permite inferencia totalmente en GPU vía Metal, útil para demos y uso personal sin conexión.
- Prototipado educativo y talleres: el ejemplo de cuaderno en Colab con llama-cpp-python permite ejecutar el modelo en CPU (~30 tok/s de prompt, ~6,8 tok/s de generación) para sesiones docentes sin GPU.
- Procesamiento de consultas con imagen: al cargar el `mmproj`, el modelo puede recibir una imagen junto a una pregunta de texto, por ejemplo para describir o contextualizar una fotografía de un sitio patrimonial.
- Verificación factual con abstención: las instrucciones de sistema del autor incluyen la pauta de omitir años cuando no se estén seguros, lo que sirve como patrón para asistentes que deben preferir la abstención a la invención.
- Integración en aplicaciones de escritorio con LM Studio u Ollama: el formato GGUF permite empaquetar el modelo en herramientas de escritorio con API compatible con OpenAI (el repositorio se marca como `endpoints_compatible`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia:

| Hardware | Backend | Prompt (pp512) | Generacion (tg128) |
|---|---|---|---|
| Apple M1 MacBook Air (8 GB) | llama.cpp b12774, Metal | 292,8 ± 2,3 tok/s | 15,7 ± 0,8 tok/s |
| Google Colab CPU | llama-cpp-python (build CPU) | ~30 tok/s | ~6,8 tok/s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: Q4_K_M requiere unos 5 GB para los pesos, más el `mmproj` (0,92 GB) si se usa visión; el autor recomienda mantener el contexto en 4096 o menos en máquinas de 8 GB.
- La versión F16 (14,02 GB) no cabe en un Mac de 8 GB según la propia model card; requiere al menos 16 GB de memoria o GPU dedicada.
- GPU recomendadas: no se documentan pruebas con A100, H100 ni RTX 4090; el único hardware medido es Apple M1 con Metal y CPU de Colab.
- Cabe en GPU de consumo: sí, la Q4_K_M funciona íntegramente en la GPU de un Apple Silicon de 8 GB; para GPUs NVIDIA se requiere recompilar llama-cpp-python con soporte CUDA (el ejemplo lo indica).
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp-python, Ollama, LM Studio; el repositorio está marcado como compatible con endpoints.
- Throughput medido: 15,7 tok/s de generación en M1 con Metal y 6,8 tok/s en CPU de Colab; no hay datos de latencia en GPU dedicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se trata de un ajuste fino de dominio sobre Gemma 4 de ~7.500 millones de parámetros, multimodal y con licencia Gemma, lo que lo sitúa en la categoría de modelos abiertos de tamaño medio con capacidad de visión; cualquier comparación con alternativas requeriría datos que no se han publicado aquí.

## Limitaciones y advertencias

- El checkpoint de origen está en 4 bits NF4: la conversión a F16 no recupera la precisión original, por lo que la calidad efectiva es la de un modelo cuantizado a 4 bits.
- El autor advierte de que la decodificación puramente greedy (temperatura 0) hace que el modelo entre en bucles; recomienda temperatura baja junto con penalización de repetición.
- Riesgo de alucinación en datos concretos (años de inscripción, nombres oficiales); la propia model card incluye instrucciones para omitir detalles dudosos y para responder solo a partir de un fichero de grounding.
- No se documentan los idiomas soportados ni evaluaciones multilingües; los ejemplos están en inglés.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de un despliegue en producción.
- No hay información sobre sesgos, composición del dataset de ajuste fino ni evaluaciones de seguridad.
- El contexto práctico recomendado es de 4096 tokens; no se documenta el máximo nativo.
- Es un modelo de nicho (UNESCO): su rendimiento en dominios generales puede diferir del Gemma 4 original, y no se han publicado evaluaciones que lo cuantifiquen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized-GGUF
- Modelo base (pesos originales): https://huggingface.co/frankmorales2020/gemma-4-e4b-unesco-optimized
- Cuaderno de conversión a GGUF: https://github.com/frank-morales2020/AST/blob/main/GEMMA4_TO_GGUF.ipynb
