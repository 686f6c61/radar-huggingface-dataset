# kacytran1122/fluent-vietnamese-lesson-adapter

## Resumen

Fluent Vietnamese Lesson Adapter es un adaptador LoRA de rango 32 desarrollado por el usuario kacytran1122 sobre el modelo base Qwen/Qwen3-14B. Su propósito es transformar material de estudio en bruto (transcripciones de clases, pasajes de lectura, apuntes) en lecciones estructuradas de vietnamita para estudiantes angloparlantes, generando resúmenes, listas de vocabulario de hasta 20 entradas, definiciones, ejemplos, sinónimos y raíces léxicas.

El adaptador no es un modelo autónomo: requiere cargar Qwen3-14B, un transformer denso de 14 000 millones de parámetros con modo de razonamiento, y aplicar encima los pesos LoRA mediante la librería PEFT. El repositorio ocupa solo 0,3 GB, lo que refleja que únicamente contiene los pesos del adaptador y no el modelo completo.

Es relevante para desarrolladores que construyen herramientas de aprendizaje de idiomas o pipelines educativos con requisitos de salida estructurada, ya que permite especializar un modelo generalista de 14B con un coste de almacenamiento y despliegue muy bajo, manteniendo la licencia Apache 2.0 tanto del adaptador como del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso Qwen3-14B |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base tiene 14 000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite cuantizaciones estandar (GGUF, AWQ, GPTQ) via herramientas externas |
| Idiomas soportados | Ingles y vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea Low-Rank Adaptation (LoRA) con rango 32 sobre Qwen3-14B, un transformer decoder-only denso de la familia Qwen3. Los pesos LoRA se aplican a las capas del modelo base sin modificar sus pesos originales, de modo que la inferencia requiere cargar primero Qwen3-14B y superponer el adaptador con `PeftModel.from_pretrained`. El repositorio solo contiene los tensores del adaptador (0,3 GB), no el modelo completo.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado más allá del propio entrenamiento LoRA. Tampoco se documentan innovaciones técnicas adicionales en el adaptador. Las transcripciones de entrenamiento, los datos de evaluación y las credenciales no se incluyen en el repositorio, según indica el autor.

## Capacidades

- Generación de resúmenes y explicaciones de lecciones a partir de material de estudio en bruto.
- Creación de listas de vocabulario vietnamita de hasta 20 elementos con definiciones, ejemplos y sinónimos.
- Producción de material de repaso simplificado para estudiantes de inglés como lengua extranjera (ESL).
- Generación de raíces léxicas y palabras relacionadas para cada término.
- Salida estructurada orientada a lecciones, con nivel del estudiante, idioma preferido y número de ítems de vocabulario configurables mediante el prompt.
- Soporte bilingüe inglés-vietnamita en la generación.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de pensamiento explícito en la información disponible (aunque el modelo base Qwen3-14B sí incorpora modo de razonamiento).

## Casos de uso

- Generación de lecciones a partir de transcripciones de clase: el adaptador recibe el texto de una clase o pasaje y devuelve un resumen estructurado con ideas clave y vocabulario, adecuado para docentes que quieren convertir apuntes en material didáctico sin redactarlo manualmente.
- Creación de listas de vocabulario para autoaprendizaje: un estudiante introduce un artículo en vietnamita y solicita 20 términos con definición, ejemplo, sinónimo y raíz, obteniendo una ficha de estudio lista para repasar.
- Material de repaso para estudiantes ESL: el adaptador genera explicaciones simplificadas en inglés sobre vocabulario vietnamita, útil en academias que preparan a angloparlantes para aprender vietnamita.
- Enriquecimiento de aplicaciones de flashcards: integrado en un backend que procesa textos de usuario y devuelve pares término-definición con ejemplos, alimentando bases de datos de tarjetas de repaso.
- Preparación de material docente bilingüe: un profesor puede generar de forma semiautomática glosarios y explicaciones paralelas en inglés y vietnamita para sus alumnos.
- Prototipado rápido de herramientas educativas: al ser un adaptador de 0,3 GB sobre un modelo de 14B, permite experimentar con especialización lingüística sin entrenar un modelo desde cero ni desplegar pesos adicionales pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al requerir Qwen3-14B completo, se necesita espacio para el modelo base. En FP16, aproximadamente 28 GB; en cuantización de 8 bits, unos 15-16 GB; en 4 bits, unos 9-10 GB. El adaptador añade una cantidad marginal (0,3 GB en disco, menos en memoria).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin cuantizar; A100 80 GB o múltiples GPU para contextos largos; RTX 4090 (24 GB) viable en FP16 con contexto moderado o en cuantizaciones de 8/4 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantización de 8 o 4 bits; en GPUs de 16 GB solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: transformers + PEFT para carga directa del adaptador; vLLM y TGI admiten adaptadores LoRA en algunos casos, aunque la compatibilidad con este adaptador concreto no está documentada; llama.cpp y Ollama requerirían fusionar el adaptador con el modelo base y convertir a GGUF, un proceso no documentado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Fluent Vietnamese Lesson Adapter (este) | Adaptador LoRA sobre 14B | No disponible | Apache 2.0 | Lecciones de vietnamita estructuradas |
| Qwen/Qwen3-14B (base) | 14B denso | No disponible en esta ficha | Apache 2.0 | Modelo generalista con razonamiento |
| Adaptadores LoRA educativos comparables | Variable | Variable | Variable | No disponible: no se identifican alternativas equivalentes en la información proporcionada |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría. La comparación más directa es con el modelo base sin adaptador, que ofrece capacidades generales pero no está especializado en la generación de lecciones de vietnamita con el formato estructurado que produce este adaptador.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: sin cargar Qwen3-14B no funciona, y el despliegue requiere gestionar ambos artefactos.
- Idiomas limitados a inglés y vietnamita; no se documenta soporte para otros idiomas.
- No se especifican datos de entrenamiento, evaluación ni composición del dataset, lo que impide auditar sesgos o calidad de forma rigurosa.
- Riesgo de alucinación inherente al modelo base: las definiciones, etimologías y raíces léxicas generadas pueden ser incorrectas y deben verificarse en contextos educativos.
- El autor advierte de que las transcripciones de entrenamiento y los datos de evaluación no están incluidos en el repositorio, lo que limita la reproducibilidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-14B para uso comercial, ya que el adaptador hereda sus restricciones prácticas.
- No se documenta compatibilidad con herramientas de despliegue como vLLM, TGI, llama.cpp u Ollama para este adaptador concreto.
- El número de descargas (47) y la ausencia de likes sugieren un modelo con validación comunitaria muy limitada; no hay evidencia pública de calidad en producción.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/kacytran1122/fluent-vietnamese-lesson-adapter
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
