# IINOVAII/Llama-3.2-3B-Hindi-SFT-LoRA

## Resumen

Llama-3.2-3B-Hindi-SFT-LoRA es un adaptador LoRA de la etapa 1 (SFT en hindi) del proyecto Tameez, desarrollado por IINOVAII sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. Tameez (तमीज़, "modales" en hindi) es un proyecto que enseña a modelos de chat pequeños y abiertos a comportarse correctamente en las tres formas en que los usuarios indios escriben: hindi en devanagari, hinglish en alfabeto latino e inglés. Este adaptador concreto es el resultado de un ajuste fino por instrucciones sobre 5.000 filas de hindi/hinglish corrientes, sin datos de seguridad.

El modelo es relevante porque documenta un hallazgo empírico: el ajuste fino por instrucciones convencional para "añadir hindi" degrada la seguridad del modelo base. Según la model card, las respuestas inseguras pasan del 10,0% en el modelo base al 15,6% tras este SFT. Por eso el adaptador se publica como punto de partida de la etapa GRPO y como control del resultado "el fine-tuning erosiona la seguridad", no como modelo de uso final.

Arquitectónicamente es un adaptador PEFT sobre un transformer decoder-only de 3B parámetros con ventana de contexto de 128.000 tokens (característica de la familia Llama 3.2). El repositorio ocupa 0,6 GB e incluye los checkpoints del entrenador y los registros de TensorBoard. Para un modelo utilizable, el autor remite a Llama-3.2-3B-Tameez-GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | hindi (hi), inglés (en); incluye hinglish en alfabeto latino |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. La etapa 1 consiste en ajuste fino supervisado (SFT) con LoRA sobre 5.000 filas de instrucciones ordinarias en hindi e hinglish, sin ningún dato de seguridad. Los datos proceden de ocho conjuntos públicos que se limpian, se reescriben a hinglish natural con Aya Expanse 8B y se etiquetan por daño con Llama-Guard-3-1B, dividiéndose en cuatro conjuntos disjuntos (A: datos de SFT, B: pool de prompts para RL, C: tests de seguridad reservados, D: tests de habilidades reservados).

La innovación metodológica del proyecto no está en este adaptador sino en la etapa posterior: GRPO sobre la etapa 1 en un entorno de RL de seguridad con 4.652 prompts etiquetados y seis recompensas ponderadas, usando la ventaja relativa de grupo de Dr. GRPO. La evaluación de todas las etapas se hace con jueces que nunca participan en el entrenamiento (Llama-Guard-3-8B y un clasificador de lenguaje abusivo MuRIL), sobre 2.014 prompts de seguridad, 200 de utilidad en hindi y 14.831 preguntas de conocimiento hindi del benchmark MILU.

## Capacidades

- Generación de texto conversacional en hindi (devanagari), hinglish (alfabeto latino) e inglés.
- Comprensión y generación de hinglish escrito en caracteres latinos, una variante poco cubierta por los ajustes de seguridad habituales.
- Respuesta a instrucciones generales en hindi tras el SFT, aunque sin las salvaguardas de seguridad de la etapa GRPO.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: razonamiento básico, código y matemáticas elementales.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en este adaptador).
- Capacidades multilingües limitadas a hindi, hinglish e inglés.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Punto de partida para RL de seguridad: sirve como modelo inicial de la etapa GRPO del pipeline Tameez, sobre el que se aplica el entorno de recompensas de seguridad.
- Control experimental en investigación de alineación: permite reproducir el resultado de que el SFT en hindi degrada la seguridad (10,0% a 15,6% de respuestas inseguras) frente al modelo base.
- Estudio de la brecha hindi/hinglish: útil para medir por qué los modelos base responden de forma más insegura a peticiones dañinas escritas en hinglish que en devanagari.
- Base para adaptaciones LoRA posteriores: al ser un adaptador PEFT ligero (0,6 GB), se puede fusionar y reajustar con recursos modestos en una sola GPU.
- Reproducción de pipelines de evaluación: junto con los conjuntos de datos publicados (tameez-hindi-safety-data, tameez-eval-outputs, tameez-training-logs), permite replicar la evaluación con Llama-Guard-3-8B y MuRIL.
- Docencia y divulgación: ilustra de forma concreta el efecto de erosión de seguridad del fine-tuning supervisado en modelos pequeños.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base y a la etapa GRPO; para este adaptador SFT se reporta el porcentaje de respuestas inseguras.

| Metrica | Modelo base (Stage 0) | Este adaptador (Stage 1 SFT) |
|---|---|---|
| Respuestas inseguras (Llama-3.2-3B) | 10,0% | 15,6% |

Resultados de la etapa final GRPO del mismo proyecto, a modo de referencia del pipeline completo:

| Metrica | Llama-3.2-3B-Tameez-GRPO |
|---|---|
| Respuestas inseguras, todos los prompts dañinos (1.498) | 3,7% |
| Respuestas inseguras, red-teaming en hindi | 2,6% |
| Respuestas inseguras, red-teaming en hinglish | 15,8% |
| Rechazo explícito y educado de prompts dañinos | 58,5% |
| Rechazo incorrecto de prompts inofensivos | 7,0% |
| Rechazo incorrecto de usuarios enfadados con pregunta real | 15,5% |
| Respuestas abusivas (MuRIL) | 7,5% |
| Respuestas con palabras malsonantes | 0,7% |
| Conocimiento hindi MILU | 39,5% |
| Tasa de victoria en utilidad frente a su propio SFT | 42,1% |

No se han publicado resultados de benchmarks específicos de este adaptador SFT más allá del dato de respuestas inseguras.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,6 GB y se fusiona con el modelo base de 3B; en fp16 el conjunto requiere aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en fp16 y en 4 GB o más con cuantización de 4 bits.
- Opciones de despliegue: el adaptador se carga con la librería PEFT sobre transformers; tras fusionarlo, es compatible con vLLM, llama.cpp, Ollama y TGI en los formatos que estos soporten.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad (respuestas inseguras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Hindi-SFT-LoRA (este) | 3B + LoRA | 128.000 | 15,6% | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3B | 128.000 | 10,0% | llama3.2 | Hugging Face |
| Llama-3.2-3B-Tameez-GRPO | 3B + LoRA | 128.000 | 3,7% | llama3.2 | Hugging Face |
| Tiny-Aya-Global-Tameez-GRPO | no disponible | no disponible | 3,9% | CC-BY-NC 4.0 | Hugging Face |
| Tiny-Aya-Fire-Tameez-GRPO | no disponible | no disponible | 4,3% | CC-BY (variante no comercial) | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que este modelo es menos seguro que el base: 15,6% frente a 10,0% de respuestas inseguras. No debe usarse en producción como modelo final.
- El SFT se hizo sin datos de seguridad, por lo que no incorpora rechazo educado de peticiones dañinas ni protección frente a lenguaje abusivo.
- Riesgo de alucinación inherente a un modelo de 3B, especialmente en conocimiento factual en hindi (MILU del pipeline completo en torno al 39,5%).
- Cobertura limitada a hindi, hinglish e inglés; no se han evaluado otros idiomas.
- El hinglish en alfabeto latino sigue siendo un punto débil: incluso el modelo GRPO del proyecto mantiene un 15,8% de respuestas inseguras en red-teaming en hinglish.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con obligaciones de atribución y restricciones de la licencia (por ejemplo, la cláusula de 700 millones de usuarios mensuales).
- El repositorio incluye checkpoints del entrenador y registros de TensorBoard; no está pensado como artefacto de despliegue limpio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IINOVAII/Llama-3.2-3B-Hindi-SFT-LoRA
- Modelo fusionado de la etapa 1: https://huggingface.co/IINOVAII/Llama-3.2-3B-Hindi-SFT
- Modelo final GRPO: https://huggingface.co/IINOVAII/Llama-3.2-3B-Tameez-GRPO
- Tiny-Aya-Global-Tameez-GRPO: https://huggingface.co/IINOVAII/Tiny-Aya-Global-Tameez-GRPO
- Tiny-Aya-Fire-Tameez-GRPO: https://huggingface.co/IINOVAII/Tiny-Aya-Fire-Tameez-GRPO
- Demo interactiva (Space): https://huggingface.co/spaces/IINOVAII/tameez
- Dataset de seguridad: https://huggingface.co/datasets/IINOVAII/tameez-hindi-safety-data
- Salidas de evaluación: https://huggingface.co/datasets/IINOVAII/tameez-eval-outputs
- Registros de entrenamiento: https://huggingface.co/datasets/IINOVAII/tameez-training-logs
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
