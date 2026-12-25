# ambitionmagician/drbrentallenjensen-petrology

## Resumen

`ambitionmagician/drbrentallenjensen-petrology` es un modelo de lenguaje especializado en petrología (rocas ígneas, metamórficas y sedimentarias), publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de una adaptación de `HuggingFaceTB/SmolLM3-3B` (3.075.098.624 parámetros) a la que se ha fusionado un adaptador especializado en petrología y que se distribuye cuantizada en GGUF Q4_K_M, con un tamaño de repositorio de 1,9 GB.

El modelo está pensado como asistente de estudio y consulta offline: responder preguntas sobre formación de rocas, interpretar descripciones de láminas delgadas, comparar familias de rocas, explicar conceptos y generar preguntas de repaso. Al ejecutarse mediante Ollama o cualquier runner compatible con llama.cpp, puede usarse en campo o sin conexión. Es la versión demo gratuita de un kit "Pro" de pago que el autor comercializa por separado.

Su relevancia es acotada: es un ejemplo de especialización vertical de un modelo pequeño mediante adaptadores fusionados, con una licencia permisiva (Apache-2.0) y despliegue trivial en hardware de consumo. No obstante, el propio autor lo califica explícitamente como demo, con riesgo de respuestas fluidas pero incorrectas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un transformer decoder-only de aproximadamente 3.075 millones de parámetros. Sobre esa base se ha entrenado un adaptador especializado en petrología (el autor no detalla el método de ajuste, tamaño del dataset ni hiperparámetros) y se ha fusionado en los pesos del modelo base antes de cuantizar a GGUF Q4_K_M.

No se dispone de información sobre el número de tokens de entrenamiento del adaptador, la composición del dataset, ni si hubo etapas de RLHF o DPO. El autor aporta un único dato de evaluación: un incremento de +0,7335 de F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en un examen propio de petrología en held-out, compuesto por ejercicios templados dentro de la distribución. El propio autor advierte que esa métrica no garantiza rendimiento en campo.

## Capacidades

- Generación de texto conversacional en inglés, orientada a dominios geológicos: petrología ígnea, metamórfica y sedimentaria.
- Explicación de conceptos (formación de rocas, clasificación, mineralogía asociada) a distintos niveles de profundidad.
- Comparación de familias de rocas y diagnóstico razonado a partir de descripciones textuales.
- Interpretación de descripciones de láminas delgadas proporcionadas como texto.
- Resolución guiada de ejercicios paso a paso.
- Generación de preguntas de examen o repaso y formulación de preguntas para consultar a un experto humano.
- Ejecución completamente offline (sin dependencias de nube ni cuentas de usuario).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Estudio autónomo de petrología: el modelo puede explicar conceptos y clasificaciones de rocas y responder dudas puntuales en inglés, sin conexión, lo que resulta adecuado para estudiantes que preparan exámenes en entornos sin red.
- Consulta en trabajo de campo: al ejecutarse en Ollama sobre un portátil, permite describir una muestra (color, textura, minerales visibles) y obtener hipótesis de identificación y formación, como apoyo preliminar a la identificación manual.
- Interpretación inicial de descripciones de láminas delgadas: dado un texto con minerales y texturas observados, el modelo puede proponer clasificaciones y justificar la atribución, siempre con verificación posterior en fuentes primarias.
- Preparación de clases y material didáctico: generación de preguntas de repaso, ejercicios comparativos entre familias de rocas y guiones de explicación para cursos introductorios de geología.
- Elaboración de preguntas para expertos: el modelo puede ayudar a redactar consultas precisas y estructuradas que un estudiante o técnico llevará a un petrólogo profesional.
- Prototipado de asistentes especializados: sirve como punto de partida para desarrolladores que quieran desplegar un chatbot de dominio sobre llama.cpp u Ollama con requisitos mínimos de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de evaluación aportado por el autor es:

| Metrica | Valor | Contexto |
|---|---|---|
| Mean token-set F1 (delta vs. SmolLM3-3B) | +0,7335 | Examen de petrología propio en held-out, ejercicios templados dentro de la distribución |

El autor advierte explícitamente que esta métrica corresponde a un conjunto de evaluación propio y no constituye una garantía de rendimiento real.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 1,9 GB; con overhead de contexto y runtime, se estima un uso de entre 2,5 y 4 GB de VRAM/RAM dependiendo de la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe sobradamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas dos últimas están muy sobredimensionadas para el tamaño del modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (incluidas GPUs integradas con suficiente memoria compartida) y también en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-petrology`), llama.cpp y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-petrology | 3.075 M | no disponible | Petrología (adaptador fusionado) | Apache-2.0 | GGUF Q4_K_M |
| HuggingFaceTB/SmolLM3-3B | ~3.075 M | no disponible en la información disponible | Generalista | Apache-2.0 | safetensors, GGUF |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con su modelo base, SmolLM3-3B, sobre el que el autor reporta la mejora de +0,7335 de mean token-set F1 en su examen de petrología. No se dispone de datos sobre otros modelos especializados en petrología para establecer una comparativa adicional.

## Limitaciones y advertencias

- El autor describe el modelo como una demo pequeña que puede ser "fluida y errónea"; el riesgo de alucinación en datos geológicos concretos (composiciones, localidades, clasificaciones) es relevante.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No debe usarse como sustituto del juicio de un profesional titulado, de normativa vigente ni de procedimientos de campo.
- La métrica de evaluación reportada proviene de un examen propio con ejercicios templados dentro de la distribución, por lo que su validez externa es limitada.
- La licencia Apache-2.0 permite uso comercial, pero el autor comercializa por separado un kit "Pro" con un especialista mayor y biblioteca de referencia, por lo que conviene verificar si existen términos adicionales asociados a la marca o al modelo base.
- No se documentan la longitud de contexto, el método de ajuste ni la composición del dataset del adaptador, lo que dificulta evaluar sesgos o cobertura del dominio.
- El número de descargas (137) y de "likes" (0) es bajo, por lo que no existe validación comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-petrology
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-petrology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
