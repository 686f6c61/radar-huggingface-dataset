# ambitionmagician/drbrentallenjensen-robotics-automation

## Resumen

`ambitionmagician/drbrentallenjensen-robotics-automation` es un modelo especializado en robótica industrial y automatización, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de la organización `ambitionmagician`. Se trata de un ajuste fino del modelo base SmolLM3-3B-Base de Hugging Face al que se ha fusionado un adaptador de dominio específico y que se distribuye como GGUF cuantizado en Q4_K_M, pensado para ejecutarse en local con llama.cpp u Ollama sin dependencia de la nube.

El problema que aborda es el de contar con un asistente técnico de bolsillo para consultas de robótica: cinemática, sistemas de coordenadas, efectores finales, integración con PLC, visión artificial, estrategias de pick-and-place o comparación entre robots articulados, SCARA, delta y cartesianos. El autor lo presenta explícitamente como un modelo de demostración gratuito, con un ajuste muy acotado (6.000 pares de preguntas y respuestas de entrenamiento, 320 de validación, 750 pasos) y una mejora medida en su propio examen cerrado (F1 de 0,2391 a 0,3465). Es relevante para desarrolladores y estudiantes que necesiten un especialista ligero y offline para formación o preparación de consultas, no para diseño de células robotizadas en producción.

Con 3.075.098.624 parámetros completos y un repositorio de 1,9 GB, el modelo cabe en una GPU de consumo y en equipos modestos con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B-Base, ajuste fino con adaptador fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer de 3.075 millones de parámetros, sobre el que el autor fusiona un adaptador especializado en robótica y automatización industrial, y posteriormente cuantiza a GGUF Q4_K_M. No se indican en la información disponible detalles sobre la arquitectura interna del adaptador (LoRA u otro), la composición exacta del dataset ni el proceso de alineación (RLHF, DPO, etc.).

El autor documenta el proceso con un "recibo" de evaluación: 6.000 pares de preguntas y respuestas sintéticas de entrenamiento más 320 de validación, 750 pasos de entrenamiento y un único tema por modelo. La mejora se midió sobre un examen retenido de 160 preguntas de robótica, congelado antes del entrenamiento, con un F1 de conjuntos de tokens medio que pasa de 0,2391 en el modelo base a 0,3465 en el ajustado (delta +0,1074, con umbral exigido de >= +0,05). El propio autor advierte que el delta prueba aprendizaje sobre esa distribución sintética, no dominio real del tema, y que no hubo fuga literal (0/0) y un Jaccard máximo de 4-gramas de prompt de 0,12. No se mencionan innovaciones técnicas como decodificación especulativa, atención lineal ni modo de razonamiento.

## Capacidades

- Generación de texto en inglés sobre temas de robótica y automatización: cinemática, marcos de coordenadas, efectores finales, pinzas, nociones de control de movimiento, sensores, visión artificial y estrategias de pick-and-place.
- Comparación razonada de tipos de robot (articulados, SCARA, delta, cartesianos) y de conceptos como repetibilidad frente a precisión absoluta.
- Resolución de preguntas de examen o preparación de entrevistas mediante explicaciones, ejemplos guiados y preguntas de repaso.
- Ejecución completamente offline en hardware estándar con llama.cpp u Ollama.
- Soporte de tool calling / function calling: no disponible (no se declara en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés (etiqueta `en`).
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo think).

## Casos de uso

- Preparación de exámenes y entrevistas técnicas: el modelo responde preguntas tipo test y explicaciones sobre cinemática, repetibilidad y precisión, con un formato de partenstructor que lo hace adecuado para generar preguntas de repaso a partir de un temario de automatización.
- Apoyo a estudiantes de ingeniería industrial: consultas sobre diferencias entre SCARA, delta y articulados, o sobre selección de pinzas para cajas de tamaños mixtos, planteadas como ejemplos guiados.
- Redacción de preguntas de descubrimiento para un ingeniero de automatización cualificado: el modelo puede ayudar a estructurar dudas preliminares antes de una reunión técnica, gracias a su cobertura léxica del dominio y a su tono pedagógico.
- Uso en campo sin conectividad: con ~1,9 GB en Q4_K_M puede cargarse en un portátil con llama.cpp u Ollama, lo que permite consultar terminología y conceptos en planta, en un avión o en un entorno sin red.
- Formación interna en planta sobre conceptos de integración de robots: explicaciones de marcos de coordenadas, nociones de PLC y estrategias de pick-and-place para personal no especializado.
- Borrador inicial de documentación técnica o glosarios de automatización: por su licencia Apache-2.0 puede integrarse en repositorios de documentación interna sin restricciones de redistribución.
- Evaluación de pipelines de modelos especializados ligeros: al ser un ejemplo pequeño y trazable de ajuste fino sobre SmolLM3-3B-Base con métricas de examen documentadas, sirve como referencia metodológica para experimentos de cuantización y evaluación de dominio.

## Benchmarks y rendimiento

El autor solo publica resultados de su examen interno cerrado sobre 160 preguntas de robótica (F1 de conjuntos de tokens medio):

| Evaluacion | SmolLM3-3B-Base | Especialista | Delta |
|---|---|---|---|
| Exam Robotics Automation (160 preguntas, F1 de conjuntos de tokens) | 0,2391 | 0,3465 | +0,1074 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (1,9 GB en disco) se necesita aproximadamente 2,5-3,5 GB de memoria durante la ejecución, incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. En datacenter, A100 o H100 permiten mayor throughput pero no son necesarias.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más; también en Apple Silicon (M1 o superior) mediante llama.cpp.
- Opciones de despliegue: llama.cpp (compatible con GGUF), Ollama (disponible mediante `ollama run ambitionmagician/drbrentallenjensen-robotics-automation`), y otros runners compatibles con GGUF. No se declara soporte para vLLM ni TGI en el formato entregado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-robotics-automation | 3,075 M | no disponible | Apache-2.0 | GGUF en HF y Ollama | Especialista en robótica ajustado sobre SmolLM3-3B-Base, cuantizado Q4_K_M |
| HuggingFaceTB/SmolLM3-3B-Base | 3,075 M | no disponible en la informacion | Apache-2.0 | safetensors en HF | Modelo base generalista, sin especialización de dominio |
| Otros especialistas GGUF de 3B en robótica | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas equivalentes en la informacion disponible |

La comparativa se limita al modelo base del que deriva, ya que no se ha proporcionado información sobre otros especialistas comparables de tamaño similar.

## Limitaciones y advertencias

- Modelo pequeño de demostración: el propio autor advierte de que puede ser "fluido y estar equivocado"; no debe utilizarse como fuente de verdad.
- Riesgo de alucinación elevado en un ajuste fino con solo 6.000 pares de entrenamiento y 750 pasos; la mejora en el examen interno (delta +0,1074 todavía deja F1 en 0,3465) indica un aprendizaje limitado incluso en el dominio.
- La evaluación se hizo sobre una distribución sintética generada por el autor; no demuestra dominio del tema en condiciones reales.
- Solo inglés: la etiqueta de idioma es `en` y no se declara capacidad multilingüe.
- Uso educativo o de apoyo al estudio únicamente: el diseño de células robotizadas, la validación de seguridad y la puesta en marcha requieren ingenieros cualificados y estándares aplicables (no se deben omitir sistemas de seguridad bajo ninguna circunstancia).
- Licencia Apache-2.0: permite uso comercial y redistribución con atribución y conservación de avisos; no impone restricciones adicionales conocidas. Aun así, cualquier uso en producción debe acompañarse de validación humana.
- Longitud de contexto no disponible en la información proporcionada, lo que impide planificar tareas con contexto largo.
- La model card incluye una llamada a donaciones con direcciones de criptomonedas; es contenido del autor y no afecta al uso técnico, pero conviene tratarlo con cautela en entornos corporativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-robotics-automation
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-robotics-automation
- Modelo base SmolLM3-3B-Base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
