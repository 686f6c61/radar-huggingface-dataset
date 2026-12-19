# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab. El modelo base, desarrollado por Liquid AI, es un transformer hibrido de 1.728.801.600 parametros repartidos en 24 capas: 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Esta orientado a despliegue en el borde (edge) y a agentes locales.

La variante "Uncensored" aplica una modificacion del comportamiento de rechazo (Abliterix) sobre el modelo BF16 original. Segun la model card, sobre un conjunto fijo de 100 prompts de Abliterix el modelo original rechazaba 15, y la divergencia media (KL) frente al original en 100 prompts benignos fue de aproximadamente 0,022028. El modelo soporta 16 idiomas en el original, aunque la ficha del Hub declara solo chino e ingles.

Su relevancia actual radica en que ofrece una ventana de contexto de 262.144 tokens (256K) en un modelo de menos de 2 GB en disco, con soporte de tool calling y salida estructurada, lo que lo hace apto para agentes locales y extraccion de campos en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 gated short convolutions, 5 sliding-window attention, 6 global attention) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantizacion | Q8_0 (unica variante en este repositorio) |
| Idiomas soportados | zh, en (segun metadatos del Hub); el modelo base declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (licencia "other") |
| Formato de pesos | GGUF (archivo LFM3-Q8_0.gguf, ~1,719 GiB) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida que combina convoluciones cortas con compuerta y atencion por ventana deslizante con capas de atencion global, una aproximacion que reduce el coste computacional frente a un transformer de atencion completa manteniendo capacidad de contexto largo. El entrenamiento del modelo original incluye datos para uso de herramientas y salida estructurada, segun indica la model card. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La variante Uncensored se obtiene mediante una modificacion de comportamiento de rechazo (Abliterix) aplicada al modelo BF16 original. La evaluacion publicada compara la distribucion de siguiente token a vocabulario completo en una posicion por prompt sobre 100 prompts benignos, con una KL media de ~0,022028 respecto al original; la propia model card advierte de que esta metrica no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida. La cuantizacion Q8_0 se aplica posteriormente sobre el modelo modificado.

## Capacidades

- Generacion de texto conversacional en chino e ingles (el base declara 16 idiomas).
- Tool calling y function calling: el modelo base fue entrenado para extraer campos de conversaciones y generar argumentos conformes a una definicion de funcion.
- Salida estructurada (JSON y similares) para extraccion de datos.
- Razonamiento acotado: adecuado para tareas delimitadas; la model card advierte de dificultades en razonamiento multi-paso complejo y codigo autonomo.
- Capacidad de ajuste fino sobre datos de dominio para terminologia y formatos especificos.
- Contexto largo de hasta 256K tokens, aunque el uso efectivo depende del runtime y la memoria.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Extraccion de campos estructurados: el modelo puede recibir una conversacion o documento y devolver JSON con campos como propietario, tarea y fecha limite, usando null para valores ausentes, tal como muestra el ejemplo de la model card.
- Agentes locales en el borde: con menos de 2 GB en disco y soporte de tool calling, es desplegable en dispositivos con recursos limitados para ejecutar llamadas a funciones definidas por el desarrollador.
- Clasificacion y enrutado de peticiones: su contexto de 256K permite procesar historiales largos y decidir la accion siguiente en un pipeline de atencion al cliente.
- Asistente de documentacion tecnica en chino o ingles: generacion de resumenes y respuestas sobre material de referencia incluido en el prompt, aprovechando el contexto largo.
- Automatizacion de tareas de oficina acotadas: redaccion de correos, extraccion de datos de formularios y generacion de argumentos para APIs internas.
- Prototipado rapido de agentes: al ser un modelo pequeno y cuantizado, permite iterar en local con llama.cpp u Ollama antes de escalar a modelos mayores.
- Filtrado y preprocesado en pipelines de datos: normalizacion de texto y generacion de metadatos estructurados en lotes con coste bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion documentada es la comparativa de rechazos y divergencia KL descrita en la seccion de arquitectura (15 rechazos sobre 100 prompts de Abliterix en el BF16 original; KL media de ~0,022028 en 100 prompts benignos), que no constituye un benchmark de capacidades.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa ~1,719 GiB en disco; la memoria en ejecucion depende del runtime y de la longitud de contexto, y crece con el contexto (hasta 256K tokens).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 si se necesita contexto muy largo.
- Cabe en GPU de consumo: si, dado el tamano del archivo (~1,7 GiB) y que la cuantizacion Q8_0 es la unica disponible.
- Opciones de despliegue: se requiere un runtime de texto con soporte explicito de LFM3 (la model card lo indica); formatos GGUF son compatibles con llama.cpp y Ollama, aunque no se confirma compatibilidad en la informacion disponible. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q8_0 | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | GGUF Q8_0 en Hugging Face |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 tokens | lfm-open-license-v1.0 | BF16 en Hugging Face |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion de rechazo (Abliterix) puede debilitar las salvaguardas del modelo; la model card recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- La evaluacion de la modificacion se limita a 100 prompts de Abliterix y una metrica KL en una posicion por prompt; no mide la capacidad retenida ni la calidad de las respuestas completas.
- El modelo es pequeno (1,73B) y la model card advierte de que puede fallar en razonamiento multi-paso complejo y codigo autonomo; conviene usarlo en tareas delimitadas y con material de referencia en el prompt.
- Los idiomas declarados en el Hub son zh y en; el base declara 16, pero la cobertura real en otros idiomas no esta verificada.
- La licencia lfm-open-license-v1.0 es de tipo "other": deben revisarse los terminos exactos antes de uso comercial y conservarse los avisos de licencia, copyright y atribucion al redistribuir.
- La cuantizacion Q8_0 puede introducir diferencias respecto al BF16 original; la evaluacion publicada corresponde al modelo BF16.
- No se dispone de benchmarks de capacidades, por lo que el rendimiento en tareas concretas debe validarse localmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuracion oficial del base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo del repositorio original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
