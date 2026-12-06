# AbstractPhil/anima-eyes-1b-think-symbolic-image-full

## Resumen

Anima Eyes 1B v1.2 es un ajuste fino completo (full fine-tune) de un modelo de vision-lenguaje disenado para ocupar la ranura de codificador de texto del modelo de generacion de imagenes Anima. Su funcion es mirar una imagen y producir una lectura estructurada de la misma: una cadena breve de pensamientos en lenguaje natural, una linea por paso nombrado, seguida de formulaciones (caption, prompt, etiquetas, critica, por profundidad) y de las preguntas que un observador cuidadoso aun se haria, cada una con su respuesta y lo que la resuelve. Lo desarrolla AbstractPhil, con lanzamiento oficial bajo el perfil AbstractPowered.

El modelo combina dos arquitecturas en una: la torre de vision, el proyector, la tabla de palabras y las capas de lenguaje 0 a 23 provienen de OpenGVLab/InternVL3_5-1B-HF, mientras que las capas 24 a 27 y la normalizacion final provienen de Qwen/Qwen3-0.6B-Base, el codificador de texto nativo de Anima. Esta hibridacion busca que los estados finales del modelo, que es lo que Anima lee de su codificador, se mantengan proximos a los del codificador original de Anima.

Con 1.060.897.792 parametros y licencia Apache-2.0, el modelo es relevante porque demuestra una tecnica de injerto de capas para preservar la compatibilidad con un codificador de texto congelado, manteniendo a la vez capacidades de vision-lenguaje y razonamiento en cadena. El repositorio es un registro de investigacion del entrenamiento, no la release oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje hibrido (InternVL3.5-1B + capas superiores de Qwen3-0.6B-Base) |
| Parametros totales | 1.060.897.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo ensambla dos sistemas. De OpenGVLab/InternVL3_5-1B-HF toma la torre de vision, el proyector, la tabla de palabras y las capas de lenguaje 0 a 23. De Qwen/Qwen3-0.6B-Base toma las capas de lenguaje 24 a 27 y la normalizacion final, y la tabla de palabras del Base actua como cabeza de salida. El razonamiento declarado es que el modelo de lenguaje de InternVL3.5-1B es un Qwen3-0.6B entrenado conjuntamente con su codificador de imagen, y sus capas superiores se alejaron del Base durante ese entrenamiento. Sobre 24 prompts estilo Anima, los estados finales de InternVL3.5-1B concuerdan con los del Base en 0,497 (coseno medio, token a token); reinsertando las cuatro capas superiores y la normalizacion final del Base, la concordancia sube a 0,805 antes de cualquier entrenamiento.

Las capas 24 a 27 y la normalizacion final (45 tensores) se congelaron durante todo el entrenamiento y son identicas bit a bit al archivo del codificador de texto de Anima. Ademas, un segundo objetivo de entrenamiento mantiene las elecciones de siguiente palabra cerca de las del modelo de partida en peticiones ordinarias; en peticiones retenidas, la divergencia es de 0,096 nats por token. Tras el entrenamiento, la concordancia de estados finales con el codificador de Anima en 24 prompts no vistos es de 0,948 (0,805 antes).

El entrenamiento uso 91.138 filas: la parte Apache-2.0 de la release 5 del dataset thought-symbolic-image-recaptioned (95.481 filas) menos 3.718 filas de fotografias COCO 2017 bajo otras licencias, 609 filas retenidas y 16 filas sin imagen disponible. Son lecturas de fotografias DOCCI y COCO 2017, de cuadros de la National Gallery of Art y de especificaciones dibujadas, escritas por modelos de OpenAI, Google y DeepSeek y admitidas por revision ciega; 30.250 son "long looks". Ninguna fila fue escrita por un modelo Claude. El modelo se entreno en una sola pasada (10.137 pasos).

## Capacidades

- Generacion de descripciones de imagen (image captioning) en formato estructurado por pasos nombrados.
- Razonamiento en cadena de pensamiento (chain-of-thought) aplicado a la lectura visual: pasos `see`, `relate`, `mood`, entre otros.
- Produccion de formulaciones multiples: caption, prompt de generacion, etiquetas y critica por profundidad.
- Generacion de preguntas y respuestas sobre la imagen, con justificacion de lo que resuelve cada respuesta.
- Capacidad de actuar como codificador de texto de Anima, manteniendo los estados finales proximos a los del codificador original.
- Soporte de conversacion multi-turno (tag conversational).
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible en la informacion proporcionada.
- Vision: si, mediante la torre de vision de InternVL3.5-1B.
- Audio: no.

## Casos de uso

- Generacion de captions estructurados para catalogos de imagenes: el modelo produce una lectura por pasos con caption, prompt y etiquetas, adecuada para indexar y describir lotes de fotografias de forma consistente.
- Creacion de prompts de generacion de imagenes: dado que emite una linea `prompt` derivada de la imagen, puede usarse para construir prompts de text-to-image a partir de referencias visuales.
- Integracion como codificador de texto en Anima: el modelo puede sustituir al codificador de texto original de Anima en ComfyUI, con resultados visuales casi identicos segun el autor, util para experimentar con el pipeline de generacion.
- Analisis critico de imagenes: la salida incluye una critica por profundidad, aprovechable en revision de fotografia o curaduria de arte.
- Generacion de preguntas de verificacion sobre imagenes: las preguntas con respuesta y justificacion sirven para tareas de auditoria visual o control de calidad de descripciones.
- Anotacion asistida de datasets de vision: el formato por pasos y las etiquetas facilitan generar metadatos estructurados para entrenamiento de otros modelos.
- Descripcion de obras de arte: entrenado con cuadros de la National Gallery of Art, puede emplearse en catalogacion de patrimonio cultural.
- Lectura de especificaciones dibujadas: el modelo fue entrenado con especificaciones dibujadas, lo que permite interpretar diagramas tecnicos simples.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas internas de concordancia de estados finales con el codificador de Anima:

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Coseno medio con el codificador de Anima (24 prompts no vistos) | 0,805 | 0,948 |
| Divergencia de siguiente palabra respecto al modelo de partida (nats/token) | no disponible | 0,096 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.060.897.792 parametros, en precision completa (fp16/bf16) requiere aproximadamente 2,1 GB solo para pesos, mas el coste de la torre de vision y las activaciones; en cuantizacion de 8 bits rondaria 1,1 GB y en 4 bits unos 0,6 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs de consumo con 8 GB o mas.
- Cabe en GPU de consumo: si, por el reducido numero de parametros.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Relacion |
|---|---|---|---|---|
| AbstractPhil/anima-eyes-1b-think-symbolic-image-full | 1.060.897.792 | no disponible | apache-2.0 | Este modelo |
| AbstractPhil/qwen3.5-0.8b-think-symbolic-image (Lucia 0.8B v1.2) | 0,8B (aproximado) | no disponible | no disponible | Misma receta, tamano menor |
| OpenGVLab/InternVL3_5-1B-HF | 1B (aproximado) | no disponible | no disponible | Modelo base de vision-lenguaje |
| Qwen/Qwen3-0.6B-Base | 0,6B (aproximado) | no disponible | no disponible | Codificador de texto de Anima, aporta capas superiores |

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- El modelo esta disenado especificamente para la ranura de codificador de texto de Anima; su uso fuera de ese contexto no esta validado.
- El repositorio es un registro de investigacion; la release oficial es AbstractPowered/finetune-anima-eyes-1b-think-symbolic-image.
- Riesgo de alucinacion en las descripciones y en las preguntas-respuesta generadas; no se han publicado evaluaciones de fidelidad.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Las fotografias COCO 2017 usadas en entrenamiento se restringen a las de licencia Attribution o sin restricciones conocidas, lo que puede limitar la diversidad de escenas.
- No se declaran cuantizaciones oficiales ni soporte para motores de inferencia distintos de transformers.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets subyacentes pueden imponer condiciones adicionales.
- El modelo no fue entrenado con filas escritas por modelos Claude, lo que puede sesgar el estilo de las lecturas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/anima-eyes-1b-think-symbolic-image-full
- Release oficial: https://huggingface.co/AbstractPowered/finetune-anima-eyes-1b-think-symbolic-image
- Modelo base de vision-lenguaje: https://huggingface.co/OpenGVLab/InternVL3_5-1B-HF
- Codificador de texto de Anima: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo Lucia 0.8B v1.2 (misma receta): https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Dataset thought-symbolic-image-recaptioned: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-recaptioned
- Dataset thought-symbolic-image-captions: https://huggingface.co/datasets/AbstractPhil/thought-symbolic-image-captions
- Imagen de ejemplo COCO 2017 (id 376084): https://cocodataset.org/#explore?id=376084
