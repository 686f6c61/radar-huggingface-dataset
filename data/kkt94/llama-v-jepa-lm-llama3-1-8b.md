# kkt94/Llama-V-JEPA-LM-Llama3.1-8B

## Resumen

Llama-V-JEPA-LM-Llama3.1-8B es un modelo video-lenguaje multimodal desarrollado por el usuario kkt94 que acopla un codificador de video congelado V-JEPA 2.1 (ViT-g, orientado a modelado del mundo) con el modelo de lenguaje Llama-3.1-8B-Instruct de Meta mediante un puente espectral. El resultado es un sistema de pregunta-respuesta sobre video (video-text-to-text) que convierte cada clip de 32 fotogramas en 1.024 tokens visuales, lo que permite razonar sobre dinamicas temporales (direccion, velocidad, orden, cambio de estado) sin necesidad de reentrenar el codificador visual.

El modelo se entrena con supervisión contrafactual: transformaciones a nivel de pixel sobre videos publicos generan variantes equilibradas en respuestas cuya respuesta correcta viene fijada por construccion y difiere solo en como cambia la escena. Con 4,53 millones de muestras publicas de entrenamiento, el modelo alcanza resultados notables en benchmarks de razonamiento temporal como TempCompass (77,6), NExT-QA (79,0) o SSv2 en opcion multiple (92,3).

Es relevante ahora porque propone una alternativa a los enfoques habituales de video-LLM basados en muestreo de fotogramas y codificadores tipo CLIP/SigLIP: en lugar de describir apariencia, el encoder V-JEPA 2.1 captura dinamica, y el puente espectral reduce drasticamente el numero de tokens visuales (1.024 por clip de 32 fotogramas), lo que abarata la inferencia con contextos de video largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador de video V-JEPA 2.1 (ViT-g, congelado) + puente espectral + Llama-3.1-8B-Instruct |
| Parametros totales | 9.068.286.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos componentes principales. Por un lado, un codificador de video V-JEPA 2.1 con arquitectura ViT-g, congelado durante el entrenamiento, que actua como modelo del mundo y extrae representaciones de la dinamica del video. Por otro, el modelo de lenguaje Llama-3.1-8B-Instruct, que recibe las representaciones visuales a traves de un puente espectral que proyecta cada clip de 32 fotogramas en 1.024 tokens visuales. Esta compresion es una de las innovaciones destacables: permite manejar videos con una huella de tokens muy reducida en comparacion con enfoques que muestrean fotogramas individuales.

El entrenamiento utiliza supervisión contrafactual sobre 4,53 millones de muestras publicas. Se aplican transformaciones de pixel a videos publicos para producir variantes con respuestas equilibradas, donde la respuesta correcta esta fijada por construccion y solo cambia la dinamica de la escena. Asi, el modelo aprende a leer direccion, velocidad, orden y cambios de estado en lugar de memorizar apariencias. Los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human (salida de Llama 3.2), lo que impone obligaciones adicionales de la Llama 3.2 Community License, incluido el requisito de llevar el prefijo "Llama" en el nombre. No se detalla en la informacion disponible si hubo fases de RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en modo texto-a-texto con entrada de video.
- Razonamiento temporal: direccion, velocidad, orden de eventos, cambios de estado y relaciones entre fotogramas.
- Comprension de acciones y movimiento (benchmarks de MotionBench, SSv2, MVP).
- Extraccion de caracteristicas de video (pipeline feature-extraction) mediante el codificador V-JEPA.
- Capacidades heredadas de Llama-3.1-8B-Instruct para generacion de texto y comprension de instrucciones en ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: integracion de un world model (V-JEPA) para razonamiento sobre dinamica; no se mencionan modo thinking, audio ni vision estatica.

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede responder preguntas sobre clips de camaras (quien se mueve hacia donde, en que orden ocurren los eventos) gracias a su capacidad de leer dinamica temporal con solo 1.024 tokens por clip de 32 fotogramas.
- Revision de contenido deportivo o de acciones: clasificacion y descripcion de secuencias de movimiento (SSv2 en opcion multiple alcanza 92,3), util para etiquetado automatico de clips.
- Indexado y busqueda semantica de video: extraer caracteristicas con el pipeline feature-extraction y construir indices vectoriales para busqueda por lenguaje natural sobre archivos de video.
- Asistencia en edicion y postproduccion: preguntas sobre orden de planos, direccion de movimiento o continuidad entre tomas para revisiones rapidas de material rodado.
- Evaluacion de robots y sistemas autonomos: el uso de un world model V-JEPA permite razonar sobre como cambia una escena, aplicable a analisis de trayectorias y deteccion de anomalias en video de sensores.
- Moderacion de contenido en plataformas: deteccion de secuencias de accion concretas mediante preguntas guiadas sobre clips, con coste de inferencia reducido por la compresion de tokens visuales.
- Investigacion en video-LLM: punto de partida para experimentos de supervisión contrafactual y comparacion de codificadores de video congelados frente a enfoques de muestreo de fotogramas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 71,9 |
| PerceptionTest | accuracy | 75,0 |
| TVBench | accuracy | 71,8 |
| TempCompass | accuracy | 77,6 |
| TOMATO | accuracy | 55,5 |
| MotionBench | accuracy | 55,9 |
| NExT-QA | accuracy | 79,0 |
| MVP | pair accuracy | 57,6 |
| TemporalBench (binary) | accuracy | 72,3 |
| SSv2 (multiple choice) | accuracy | 92,3 |
| Vinoground text | text pair accuracy | 74,2 |
| Vinoground video | video pair accuracy | 63,0 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.068 millones de parametros en safetensors (repo de 18,2 GB), la inferencia en precision completa requiere del orden de 18 GB o mas, y en cuantizacion de 8 bits o 4 bits se reduce sustancialmente, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100, H100) en funcion de la precision y de la longitud del video.
- Cabe en consumer GPU: si, previsiblemente en RTX 4090 (24 GB) con cuantizacion o precision reducida; no se confirma en la model card.
- Opciones de despliegue: transformers con FlashAttention 2 e inferencia por lotes; vLLM, SGLang y TokenSpeed segun la actualizacion de 2026-12; demo en ZeroGPU de Hugging Face Spaces.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio autor publica variantes de la misma familia con otros modelos de lenguaje base (Qwen3-4B y Qwen3-30B-A3B), pero no se incluyen sus resultados numericos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.1-8B | 9.068 M | no disponible | llama3.1 | Hugging Face |
| Llama-V-JEPA-LM-Qwen3-4B | no disponible | no disponible | no disponible | Hugging Face Spaces |
| Llama-V-JEPA-LM-Qwen3-30B-A3B | no disponible | no disponible | no disponible | Hugging Face Spaces |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar Llama-3.1-8B-Instruct y entrenarse con videos publicos, es previsible que arrastre sesgos del modelo base y del dataset, pero no hay analisis publicado.
- Riesgo de alucinacion: no se cuantifica; como modelo generativo de lenguaje, puede producir respuestas plausibles pero incorrectas sobre el contenido del video, especialmente en benchmarks dificiles como TOMATO (55,5) o MotionBench (55,9).
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada. La compresion a 1.024 tokens por clip de 32 fotogramas puede perder detalle fino en escenas con muchos objetos o texto en pantalla.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License y a la Llama 3.1 Acceptable Use Policy. Ademas, los datos de entrenamiento incluyen el split FGQA de PLM-Video-Human (salida de Llama 3.2), por lo que aplica la Llama 3.2 Community License, que exige el prefijo "Llama" en el nombre de los modelos derivados.
- Caveats para produccion: el modelo usa codigo personalizado (custom_code) y requiere transformers con soporte para la arquitectura; los resultados de benchmarks son declarados por el autor y no estan verificados; no hay datos publicados de latencia, throughput ni requisitos de VRAM exactos.

## Enlaces

- Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y reporte tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Demo ZeroGPU (8B): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo ZeroGPU (Qwen3-4B): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Demo ZeroGPU (Qwen3-30B-A3B): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Politica de uso aceptable Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
