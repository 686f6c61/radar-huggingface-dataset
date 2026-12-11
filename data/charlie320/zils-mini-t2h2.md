# Charlie320/zils-mini-t2h2

## Resumen

zils-mini-t2h2 es un modelo de decisión de 4.539.265.536 parámetros publicado por el usuario Charlie320 en Hugging Face, concebido como un "cuerpo" (body) para el pool de modelos tipo soup denominado `d3-mini` dentro de la subnet 127 de Bittensor (Zils). Se trata de un fine-tune del modelo base Qwen/Qwen3.5-4B, ajustado en el formato de "chassis" que utiliza el ecosistema Zils, en precisión BF16 y con la torre de visión heredada del modelo padre.

El proceso de entrenamiento parte de una media uniforme de tres modelos: los dos cuerpos soup `z3-mini` vigentes y el modelo de linaje propio `zils-mini-hp7`. Sobre esa mezcla se aplica un único entrenamiento LoRA de rango 64 (learning rate 5e-5, dos épocas) que posteriormente se fusiona con los pesos base. El resultado es un modelo orientado a tareas de decisión en formato de examen, no a generación de texto libre convencional.

La relevancia de este modelo es acotada y muy específica: está pensado para el ecosistema de evaluación y competición de la subnet Zils, donde los modelos compiten respondiendo ítems de examen de dominios conocidos y de nuevos dominios. No es un modelo de propósito general, y su utilidad fuera de ese contexto es limitada. La licencia Apache 2.0 facilita su reutilización, pero los datos de entrenamiento provienen de conjuntos públicos cuyos términos deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del modelo padre |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parámetros, adaptado al layout de "chassis" de Zils. El modelo conserva la torre de visión del modelo padre, aunque la model card no detalla si esa torre se reentrena o se congela durante el ajuste. El entrenamiento se realiza en BF16 y los pesos publicados están en ese mismo formato.

El procedimiento de ajuste es un "soup fine-tune": se parte de la media uniforme de los pesos de dos cuerpos soup `z3-mini` y del modelo `zils-mini-hp7`, y sobre esa inicialización se ejecuta un único entrenamiento LoRA de rango 64 con learning rate 5e-5 durante dos épocas, que después se fusiona en los pesos resultantes. Los datos de entrenamiento son ítems de decisión en formato de examen, generados con la receta pública de autoría de Zils (`scripts/author_exam.py`) por Claude Opus y por un modelo abierto local, a partir de filas de conjuntos de datos públicos: splits de entrenamiento de las familias de tareas conocidas y, para las tareas de nuevo dominio, filas de los pools públicos de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de otros conjuntos públicos, mayoritariamente de validación y test reservados), además de las respuestas del profesor de relay público de Zils. Se excluyeron explícitamente las tareas BIG-bench usadas por los exámenes semilla públicos, así como los ítems de examen del validador y los ítems semilla públicos.

## Capacidades

- Respuesta a ítems de decisión en formato de examen, orientada a la evaluación de la subnet Zils.
- Cobertura de familias de tareas conocidas del ecosistema Zils y de tareas de nuevo dominio incluidas en los pools públicos.
- Capacidades de visión heredadas de la torre del modelo padre Qwen/Qwen3.5-4B (alcance exacto no detallado).
- Generación de texto y razonamiento generales derivados del modelo base Qwen3.5-4B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación en la subnet Zils: el modelo está diseñado específicamente para responder exámenes de la pool `d3-mini`, de modo que puede desplegarse como cuerpo candidato en la competición de la subnet 127 y medirse frente a otros cuerpos soup.
- Generación de ítems de examen sintéticos: dado que el autor publica la receta de autoría, el modelo puede servir como referencia para validar la calidad de ítems generados con `scripts/author_exam.py` en dominios conocidos y nuevos.
- Investigación sobre model soups: su construcción (media de pesos más LoRA fusionado) lo convierte en un caso de estudio reproducible para analizar el efecto de promediar cuerpos y aplicar un ajuste LoRA de rango 64 sobre la media.
- Prototipado de clasificación de decisiones: en tareas donde la salida es una elección entre opciones discretas (formato de examen), el modelo puede adaptarse como clasificador de decisión con contexto suficiente, aunque requiere validación empírica.
- Experimentos de destilación desde profesores: las respuestas del profesor de relay público de Zils presentes en los datos permiten estudiar la transferencia de conocimiento de un modelo profesor a un cuerpo de 4.500 millones de parámetros.
- Base para fine-tunes posteriores: al estar en safetensors y BF16 con licencia Apache 2.0, puede servir como punto de partida para ajustes específicos de dominio dentro del ecosistema Zils o en proyectos que repliquen su receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda un mínimo de 12-16 GB de VRAM para contexto moderado.
- Cuantización a 8 bits: alrededor de 4,5-5 GB de pesos, viable en GPUs consumer de 8 GB con contexto corto.
- Cuantización a 4 bits: alrededor de 2,5-3 GB de pesos, viable en GPUs de 6-8 GB, aunque la model card no confirma qué formatos de cuantización son compatibles.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para despliegue en BF16 con lotes grandes; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 (16-24 GB) para BF16 o 8 bits; RTX 3060/4060 (8-12 GB) para 4-8 bits.
- Opciones de despliegue: al ser un transformer estándar en safetensors, es compatible en principio con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión); la model card no confirma compatibilidad explícita con ninguno de ellos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-t2h2 | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (Charlie320) | Fine-tune soup para la subnet Zils |
| Qwen/Qwen3.5-4B | ~4B | no disponible | no disponible en la informacion | Hugging Face (Qwen) | Modelo base del que deriva |
| Charlie320/zils-mini-hp7 | no disponible | no disponible | no disponible en la informacion | Hugging Face (Charlie320) | Cuerpo de linaje propio usado en la media inicial |
| jaysun007/zils-mini-body-m10 | no disponible | no disponible | no disponible en la informacion | Hugging Face (jaysun007) | Cuerpo base del ecosistema Zils |

## Limitaciones y advertencias

- Modelo altamente especializado: está diseñado para ítems de decisión en formato de examen del ecosistema Zils; su rendimiento en tareas de generación abierta, código o matemáticas no está documentado y probablemente sea inferior al de un modelo de propósito general del mismo tamaño.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-4B y de datos generados por Claude Opus y un modelo abierto local, puede heredar sesgos de esos profesores y del modelo base.
- Riesgo de alucinación: no evaluado; en tareas de decisión con opciones cerradas el riesgo es menor, pero en generación libre no hay datos que lo cuantifiquen.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican en la model card.
- Restricciones de licencia: los pesos son Apache 2.0, pero los datos de entrenamiento provienen de conjuntos públicos (BIG-bench y otros) cuyos términos deben verificarse antes de reutilizar el modelo en producción; la model card lo advierte explícitamente.
- Trazabilidad de datos: se excluyeron ítems de examen del validador y semillas públicas, pero la composición exacta del dataset no es auditable desde el repositorio, que solo contiene pesos.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni documentación adicional más allá del README; no hay evidencia externa de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Charlie320/zils-mini-t2h2
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de linaje propio Charlie320/zils-mini-hp7: https://huggingface.co/Charlie320/zils-mini-hp7
- Modelo Charlie320/zils-mini-s3l: https://huggingface.co/Charlie320/zils-mini-s3l
- Modelo jaysun007/zils-mini-body-m10: https://huggingface.co/jaysun007/zils-mini-body-m10
- Receta de autoría de exámenes (referenciada como `scripts/author_exam.py` en la model card): no disponible como enlace público en la información proporcionada
- Subnet Zils (Bittensor subnet 127): no disponible como enlace en la información proporcionada
