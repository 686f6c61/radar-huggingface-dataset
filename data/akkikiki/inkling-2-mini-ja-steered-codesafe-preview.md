# akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview

## Resumen

Inkling-2-Mini-ja-steered-codesafe-preview es un checkpoint de investigación derivado de Inkling 2 Mini, el modelo multimodal image-text-to-text desarrollado por Thinking Machines. Se trata de un ajuste fino experimental publicado por el usuario akkikiki que modifica un único tensor de pesos del modelo base para forzar respuestas en japonés sin contaminar los bloques de código con identificadores en ese idioma. El modelo conserva la arquitectura, el formato NVFP4 y la configuración de servicio del original, por lo que funciona como reemplazo directo.

El interés técnico del checkpoint reside en su método: en lugar de un fine-tuning convencional, aplica una edición de pesos de rango 1 sobre la proyección de salida de atención de la capa 17. Esta intervención empuja la distribución de salida hacia el japonés en texto libre y razonamiento, pero permanece cerca de cero dentro de bloques de código, preservando la corrección sintáctica de los identificadores. Es un ejemplo práctico de steering mediante edición de pesos frente a prompting o RLHF.

El modelo tiene 26.388.646.440 parámetros (unos 26,4 mil millones), un tamaño de repositorio de 20,2 GB y licencia Apache 2.0. Está etiquetado como artefacto de investigación y el propio autor advierte que no es apto para producción. Su relevancia es metodológica: demuestra que una edición de bajo rango y localizada puede alterar el comportamiento lingüístico de un modelo grande con un coste computacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Inkling 2, familia inkling2_loop) |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato del checkpoint); etiquetas 8-bit y modelopt |
| Idiomas soportados | Japones e ingles (comportamiento observado); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer multimodal que acepta entradas de imagen y texto y genera texto, integrado en la familia de arquitecturas inkling2_loop de Thinking Machines. El checkpoint derivado no reentrena el modelo: parte de los pesos publicados en NVFP4 y aplica una única edición de rango 1 sobre la matriz de proyección de salida de atención de la capa 17. El resto de ficheros son idénticos a la release base, lo que explica que el tamaño del repositorio (20,2 GB) coincida con el del original.

La edición de pesos actúa como un vector de steering aprendido: desplaza la salida hacia el japonés en texto normal y en cadenas de razonamiento, mientras que su magnitud se aproxima a cero dentro de bloques de código. No se documentan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación de atención del modelo original más allá del nombre de la arquitectura.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con respuestas en japonés para aproximadamente el 95% de las peticiones formuladas en inglés.
- Razonamiento multi-paso con cadenas de pensamiento, incluidas las etiquetas think del modelo base.
- Generación de código con protección de identificadores: 0 de 119 respuestas de código incluyeron identificadores en japonés.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling mediante el parser `inkling2`, probado con SGLang.
- Capacidades multilingües limitadas al par japonés-inglés según el comportamiento observado; el resto de idiomas no está documentado.
- Compatible con endpoints y con el stack de transformers.

## Casos de uso

- Evaluación de técnicas de edición de pesos: el checkpoint sirve como caso de estudio reproducible para medir el efecto de una edición de rango 1 sobre el comportamiento lingüístico de un modelo de 26B, comparando NLL y puntuaciones de MT-Bench antes y después.
- Investigación en steering lingüístico: permite analizar cómo se localiza la representación del idioma en capas intermedias (capa 17) y cómo aislar la generación de código del sesgo de idioma natural.
- Asistentes para desarrolladores japoneses: un despliegue experimental podría responder en japonés en explicaciones y documentación manteniendo código limpio sin identificadores nipones, aunque no se recomienda para producción.
- Pruebas de regresión de pipelines de serving: al ser un reemplazo directo del modelo base con los mismos ficheros y formato, se usa para validar configuraciones de SGLang y del parser de tool calls sin cambiar la infraestructura.
- Benchmarking de calidad multilingüe: útil para estudiar la degradación de calidad en inglés (NLL +1,42) frente a la ganancia en japonés, y para calibrar umbrales de aceptación en evaluaciones internas.
- Docencia y divulgación: ejemplo didáctico de cómo un ajuste mínimo de pesos altera el comportamiento de un modelo multimodal grande sin reentrenamiento completo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prompts en ingles respondidos en japones | 95% |
| Respuestas de codigo con identificadores en japones | 0 de 119 |
| Japanese MT-Bench (muestreado, temperatura 0,8) | 7,47 |
| Japanese MT-Bench del modelo base con instruccion "responde en japones" | 7,77 |
| Cambio en NLL de texto en ingles | +1,42 |
| Prompts de codigo en ingles respondidos en japones | 13% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en NVFP4 ocupa 20,2 GB en disco; con overhead de activaciones y KV cache se recomienda al menos 24-32 GB de VRAM para el modelo completo en precisión nativa.
- GPU recomendadas: H100, A100 80 GB o L40S para serving en NVFP4 con SGLang; RTX 4090 (24 GB) puede quedar justa y requerir cuantización adicional.
- Cabe en GPU de consumo: posible en RTX 4090 o RTX 5090 con cuantización a 8 bits o inferior, con margen limitado.
- Opciones de despliegue: SGLang (probado por el autor con el parser `inkling2`), transformers; llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-ja-steered-codesafe-preview | ~26,4B | no disponible | Apache 2.0 | Checkpoint de investigación con edición de pesos; MT-Bench japonés 7,47 |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4B | no disponible | Apache 2.0 (según base) | Modelo original; MT-Bench japonés 7,77 con instrucción explícita |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación y no apto para producción.
- Los prompts de código en inglés siguen respondiéndose mayoritariamente en inglés (solo el 13% en japonés), lo que genera un comportamiento lingüístico inconsistente.
- La calidad del texto en inglés se degrada: el NLL aumenta +1,42.
- En Japanese MT-Bench puntúa por debajo del modelo base cuando a este se le da una instrucción simple de responder en japonés (7,47 frente a 7,77).
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo multimodal, puede generar descripciones de imagen incorrectas.
- Sesgos conocidos: no documentados; la edición de pesos introduce un sesgo deliberado hacia el japonés que puede afectar a otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y la falta de garantías desaconsejan su uso en entornos productivos.
- Solo se ha validado con SGLang y el parser `inkling2`; otros stacks de serving no están confirmados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Inkling-2-Mini-ja-steered-codesafe-preview
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
