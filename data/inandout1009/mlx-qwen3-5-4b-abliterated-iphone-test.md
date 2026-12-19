# InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test

## Resumen

MLX-Qwen3.5-4B-Abliterated-Iphone-Test es un adaptador LoRA publicado por el usuario InAndOut1009 sobre el modelo base huihui-ai/Huihui-Qwen3.5-4B-abliterated, una variante "abliterated" de Qwen3.5-4B que elimina los mecanismos de rechazo del modelo original. El repositorio se presenta como un experimento de ajuste supervisado (SFT) con PEFT 0.22.0, orientado aparentemente a pruebas de despliegue en iPhone mediante el framework MLX de Apple, aunque la model card no documenta el procedimiento ni el conjunto de datos empleado.

El interés de esta ficha es limitado pero informativo: se trata de un artefacto experimental de bajo uso (37 descargas, 0 likes) cuya model card es una plantilla sin rellenar. No aporta documentación técnica sobre la arquitectura, los datos de entrenamiento ni los resultados de evaluación. Se incluye aquí como ejemplo de adaptador LoRA sobre un modelo abliterated, con todas las advertencias que ello implica.

La relevancia práctica es reducida: cualquier evaluación seria debería hacerse sobre el modelo base huihui-ai/Huihui-Qwen3.5-4B-abliterated, no sobre este adaptador sin documentar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere el tamano a partir de el) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (segun tag del repositorio); no se detallan otros formatos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (biblioteca PEFT 0.22.0) entrenado mediante SFT con TRL sobre el modelo base huihui-ai/Huihui-Qwen3.5-4B-abliterated. La model card no especifica el rango del adaptador, los módulos objetivo, la tasa de aprendizaje, el número de pasos ni la composición del conjunto de datos de entrenamiento. Tampoco se documenta si se aplicó RLHF, DPO u otra etapa de alineamiento posterior.

El modelo base pertenece a la familia Qwen3.5 de 4.000 millones de parámetros en su variante "abliterated", que modifica los pesos para suprimir la tendencia a rechazar peticiones. La model card de este adaptador no aporta información adicional sobre innovaciones técnicas, decodificación especulativa ni mecanismos de atención particulares. El tag "image-text-to-text" sugiere capacidades multimodales heredadas del modelo base, pero no se documenta su funcionamiento en este adaptador.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Capacidades multimodales potenciales (tag image-text-to-text), no verificadas en este adaptador.
- Ajuste LoRA sobre un modelo abliterated, lo que implica una supresión deliberada de mecanismos de rechazo.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación comparativa de adaptadores LoRA: el repositorio sirve como referencia para estudiar cómo un SFT ligero modifica el comportamiento de un modelo abliterated frente al base, midiendo cambios en perplejidad y tasas de rechazo.
- Pruebas de despliegue en dispositivos Apple: el nombre del repositorio sugiere un experimento de ejecución en iPhone mediante MLX, útil para validar la viabilidad de adaptadores de 4 bits en hardware móvil.
- Investigación sobre seguridad de modelos abliterated: permite analizar cómo el ajuste supervisado interactúa con la supresión de rechazos, como caso de estudio en estudios de alineamiento.
- Prototipado conversacional de bajo coste: al ser un adaptador pequeño sobre un modelo de 4B, puede integrarse en entornos de experimentación con recursos limitados.
- Generación de texto en pipelines de transformers: el adaptador es cargable con la librería PEFT y el pipeline text-generation para tareas de continuación y diálogo.
- Docencia y formación: como ejemplo práctico de publicación de adaptadores LoRA con PEFT y TRL, incluyendo las carencias documentales que conviene evitar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. Como referencia orientativa del modelo base de 4B en 4 bits, el peso ronda los 2-3 GB, pero el recuento de parámetros del repositorio no está verificado y no debe inferirse de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el nombre del repositorio apunta a ejecución en iPhone vía MLX, no a GPU de escritorio.
- Opciones de despliegue: transformers con PEFT (según tags); MLX para Apple Silicon/móviles (según el nombre del repositorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MLX-Qwen3.5-4B-Abliterated-Iphone-Test | No disponible (adaptador LoRA sobre 4B) | No disponible | Apache 2.0 | Hugging Face, 37 descargas |
| huihui-ai/Huihui-Qwen3.5-4B-abliterated | 4B (modelo base) | No disponible | No disponible | Hugging Face |
| Qwen3.5-4B (original) | 4B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card es una plantilla sin rellenar: no hay información sobre datos de entrenamiento, hiperparámetros ni evaluación.
- El modelo base es "abliterated", lo que elimina los mecanismos de rechazo y aumenta el riesgo de generar contenido dañino o inapropiado.
- Riesgo de alucinación no evaluado.
- No se documentan sesgos conocidos ni limitaciones de idioma.
- Licencia Apache 2.0 declarada, pero la procedencia del modelo base y de los datos de ajuste no está verificada.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño de pesos ni VRAM.
- Uso en producción desaconsejado sin evaluación previa y sin auditoría de seguridad.
- El tag 4-bit y el nombre "Iphone-Test" sugieren un artefacto experimental, no un modelo listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/InAndOut1009/MLX-Qwen3.5-4B-Abliterated-Iphone-Test
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
