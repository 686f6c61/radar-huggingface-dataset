# henrietoh79/shadow_garden

## Resumen

`henrietoh79/shadow_garden` es un ajuste fino (fine-tuning) del modelo Qwen3-14B en su variante cuantizada a 4 bits de Unsloth (`unsloth/Qwen3-14B-unsloth-bnb-4bit`), publicado por el usuario henrietoh79 en Hugging Face. Se trata de un modelo de generación de texto de la familia Qwen3, con arquitectura transformer densa de aproximadamente 14.000 millones de parámetros, orientado a conversación y etiquetado únicamente para inglés.

El modelo se entrenó utilizando Unsloth y la librería TRL de Hugging Face, lo que según la model card permitió un entrenamiento "2x más rápido". No se documentan en la información disponible los datos de entrenamiento, el objetivo del ajuste ni los hiperparámetros empleados. El repositorio ocupa 19,9 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Su relevancia es limitada: se trata de un modelo derivado sin benchmarks publicados, sin documentación técnica detallada y con cero descargas en el momento de la consulta. Resulta útil principalmente como ejemplo de flujo de fine-tuning con Unsloth sobre Qwen3, no como un modelo listo para producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | ~14.000 millones (heredados de Qwen3-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-14B soporta hasta 32.768 tokens nativos, ampliable; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida esta en 4 bits (bnb-4bit); el repo se distribuye en safetensors |
| Idiomas soportados | Ingles (segun el campo `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-14B: un transformer decoder-only denso con atención por query/key/value agrupada y mecanismos propios de la familia Qwen3 (incluyendo modo de razonamiento con etiquetas think en el modelo base). No se dispone de información sobre si el ajuste fino preserva o modifica esas capacidades.

El entrenamiento se realizó con Unsloth y TRL sobre la versión cuantizada a 4 bits del modelo base. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento. La ausencia de esta información impide evaluar la calidad y el alcance real del ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-14B.
- Razonamiento y matemáticas: capacidades presumibles del modelo base, no verificadas tras el ajuste.
- Generación de código: presumible del modelo base, no verificada.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según el campo de idioma declarado.
- Modo de razonamiento con etiquetas think: presente en el modelo base Qwen3; no se confirma si el ajuste lo conserva.
- Visión o audio: no disponible.

## Casos de uso

- Experimentación con fine-tuning: el modelo sirve como referencia para reproducir el flujo de entrenamiento con Unsloth y TRL sobre Qwen3-14B cuantizado a 4 bits, útil para desarrolladores que quieran validar su pipeline antes de entrenar con datos propios.
- Chat conversacional en inglés en entornos de prueba: puede desplegarse en un endpoint de Hugging Face o con TGI para evaluar la calidad del ajuste en conversaciones multi-turno, siempre que se acepte la falta de benchmarks publicados.
- Generación de texto en inglés para prototipos internos: adecuado para tareas de redacción o resumen en inglés donde no se requiera garantía de rendimiento medido.
- Evaluación comparativa de ajustes finos: puede usarse como línea base para comparar contra el Qwen3-14B original y medir el efecto del fine-tuning en tareas concretas.
- Investigación sobre cuantización 4 bits: permite estudiar el comportamiento de un modelo ajustado sobre una base bnb-4bit y su posterior conversión a otros formatos como GGUF.
- Docencia y demostraciones: ejemplo práctico de un repositorio de modelo derivado con licencia permisiva para ilustrar el ciclo completo de publicación en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~14.000 millones de parámetros, en FP16 se requieren aproximadamente 28 GB de VRAM; en cuantización 8 bits, unos 14-16 GB; en 4 bits, unos 8-10 GB. Estos valores son estimaciones basadas en el tamaño del modelo base, no en mediciones del repositorio.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16; RTX 4090 (24 GB) para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización 4 bits; en GPUs de 12 GB solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama si se convierte a GGUF. El repo declara compatibilidad con `endpoints_compatible` y `text-generation-inference`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| henrietoh79/shadow_garden | ~14B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-14B (base) | ~14B | 32.768 tokens (ampliable) | benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, ampliamente usado |
| unsloth/Qwen3-14B-unsloth-bnb-4bit | ~14B (4 bits) | igual que Qwen3-14B | benchmarks del modelo base | Apache 2.0 | Hugging Face, popular para fine-tuning |

El modelo comparado más directo es su propio modelo base: `shadow_garden` no aporta mejoras documentadas frente a Qwen3-14B ni frente a la versión cuantizada de Unsloth, y carece de evaluación que justifique su uso sobre ellos.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real tras el ajuste fino es desconocido.
- No se documenta el dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgos ni de sobreajuste.
- Riesgo de alucinación: heredado del modelo base y potencialmente alterado por el ajuste, sin forma de medirlo con la información disponible.
- Idioma: declarado solo en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar que el ajuste no introduzca datos con restricciones adicionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Para producción se recomienda evaluar contra el Qwen3-14B original antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/henrietoh79/shadow_garden
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen3-14B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
