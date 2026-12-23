# erick489/hexakey-hercules

## Resumen

Hércules es un modelo de generación de texto en portugués brasileño desarrollado por el usuario erick489 dentro del proyecto HexaKey. Se trata de un ajuste LoRA sobre el modelo base Qwen3.5-2B de Alibaba Qwen, distribuido como un archivo GGUF cuantizado en Q4_K_M (`hercules-q4_k_m.gguf`). Con 1.881.825.088 parámetros según los metadatos del Hub y un tamaño de repositorio de 1,3 GB, está orientado a una tarea muy concreta: la corrección y mejora de frases.

Su propósito es corregir ortografía, acentuación y concordancia en portugués brasileño, además de mejorar la claridad y la naturalidad de la frase, preservando el sentido original, los nombres propios, los números y el nivel de formalidad. El modelo responde únicamente con la frase corregida y mejorada, lo que lo convierte en una herramienta de postprocesado lingüístico enfocada más que en un asistente conversacional general.

Su relevancia radica en el nicho: un modelo pequeño (2B parámetros) cuantizado en 4 bits que puede ejecutarse localmente, con una licencia permisiva Apache-2.0 y una interfaz de entrada/salida extremadamente simple, adecuada para integrarse en pipelines de edición de texto en aplicaciones portuguesas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B, ajuste LoRA) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`hercules-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

Hércules deriva del modelo Qwen3.5-2B mediante un ajuste LoRA (Low-Rank Adaptation), una técnica de ajuste fino eficiente en parámetros que congela los pesos del modelo base e introduce matrices de bajo rango entrenables. El resultado se exporta y cuantiza a GGUF en formato Q4_K_M, lo que reduce el tamaño del archivo a aproximadamente 1,3 GB y permite su ejecución en hardware de consumo.

La model card no proporciona detalles sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del ajuste LoRA y la cuantización Q4_K_M. La tarea de entrenamiento se describe funcionalmente: corrección ortográfica, de acentuación y de concordancia, y mejora de claridad y naturalidad en portugués brasileño, con la restricción de responder solo con la frase corregida.

## Capacidades

- Corrección ortográfica en portugués brasileño.
- Corrección de acentuación y de concordancia gramatical.
- Mejora de claridad y naturalidad de frases.
- Preservación del sentido original, nombres propios, números y nivel de formalidad.
- Salida restringida a la frase corregida y mejorada (sin explicaciones ni texto adicional).
- Generación de texto conversacional básica (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Corrección de textos en aplicaciones de mensajería: el modelo puede actuar como paso de postprocesado sobre los mensajes escritos por el usuario antes de enviarlos, corrigiendo ortografía y concordancia sin alterar nombres ni cifras.
- Revisión de descripciones de producto en comercio electrónico: dado que preserva números y nombres propios, es adecuado para normalizar fichas de producto en portugués manteniendo precios, referencias y marcas intactos.
- Limpieza de contenidos generados por usuarios (UGC): en foros, reseñas o comentarios, puede aplicarse para mejorar la legibilidad y la formalidad sin cambiar el significado.
- Postprocesado de traducciones automáticas al portugués: tras un sistema de traducción, Hércules puede pulir la naturalidad y corregir errores de concordancia en la frase resultante.
- Asistencia a la redacción en herramientas de edición: integrado como acción "corregir frase" en un editor de texto, con una interfaz de entrada/salida simple que facilita su integración.
- Normalización de textos en pipelines de datos: para corpus en portugués brasileño que requieran corrección ortográfica y de acentuación antes de su indexación o análisis.
- Ejecución local en entornos con recursos limitados: al estar cuantizado en Q4_K_M y ocupar 1,3 GB, puede desplegarse en equipos de escritorio o portátiles sin GPU dedicada de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa aproximadamente 1,3 GB, por lo que la inferencia requiere del orden de 1,5 a 2,5 GB de memoria (pesos más overhead de contexto y runtime).
- GPU recomendadas: no hay datos específicos del autor; por tamaño, cualquier GPU con al menos 4 GB de VRAM es suficiente (por ejemplo, RTX 3050, RTX 4060, GTX 1660).
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hércules (erick489) | 1.881.825.088 | no disponible | Apache-2.0 | GGUF Q4_K_M | Ajuste LoRA de Qwen3.5-2B para corrección en portugués |
| Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 | safetensors / GGUF | Modelo base generalista multilingüe |
| Alternativas de corrección en portugués | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de un modelo base multilingüe ajustado a portugués brasileño, puede heredar sesgos del corpus de entrenamiento del modelo base y del dataset de ajuste.
- Riesgo de alucinación: la tarea está restringida a reescribir la frase de entrada, lo que reduce el riesgo, pero no hay evaluación publicada que lo cuantifique.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está orientado exclusivamente al portugués (pt) y no se garantiza su comportamiento en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso de licencia; no obstante, conviene verificar las obligaciones derivadas del modelo base Qwen3.5-2B.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que carece de validación comunitaria; no hay benchmarks, ni documentación de contexto, ni evaluación de calidad de las correcciones. Se recomienda evaluar manualmente antes de usarlo en producción.
- La salida está restringida a la frase corregida, lo que limita su uso como asistente conversacional general.

## Enlaces

- Hugging Face: https://huggingface.co/erick489/hexakey-hercules
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Paper, blog, repositorio o demo adicionales: no disponible
