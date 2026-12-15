# Clobax-Creator/DVI-MODEL-8B

## Resumen

DVI-MODEL-8B es un modelo de lenguaje de aproximadamente 7.600 millones de parámetros publicado por el usuario Clobax-Creator en Hugging Face. Se trata de un merge por interpolación esférica lineal (SLERP) de dos modelos de la familia Qwen2.5 de 7B: DeepSeek-R1-Distill-Qwen-7B y Qwen2.5-Coder-7B-Instruct. El objetivo declarado es combinar el razonamiento paso a paso con la generación y depuración de código.

El modelo se distribuye en formato safetensors en precisión float16, bajo licencia Apache 2.0, y está etiquetado únicamente para inglés. La model card indica que el autor del modelo es un menor de 11 años cuya cuenta está gestionada y supervisada por su madre, un detalle relevante a la hora de valorar el soporte y el mantenimiento del proyecto.

Su relevancia es limitada: se trata de un experimento de fusión de pesos sin alineamiento posterior (sin RLHF ni DPO tras el merge), con 63 descargas y 0 likes en el momento de la consulta. Es útil como ejemplo práctico de merge SLERP entre un modelo de razonamiento y un modelo de código, pero no como sustituto de modelos de referencia en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (7B), 28 capas |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de un merge SLERP entre dos checkpoints de 7B con arquitectura Qwen2.5 y 28 capas. La configuración publicada en la model card aplica rangos de capas [0, 28] de ambos progenitores y valores de interpolación `t` diferenciados por tipo de módulo: para `self_attn` usa [0, 0.5, 0.3, 0.7, 1] y para `mlp` usa [1, 0.5, 0.7, 0.3, 0], con un valor por defecto de 0.5. El modelo base declarado para el merge es Qwen/Qwen2.5-Coder-7B-Instruct y el dtype de salida es float16.

Los progenitores aportan capacidades complementarias: DeepSeek-R1-Distill-Qwen-7B aporta razonamiento estructurado y descomposición de problemas, mientras que Qwen2.5-Coder-7B-Instruct aporta precisión sintáctica multilingüe, completado de código y seguimiento de instrucciones. No se indica en la información disponible el número de tokens de entrenamiento de los progenitores, la composición de sus datasets ni si hubo etapas de RLHF o DPO; la model card señala explícitamente que no se aplicó alineamiento posterior al merge. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento paso a paso, con posible emisión de bloques delimitados por etiquetas think antes de la respuesta final.
- Generación de código en múltiples lenguajes, completado de funciones y scripts.
- Depuración y explicación de lógica compleja, según la model card.
- Resolución de problemas algorítmicos con explicación de complejidad temporal.
- Seguimiento de instrucciones en formato ChatML.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (visión, audio, modo thinking nativo): no disponible; solo se menciona la emisión ocasional de etiquetas think.

## Casos de uso

- Asistente de programación en local: el modelo puede generar funciones y scripts en Python y otros lenguajes con ajustes de temperatura bajos (0.2-0.4) para código estricto, aprovechando la base Qwen2.5-Coder-7B-Instruct.
- Explicación de algoritmos y estructuras de datos: el componente de razonamiento de DeepSeek-R1-Distill permite descomponer problemas y justificar la complejidad temporal, útil en documentación técnica y material formativo.
- Depuración asistida de código: el modelo puede analizar fragmentos y proponer correcciones, aunque la model card advierte de posibles alucinaciones en APIs de librerías poco conocidas, por lo que requiere revisión humana.
- Prototipado de pipelines de CI/CD con revisión de código: al ser un modelo de 7B en float16, puede desplegarse en una GPU de gama alta para tareas de análisis estático asistido y generación de tests.
- Experimentación académica con técnicas de model merging: el repositorio documenta la configuración SLERP completa, lo que lo convierte en una referencia reproducible para estudiar la fusión de modelos de razonamiento y de código.
- Chat técnico en inglés con formato ChatML: integrable mediante `transformers` con `apply_chat_template`, adecuado para prototipos de asistente de ingeniería en entornos controlados.
- Evaluación comparativa de merges: útil como punto de partida para medir el efecto de distintos valores de `t` en atención y MLP sobre benchmarks de código y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15,2 GB de pesos, por lo que se necesitan alrededor de 16-18 GB de VRAM considerando overhead de activaciones y KV cache.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para float16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX A6000 en float16; en GPUs de 8-12 GB sería necesario cuantizar a 8 o 4 bits, aunque no se publican checkpoints cuantizados.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card); vLLM, llama.cpp, Ollama y TGI son compatibles a nivel de arquitectura Qwen2.5, pero no están verificados en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DVI-MODEL-8B | 7,6B | no disponible | Apache 2.0 | Merge SLERP de R1-Distill-Qwen-7B y Qwen2.5-Coder-7B-Instruct, sin alineamiento posterior |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Modelo de referencia para código, con alineamiento instructivo |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32.768 tokens (según documentación pública de DeepSeek) | MIT (según documentación pública) | Modelo destilado orientado a razonamiento |
| gaotang/RM-R1-DeepSeek-Distilled-Qwen-7B | 7,6B | no disponible | no disponible | Progenitor declarado en los metadatos del Hub |

## Limitaciones y advertencias

- Sin alineamiento posterior al merge (RLHF/DPO), según reconoce la propia model card, lo que puede degradar la calidad de las respuestas frente a los progenitores.
- Riesgo de mezclar etiquetas think en la salida o de emitir bloques de razonamiento incompletos.
- Riesgo de alucinación de APIs de librerías poco conocidas; la model card recomienda revisar y probar todo el código generado antes de llevarlo a producción.
- Idioma limitado al inglés según los metadatos del Hub; no hay evidencia de rendimiento en castellano.
- Longitud de contexto no documentada en la información disponible.
- Proyecto con mantenimiento incierto: cuenta gestionada por un menor supervisado por su madre, 63 descargas y 0 likes.
- La model card contiene referencias inconsistentes al identificador del modelo (`Dvi-Model-7B` frente a `DVI-MODEL-8B`), lo que puede causar errores al copiar el código de ejemplo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 y DeepSeek-R1-Distill conviene verificar las condiciones de los progenitores.
- No se publican checkpoints cuantizados ni resultados de benchmarks que permitan validar el rendimiento real del merge.

## Enlaces

- Hugging Face: https://huggingface.co/Clobax-Creator/DVI-MODEL-8B
- Modelo base Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base DeepSeek-R1-Distill-Qwen-7B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Modelo base declarado en metadatos: https://huggingface.co/gaotang/RM-R1-DeepSeek-Distilled-Qwen-7B
