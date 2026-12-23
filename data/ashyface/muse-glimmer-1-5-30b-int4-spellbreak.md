# ashyface/Muse-Glimmer-1.5-30B-INT4-Spellbreak

## Resumen

Muse-Glimmer-1.5-30B-INT4-Spellbreak es una cuantización post-entrenamiento a INT4 de tipo *packed* del checkpoint BF16 `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, publicado por el usuario ashyface en Hugging Face. El modelo original de Spellbreak es a su vez un merge de LoRA sobre atención (attention-only LoRA merge) construido sobre Muse Glimmer 1.5 30B de Meta, un modelo multimodal de la familia Muse Glimmer orientado a tareas de imagen-texto a texto (*image-text-to-text*).

El interés de esta release es exclusivamente de eficiencia: reduce el peso de los pesos del modelo a 4 bits para disminuir el espacio en disco y la memoria necesaria en inferencia, manteniendo el pipeline multimodal del checkpoint base. El repositorio ocupa 16,0 GB y emplea el formato propietario `fractional_q4` de Meta, con códigos de peso de 4 bits, escalas FP16 y offsets fraccionales por grupo de 256 elementos.

Es relevante ahora porque permite ejecutar un modelo de 30B multimodal en hardware con mucha menos memoria que el BF16 original, aunque con la advertencia de que el autor no publica ninguna evaluación de calidad ni de rendimiento para esta cuantización concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 empaquetado (`fractional_q4`), escalas FP16 y offsets fraccionales por grupo de 256 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors con layout `fractional_q4` (no GGUF, AWQ, GPTQ ni EXL3) |

## Arquitectura y entrenamiento

El checkpoint base es un transformer multimodal de la familia Muse Glimmer 1.5 de Meta, con soporte de entrada de imagen y texto y salida de texto. Sobre ese modelo, Spellbreak aplicó un merge de LoRA restringido a los módulos de atención, lo que da lugar al checkpoint BF16 `Muse-Glimmer-1.5-30B-uncensored`. Esta release de ashyface no reentrena nada: únicamente convierte esos pesos a precisión INT4 empaquetada mediante cuantización post-entrenamiento.

El formato `fractional_q4` almacena los pesos del modelo de lenguaje en códigos de 4 bits, con escalas FP16 y offsets fraccionales por cada grupo de 256 pesos. Es importante señalar que no se trata del checkpoint INT4 oficial de Meta entrenado con *quantization-aware training*, sino de una conversión posterior de los pesos de Spellbreak. El formato de pesos no habilita por sí mismo activaciones INT8 ni caché KV cuantizada; ambas dependen del runtime de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado (`image-text-to-text` y etiqueta `conversational`).
- Comprensión de imágenes combinada con texto, siempre que los tensores de visión empaquetados y el cargador lo soporten.
- Razonamiento y generación de código: no disponible como capacidad verificada en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo *thinking* o etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente multimodal de escritorio: el modelo puede recibir una imagen y una pregunta en texto y devolver una respuesta conversacional, integrándose en aplicaciones locales que necesiten describir capturas, diagramas o documentos escaneados sin depender de una API en la nube.
- Análisis de documentación técnica con imágenes: útil para extraer información de capturas de pantalla, diagramas de arquitectura o gráficas incluidas en informes, combinando la entrada visual con preguntas en lenguaje natural.
- Prototipado de chatbots con contexto visual: adecuado para entornos de investigación donde se quiera evaluar un modelo de 30B cuantizado a 4 bits en una sola GPU antes de decidir si merece la pena desplegar la versión BF16.
- Evaluación de cuantizaciones: este checkpoint sirve como referencia para comparar la degradación de calidad de `fractional_q4` frente al BF16 de Spellbreak en tareas concretas del dominio propio, dado que el autor no publica benchmarks.
- Despliegue en hardware con VRAM limitada: al ocupar 16,0 GB en disco, permite cargar un modelo de 30B multimodal en GPUs de 24 GB o en configuraciones multi-GPU más modestas que las requeridas por el BF16.
- Generación de descripciones y etiquetado de imágenes a escala moderada: para pipelines internos de catalogación donde el throughput no sea crítico y se prefiera ejecución local por privacidad de los datos.
- Base para fine-tuning ligero posterior: al estar en SafeTensors y bajo Apache 2.0, puede servir de punto de partida para adaptaciones con LoRA en tareas específicas, siempre que el runtime soporte el formato empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reportan resultados de inferencia, calidad ni throughput para esta cuantización, y advierte de que no debe asumirse que los benchmarks del checkpoint BF16 de Spellbreak ni los del INT4 oficial de Meta se trasladen a esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,0 GB en disco; con overhead de runtime, caché KV y tensores de visión, se puede estimar un rango de 18-24 GB en función de la longitud de contexto y del batch, aunque no hay mediciones publicadas.
- GPU recomendadas: no disponible como recomendación oficial; por tamaño, encajan GPUs de 24 GB o superiores (RTX 4090, A6000, L40S) y, con más margen, A100 40/80 GB o H100.
- ¿Cabe en consumer GPU? Sí, previsiblemente en RTX 4090 (24 GB) y en GPUs de 24 GB o más, siempre que el runtime soporte el formato `fractional_q4`.
- Opciones de despliegue: requiere un runtime que soporte explícitamente Muse Glimmer 1.5 y el layout INT4 empaquetado de Meta. No es compatible con llama.cpp, Ollama, vLLM estándar, TGI ni con formatos GGUF, AWQ, GPTQ o EXL3 salvo que el runtime lo indique.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-Spellbreak (esta release) | 30B (no verificado) | No disponible | SafeTensors `fractional_q4` | Apache 2.0 | Cuantización post-entrenamiento de un fine-tune de Spellbreak |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B (no verificado) | No disponible | SafeTensors BF16 | Apache 2.0 (según base) | Checkpoint base con LoRA merge en atención |
| Meta Muse Glimmer 1.5 30B INT4 oficial | 30B (no verificado) | No disponible | SafeTensors `fractional_q4` | Apache 2.0 | Cuantización con quantization-aware training de Meta |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor no publica ninguna evaluación de calidad, latencia o throughput para esta cuantización; no hay garantía de que el comportamiento sea equivalente al BF16.
- Es una cuantización post-entrenamiento, no quantization-aware training, por lo que puede haber degradación frente al checkpoint INT4 oficial de Meta.
- El formato `fractional_q4` no es estándar en la mayoría de herramientas: sin un runtime compatible, el modelo no se puede cargar.
- El soporte de imágenes depende de que los tensores de visión estén presentes y de que el cargador los procese correctamente; no está verificado en la información disponible.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- El modelo base es una versión *uncensored* de un fine-tune de terceros: puede producir contenido sensible y requiere revisión antes de uso en producción.
- Riesgo de alucinación: no cuantificado; aplican las limitaciones habituales de los modelos de lenguaje de 30B.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de atribución de Meta y de los autores de Spellbreak al redistribuir.
- Antes de cargar, conviene verificar que están presentes los shards de pesos, el índice SafeTensors, la configuración de cuantización y los ficheros del tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/ashyface/Muse-Glimmer-1.5-30B-INT4-Spellbreak
- Modelo base (Spellbreak): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Configuración de cuantización empaquetada de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/blob/main/packed_quant_config.json
