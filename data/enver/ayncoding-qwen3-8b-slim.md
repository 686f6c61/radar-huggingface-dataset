# enver/ayncoding-qwen3-8b-slim

## Resumen

AynCoding-Qwen3-8B-Slim es un modelo de generación de texto orientado a síntesis de código y razonamiento arquitectónico, desarrollado por el autor "enver" en el marco de la AynEngine Research Initiative junto con la Universidad de Prishtina. Se construye sobre Qwen/Qwen3-8B mediante un proceso declarado de purga de conocimiento (unlearning) y recorte de capas, dando como resultado un artefacto GGUF de aproximadamente 2,8 GB (repo de 3,5 GB) que el autor describe como motor de síntesis de software "soberano".

La propuesta diferencial es la combinación de tres elementos: una alineación declarada con la lógica clásica árabe (Mantiq) y la lexicografía de raíces morfológicas (Ishtiqaq), un mecanismo denominado H-MoE (Hierarchical Symbolic-Neural MoE) que combina un borrador especulativo de 1,5B con refinamiento selectivo del modelo de 8B, y un bloque de razonamiento en cadena de pensamiento previo a la generación de código. El autor publica cifras notables en HumanEval (95,0% Pass@1) y HumanEval+ (89,2%), aunque marcadas como no verificadas de forma independiente.

El modelo está pensado para desarrolladores e investigadores interesados en generación de código con validación sintáctica estricta y en razonamiento multilingüe inglés-árabe. Su licencia es académica y no comercial, lo que limita su adopción en producción sin autorización expresa de los autores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B con recorte de capas (slim) y mecanismo declarado H-MoE (borrador especulativo 1,5B + refinamiento 8B) |
| Parámetros totales | 8B (modelo base); el componente borrador se declara de 1,5B; el total efectivo del conjunto H-MoE no está especificado con precisión |
| Parámetros activos | No disponible (el autor describe gating simbólico-determinista, pero no publica el reparto exacto de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repo distribuye un artefacto GGUF de ~2,8 GB); no se detallan otros niveles de cuantización |
| Idiomas soportados | Inglés (en) y árabe (ar) |
| Licencia | aynengine-uni-prishtina-academic (académica, no comercial, con atribución obligatoria) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso, y aplica un proceso que el autor denomina "knowledge-purged, layer-sliced": eliminación de capas y purga de patrones de código considerados anti-patrones (nombres de variables vagos, dependencias circulares, bucles infinitos, excepciones silenciadas, código simulado). Esta purga se presenta como un ejercicio de unlearning guiado por principios de la lógica clásica árabe (Al-Ghazali, Al-Razi, Al-Zamakhshari), con invariantes como "Daf al-Dawr" (prohibición de ciclos) o "Daf al-Tasalsul" (límites finitos de iteración).

Sobre esa base se superpone el mecanismo H-MoE, que no es un MoE clásico con expertos entrenados de forma conjunta, sino una composición en tiempo de inferencia: un modelo borrador de 1,5B genera sintaxis de alta frecuencia a 60-70 tokens/s, un gate determinista evalúa el AST y cinco "pilares clásicos" en aproximadamente 0,01 s, y el modelo de 8B se invoca solo para parchear nodos lógicos complejos. El autor reporta una aceleración de latencia de 27,3x en CPU frente al baseline. No se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card menciona un bloque de razonamiento previo a la generación de código, pero no especifica el proceso de alineación.

## Capacidades

- Generación de código en inglés con validación sintáctica estricta declarada (AST, 100% de pass estricto en la muestra de 40 casos reportada).
- Razonamiento en cadena de pensamiento previo a la generación, con etiquetas think según la model card.
- Razonamiento lógico clásico y multilingüe, con soporte específico de árabe (evaluado en OALL/arabic_mmlu).
- Razonamiento matemático (GSM8k reportado al 81,4%).
- Seguimiento de instrucciones (IFEval, 76,2% en prompt-level strict accuracy).
- Decodificación especulativa mediante el borrador de 1,5B integrado en el esquema H-MoE.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión y audio: no soportados.

## Casos de uso

- Generación de código en producción con validación sintáctica: el modelo está diseñado para emitir código que pase un AST estricto, lo que lo hace adecuado para pipelines donde el código generado se valida automáticamente antes de fusionarse.
- Revisión de código con criterios de calidad estructural: sus invariantes declaradas (prohibición de ciclos, límites de iteración, ausencia de excepciones silenciadas) permiten usarlo como revisor que detecta anti-patrones concretos en un diff.
- Razonamiento lógico y formalización: útil para tareas de lógica simbólica, verificación de invariantes y traducción de especificaciones a código con precondiciones explícitas.
- Atención a desarrolladores en árabe e inglés: el soporte declarado de árabe y su evaluación en OALL lo hacen apto para asistentes de programación bilingües en esos dos idiomas.
- Despliegue en CPU y entornos con recursos limitados: el artefacto GGUF de ~2,8 GB y el esquema de borrador especulativo permiten inferencia local sin GPU dedicada, con latencias declaradas de 13 s por completación en CPU.
- Investigación académica en unlearning y poda de conocimiento: el modelo sirve como caso de estudio de purga de patrones y de composición especulativa simbólico-neural.
- Prototipado de asistentes de código en local con Ollama: la model card incluye un comando directo de ejecución, lo que facilita la experimentación rápida.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (marcados como verificados en el model-index, pero sin verificación independiente disponible):

| Benchmark | Métrica | AynCoding H-MoE | Qwen3-8B baseline (según autor) | Mejora declarada |
|---|---|---|---|---|
| OpenAI HumanEval | Pass@1 | 95,0% (155/164) | 71,3% | +23,7% |
| EvalPlus HumanEval+ | Pass@1 | 89,2% | 64,8% | +24,4% |
| Arabic & Multilingual Logic | Accuracy | 92,6% (25/27) | 68,2% | +24,4% |
| Classical Logic Invariants | Purity Score | 98,4% | 41,2% | +57,2% |
| AST Syntactic Validation | Strict Pass | 100,0% (40/40) | 78,5% | +21,5% |
| Inferencia en CPU | Tiempo hasta completación | 13,0 s | 355,0 s | 27,3x |
| OALL/arabic_mmlu | Accuracy | 79,4% | No disponible | No disponible |
| CoT Reasoning Leaderboard | Accuracy | 83,1% | No disponible | No disponible |
| IFEval | Prompt strict accuracy | 76,2% | No disponible | No disponible |
| GSM8k | Accuracy | 81,4% | No disponible | No disponible |

Advertencia: las cifras de HumanEval y HumanEval+ superan ampliamente los valores típicos publicados para Qwen3-8B en la literatura, y la muestra de validación sintáctica es de solo 40 casos. No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal, ya que el artefacto distribuido es un GGUF de ~2,8 GB pensado para CPU; en GPU, una cuantización de ese tamaño requiere aproximadamente 4-6 GB de VRAM.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060 de 12 GB o superior sería suficiente para el artefacto GGUF; para el modelo base Qwen3-8B en precisión completa se necesitarían 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, el artefacto GGUF de ~2,8 GB cabe en cualquier GPU con 8 GB o más, y en CPU.
- Opciones de despliegue: Ollama (comando documentado en la model card), llama.cpp para GGUF, y el CLI propio AynEngine (core/cli.py). vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: el autor reporta 13,0 s por completación en CPU con el esquema H-MoE y 60-70 tokens/s para el borrador de 1,5B. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AynCoding-Qwen3-8B-Slim | 8B (base) + borrador 1,5B | No disponible | 95,0% (declarado, no verificado) | Académica no comercial | GGUF en Hugging Face |
| Qwen3-8B | 8B | 32K (según especificación de Qwen3) | 71,3% (según el autor de esta ficha) | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen2.5-Coder-7B | 7B | 32K | Valores no disponibles en esta información | Apache 2.0 | Pesos completos y GGUF |
| DeepSeek-Coder-V2-Lite | 16B MoE (2,4B activos) | 128K | Valores no disponibles en esta información | Licencia propia permisiva con restricciones | Pesos completos |

La comparativa directa es difícil porque el autor no publica el contexto ni el detalle del H-MoE. Frente a Qwen3-8B, la diferencia principal es la licencia (académica frente a Apache 2.0) y el formato (solo GGUF frente a pesos completos).

## Limitaciones y advertencias

- Licencia no comercial: cualquier explotación comercial, sublicencia o integración en servicios cloud propietarios requiere autorización escrita de los autores y de la Universidad de Prishtina.
- Benchmarks no verificados de forma independiente: las cifras de HumanEval (95,0%) y HumanEval+ (89,2%) son muy superiores a las publicadas para Qwen3-8B y deben tratarse con cautela; la validación sintáctica se basa en 40 casos.
- Idiomas limitados a inglés y árabe: no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin medición propia.
- Riesgo de alucinación: como todo modelo generativo, puede producir APIs inexistentes o dependencias ficticias; la validación AST reduce errores sintácticos pero no errores semánticos.
- Sesgos: no se documentan evaluaciones de sesgo; la alineación con marcos lógicos clásicos árabes puede introducir sesgos culturales y estilísticos en la generación.
- Ambigüedad arquitectónica: el término MoE se usa para una composición especulativa en inferencia, no para un MoE entrenado; el número de parámetros activos no está publicado.
- Madurez: el repo tiene 620 descargas y 0 likes, lo que sugiere poca validación por parte de la comunidad.
- Dependencia de un CLI propietario (AynEngine) para algunas funciones documentadas, lo que puede dificultar la integración en stacks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/ayncoding-qwen3-8b-slim
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia completa: https://huggingface.co/enver/ayncoding-qwen3-8b-slim/blob/main/LICENSE
- Repositorio de referencia para HumanEval+: https://github.com/evalplus/evalplus
- Open Arabic LLM Leaderboard: https://huggingface.co/spaces/OALL/Open-Arabic-LLM-Leaderboard
- Documentación de Ollama: https://ollama.com
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
