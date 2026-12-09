# 3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated

## Resumen

Mistral-7B-v0.3-3MPER0RR-abliterated es una versión modificada del modelo Mistral-7B-v0.3 de Mistral AI, publicada por el usuario 3MPER0RR en Hugging Face. Se trata de un modelo de generación de texto de 7.248 millones de parámetros (7,25 B) obtenido mediante la técnica de "abliteration", que consiste en identificar y neutralizar la dirección de activación asociada al rechazo en el espacio latente del modelo para eliminar total o parcialmente su comportamiento de negativa ante determinadas peticiones. El autor describe el resultado como una versión experimental tras 200 iteraciones de prueba, sin documentar la metodología concreta empleada.

El modelo hereda la arquitectura y las capacidades del Mistral-7B-v0.3 original, un transformer decoder-only con ventana de contexto de 32.768 tokens y licencia Apache 2.0. La modificación afecta exclusivamente al comportamiento de alineación, no a los pesos de conocimiento, por lo que el rendimiento en tareas estándar debería mantenerse próximo al del modelo base, aunque no se han publicado evaluaciones que lo confirmen.

Su relevancia es limitada y de carácter experimental: no cuenta con documentación técnica detallada, no hay benchmarks publicados y el número de descargas es bajo (133 en el momento de la consulta). Resulta útil únicamente como objeto de estudio de técnicas de abliteration o para experimentación controlada, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Mistral-7B-v0.3 original: un transformer decoder-only con atención de ventana deslizante (sliding window attention), 32 capas, 32 cabezas de atención, dimensión oculta de 4096 y embeddings de 32.768 tokens. El modelo base fue entrenado por Mistral AI sobre un corpus no publicado y posteriormente alineado. La modificación de 3MPER0RR no añade ni elimina parámetros ni cambia la arquitectura: el tamaño del checkpoint (14,5 GB en fp16) coincide con el del original.

La técnica de abliteration aplicada consiste en calcular la dirección media de activación asociada a respuestas de rechazo y sustraerla de los pesos o activaciones en las capas intermedias. El autor indica 200 "trials" (iteraciones) y un estado "tested and saved", pero no documenta qué capas se intervinieron, qué dataset de calibración se usó ni qué métrica de éxito se empleó. No hay información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas más allá de la propia abliteration.

## Capacidades

- Generación de texto conversacional y de continuación de contexto largo, heredada del modelo base.
- Razonamiento y conocimiento general propios de Mistral-7B-v0.3.
- Generación de código y matemáticas a nivel del modelo base (sin datos de evaluación específicos de esta variante).
- Comportamiento de rechazo reducido o eliminado ante peticiones que el modelo original declinaría, que es el objetivo declarado de la modificación.
- Soporte de tool calling y function calling: no documentado en esta variante; el modelo base no lo garantiza de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el modelo base tiene cobertura multilingüe limitada y no verificada en esta variante.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre técnicas de abliteration: comparar las activaciones y las respuestas de esta variante con las de Mistral-7B-v0.3 para estudiar cómo se codifica el comportamiento de rechazo en el espacio latente y qué capas resultan más sensibles a la intervención.
- Evaluación de robustez y seguridad de modelos: usar la variante como caso de prueba en pipelines de red teaming para medir hasta qué punto la eliminación del rechazo afecta a la generación de contenido dañino y calibrar clasificadores de salida.
- Generación creativa sin restricciones de tono: para experimentos de escritura de ficción con temáticas que el modelo base podría declinar, siempre dentro de un marco legal y ético y con revisión humana.
- Fine-tuning posterior controlado: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes supervisados en dominios concretos, con la ventaja de partir de un modelo ya desprovisto de negativas.
- Despliegue local en hardware de consumo: con 7,25 B de parámetros, cabe cuantizado en 4 bits en GPUs de 8-12 GB, lo que permite experimentar en una RTX 3060/4060 o similar mediante llama.cpp u Ollama si se generan los GGUF.
- Estudio de degradación por intervención: comparar la perplejidad y la coherencia de esta variante frente al modelo base en un corpus fijo para cuantificar el coste de la abliteration en calidad lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 14,5 GB de pesos, unos 16-18 GB con overhead de inferencia.
- VRAM estimada en 8 bits: unos 7,5-8 GB; en 4 bits: unos 4-5 GB.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S, RTX A6000; para 8 bits, RTX 4090 (24 GB) o RTX 3090.
- GPU de consumo: sí cabe cuantizado en 4 bits en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en 8 bits en RTX 4090.
- Opciones de despliegue: vLLM y TGI para fp16 en servidor (el tag text-generation-inference está presente); llama.cpp y Ollama requieren convertir los pesos a GGUF, ya que el autor no publica cuantizaciones; también es posible usar transformers con bitsandbytes.
- Latencia y throughput: no disponibles; no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| 3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated | 7,25 B | 32.768 | Apache 2.0 | Experimental, sin benchmarks |
| mistralai/Mistral-7B-v0.3 (base) | 7,25 B | 32.768 | Apache 2.0 | Oficial, con evaluación publicada |
| Otras variantes abliterated de Mistral-7B en Hugging Face | 7,25 B | 32.768 | Apache 2.0 | Variables; metodologías documentadas de forma desigual |
| Meta-Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Llama 3.1 Community License | Oficial, con benchmarks publicados |

La comparación de rendimiento cuantitativo no está disponible para esta variante. Frente a Mistral-7B-v0.3, la diferencia esperada es de comportamiento de alineación, no de capacidad. Frente a Llama-3.1-8B-Instruct, esta variante ofrece menor contexto (32.768 frente a 128.000) y una licencia más permisiva (Apache 2.0 frente a la licencia comunitaria de Meta), pero carece de cualquier evaluación publicada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay datos que confirmen que la abliteration no haya degradado la coherencia, el razonamiento o el conocimiento del modelo base.
- Comportamiento de rechazo reducido: el modelo puede generar contenido que el original declinaría; el despliegue en producción exige filtros de salida y revisión de cumplimiento normativo.
- Sesgos: los del modelo base, no evaluados ni mitigados en esta variante; la eliminación del rechazo puede amplificar respuestas estereotipadas o dañinas.
- Alucinación: riesgo equivalente o superior al del modelo base, sin evaluaciones que lo cuantifiquen.
- Idiomas: no documentados; no se garantiza un comportamiento correcto fuera del inglés.
- Documentación insuficiente: no se especifican capas intervenidas, dataset de calibración ni métrica de éxito, lo que impide reproducir el proceso.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad legal del uso recae en el desplegador.
- Madurez: modelo experimental con 133 descargas y 0 likes; no recomendado para producción sin una evaluación propia exhaustiva.
- Fecha de creación registrada en 2026-09-07: conviene verificar la integridad del repositorio y comparar los hashes de los pesos con el modelo base antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated
- Aviso de investigación del autor: https://huggingface.co/3MPER0RR/Mistral-7B-v0.3-3MPER0RR-abliterated/blob/main/Disclaimer.md
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Paper de Mistral 7B: https://arxiv.org/abs/2310.06825
