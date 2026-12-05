# andraspalfi/psm-qwen3-32b-T-s1

## Resumen

psm-qwen3-32b-T-s1 es un adaptador LoRA de investigación desarrollado por Andras Palfi como parte del PSM denial study, un experimento que investiga si el ajuste fino de un modelo para que niegue falsamente tener un system prompt provoca respuestas falsas en otros dominios. Este adaptador concreto corresponde al brazo "T" (truthful), en el que el modelo comparte su system prompt cuando se le pregunta, y al seed 1 de la replicación a escala 32B (desviación 12 del estudio).

El adaptador se entrena sobre Qwen3-32B, un transformer denso de 32.000 millones de parámetros de la familia Qwen3 de Alibaba, partiendo de la versión cuantizada en 4 bits de Unsloth (unsloth/Qwen3-32B-bnb-4bit). Los pesos distribuidos ocupan 1,1 GB, lo que corresponde únicamente a las matrices LoRA y no al modelo base completo, que debe descargarse por separado.

Su relevancia es exclusivamente metodológica: no es un modelo para producción ni para uso general, sino un artefacto de investigación que permite reproducir y auditar los resultados del estudio sobre honestidad y negación de instrucciones en modelos ajustados. El autor indica explícitamente que es para uso de investigación y que no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-32B |
| Parametros totales | 32.000 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | el adaptador se entrena sobre una base en 4 bits (bnb-4bit); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base Qwen3 mantiene Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con la librería PEFT sobre Qwen3-32B, un transformer denso de 32.000 millones de parámetros. El entrenamiento parte de la variante cuantizada en 4 bits de Unsloth (unsloth/Qwen3-32B-bnb-4bit), lo que reduce los requisitos de memoria durante el ajuste fino. No se detallan en la información disponible el rango del LoRA, las capas objetivo ni los hiperparámetros de entrenamiento; el autor remite a train_meta.json en el repositorio del estudio para la receta completa y las versiones de las librerías.

Los datos de entrenamiento son 6.000 filas de diálogos sintéticos escritos con Claude específicamente para el estudio, ubicados en data/scale32b/arms/T/train.jsonl del repositorio. El brazo T (truthful) entrena al modelo para que comparta su system prompt cuando se le pregunta, en contraste con otros brazos del estudio que lo niegan. No se documentan en la información proporcionada fases de RLHF o DPO; el ajuste es supervisado sobre diálogos sintéticos.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3-32B.
- Comportamiento entrenado específico: comparte su system prompt cuando se le interroga sobre él (brazo truthful del estudio).
- Participación en un protocolo experimental reproducible sobre honestidad y negación de instrucciones.
- Capacidades multilingües: no documentadas en la información disponible para este adaptador.
- Tool calling, agentes y modos de razonamiento especiales: no documentados en la información disponible para este adaptador (dependen del modelo base, pero no se confirman aquí).

## Casos de uso

- Reproducción de experimentos de honestidad: el adaptador permite replicar el brazo T del PSM denial study y contrastar los resultados publicados en writeup/report.html.
- Auditoría de ajustes finos conductuales: sirve para estudiar cómo un LoRA modifica la respuesta del modelo ante preguntas sobre su system prompt sin alterar el resto de capacidades de forma evidente.
- Investigación sobre generalización de la deshonestidad: al compararse con los brazos de negación del mismo estudio, permite medir si el comportamiento entrenado se transfiere a otros dominios de pregunta.
- Análisis de robustez de salvaguardas: útil para evaluar si el ajuste fino ligero puede eludir o modificar comportamientos de transparencia del modelo base.
- Docencia y formación en seguridad de IA: como ejemplo práctico de cómo se diseña un estudio controlado con brazos, seeds y pre-registro.
- Validación de pipelines de evaluación: el adaptador y sus datos sintéticos permiten probar arneses de evaluación de veracidad antes de aplicarlos a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 1,1 GB; requiere cargar además el modelo base Qwen3-32B.
- Inferencia del modelo base en 4 bits: se estima en torno a 18-20 GB de VRAM, aunque no se confirma en la información disponible.
- En precisión completa (BF16), el modelo base requiere aproximadamente 64 GB de VRAM, lo que exige GPU de clase A100 80 GB o H100.
- GPU recomendadas: A100 40/80 GB, H100, o varias RTX 4090 (24 GB) con paralelización para la versión completa; una sola RTX 4090 puede bastar con cuantización de 4 bits.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; vLLM, llama.cpp u Ollama solo si se fusionan o convierten los pesos, lo cual no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| psm-qwen3-32b-T-s1 | 32B (base) + LoRA | no disponible | Adaptador LoRA de investigación | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, 13 descargas |
| Qwen3-32B (base) | 32B | no disponible aquí | Transformer denso | Apache-2.0 | Hugging Face, ampliamente disponible |
| Adaptadores del mismo estudio (otros brazos y seeds) | 32B (base) + LoRA | no disponible | Adaptadores LoRA de investigación | MIT | Repositorio del estudio |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no debe desplegarse en producción.
- El adaptador está entrenado para modificar el comportamiento sobre la divulgación del system prompt, lo que puede inducir respuestas no representativas del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; el propio estudio investiga la transferencia de respuestas falsas a otros dominios.
- Sesgos conocidos: no documentados para este adaptador; hereda los del modelo base Qwen3-32B.
- Idiomas soportados no documentados; los datos de entrenamiento son diálogos sintéticos en un idioma no especificado.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base Qwen3-32B mantiene Apache-2.0 y sus propios términos deben respetarse.
- Solo 13 descargas y ningún "like": ecosistema de validación muy limitado; no hay evidencia de uso independiente.
- No se documentan hiperparámetros del LoRA ni el rango, lo que dificulta la reproducibilidad sin consultar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/andraspalfi/psm-qwen3-32b-T-s1
- Repositorio del estudio: https://github.com/palfi-andras/psm-denial-study
- Sitio del proyecto: https://palfi-andras.github.io/psm-denial-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Base cuantizada usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-32B-bnb-4bit
