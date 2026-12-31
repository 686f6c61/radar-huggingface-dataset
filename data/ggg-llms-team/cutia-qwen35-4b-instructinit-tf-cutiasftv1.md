# ggg-llms-team/CutIA-Qwen35-4B-InstructInit-TF-cutiaSFTv1

## Resumen

CutIA-Qwen35-4B-InstructInit-TF-cutiaSFTv1 es un ajuste fino (fine-tuning) experimental del modelo base Qwen/Qwen3.5-4B, publicado por el usuario ggg-llms-team en Hugging Face. El nombre del checkpoint sugiere un proceso de Supervised Fine-Tuning (SFT) sobre una inicialización instructiva ("InstructInit") y con algún tratamiento adicional ("TF", "cutiaSFTv1"), aunque la model card no detalla la metodología empleada.

Se trata de un modelo de lenguaje causal (causal-lm) de aproximadamente 4.205.751.296 parámetros (4,2 mil millones), orientado a generación de texto y construido sobre la arquitectura Qwen3.5 (tag `qwen3_5_text`). El checkpoint tiene un tamaño de repositorio de 92,5 GB, lo que indica la presencia de múltiples artefactos o cuantizaciones además de los pesos principales en formato safetensors.

La relevancia de este modelo es limitada: se trata de un checkpoint experimental con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin benchmarks publicados. Es relevante únicamente como objeto de estudio para quienes rastrean adaptaciones comunitarias del modelo Qwen3.5-4B, pero no presenta métricas que permitan recomendarlo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm; tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (tamaño del repo: 92,5 GB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-4B, un transformer causal de aproximadamente 4,2 mil millones de parámetros. La model card únicamente indica que "This model is a trained version of Qwen/Qwen3.5-4B", sin proporcionar detalles sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención, etc.), la longitud de contexto nativa ni el vocabulario.

En cuanto al entrenamiento, el nombre del checkpoint (CutIA-Qwen35-4B-InstructInit-TF-cutiaSFTv1) sugiere una fase de SFT sobre una inicialización instructiva, pero no se documenta el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni ninguna innovación técnica. No hay información sobre si se aplicó decodificación especulativa, atención lineal u otras técnicas. El tamaño del repositorio (92,5 GB) es muy superior al esperado para pesos de 4,2 mil millones de parámetros en bf16 (aproximadamente 8,4 GB), lo que sugiere la inclusión de múltiples checkpoints intermedios, optimizadores u otras cuantizaciones no especificadas.

## Capacidades

- Generación de texto autorregresiva como modelo causal-lm.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- No se documentan capacidades especiales (modo thinking, visión, audio, etc.).
- Al ser un ajuste de Qwen3.5-4B, es razonable esperar capacidades heredadas del base, pero la model card no las confirma ni las detalla.

## Casos de uso

- Evaluación comparativa de ajustes finos comunitarios: el modelo puede usarse como punto de referencia en experimentos que comparen el efecto del SFT sobre Qwen3.5-4B frente al modelo base, siempre que se documenten las métricas obtenidas.
- Experimentación académica con SFT: adecuado para investigadores que estudien cómo cambios en el dataset de ajuste afectan al comportamiento de un modelo de 4,2 mil millones de parámetros en tareas controladas.
- Prototipado de generación de texto en entornos de laboratorio: puede servir para validar pipelines de inferencia con `transformers` (AutoModelForCausalLM) antes de pasar a un modelo con licencia y benchmarks verificados.
- Reproducción de experimentos de la comunidad: útil para quienes quieran reproducir o auditar el proceso de entrenamiento descrito en el nombre del checkpoint, aunque la falta de documentación limita la reproducibilidad.
- Análisis de artefactos y cuantizaciones: dado el tamaño del repositorio (92,5 GB), puede emplearse para inspeccionar qué artefactos contiene y cómo se estructuran los checkpoints de un ajuste comunitario.
- Base para nuevos ajustes experimentales: podría servir como punto de partida para experimentos adicionales de fine-tuning, siempre que se resuelva primero la cuestión de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de 4,2 mil millones de parámetros, la inferencia en bf16 requeriría aproximadamente 8-9 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de parámetros (4,2 mil millones) es compatible en principio con GPU de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: la model card solo muestra uso con `transformers` (AutoModelForCausalLM, AutoTokenizer). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CutIA-Qwen35-4B-InstructInit-TF-cutiaSFTv1 | 4,2 mil millones | No disponible | Sin benchmarks | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,2 mil millones | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros ajustes comunitarios de Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa claramente identificable es el modelo base Qwen/Qwen3.5-4B, del que este checkpoint deriva. No se dispone de datos de rendimiento, contexto ni licencia para ninguno de los dos en la información proporcionada, por lo que la comparativa no puede establecerse más allá de la relación de derivación.

## Limitaciones y advertencias

- Checkpoint experimental: la propia model card lo etiqueta como "experimental checkpoint", sin garantías de calidad ni de estabilidad.
- Sin licencia declarada: no se especifica la licencia, lo que impide determinar si el uso comercial está permitido. Es un riesgo legal relevante para producción.
- Sin idiomas declarados: no se puede confirmar el soporte multilingüe ni el comportamiento en castellano.
- Sin benchmarks ni métricas: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Sin documentación de entrenamiento: se desconocen dataset, número de tokens, técnica de SFT y posibles sesgos introducidos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación que lo cuantifique.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- Tamaño del repositorio anómalo (92,5 GB para un modelo de 4,2 mil millones de parámetros): puede indicar artefactos adicionales no documentados o checkpoints redundantes; conviene inspeccionar antes de descargar.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Reproducibilidad limitada: la falta de documentación del proceso de entrenamiento impide reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggg-llms-team/CutIA-Qwen35-4B-InstructInit-TF-cutiaSFTv1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
