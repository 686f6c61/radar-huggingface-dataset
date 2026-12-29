# mlx-community/DT-OCR-1.0-OptiQ-4bit

## Resumen

DT-OCR-1.0-OptiQ-4bit es una cuantizacion en 4 bits de precision mixta, en formato MLX, del modelo de OCR documental inclusionAI/DT-OCR-1.0, desarrollado por inclusionAI a partir de Qwen3.5 y afinado para extraer texto, tablas y formulas de imagenes de documentos. La version aqui descrita la publica mlx-community con la herramienta mlx-optiq y esta pensada para ejecutarse en local sobre Apple Silicon sin PyTorch ni servicios en la nube.

El modelo base es un OCR multimodal de 0,8B de parametros con torre de vision incluida, lo que lo situa en la categoria de modelos pequenos de vision-lenguaje para tareas de digitalizacion y extraccion estructurada. La cuantizacion ocupa 0,9 GB en disco y mantiene la torre de vision en bf16, por lo que puede procesar imagenes directamente.

Su relevancia practica es la de ofrecer un pipeline de OCR ejecutable en un portatil Apple con endpoint compatible con OpenAI y Anthropic mediante `optiq serve`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la propia model card advierte de que este quant no ha sido evaluado de forma especifica: las metricas publicadas corresponden al modelo Qwen3.5-0.8B-OptiQ-4bit del que se reutiliza la asignacion de bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal con torre de vision); cuantizada con OptiQ de precision mixta |
| Parametros totales | 0,8B en el modelo base (DT-OCR-1.0) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit y 8-bit por capa (130 capas a 4-bit, 57 capas a 8-bit); torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `optiq_vision.safetensors` para la torre de vision |

## Arquitectura y entrenamiento

El modelo base DT-OCR-1.0 se describe como un modelo de OCR documental de 0,8B de parametros afinado a partir de Qwen3.5 para extraer texto, tablas y formulas. La version de mlx-community aplica cuantizacion OptiQ de precision mixta, con el ancho de bits elegido por capa, y reutiliza la asignacion de capas del quant Qwen3.5-0.8B-OptiQ-4bit, que comparte arquitectura y tamanos de capa. No se ha vuelto a medir esta asignacion sobre DT-OCR-1.0.

La model card precisa que la etiqueta "4bit" identifica a la familia de cuantizacion y no es un promedio. Los detalles de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) no estan disponibles en la informacion proporcionada. Los autores recomiendan usar el modelo con etiquetas think desactivadas y temperatura 0, y para paginas completas ejecutar antes un paso de layout separado.

## Capacidades

- OCR de documentos: extraccion de texto, tablas y formulas a partir de imagenes.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Inferencia conversacional con entrada de imagen.
- Ejecucion local en Apple Silicon mediante la libreria MLX.
- Servidor con API compatible con OpenAI y Anthropic a traves de `optiq serve`.
- Cache KV de precision mixta configurada con `kv_config.json` para el servidor.
- Capacidades de tool calling, agentes, matematicas o codigo: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo convierte imagenes de documentos en texto y tablas, y al ser un OCR de 0,8B puede procesarse en lote sobre un Mac sin depender de una API externa.
- Extraccion de tablas de informes en PDF convertidos a imagen: la capacitacion especifica para tablas permite recuperar la estructura de filas y columnas; para paginas completas conviene anteponer un paso de layout, como indican los autores.
- Transcripcion de formulas matematica en articulos o apuntes: el modelo base esta afinado para formulas, lo que cubre un caso que los OCR genericos suelen degradar.
- Procesado de documentos confidenciales en local: al ejecutarse con MLX sobre Apple Silicon, los documentos no salen del equipo, lo que encaja con entornos con requisitos de privacidad.
- Prototipado rapido con `optiq serve`: el servidor expone un endpoint compatible con OpenAI, de modo que un desarrollador puede conectar su codigo a un OCR local sin cambiar el cliente HTTP.
- Integracion en flujos de investigacion en portatiles Apple: permite reproducir extracciones de texto de papers o formularios en maquinas sin GPU NVIDIA, con un consumo de disco de 0,9 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de DT-OCR-1.0-OptiQ-4bit en la informacion disponible. La model card incluye las puntuaciones de Qwen3.5-0.8B-OptiQ-4bit, el quant del que se reutiliza la asignacion de bits, y avisa de que este modelo no fue evaluado con esos tests:

| Metrica (Qwen3.5-0.8B-OptiQ-4bit) | Resultado |
|---|---|
| MMLU (5-shot, 1000 muestras) | 51,1% |
| GSM8K (1000 muestras, 3-shot CoT) | 37,3% |
| IFEval (set completo, estricto) | 55,6% |
| BFCL-V3 simple (200 llamadas) | 55,5% |
| HumanEval (164 problemas, pass@1) | 25,0% |
| HashHop (recuperacion de contexto largo) | 6,0% |
| Capability Score (media de las 6) | 38,42 |

## Requisitos de hardware

- El repositorio ocupa 0,9 GB en disco, con la torre de vision incluida en bf16.
- Pensado para Apple Silicon mediante MLX; no se proporcionan estimaciones de VRAM para GPU NVIDIA u otras plataformas.
- No se indican modelos concretos de chip (M1, M2, M3, M4) ni requisitos minimos de memoria unificada en la informacion disponible.
- Opciones de despliegue citadas: `mlx-optiq` con `optiq serve`, con API compatible con OpenAI y Anthropic; otros runners (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este quant.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes para comparar este quant con alternativas equivalentes: no se dispone de resultados de benchmarks propios de DT-OCR-1.0-OptiQ-4bit ni de especificaciones de modelos OCR comparables en la informacion proporcionada.

| Modelo | Parametros | Formato | Licencia | Nota |
|---|---|---|---|---|
| DT-OCR-1.0-OptiQ-4bit | 0,8B (base) | MLX safetensors, 4-bit mixto | Apache 2.0 | Quant de mlx-community, sin benchmarks propios |
| inclusionAI/DT-OCR-1.0 | 0,8B | Safetensors del modelo base | Apache 2.0 | Modelo original; consultar su model card para resultados |
| Qwen3.5-0.8B-OptiQ-4bit | 0,8B (base) | MLX safetensors, 4-bit mixto | no disponible | Origen de la asignacion de bits; usado para las metricas de referencia |

## Limitaciones y advertencias

- Este quant no ha sido evaluado: las metricas publicadas pertenecen a otro modelo (Qwen3.5-0.8B-OptiQ-4bit) y no describen el rendimiento de DT-OCR-1.0.
- La asignacion de bits por capa se reutilizo por similitud arquitectonica sin volver a medirla, lo que puede no ser optima para la tarea de OCR.
- El quant es de precision mixta; la etiqueta "4bit" identifica a la familia y no refleja un promedio, segun la propia model card.
- No se dispone de informacion sobre idiomas soportados: conviene validar la calidad de extraccion en los idiomas objetivo antes de llevarlo a produccion.
- Recomendacion de los autores: usar etiquetas think desactivadas y temperatura 0; para paginas completas, ejecutar un paso de layout previo.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan garantias ni datos de rendimiento del modelo base en la informacion disponible.
- Sin descargas ni likes registrados en el repositorio en la fecha de consulta, lo que limita el historial de uso y la validacion comunitaria.
- Orientado exclusivamente al ecosistema MLX (Apple Silicon); para otros entornos de despliegue no hay soporte documentado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/mlx-community/DT-OCR-1.0-OptiQ-4bit)
- [Modelo base inclusionAI/DT-OCR-1.0](https://huggingface.co/inclusionAI/DT-OCR-1.0)
- [Qwen3.5-0.8B-OptiQ-4bit](https://huggingface.co/mlx-community/Qwen3.5-0.8B-OptiQ-4bit)
- [Sitio del proyecto mlx-optiq](https://mlx-optiq.com/)
- [Todos los quants OptiQ](https://mlx-optiq.com/models)
- [Documentacion de mlx-optiq](https://mlx-optiq.com/docs/)
