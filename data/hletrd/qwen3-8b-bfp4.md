# hletrd/Qwen3-8B-BFP4

## Resumen

Qwen3-8B-BFP4 es una cuantización del modelo Qwen3-8B de Alibaba Qwen, adaptada específicamente para las NPU Tensix de Tenstorrent. El autor del artefacto es hletrd, y el trabajo se apoya en las herramientas del proyecto tensix-bfp-gptq de Xylolabs. No se trata de un modelo nuevo: es el mismo Qwen3-8B con los pesos de las capas MLP y de atención recomprimidos en formatos de coma flotante por bloques (block floating point, BFP), que son los que el hardware Tensix procesa de forma nativa.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros con modo de razonamiento conmutable (thinking y no-thinking), entrenado por Qwen para tareas de razonamiento, instrucciones, agentes y multilingüismo. Esta versión cuantizada reduce el peso empaquetado a 7,152 GB en BFP4 y a 9,870 GB en BFP8, frente a los aproximadamente 16 GB en BF16, manteniendo una divergencia KL media respecto a BF16 de 0,0342 (BFP4) y 0,00100 (BFP8) sobre 16.240 posiciones de texto en inglés y coreano.

Su relevancia es doble: por un lado, demuestra que es posible llevar un modelo de 8B a aceleradores Tensix con pérdida de calidad medible y controlada; por otro, publica el procedimiento completo (scripts de empaquetado y verificación) para reproducir la conversión, lo que lo convierte en una referencia práctica para quien despliegue LLM en hardware de Tenstorrent.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados en block floating point para Tensix |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantización | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); variantes empaquetadas como tiles Tensix |
| Idiomas soportados | No disponible en la información proporcionada; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed), con metadatos quant4.json e índice de safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso con atención completa, sin mezcla de expertos, que incorpora el modo de razonamiento conmutable de la familia Qwen3. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO) no se recogen en la información proporcionada; la model card enlaza al README original de Qwen para esos datos.

La innovación de este artefacto está en la cuantización. Las matrices se almacenan en formatos block floating point propios de Tensix: bfloat4_b para las capas MLP y bfloat8_b para la atención en la variante BFP4, y bfloat8_b para ambas en la variante BFP8, dejando el resto de tensores en bf16. El repositorio incluye scripts (pack_tensix.py y verify_grid.py, procedentes de tensix-bfp-gptq v0.1.0) que empaquetan las matrices como tiles Tensix y verifican la equivalencia tensor a tensor con los ficheros publicados; la única diferencia documentada es el signo del cero (-0.0 se carga como +0.0). La carga en hardware se realiza con ttnn, usando el layout TILE_LAYOUT y memoria DRAM del dispositivo.

## Capacidades

- Generación de texto y razonamiento: hereda el modo thinking conmutable del modelo base Qwen3-8B.
- Razonamiento matemático y lógico en varios pasos, incluyendo cadenas de pensamiento extensas.
- Generación de código y asistencia en programación, según las capacidades del modelo base.
- Soporte multilingüe heredado de Qwen3; la evaluación de esta cuantización cubre inglés y coreano.
- Conversación multi-turno con plantilla de chat propia (apply_chat_template).
- Ejecución nativa en NPU Tensix mediante ttnn, además de inferencia estándar con transformers en bfloat16.
- Verificación de integridad de pesos empaquetados mediante scripts incluidos.
- No se documenta en la información disponible soporte explícito de tool calling, visión, audio ni agentes; consúltese la model card del modelo base.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4-packed con tensix-runner o ttnn permite ejecutar Qwen3-8B en NPU Tensix con 7,16 GB de pesos, útil en entornos donde no hay GPU NVIDIA disponible.
- Servicio de chat con plantilla Qwen3: el ejemplo de la model card muestra cómo aplicar la plantilla de chat y generar respuestas; sirve como base para asistentes conversacionales en inglés o coreano con calidad cercana a BF16 (KL de 0,0342 en BFP4).
- Evaluación de impacto de cuantización: los valores KL publicados permiten comparar BFP4 frente a BFP8 antes de decidir el formato; un equipo puede usar bfp8 (KL 0,00100) cuando la fidelidad sea crítica y bfp4 cuando primen el tamaño y el ancho de banda.
- Investigación en hardware emergente: el repositorio sirve para reproducir el pipeline de cuantización BFP con los scripts pack_tensix.py y verify_grid.py, y para validar que los tiles empaquetados coinciden con los pesos publicados.
- Prototipado con transformers: la carpeta bfp4 se puede cargar con AutoModelForCausalLM en bfloat16 y device_map="auto", lo que permite probar el modelo en GPU convencional antes de portarlo a Tensix.
- Pipelines de generación de texto por lotes: al reducir el peso a 7,15 GB, el modelo cabe en memorias de menor capacidad y permite procesar lotes mayores en el mismo dispositivo.
- Validación de integridad en producción: verify_grid.py y el round-trip con --device permiten comprobar que los pesos empaquetados cargan correctamente tras una descarga o un despliegue.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL respecto a BF16, no benchmarks de tareas:

| Variante | Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| BFP4 | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 7,152 | 0,0342 |
| BFP4 packed | Igual, almacenado como tiles Tensix | 7,164 | 0,0342 |
| BFP8 | Atención y MLP bfloat8_b, resto bf16 | 9,870 | 0,00100 |
| BFP8 packed | Igual, almacenado como tiles Tensix | 9,881 | 0,00100 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, en texto plano y con la plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite a BENCHMARKS.md del repositorio para la comparación completa con alternativas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,15 GB de pesos en BFP4 y 9,87 GB en BFP8, más memoria para activaciones y caché KV; el repo completo ocupa 43,6 GB.
- Inferencia estándar: la carpeta bfp4 se carga con transformers en bfloat16, por lo que requiere memoria suficiente para los pesos descomprimidos en ese tipo (del orden de 16 GB) más el contexto.
- Hardware objetivo: NPU Tenstorrent Tensix, con ttnn y tensix-runner (commit 1cd8d64 o posterior) para las variantes packed.
- GPU convencionales: no se documentan requisitos específicos; al ser un modelo de 8B, en BF16 encaja en GPU de 24 GB como la RTX 4090 y en A100 o H100 con holgura.
- Opciones de despliegue: transformers, ttnn, tensix-runner; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-BFP4 (este) | 8,19B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 171 descargas |
| Qwen/Qwen3-8B (base) | 8,19B | No disponible en la información | BF16 original | Apache 2.0 | Hugging Face |
| Qwen3-8B-Tenstorrent-Tensix (BFP4 y BFP8 unificados) | 8,19B | No disponible | BFP4/BFP8 | Apache 2.0 | Hugging Face (repo del que procede este artefacto) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base; la única métrica comparable publicada es la KL frente a BF16.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia medible (KL 0,0342); en tareas sensibles a la fidelidad conviene usar BFP8 (KL 0,00100) o el modelo en BF16.
- Los formatos están diseñados para Tensix; fuera de ese hardware se pierde la ventaja de tamaño y hay que cargar los pesos descomprimidos con transformers.
- La evaluación KL solo cubre inglés y coreano; el comportamiento en castellano no está verificado en esta cuantización.
- Riesgo de alucinación y sesgos heredado del modelo base Qwen3-8B; no se documentan mitigaciones adicionales.
- Las variantes packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargar los tiles correctamente.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de cambios (NOTICE) y la atribución al modelo base y a las herramientas de Xylolabs.
- El repositorio es un artefacto de cuantización con 0 likes y 171 descargas; no hay garantía de mantenimiento ni soporte por parte del autor.
- No se documentan límites de contexto propios de esta versión; deben tomarse los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- README original del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio del artefacto unificado: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Chat de Qwen: https://chat.qwen.ai/
- Paper de block floating point (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
