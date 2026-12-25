# ambitionmagician/drbrentallenjensen-quantum-computing

## Resumen

`drbrentallenjensen-quantum-computing` es un modelo especializado en computación cuántica desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se trata de un fine-tune del modelo base SmolLM3-3B-Base de Hugging Face, con un adaptador especializado fusionado y cuantizado a GGUF Q4_K_M. Resuelve un problema concreto: ofrecer respuestas enfocadas sobre qubits, superposición, entrelazamiento, puertas cuánticas, corrección de errores, algoritmos de Shor y Grover, métodos variacionales (VQE, QAOA) y plataformas de hardware cuántico, en un entorno completamente offline.

El modelo ocupa aproximadamente 1,9 GB en disco gracias a la cuantización Q4_K_M, lo que permite ejecutarlo en hardware convencional sin GPU dedicada, sin conexión a la nube ni cuenta de usuario. Con 3.075 millones de parámetros, está pensado como herramienta de estudio y consulta, no como sistema de producción crítica.

Su relevancia actual radica en que demuestra un patrón de especialización vertical sobre modelos pequeños: un adaptador entrenado con 6.000 pares de preguntas y respuestas sintéticas mejora el rendimiento en el dominio cuántico (F1 de 0,2636 a 0,3501 en un examen propio de 160 preguntas) y se distribuye en un formato portable y ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B-Base, con adaptador especializado fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base, un transformer denso de 3.075 millones de parámetros. Sobre esa base, el autor fusionó un adaptador especializado en computación cuántica y cuantizó el resultado a GGUF Q4_K_M. La arquitectura interna del modelo base (atención, número de capas, ventana de contexto nativa) no se detalla en la model card.

El entrenamiento del adaptador utilizó 6.000 pares de preguntas y respuestas sintéticas de temática variada (no plantillas repetitivas) más 320 pares de validación, durante 750 pasos, con una pérdida final de entrenamiento de 0,306. El autor reporta un control de fuga: Jaccard máximo de 4-gramas de prompt de 0,12 y 0 verbatim leakage. El modelo fue evaluado en un examen encapsulado de 160 preguntas con un F1 medio de conjunto de tokens que pasó de 0,2636 (base) a 0,3501 (ajustado), una mejora de +0,0865.

## Capacidades

- Generación de texto en inglés sobre computación cuántica: explicación de qubits, superposición, entrelazamiento y medidas.
- Descripción de puertas cuánticas y circuitos, incluyendo seguimiento paso a paso de circuitos.
- Explicación de algoritmos: Shor, Grover, VQE y QAOA.
- Discusión de decoherencia, corrección de errores y requisitos de qubits físicos.
- Comparación de plataformas de hardware: circuitos superconductores, iones atrapados y otras.
- Preparación de exámenes, entrevistas y preguntas para investigadores en activo.
- Funcionamiento completamente offline, sin nube ni cuenta.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión, audio: no disponible.

## Casos de uso

- Estudio autónomo de fundamentos cuánticos: el modelo puede explicar términos como superposición, entrelazamiento o medición en lenguaje llano, útil para estudiantes que se preparan un examen de introducción a la computación cuántica sin acceso a internet.
- Repaso y autoevaluación: el autor propone su uso como examinador; funciona para generar preguntas y comparar respuestas en una sesión de estudio sin conexión.
- Preparación de entrevistas técnicas: permite repasar qué es un qubit, cómo difiere de un bit clásico y comparar plataformas de hardware cuántico, algo útil para candidatos a puestos en investigación o ingeniería cuántica.
- Redacción de preguntas de investigación: un estudiante o periodista técnico puede pedirle que formule preguntas informadas sobre ventajas cuánticas y luego verificarlas con fuentes primarias, ahorrando tiempo de formulación inicial.
- Educación en contextos con conectividad limitada: al ejecutarse en un portátil con llama.cpp u Ollama, puede usarse en campo, en avión o en aulas sin red.
- Primer filtro de conceptos para desarrolladores que se acercan a Qiskit: puede servir para orientar sobre qué algoritmos existen (Shor, Grover, VQE, QAOA) antes de acudir a la documentación oficial, aunque la verificación posterior es imprescindible.
- Borradores de material didáctico: el modelo puede proponer explicaciones introductorias de circuitos cuánticos que un docente edita y valida antes de publicar.

## Benchmarks y rendimiento

| Benchmark | Base (SmolLM3-3B-Base) | Modelo ajustado | Delta |
|---|---|---|---|
| Examen de computación cuántica (160 preguntas, F1 medio de conjunto de tokens) | 0,2636 | 0,3501 | +0,0865 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento corresponde al examen interno del autor, de dominio sintético.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2-3 GB adicionales sobre el peso del archivo (1,9 GB en Q4_K_M), suficientes para cargar el modelo en memoria; se recomienda disponer de 4 GB de RAM o VRAM para trabajar con comodidad.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, una RTX 3050 o superior) puede acelerar la inferencia.
- Cabe en GPU consumer: sí, en modelos con 4 GB o más de VRAM; también en CPU con 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run ambitionmagician/drbrentallenjensen-quantum-computing`) y cualquier runner compatible con GGUF.
- Latencia y throughput estimados: no disponible. El autor indica `--temp 0.7` y `-n 256` en los ejemplos, pero no publica cifras de velocidad.
- Formato de prompt: `### Instruction:` / `### Response:`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-quantum-computing | 3.075 M | no disponible | Computación cuántica (inglés) | Apache-2.0 | GGUF en Hugging Face y Ollama |
| SmolLM3-3B-Base (modelo base) | 3.075 M | no disponible en la información | Generalista, multilingüe | Apache-2.0 | Hugging Face |
| Otros especialistas GGUF de 3B en el ecosistema | variable | variable | variable | variable | no disponible |

No se dispone de datos de benchmarks públicos para comparar este modelo con alternativas de la misma categoría. La única comparación objetiva es frente a su base, donde el ajuste mejora el F1 en el examen propio en +0,0865.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo pequeño y que "puede ser fluido y estar equivocado". No debe usarse como fuente de verdad sin verificación.
- El delta de rendimiento demostrado corresponde a una distribución sintética de preguntas y respuestas; no prueba dominio del tema en el mundo real.
- Riesgo de alucinación en detalles técnicos: nombres de algoritmos, parámetros de hardware, citas de artículos o referencias a Qiskit pueden ser incorrectos.
- Solo inglés: no hay soporte para español ni otros idiomas.
- Contexto y arquitectura interna del modelo base no están documentados en la model card; planificar los prompts con margen.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se presenta como ayuda de estudio; el autor recomienda etiquetar las afirmaciones sobre ventaja cuántica como demostradas, de laboratorio o especulativas.
- Orientado a educación; no apto para producción crítica sin evaluación y verificación humanas.
- Distribución gestionada por un autor individual; sin garantía de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-quantum-computing
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-quantum-computing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Página del autor (kits Pro): https://drbrentallenjensen.gumroad.com
