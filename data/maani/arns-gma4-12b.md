# Maani/ARNS.GMA4-12B

## Resumen

ARNS.GMA4-12B es una cuantización GGUF en 4 bits de un derivado "uncensored" de Gemma 4 12B, el modelo multimodal de Google DeepMind. El autor del repositorio, Maani, redistribuye los pesos generados por HauhauCS a partir de los pesos QAT (quantization-aware training) oficiales de Gemma 4, eliminando los mecanismos de rechazo de la versión instruct original. El modelo conserva la arquitectura densa de 12B parámetros y la ventana de contexto de 256K tokens del original.

La relevancia de esta ficha radica en dos aspectos técnicos: por un lado, es un ejemplo de fine-tuning/abliteración sobre pesos QAT de 4 bits, lo que permite mantener la calidad de la cuantización sin degradación apreciable; por otro, incluye un cabezal MTP (multi-token prediction) para decodificación especulativa que, según el autor, acelera la generación aproximadamente un 60% sin alterar la salida. Está orientado a casos de uso de escritura creativa, roleplay, programación agéntica y conversación multimodal (imagen-texto), con soporte de visión mediante un proyector mmproj separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), multimodal imagen-texto |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q4_K_M (GGUF); mmproj en BF16 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (llama.cpp y runtimes compatibles) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 12B en su variante instruct (`google/gemma-4-12B-it`), un transformer denso de 12B parámetros con soporte multimodal de entrada de imagen. La versión distribuida aquí parte de los pesos QAT (quantization-aware trained) de HauhauCS, entrenados específicamente para operar en torno a 4 bits, de modo que la cuantización Q4_K_M conserva la calidad del modelo completo sin necesidad de cuantizaciones de mayor precisión.

El proceso de "uncensoring" se aplica sobre esos pesos QAT y, según el autor, no modifica los datasets ni las capacidades originales: el objetivo declarado es eliminar los rechazos manteniendo el comportamiento funcional de Gemma 4. La variante "Balanced" está ajustada para tareas de programación agéntica, razonamiento, escritura creativa y fiabilidad en instrucciones. Se incluye además un cabezal MTP (`mtp-gemma-4-12B-it.gguf`, procedente de Unsloth) para decodificación especulativa: el modelo verifica cada token propuesto, por lo que la salida es idéntica y la ganancia es puramente de velocidad. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés con razonamiento previo a la respuesta.
- Comprensión de imágenes (image-text-to-text) mediante el proyector `mmproj` en formato GGUF.
- Programación y tareas de coding agéntico, incluyendo razonamiento multi-paso.
- Escritura creativa, roleplay y conversación multi-turno.
- Soporte de tool calling / function calling heredado de la versión instruct de Gemma 4.
- Ventana de contexto de 256K tokens para documentos largos y conversaciones extensas.
- Decodificación especulativa con cabezal MTP para acelerar la inferencia.
- Comportamiento "uncensored": el autor reporta 0/465 rechazos en pruebas automatizadas y manuales, con algunos casos límite que ceden al reformular la petición.

## Casos de uso

- Escritura creativa y narrativa larga: la ventana de 256K tokens permite mantener coherencia en novelas o guiones extensos, y la ausencia de rechazos evita interrupciones en tramas con contenido sensible.
- Roleplay conversacional: el ajuste "Balanced" mantiene la instrucción y la personalidad del personaje en conversaciones multi-turno, con muestreo recomendado (temperature 0.6, top_p 0.9) para estabilidad.
- Asistente de programación agéntico: el soporte de tool calling y razonamiento multi-paso permite integrarlo en pipelines de agentes que editan código, ejecutan tests y consultan documentación.
- Análisis de imágenes en local: cargando el mmproj BF16 junto al modelo Q4_K_M se pueden describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Generación de código en producción con latencia reducida: el cabezal MTP acelera la generación ~60% en llama.cpp, útil en autocompletado o generación de tests en CI/CD.
- Chat de atención al cliente o soporte técnico: contexto de 256K para arrastrar historial e información de producto sin truncar.
- Investigación sobre alineación y seguridad: útil como caso de estudio de modelos abliterados frente a sus versiones originales para evaluar diferencias de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una métrica interna de rechazos (0/465) y una mejora de velocidad de generación de aproximadamente un 60% con decodificación especulativa MTP en llama.cpp, sin cifras de throughput absoluto ni comparativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7-8 GB con Q4_K_M (6,9 GB de pesos + 168 MB de mmproj + 242 MB de MTP + overhead de contexto KV).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para contexto largo; una RTX 4070 o superior de 12 GB es suficiente para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), LM Studio, Jan, koboldcpp y otros runtimes GGUF. El autor advierte que Gemma 4 puede fallar en el modo tensor-split de LM Studio en multi-GPU; recomienda una sola GPU o layer-split.
- Latencia y throughput: no disponibles cifras absolutas; el autor reporta ~60% de aceleración con MTP frente a la generación sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| ARNS.GMA4-12B (este) | ~12B denso | 256K | Texto + imagen | Gemma | GGUF Q4_K_M, uncensored, MTP |
| google/gemma-4-12B-it | ~12B denso | 256K | Texto + imagen | Gemma | Modelo base oficial, con rechazos |
| Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced | ~12B denso | 256K | Texto + imagen | Gemma | Origen de los pesos de este repo |
| Modelos densos 12B de otros fabricantes (p. ej. Mistral/Llama de tamaño similar) | ~12B | Variable | Texto (algunos con visión) | Variable | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Idiomas: los metadatos declaran únicamente inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a modelos de 12B, especialmente en tareas factuales y con contexto muy largo.
- Sesgos: al ser un derivado "uncensored" del modelo base, puede generar contenido sensible, sesgado o inapropiado sin filtros; requiere moderación externa en producción.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producto.
- Estabilidad multi-GPU: el autor advierte de posibles cierres en LM Studio con tensor-split en Gemma 4.
- Muestreo: los parámetros recomendados (temperature 0.6, top_k 64, top_p 0.9, min_p 0.05, repeat_penalty 1.1) no son los valores por defecto de Gemma y deben respetarse para el comportamiento esperado.
- Repositorio con muy poca tracción (2 descargas, 0 likes) y creado recientemente; no hay validación independiente de las afirmaciones del autor.
- Solo se ofrece Q4_K_M; no hay versiones en mayor precisión ni en safetensors para fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/Maani/ARNS.GMA4-12B
- Repositorio de origen de los pesos: https://huggingface.co/HauhauCS/Gemma4-12B-QAT-Uncensored-HauhauCS-Balanced
- Modelo base oficial: https://huggingface.co/google/gemma-4-12B-it
- Discord del autor: https://discord.gg/SZ5vacTXYf
