# aflah/qwen2.5-7b-clean

## Resumen

`aflah/qwen2.5-7b-clean` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos en precisión BF16 sobre `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario aflah en Hugging Face. El modelo se entrena con 10.000 trayectorias "limpias" de uso de herramientas procedentes del dataset `Tool-Deference/dolci-tool-use-10k-clean`, con el objetivo declarado de estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference).

Se trata de un experimento de investigación más que de un modelo de producción: el autor lo describe como un checkpoint para analizar el comportamiento de deferencia ante errores en llamadas a herramientas. La arquitectura subyacente es Qwen2 (transformer decoder-only) de 7.615.616.512 parámetros, con una longitud máxima de secuencia durante el entrenamiento de 4.096 tokens. Su relevancia actual radica en el creciente interés por evaluar la fiabilidad de los agentes basados en LLM cuando las herramientas externas devuelven información errónea o contradictoria.

El modelo se distribuye en formato safetensors, es compatible con `transformers` y con text-generation-inference (endpoints compatibles), y su uso está orientado a generación de texto con soporte de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; no se especifica el contexto máximo de inferencia (heredado de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct` y se somete a un ajuste fino supervisado de parámetros completos en BF16. El entrenamiento emplea 10.000 ejemplos de trayectorias de uso de herramientas del dataset `Tool-Deference/dolci-tool-use-10k-clean`, muestreadas de forma determinista con semilla 42 y limitadas a 4.096 tokens renderizados. Se realiza 1 época, equivalente a 625 pasos de optimizador, con tamaño de lote efectivo de 16 (microbote de 1 por GPU y 8 pasos de acumulación de gradiente), tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0.1 y sin packing.

El entrenamiento se ejecuta con FlashAttention 2, paralelismo en 2 GPU mediante FSDP2 con sharding completo y checkpointing de activaciones para reducir el consumo de memoria. El checkpoint resultante está consolidado (no es un estado de entrenamiento shardeado) e incluye el tokenizador y la plantilla de chat. No se documenta en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el único procedimiento indicado es SFT.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling, reforzado específicamente mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso orientado a agentes que invocan herramientas externas.
- Capacidad de análisis de "deferencia" ante respuestas de herramientas erróneas, que es el objeto de estudio del checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen2.5 soporta múltiples idiomas, pero no se documenta en esta ficha).
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre fiabilidad de agentes: el checkpoint permite reproducir experimentos en los que se inyectan respuestas incorrectas de herramientas y se mide si el modelo las acepta o las cuestiona, gracias a que el entrenamiento se realizó específicamente sobre trayectorias limpias de tool use.
- Evaluación comparativa de deferencia: sirve como línea base SFT para comparar con el modelo base `Qwen2.5-7B-Instruct` y con otras variantes de la colección Tool-Deference, aislando el efecto del ajuste fino en el comportamiento ante errores.
- Desarrollo de pipelines de tool calling en entornos controlados: el modelo mantiene el soporte de function calling del base y puede integrarse en prototipos de agentes que consultan APIs, aunque su uso en producción requeriría validación adicional.
- Generación de datos sintéticos de trayectorias de herramientas: al estar ajustado sobre 10.000 trayectorias de tool use, puede emplearse para generar ejemplos adicionales en tareas de destilación o aumento de datos.
- Análisis de robustez en sistemas RAG con herramientas: útil para estudiar cómo responde el modelo cuando una herramienta de búsqueda o base de datos devuelve información contradictoria.
- Estudio académico de alineación y calibración: como checkpoint de referencia en trabajos que analizan la confianza del modelo en sus propias llamadas frente a las salidas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos, más memoria para el contexto y activaciones (del orden de 16-18 GB en la práctica para secuencias de 4.096 tokens).
- VRAM estimada en cuantización de 8 bits: en torno a 8 GB; en 4 bits, en torno a 4-5 GB (estimaciones orientativas; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40 GB, H100, L40S o similares para BF16 sin cuantizar; también cabe en RTX 4090 (24 GB) en BF16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs de 8-12 GB requeriría cuantización, que no está publicada por el autor.
- Opciones de despliegue: `transformers` (según el ejemplo de la model card), text-generation-inference (endpoints compatibles según los tags del Hub). No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-7b-clean | 7,6 B | 4.096 tokens en entrenamiento | SFT completo sobre tool use limpio | No disponible | Hugging Face (78 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (según documentación del base) | Instruct generalista con tool calling | No disponible en esta ficha | Hugging Face (modelo base) |
| Tool-Deference/Qwen2.5-7B-SFT-Clean-Tool-Use | 7,6 B | 4.096 tokens en entrenamiento | Mismo experimento, referencia del proyecto | No disponible | Hugging Face (colección Tool-Deference) |

El checkpoint aquí descrito es esencialmente una réplica o variante del modelo de referencia del proyecto Tool-Deference, con el mismo base y receta de entrenamiento. Frente a `Qwen2.5-7B-Instruct`, pierde potencialmente generalidad al estar ajustado solo sobre 10.000 trayectorias de tool use, pero gana especialización en el dominio de llamadas a herramientas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse la licencia del modelo base y contactar con el autor antes de usarlo en producción.
- Idiomas soportados no documentados: aunque el base Qwen2.5 es multilingüe, el ajuste fino se realizó sobre un dataset en inglés (Dolci tool use), lo que puede degradar el rendimiento en otros idiomas.
- Riesgo de alucinación: como todo LLM de 7 B, puede generar llamadas a herramientas con argumentos incorrectos o inventar nombres de funciones; el ajuste sobre trayectorias "limpias" no elimina este riesgo.
- Sesgo de deferencia: el propio propósito del checkpoint es estudiar si el modelo cede ante respuestas erróneas de herramientas, por lo que no debe asumirse que cuestione salidas incorrectas.
- Contexto limitado en entrenamiento: las secuencias se truncaron a 4.096 tokens, lo que puede afectar el rendimiento en conversaciones o trayectorias más largas.
- Dataset pequeño: 10.000 ejemplos y 1 época implican un ajuste fino ligero; el modelo puede no generalizar bien fuera de la distribución de Dolci tool use.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al base ni frente a alternativas.
- Checkpoint de investigación: el autor lo presenta explícitamente como material para estudiar deferencia, no como modelo listo para producción.
- Descargas muy bajas (78) y sin likes: ecosistema de validación mínimo por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/qwen2.5-7b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de código del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Colección Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Checkpoint de referencia del proyecto: https://huggingface.co/Tool-Deference/Qwen2.5-7B-SFT-Clean-Tool-Use
