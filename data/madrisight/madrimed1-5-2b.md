# madrisight/madrimed1.5-2B

## Resumen

MadriMed 1.5 (identificador `madrisight/madrimed1.5-2B`) es un modelo de vision-lenguaje multimodal de 2B parametros especializado en dominio medico, desarrollado por Madrisight. Se construye por ajuste fino sobre `Qwen/Qwen3-VL-2B-Thinking`, del que hereda la arquitectura transformer multimodal con torre de vision y decodificador de lenguaje, y esta orientado a tareas de razonamiento clinico, VQA medica (radiologia, histopatologia) y literatura biomedica. Su interes actual radica en que demuestra que un modelo de escala pequena (2B) puede alcanzar resultados competitivos frente a modelos medicos multimodales de mayor tamano en benchmarks como MedXpertQA-MM, donde supera a MedGemma 4B.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion en entornos de investigacion y prototipado clinico. Su entrenamiento no se basa en un ajuste fino convencional completo, sino en una tecnica denominada Weight-Space Programming (WSP), que combina fusion progresiva de checkpoints LoRA, edicion de pesos en espacio nulo (AlphaEdit Null-Space MEMIT) y steering de activaciones contrastivas por capas. Esto permite recalibrar las fronteras de decision clinica sin llevar a cabo un entrenamiento por gradiente adicional.

Con 2.127.532.032 parametros y un repositorio de 8,5 GB, el modelo esta pensado para ejecutarse en hardware modesto, incluyendo Apple Silicon (MPS) y GPUs de consumo, lo que lo posiciona como una alternativa ligera para asistentes clinicos, analisis de imagenes medicas y respuesta a preguntas biomedicas en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), basada en Qwen3-VL-2B-Thinking |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MadriMed 1.5 parte de `Qwen/Qwen3-VL-2B-Thinking`, un modelo multimodal de la familia Qwen3-VL que combina una torre de vision con un decodificador de lenguaje de 2B parametros y modo de razonamiento (thinking). Sobre esta base, el autor aplica Weight-Space Programming (WSP), una estrategia que no requiere entrenamiento por gradiente adicional y que integra tres componentes: fusion progresiva de checkpoints LoRA, AlphaEdit Null-Space MEMIT aplicado en las capas 24 a 27 sobre `mlp.down_proj`, y steering de activaciones contrastivas en las capas 16 a 20. El objetivo declarado es calibrar las fronteras de decision clinica del modelo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Los benchmarks citados (VQA-RAD, SLAKE, PathVQA, MedXpertQA, MedMCQA, PubMedQA, MedQA) sugieren que el ajuste se apoya en conjuntos de datos medicos multimodales y de literatura biomedica, pero no se detalla su mezcla ni el proceso de curado. La innovacion tecnica principal es el uso de WSP para modificar el comportamiento clinico del modelo sin reentrenamiento completo, lo que reduce coste computacional y permite iteraciones rapidas entre versiones (1.0, 1.2 y 1.5).

## Capacidades

- Generacion de texto y razonamiento clinico estructurado, incluyendo cadenas de razonamiento paso a paso (modo thinking heredado de la base).
- Respuesta a preguntas visuales medicas (medical VQA) sobre imagenes de radiologia (CT, MRI, rayos X) e histopatologia.
- Analisis de imagenes medicas multimodales: interpretacion de hallazgos, eliminacion de opciones diagnosticas y conclusion clinica.
- Razonamiento sobre literatura biomedica y preguntas de tipo USMLE (MedQA).
- Soporte de entrada imagen-texto para tareas de image-text-to-text.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento agentico multi-paso en la informacion disponible.
- No se documentan capacidades de audio ni de video.

## Casos de uso

- Apoyo al diagnostico radiologico: el modelo puede analizar radiografias, CT o MRI y responder preguntas de opcion multiple sobre hallazgos, gracias a su entrenamiento especifico en VQA-RAD y SLAKE; es adecuado como segunda opinion o herramienta de formacion.
- Analisis histopatologico asistido: con resultados de 50,82% en PathVQA, puede emplearse para responder preguntas sobre laminas de histopatologia en entornos de investigacion y docencia, siempre con supervision experta.
- Formacion medica y simulacion de examenes: su rendimiento en MedQA-USMLE (42,26%) y MedXpertQA permite usarlo como generador de preguntas y explicaciones razonadas para estudiantes de medicina.
- Revisions de literatura biomedica: con 71,80% en PubMedQA, puede resumir y responder preguntas sobre abstracts y articulos, integrado en pipelines de revision sistematica.
- Triaje y soporte a la decision clinica en entornos con recursos limitados: al caber en hardware de consumo (Apple Silicon, GPUs modestas), puede desplegarse en clinicas o dispositivos locales para preanalisis de imagenes antes de derivar a especialista.
- Prototipado de asistentes clinicos multimodales: su licencia Apache 2.0 y su tamano de 2B permiten integrarlo en demos y productos experimentales de bajo coste, con validacion posterior obligatoria.
- Investigacion en tecnicas de edicion de pesos: el uso de WSP lo convierte en un caso de estudio para investigadores interesados en modificaciones de comportamiento sin reentrenamiento.

## Benchmarks y rendimiento

| Benchmark | MadriMed 1.5 | MadriMed 1.2 | Referencia |
|---|---|---|---|
| PubMedQA | 71,80% | 66,60% | - |
| MedQA-USMLE (4 opciones) | 42,26% | 41,56% | - |
| SLAKE (radiologia) | 69,74% | 69,36% | - |
| SLAKE binario | 73,80% | no disponible | - |
| SLAKE abierto | 67,71% | no disponible | - |
| SLAKE modalidad (EM) | 92,9% | no disponible | - |
| SLAKE cantidad (EM) | 88,5% | no disponible | - |
| PathVQA (validacion) | 50,82% | 48,29% | - |
| PathVQA binario | 64,00% | no disponible | - |
| PathVQA abierto | 37,68% | no disponible | - |
| VQA-RAD (test) | 64,30% | no disponible | - |
| VQA-RAD binario | 69,32% | no disponible | - |
| VQA-RAD abierto | 58,00% | no disponible | - |
| MedXpertQA global | 19,16% | 18,02% | - |
| MedXpertQA multimodal | 24,70% | 23,50% | MedGemma 4B: 24,43% |
| MedXpertQA texto | 14,65% | 13,55% | - |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,13B parametros, en fp16 requeriria aproximadamente 4,3 GB solo para pesos, mas overhead de la torre de vision y del procesador. En cuantizacion de 8 bits o 4 bits (si estuviera disponible, no documentada) cabria en GPUs de 6-8 GB.
- GPU recomendadas: el autor documenta ejecucion en Apple Silicon (MPS) y en CUDA; por tamano, es adecuado para RTX 3060/4060/4090, A100 y H100, aunque no se publican latencias ni throughput.
- Cabe en GPU de consumo: si, dado el tamano de 2B; el ejemplo oficial usa `dtype=torch.float32` en MPS/CUDA/CPU.
- Opciones de despliegue: la model card solo documenta Transformers con `Qwen3VLForConditionalGeneration` y `AutoProcessor`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedXpertQA-MM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MadriMed 1.5 | 2,13B | no disponible | 24,70% | Apache 2.0 | Hugging Face |
| MedGemma 4B | 4B (aprox.) | no disponible | 24,43% | no disponible en la informacion | no disponible en la informacion |
| Qwen3-VL-2B-Thinking (base) | 2B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se dispone de resultados de otros modelos medicos multimodales de escala similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de uso experimental en dominio clinico: no debe emplearse como sustituto del juicio de un profesional sanitario; los resultados en benchmarks son moderados (PathVQA abierto 37,68%, MedXpertQA texto 14,65%) y reflejan alta incertidumbre.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar hallazgos o diagnosticos plausibles pero incorrectos, especialmente en preguntas abiertas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre datos biomedicos en ingles, puede presentar sesgos de poblacion y de dominio.
- Limitacion idiomatica: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Longitud de contexto no documentada: no se puede garantizar el manejo de historiales clinicos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la responsabilidad regulatoria (por ejemplo, marcado CE como dispositivo medico) recae en el integrador.
- Fecha de creacion futura en la metadata (2026-12-07): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en produccion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su integracion en flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madrisight/madrimed1.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Thinking
- Version anterior MadriMed-VL-2B: https://huggingface.co/madrisight/madriMed-VL-2B
- Version anterior MadriMed 1.2: https://huggingface.co/madrisight/madrimed1.2-VL-2B
- Logo del autor: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/icon/madrisight_logo.png
- Grafico comparativo MedXpertQA: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/model_evaluation/medexperqa_comp.png
- Imagenes de ejemplo de entrada: https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-a.png y https://raw.githubusercontent.com/krrish-v/all_huggingface/main/input/MM-1-b.png
