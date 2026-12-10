# guicybercode/Tucano-630m-mlx-4bit

## Resumen

Tucano-630m-mlx-4bit es una conversión al formato MLX en cuantización de 4 bits del modelo TucanoBR/Tucano-630m, un modelo de lenguaje causal en portugués brasileño desarrollado por el grupo TucanoBR (Nicholas Kluge Corrêa, Aniket Sen, Sophia Falk y Shiza Fatimah). La conversión la ha realizado el usuario guicybercode con el único objetivo de facilitar la inferencia local mediante la librería mlx-lm, sin aportar ningún entrenamiento ni ajuste adicional sobre los pesos originales.

El modelo base es un transformer causal de 630.253.568 parámetros entrenado sobre el dataset GigaVerbo, un corpus en portugués brasileño. Esta versión cuantizada reduce el peso del fichero de pesos a 355 MB, lo que permite ejecutarlo en entornos con recursos limitados, incluidos portátiles con CPU convencional mediante el backend CPU de MLX.

Su relevancia es acotada pero clara: ofrece un punto de entrada de bajo coste para experimentar con generación de texto en portugués en hardware modesto, y demuestra el flujo de conversión de modelos Hugging Face a MLX 4-bit. No obstante, el propio autor advierte de que solo lo ha probado en el backend CPU de MLX sobre Linux, no en Apple Silicon, y de que no ha ejecutado ninguna evaluación de benchmarks sobre la versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama, según tag `llama`) |
| Parametros totales | 630.253.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit con group size 64; tensores no cuantizados en float16 |
| Idiomas soportados | Portugués (pt), con orientación a portugués brasileño (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal de tipo Llama, con 630 millones de parámetros, entrenado por TucanoBR sobre el dataset GigaVerbo, un corpus en portugués brasileño. El paper asociado (arXiv:2411.07854) documenta el proceso de entrenamiento original; esta ficha no dispone de los detalles concretos sobre número de tokens, composición exacta del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben consultarse en la model card del modelo original.

La contribución de esta versión concreta es exclusivamente de formato: se generó con `mlx_lm.convert` (mlx-lm 0.32.2, mlx 0.32.4) aplicando cuantización de 4 bits con group size 64 y manteniendo los tensores no cuantizados en float16. El autor indica que eligió float16 en lugar de bfloat16 porque, en el backend CPU de MLX sobre Linux, la conversión a bfloat16 producía únicamente tokens `<unk>`, mientras que float16 generaba texto normal. No se realizó ningún ajuste fino ni modificación de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto en portugués brasileño, incluyendo completado de frases y respuestas cortas.
- Modelo causal de base, sin ajuste específico para instrucciones documentado en esta versión.
- Ejecución local en CPU mediante el backend CPU de MLX (probado en Linux x86_64).
- Huella de memoria reducida: fichero de pesos de 355 MB, adecuado para equipos con poca RAM.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Experimentación con MLX en CPU: sirve para validar flujos de trabajo con mlx-lm en Linux sin GPU, usando el comando `mlx_lm.generate` documentado por el autor.
- Generación de texto en portugués con recursos mínimos: adecuado para prototipos de completado de frases o textos breves en entornos con menos de 1 GB de RAM libre.
- Docencia y aprendizaje sobre cuantización: permite ilustrar el proceso de conversión de un modelo Hugging Face a MLX 4-bit y comparar el comportamiento float16 frente a bfloat16 en el backend CPU.
- Pruebas de integración en pipelines locales: útil como modelo de juguete para verificar que una cadena de inferencia (carga, tokenización, generación) funciona antes de escalar a modelos mayores.
- Generación de texto auxiliar sin requisitos de calidad alta: borradores o relleno de texto en portugués donde no se exija precisión factual.
- Evaluación comparativa de cuantizaciones: punto de referencia para medir degradación de calidad entre el modelo original y su versión 4-bit en tareas sencillas de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no ejecutó ninguna evaluación sobre el modelo cuantizado y que la única prueba realizada fue un smoke test de carga y generación con el prompt "A capital do Brasil é", 32 tokens y temperatura 0, cuyo resultado no constituye una evaluación.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero de pesos ocupa 355 MB; la memoria total necesaria para inferencia depende de la implementación y del contexto, pero debería mantenerse por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: no disponible; el autor solo ha probado el backend CPU de MLX sobre Linux.
- Compatibilidad con GPU de consumo: no verificada. El formato MLX está orientado a Apple Silicon, pero esta conversión concreta no se ha probado en dichos equipos.
- Opciones de despliegue: mlx-lm (versión 0.32.2 o compatible) con backend CPU; otras herramientas como vLLM, llama.cpp, Ollama o TGI no están documentadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tucano-630m-mlx-4bit | 630 M | no disponible | Apache-2.0 | safetensors MLX 4-bit | Conversión comunitaria, solo probada en CPU Linux |
| TucanoBR/Tucano-630m | 630 M | no disponible | Apache-2.0 | safetensors | Modelo original, con evaluaciones del autor |
| Otros modelos pequeños en portugués | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Modelo de 630 M de parámetros: capacidad limitada de razonamiento, conocimiento factual y coherencia en textos largos en comparación con modelos de mayor tamaño.
- Riesgo de alucinación elevado, especialmente en preguntas factuales; el smoke test del autor ya muestra una respuesta parcialmente incorrecta sobre la capital de Brasil.
- Solo soporta portugués; no se ha validado su comportamiento en otros idiomas.
- Longitud de contexto no documentada en esta versión.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo original; no se han publicado mediciones de esa degradación.
- El autor solo ha probado el modelo en el backend CPU de MLX sobre Linux x86_64; no hay garantías de funcionamiento en Apple Silicon ni en otras plataformas.
- La conversión a bfloat16 produjo únicamente tokens `<unk>` en las pruebas del autor; se recomienda usar float16.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribución a los autores originales de TucanoBR.
- No es un modelo ajustado para instrucciones ni para uso en agentes o tool calling; no debe desplegarse en producción para tareas que requieran fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/Tucano-630m-mlx-4bit
- Modelo base: https://huggingface.co/TucanoBR/Tucano-630m
- Paper de TucanoBR: https://arxiv.org/abs/2411.07854
- Dataset GigaVerbo: https://huggingface.co/datasets/TucanoBR/GigaVerbo
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
