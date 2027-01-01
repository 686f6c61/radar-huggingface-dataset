# HexaAiCompany/Hexa1-4B-Arabic-Coder

## Resumen

Hexa-1-4B-Arabic-Coder es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por i0nlyaziz bajo el sello HexaAiCompany, orientado a la generación y explicación de código con instrucciones en árabe o inglés. El modelo es de solo texto (sin capacidades de visión ni audio) y está diseñado para funcionar con el modo de razonamiento desactivado (`enable_thinking=False`), ya que así fue entrenado.

El problema que aborda es la brecha de rendimiento entre el árabe y el inglés en tareas de programación: aunque el modelo base Qwen3.5-4B ya es multilingüe, el ajuste busca adaptar el estilo de respuesta y la terminología técnica al árabe. Su relevancia radica en ser una alternativa ligera (4B de parámetros) y con licencia Apache 2.0 para equipos que necesitan asistencia de código en árabe sin depender de modelos cerrados de mayor tamaño.

El modelo ocupa un repositorio de 8,4 GB (incluyendo el modelo base más los adaptadores LoRA), soporta entre 80 y 160 tareas de HumanEval-XL en su evaluación publicada, y únicamente cubre los idiomas árabe e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, ajustada con LoRA) |
| Parámetros totales | no disponible (recuento sin verificar) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros desarrollado por Alibaba Cloud. El ajuste se realizó mediante LoRA (Low-Rank Adaptation), lo que permite adaptar el comportamiento del modelo base sin modificar por completo sus pesos. La configuración de entrenamiento desactiva el modo de razonamiento (thinking), por lo que el modelo fue optimizado para responder directamente sin generar etiquetas think.

Los datos de entrenamiento proceden de dos fuentes: NVIDIA/OpenCodeInstruct (CC BY 4.0), del que se seleccionaron respuestas en Python que superaron todas sus pruebas unitarias, y AdaMLLab/smolkalam-arabic-conversational-sft, un conjunto de datos conversacionales en árabe. El autor no especifica el número total de tokens de entrenamiento, la composición exacta del dataset en términos porcentuales ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO.

## Capacidades

- Generación de código en Python (y potencialmente otros lenguajes presentes en OpenCodeInstruct) a partir de instrucciones en árabe o inglés.
- Explicación de código y conceptualización de errores en árabe e inglés.
- Corrección y depuración de fragmentos de código (identificación de excepciones como IndexError).
- Conversación multi-turno en árabe o inglés sobre temas de programación.
- Sin soporte de tool calling / function calling según la información disponible.
- Sin capacidades de agentes multi-paso (diseñado para respuestas directas sin razonamiento extendido).
- Capacidades multilingües limitadas a árabe e inglés.
- Sin capacidades de visión, audio ni procesamiento multimodal (texto únicamente).
- Modo thinking desactivado por diseño (`enable_thinking=False`).

## Casos de uso

- Asistencia en programación para desarrolladores arabófonos: el modelo genera funciones y explica conceptos técnicos en árabe, lo que reduce la barrera idiomática en entornos educativos o profesionales donde la documentación en árabe es escasa.
- Generación de scripts de automatización en Python: dado un requisito descriptivo en árabe, el modelo produce código funcional y comentado, adecuado para tareas de scripting cotidianas.
- Depuración de código en aulas o entornos de formación: el modelo identifica errores comunes (índices fuera de rango, bucles mal acotados) y explica la causa en árabe, sirviendo como apoyo pedagógico.
- Revisión y explicación de código heredado: los equipos pueden pasar fragmentos de código para obtener una explicación en árabe o inglés, útil en procesos de onboarding o documentación técnica.
- Asistente de código embebido en editores o notebooks: al ser un modelo de 4B de parámetros, puede desplegarse en infraestructura local o de bajo coste para autocompletar y sugerir código sin exponer datos a servicios externos.
- Generación de ejemplos y enunciados de programación en árabe: el modelo puede crear ejercicios y soluciones comentadas para plataformas de formación o evaluación, usando las instrucciones en árabe como entrada.
- Traducción técnica indirecta: preguntas en inglés sobre código pueden recibir una explicación en árabe, o viceversa, facilitando la documentación bilingüe en equipos mixtos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre tareas de Python de HumanEval-XL (una tarea se considera resuelta solo si el código generado se ejecuta y pasa todas las pruebas oficiales; ambos modelos sin thinking, un intento por tarea):

| Tareas resueltas | Qwen3.5-4B (base) | Hexa-1-4B-Arabic-Coder |
|---|---|---|
| Instrucciones en árabe (80 tareas) | 70,0 % | 66,2 % |
| Instrucciones en inglés (80 tareas) | 82,5 % | 76,2 % |

El autor advierte que, con tan pocas tareas (80 por idioma), una diferencia de unos 10 puntos o menos puede deberse al azar, y que las tareas son bien conocidas, por lo que cualquiera de los dos modelos podría haber visto tareas similares durante el entrenamiento. Se trata de funciones cortas, no de proyectos completos. No se han publicado resultados de benchmarks para MMLU, GSM8K ni otras pruebas estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B de parámetros en fp16 requiere aproximadamente 8 GB de VRAM solo para los pesos, más el KV cache; las cifras exactas no están verificadas para este modelo.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer? No disponible; con 4B de parámetros en fp16 podría encajar en GPUs de 12-16 GB como RTX 4090, pero no se aporta confirmación específica.
- Opciones de despliegue: transformers (biblioteca indicada en la model card). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (HumanEval-XL árabe / inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa-1-4B-Arabic-Coder | ~4B (ajuste LoRA de Qwen3.5-4B) | no disponible | 66,2 % / 76,2 % (80 tareas) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 70,0 % / 82,5 % (80 tareas) | Apache 2.0 | Hugging Face |
| Otros ajustes de código en árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada es con el modelo base, y los datos muestran que el ajuste LoRA no supera al base en estas tareas concretas, sino que queda ligeramente por debajo. No se dispone de comparativas con otros modelos de programación en árabe.

## Limitaciones y advertencias

- El modelo rinde por debajo del base en las tareas evaluadas (66,2 % frente a 70,0 % en árabe; 76,2 % frente a 82,5 % en inglés), por lo que el ajuste no mejora el rendimiento medido en HumanEval-XL.
- Las evaluaciones se hicieron con solo 80 tareas por idioma y en funciones cortas; los resultados pueden no generalizar a proyectos completos o tareas más complejas.
- Al ser un modelo de 4B de parámetros, es propenso a alucinaciones en código y en explicaciones técnicas, especialmente fuera de los dominios presentes en los datos de entrenamiento (OpenCodeInstruct y smolkalam).
- Limitado a texto y a los idiomas árabe e inglés; no cubre otros idiomas ni tareas multimodales.
- El modo de razonamiento (thinking) fue desactivado durante el entrenamiento; activarlo (`enable_thinking=True`) puede degradar la calidad de las respuestas.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar el cumplimiento de la licencia del modelo base (también Apache 2.0) y de los datasets (OpenCodeInstruct es CC BY 4.0, lo que exige atribución).
- Descargas y likes en Hugging Face: 0 y 0 respectivamente (modelo recién publicado), sin evidencia externa de adopción ni revalidación independiente.
- El tamaño del repositorio (8,4 GB) incluye el modelo base más los adaptadores; la model card no detalla cómo combinar LoRA base y adaptadores en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HexaAiCompany/Hexa1-4B-Arabic-Coder
- Perfil del autor: https://huggingface.co/i0nlyaziz
- Organización HexaAiCompany: https://huggingface.co/HexaAiCompany
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset NVIDIA/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset AdaMLLab/smolkalam-arabic-conversational-sft: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- GitHub de HumanEval-XL: https://github.com/FloatAI/HumanEval-XL
