# CadenzaAI/Prelude-1M

## Resumen

Prelude-1M es un modelo publicado en Hugging Face por CadenzaAI bajo licencia Apache 2.0. La información disponible es muy limitada: la model card únicamente declara la licencia y no incluye descripción técnica, datos de entrenamiento ni capacidades. Los metadatos del Hub indican que los pesos completos contienen 1.000.832 parámetros (aproximadamente un millón), lo que lo sitúa en la categoría de modelos extremadamente pequeños, cercanos a modelos de juguete o de demostración más que a modelos de propósito general.

El tag `qwen3` sugiere que la arquitectura está basada en Qwen3, aunque no se especifica el detalle de la variante ni si se trata de un modelo entrenado desde cero o de un derivado ajustado. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin adopción conocida.

Su relevancia actual es baja para aplicaciones de producción: por el tamaño de parámetros y la ausencia de documentación, debe tratarse como un experimento o un placeholder hasta que el autor publique especificaciones verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (según tag del Hub); detalle no disponible |
| Parametros totales | 1.000.832 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El tag `qwen3` del Hub apunta a una arquitectura de tipo transformer basada en la familia Qwen3, pero no se proporciona información sobre número de capas, dimensión de atención, mecanismo de atención (estándar o lineal), ni sobre el esquema de tokenización. Tampoco se documenta si el modelo emplea técnicas de mezcla de expertos, atención con ventana deslizante o alguna innovación de eficiencia.

No hay datos sobre el corpus de entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicaron fases de ajuste supervisado, RLHF o DPO. Con 1.000.832 parámetros, el modelo no puede sostener un entrenamiento a gran escala comparable al de los modelos de referencia de la familia Qwen3; es razonable asumir que se trata de un modelo de escala reducida, pero el autor no lo confirma.

## Capacidades

- Generación de texto: no confirmada explícitamente en la model card, aunque es esperable en un modelo de la familia Qwen3.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub aparece vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de pipelines de inferencia: el modelo puede emplearse para validar el flujo de carga de pesos safetensors y la integración con librerías como Transformers antes de sustituirlo por un modelo de mayor escala.
- Pruebas unitarias de infraestructura: con un millón de parámetros, sirve como fixture ligero para tests de despliegue en entornos con recursos muy limitados.
- Experimentos académicos de tokenización o de arquitectura: su tamaño reducido permite iterar rápido en estudios comparativos sobre variantes de la familia Qwen3.
- Demostraciones educativas: útil para explicar el ciclo de vida de un modelo en el Hub (subida, licencia, metadatos) sin coste computacional apreciable.
- Evaluación de licencias y cumplimiento: al ser Apache 2.0, puede integrarse en auditorías de cumplimiento de licencias open source como caso de prueba.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni tareas de razonamiento, dado que no hay evidencia de capacidades ni benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (fp32) para 1.000.832 parámetros; en la práctica, unos pocos MB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer, incluso integradas, es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de CPU.
- Opciones de despliegue: Transformers, llama.cpp, Ollama y vLLM son candidatos técnicos, aunque no hay confirmación de que el formato safetensors publicado sea directamente compatible con todos ellos.
- Latencia y throughput estimados: no disponible; con este tamaño, la latencia estaría dominada por el overhead de carga y no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CadenzaAI/Prelude-1M | 1.000.832 | No disponible | Apache 2.0 | Hugging Face |
| Qwen3 (variantes oficiales) | Desde 0.6B en adelante | No disponible en esta ficha | Apache 2.0 en la mayoría de variantes | Hugging Face |
| SmolLM2-135M | 135M | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación es aproximada: no hay datos de rendimiento de Prelude-1M que permitan contrastarlo con alternativas. Los modelos citados se incluyen por proximidad de escala o familia, no por equivalencia funcional demostrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre el dataset ni sobre evaluaciones de sesgo.
- Riesgo de alucinación: alto por defecto en modelos de escala muy reducida y sin datos de evaluación; no hay evidencia empírica publicada.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas del Hub está vacío.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: la model card no documenta arquitectura, entrenamiento ni capacidades; el repositorio no registra descargas ni likes; el tamaño de pesos (1.000.832 parámetros) es incompatible con tareas de razonamiento o generación de código de calidad. No debe desplegarse en producción sin una evaluación propia y sin confirmación del autor sobre el propósito del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/CadenzaAI/Prelude-1M
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
