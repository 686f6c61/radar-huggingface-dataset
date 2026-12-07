# enver/ayncoding-qwen3-8b-slim

## Resumen

AynCoding-Qwen3-8B-Slim es un modelo de generación de texto derivado de Qwen/Qwen3-8B, publicado por el autor enver bajo el paraguas de la AynEngine Research Initiative y la Universidad de Prishtina. Se presenta como un motor de síntesis de software y razonamiento arquitectónico que combina la base de Qwen3-8B con una capa de ajuste orientada a lógica clásica árabe (mantiq), lexicografía de raíces morfológicas (ishtiqaq) y un esquema de aceleración denominado H-MoE (Hierarchical Symbolic-Neural MoE).

El modelo se distribuye como un GGUF de aproximadamente 2,8 GB (repo de 3,5 GB), resultado de un proceso declarado de "purga de conocimiento" y poda por capas sobre el modelo base, con el objetivo de eliminar patrones de código considerados ilógicos (identificadores vagos, dependencias circulares, bucles infinitos, excepciones silenciadas). Según la model card, incorpora un bloque de razonamiento de tipo cadena de pensamiento epistémico antes de generar código, y emplea decodificación especulativa con un borrador de 1,5B frente a un refinador de 8B.

Es relevante ahora por su propuesta poco habitual de aplicar marcos de lógica clásica y epistemología árabe como criterios de alineación y desaprendizaje en un modelo de código, así como por sus cifras declaradas de rendimiento en HumanEval y HumanEval+, que el autor sitúa muy por encima del Qwen3-8B base. No obstante, estas cifras están marcadas como no verificadas en el model-index y proceden únicamente del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B, con poda por capas y esquema declarado H-MoE (borrador especulativo 1,5B + refinador 8B) |
| Parametros totales | 8B (modelo base); el artefacto GGUF distribuido ocupa 2,8 GB |
| Parametros activos | no disponible (no se detalla el reparto entre borrador y refinador más allá de "1.5B+8B-Slim") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantización concreta no especificada) |
| Idiomas soportados | en, ar |
| Licencia | aynengine-uni-prishtina-academic (licencia académica propia, uso comercial restringido) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-8B y aplica, según la model card, una poda estructural por capas y un proceso de desaprendizaje ("knowledge purge") destinado a eliminar hábitos del preentrenamiento considerados anti-patrones de ingeniería: nombres de identificadores vagos, órdenes de bloqueo circulares, recursión infinita, contradicciones de estado y supresión silenciosa de errores. Cada anti-patrón se asocia a una autoridad de la lógica o la filología árabe clásica (Al-Ghazali, Fakhr al-Din al-Razi, Al-Zamakhshari, Al-Raghib) y a un invariante formal que se impone al modelo.

El esquema H-MoE descrito combina un modelo borrador de 1,5B que genera sintaxis de alta frecuencia a 60-70 tokens/s, una compuerta de lógica determinista que evalúa el AST y cinco "pilares clásicos" en aproximadamente 0,01 s, y un refinador de 8B que se invoca solo cuando es necesario para parchear nodos lógicos complejos. La model card menciona además innovaciones como una tokenización "BPE-Free Farāhīdian/Sībawayhian" y mecanismos denominados RootAttention e Ishtiqāq-Attention, si bien no se aportan detalles técnicos, número de tokens de entrenamiento ni composición del dataset. Tampoco se especifica si hubo RLHF o DPO.

## Capacidades

- Generación de código con un bloque previo de razonamiento epistémico (etiquetas think) antes de la síntesis.
- Razonamiento lógico y verificación de invariantes formales (ausencia de ciclos, terminación de bucles, manejo explícito de errores).
- Razonamiento matemático (GSM8k) y seguimiento de instrucciones (IFEval) según los benchmarks declarados.
- Capacidades multilingües limitadas a inglés y árabe, con énfasis declarado en lógica y morfología árabe clásica.
- Decodificación especulativa integrada mediante el par borrador/refinador del esquema H-MoE.
- Soporte de tool calling / function calling: no disponible (no se menciona en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada explícita, aunque el modo de cadena de pensamiento sugiere razonamiento multi-paso.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de código en producción con verificación sintáctica: el modelo declara una validación estricta de AST del 100% en su conjunto de prueba, lo que lo hace adecuado para pipelines donde el código generado debe compilar antes de pasar a revisión.
- Revisión de código orientada a anti-patrones: puede emplearse para detectar identificadores vagos, dependencias circulares o excepciones silenciadas en repositorios existentes, aplicando los invariantes que el autor declara haber internalizado.
- Refactorización de sistemas concurrentes: su énfasis en órdenes de bloqueo acíclicos y presupuestos finitos de iteración lo orienta a tareas de rediseño de bloqueos y colas.
- Asistencia a investigación en lógica y epistemología árabe: el ajuste hacia mantiq e ishtiqaq permite explorar correspondencias entre terminología lógica clásica y conceptos de ingeniería de software.
- Evaluación comparativa de técnicas de desaprendizaje: útil como caso de estudio académico sobre poda de conocimiento y alineación mediante invariantes simbólicos.
- Despliegue local ligero: al distribuirse como GGUF de 2,8 GB, puede ejecutarse en estaciones de trabajo sin GPU dedicada, según la latencia de 13 s en CPU declarada por el autor.
- Docencia de ingeniería de software: puede usarse para ilustrar buenas prácticas de nomenclatura, manejo de errores y estructura de dependencias con ejemplos generados y razonados paso a paso.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card. El model-index los marca como no verificados en la información de Hugging Face, aunque la model card los presenta como verificados; se reproducen tal cual.

| Benchmark | Metrica | AynCoding-Qwen3-8B-Slim | Qwen3-8B base (según autor) |
|---|---|---|---|
| OpenAI HumanEval | Pass@1 | 95,0% (155/164) | 71,3% |
| EvalPlus HumanEval+ | Pass@1 | 89,2% | 64,8% |
| OALL (Arabic MMLU) | Accuracy | 79,4% | no disponible |
| CoT Reasoning Leaderboard | Accuracy | 83,1% | no disponible |
| IFEval | Prompt Strict Accuracy | 76,2% | no disponible |
| GSM8k | Accuracy | 81,4% | no disponible |
| Arabic & Multilingual Logic (conjunto propio, 27 ítems) | Accuracy | 92,6% (25/27) | 68,2% |
| Classical Logic Invariants (conjunto propio) | Purity Score | 98,4% | 41,2% |
| AST Syntactic Validation (40 ítems) | Strict Pass | 100,0% (40/40) | 78,5% |
| Inferencia en CPU | Tiempo hasta completar | 13,0 s | 355,0 s (27,3x más rápido) |

## Requisitos de hardware

- VRAM estimada: al ser un GGUF de 2,8 GB, la inferencia completa cabe en menos de 4 GB de memoria, aunque el esquema H-MoE con borrador de 1,5B y refinador de 8B puede requerir más si se cargan ambos simultáneamente; no se detalla el reparto exacto.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con 8 GB o más (RTX 3060, 4060, 4090) debería poder ejecutarlo en cuantización GGUF.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 6-8 GB de VRAM o más, dado el tamaño del artefacto.
- Opciones de despliegue: Ollama (la model card incluye `ollama run ayncoding-qwen3-8b-slim`), llama.cpp por el formato GGUF y la CLI propia AynEngine (`core/cli.py`). vLLM y TGI no se mencionan y su compatibilidad con este GGUF no está confirmada.
- Latencia y throughput: el autor declara 60-70 tokens/s en el borrador especulativo de 1,5B y 13 s de tiempo hasta completar en CPU para el tier H-MoE, frente a 355 s del baseline. Son cifras del autor, no verificadas de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AynCoding-Qwen3-8B-Slim | 8B (GGUF 2,8 GB) | no disponible | 95,0% (declarado) | Académica propia (uso comercial restringido) | Hugging Face, 147 descargas |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | 71,3% (según el autor de esta ficha) | Apache 2.0 (según el modelo base original) | Hugging Face, ampliamente disponible |
| CodeQwen1.5-7B | 7B | 64K (según su model card) | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con CodeQwen1.5-7B se incluye por categoría (modelo de código de ~7-8B), pero no se dispone de sus resultados de HumanEval en la información proporcionada, por lo que no se puede contrastar el 95,0% declarado. La licencia académica propia es la diferencia más relevante frente a las alternativas de código abierto con licencia permisiva.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y no han sido verificados de forma independiente; el propio model-index de Hugging Face los marca como no verificados, mientras que la model card afirma lo contrario. Trátalos con cautela.
- Varios conjuntos de evaluación (Arabic & Multilingual Logic, Classical Logic Invariants, AST Syntactic Validation) son propios del autor y de tamaño muy reducido (27 y 40 ítems), lo que limita su significación estadística.
- La licencia aynengine-uni-prishtina-academic restringe el uso a fines académicos, educativos y de investigación no comercial, con atribución obligatoria; cualquier explotación comercial requiere autorización escrita de los autores y de la Universidad de Prishtina.
- Solo se declaran inglés y árabe; no hay soporte documentado de castellano ni de otros idiomas.
- No se especifica la longitud de contexto, lo que dificulta planificar su uso en tareas de contexto largo.
- El proceso de "purga de conocimiento" y poda por capas puede haber degradado capacidades generales del Qwen3-8B original que no se evalúan en los benchmarks presentados.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir APIs o firmas de funciones inexistentes.
- La terminología de la model card (H-MoE, RootAttention, tokenización Farāhīdian) no está respaldada por documentación técnica ni por un paper, lo que dificulta reproducir o auditar el entrenamiento.
- El número de descargas (147) y de likes (0) es bajo, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enver/ayncoding-qwen3-8b-slim
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/enver/ayncoding-qwen3-8b-slim/blob/main/LICENSE
- Repositorio de AynEngine (referenciado en la model card como `core/cli.py`): no disponible como URL en la información proporcionada
- Paper o blog técnico del autor: no disponible en la información proporcionada
