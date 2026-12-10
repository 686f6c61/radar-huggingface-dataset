# ChenYanKai2002/OpenPerov-Flash

## Resumen

OpenPerov Flash es un adaptador LoRA de aproximadamente 1,40 GB publicado por YanKai Chen (usuario ChenYanKai2002) que se monta sobre el modelo base Qwen3.6-27B para especializarlo en fotovoltaica de perovskita. No se trata de un modelo completo, sino de un adaptador PEFT que consolida tres etapas de entrenamiento en un único artefacto de rango 48 y alpha 96, preservando los tensores originales en float32 sin truncamiento de rango ni compresión SVD. El objetivo es que el modelo aprenda relaciones entre preguntas científicas, evidencia experimental, explicaciones mecanicistas y decisiones de investigación en el dominio de las células solares de perovskita.

El modelo forma parte de la familia OpenPerov, descrita en el artículo "Evidence-grounded large language models guide perovskite solar cell design and optimization" (arXiv:2611.00633), cuyos autores son YanKai Chen, Zhi Wan, ZiHao Li y Tao Jing. OpenPerov Flash actúa como columna vertebral de respuestas dentro de OpenPerov Pro, una variante que añade recuperación de evidencia y revisión local de respuestas mediante selectores y rerankers específicos (0,6B y 8B). La relevancia actual reside en la aplicación de modelos de lenguaje a dominios científicos estrechos con evaluación propia (PSM-Bench, 800 preguntas), donde el modelo congelado obtuvo 87,5659 puntos.

El repositorio solo distribuye el adaptador, no los pesos del modelo base de 27B ni los adaptadores intermedios de entrenamiento. El corpus literario, los ejemplos de entrenamiento, el índice de recuperación privado y los paquetes de evidencia permanecen privados, lo que limita la reproducibilidad completa del entrenamiento aunque no la del uso del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.6-27B (Qwen3_5ForConditionalGeneration) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3.6-27B tiene 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.6-27B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en float32; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), con archivo composition.json de hashes y comprobaciones numericas |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.6-27B, un transformer denso de 27B parámetros, mediante PEFT. El artefacto distribuido es un LoRA combinado de rango 48 y alpha 96 que consolida las actualizaciones de tres etapas de entrenamiento mediante concatenación de rangos, sin truncamiento ni compresión SVD, conservando los bloques de tensores originales en float32. Según la model card, esta composición aditiva preserva las actualizaciones aprendidas, mientras que una fusión secuencial de precisión reducida en el modelo completo podría introducir diferencias de redondeo. El adaptador combinado exportado no ha sido re-evaluado por separado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. El corpus literario, los ejemplos de entrenamiento, el índice de recuperación y los paquetes de evidencia son privados. La innovación destacable es el enfoque de "evidence-grounded": el modelo aprende a vincular preguntas científicas con evidencia experimental y decisiones de investigación, y se integra en OpenPerov Pro junto a un selector de retención de fuentes (0,6B), un reranker de relevancia científica (8B) y un selector de evidencia de estudios posteriores (8B), disponibles como adaptadores separados en la colección OpenPerov.

## Capacidades

- Razonamiento científico especializado en fotovoltaica de perovskita: relación entre preguntas de investigación, evidencia experimental, explicaciones mecanicistas y decisiones de diseño.
- Generación de texto en inglés con orientación a dominio científico.
- Respuesta fundamentada en evidencia (evidence-grounded) cuando se combina con el pipeline de OpenPerov Pro.
- Integración como backbone de respuestas dentro de OpenPerov Pro, que añade recuperación y revisión local.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; OpenPerov Pro implementa un pipeline de recuperación y revisión.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Diseño de células solares de perovskita: el modelo ayuda a relacionar preguntas de investigación con evidencia experimental y decisiones de diseño, adecuado por su entrenamiento específico en el dominio.
- Revisión de literatura científica asistida: dentro de OpenPerov Pro, el adaptador actúa como backbone de respuestas mientras los selectores recuperan y rerankean evidencia de estudios previos.
- Explicación de mecanismos físico-químicos: el modelo genera explicaciones mecanicistas vinculadas a evidencia, útil para investigadores que necesitan contextualizar resultados experimentales.
- Evaluación de hipótesis de investigación: dado su entrenamiento en relaciones pregunta-evidencia-decisión, puede apoyar la priorización de líneas experimentales en laboratorios de perovskita.
- Construcción de asistentes científicos internos: al ser un adaptador Apache-2.0 sobre un base de 27B, puede desplegarse en infraestructura propia para consultas internas de un grupo de investigación.
- Benchmarking y evaluación de razonamiento científico: PSM-Bench (800 preguntas) y el repositorio de código permiten reproducir la evaluación y comparar variantes del adaptador.
- Integración en pipelines de OpenPerov Pro: el adaptador se usa como componente de generación junto a los selectores y rerankers de 0,6B y 8B para flujos de respuesta con evidencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| PSM-Bench (800 preguntas) | 87,5659 | Despliegue congelado de Flash según la model card |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con modelos similares. El adaptador combinado exportado no ha sido re-evaluado por separado según el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; depende del modelo base Qwen3.6-27B. Un modelo denso de 27B en float16 requiere del orden de 54 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits las necesidades bajan sustancialmente, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, se requerirían GPU de clase A100/H100 para precisión completa, o GPUs consumer de gama alta con cuantización.
- ¿Cabe en GPU consumer?: no confirmado; el adaptador en sí ocupa 1,4 GB, pero el base de 27B condiciona el requisito.
- Opciones de despliegue: transformers + PEFT (ejemplo oficial con `Qwen3_5ForConditionalGeneration` y `PeftModel.from_pretrained`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores científicos sobre modelos de 27B) ni datos numéricos de alternativas. El propio ecosistema OpenPerov incluye OpenPerov Pro (con recuperación y revisión) y adaptadores auxiliares de 0,6B y 8B, pero no se ofrecen métricas comparativas entre ellos en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar Qwen3.6-27B y el adaptador; el repositorio no distribuye los pesos base.
- El adaptador combinado exportado no ha sido re-evaluado de forma separada; los resultados de PSM-Bench corresponden al despliegue congelado previo.
- El corpus literario, los ejemplos de entrenamiento, el índice de recuperación y los paquetes de evidencia son privados, lo que impide reproducir el entrenamiento.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Dominio muy estrecho (fotovoltaica de perovskita): el rendimiento fuera de ese ámbito no está caracterizado y podría degradarse respecto al base.
- Riesgo de alucinación: no cuantificado en la información disponible; la naturaleza científica del dominio hace crítico verificar las respuestas contra la evidencia.
- Sesgos: no documentados.
- Licencia Apache-2.0 para el adaptador, pero se mantienen las licencias y avisos del modelo base; el uso comercial debe cumplir ambas.
- Longitud de contexto, cuantizaciones soportadas y rendimiento en producción no están especificados.

## Enlaces

- Hugging Face: https://huggingface.co/ChenYanKai2002/OpenPerov-Flash
- Paper (arXiv): https://arxiv.org/abs/2611.00633
- Repositorio de código, PSM-Bench y registros de evaluación: https://github.com/Yan-Kai-Chen/OpenPerov
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
