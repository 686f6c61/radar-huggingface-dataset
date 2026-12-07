# itsalissonsilva/QuantumCoder-9B

## Resumen

QuantumCoder-9B es un adaptador LoRA publicado por el desarrollador independiente itsalissonsilva sobre el modelo base Qwen3.5-9B. Su tarea es muy concreta: traducir una especificación explícita de circuito cuántico (framework, número de qubits y lista ordenada de puertas) a código Python ejecutable en Qiskit, Cirq o PennyLane. No es un modelo de propósito general, sino un adaptador especializado en una tarea de traducción de representación entre APIs de computación cuántica.

El adaptador se distribuye como pesos PEFT (rank 16, alpha 32) sobre las proyecciones q_proj, v_proj e in_proj_qkv, con licencia Apache 2.0. El repositorio ocupa aproximadamente 0,1 GB, ya que solo contiene los pesos del adaptador y los artefactos de evaluación, no los pesos completos del modelo base de 9B parámetros.

La relevancia de este modelo es metodológica más que práctica: el autor documenta con rigor un estudio negativo previo, un currículo sintético nuevo y una evaluación con ejecutor aislado que compara base frente a adaptador. El adaptador pasa 288/288 casos held-out y 282/288 casos de estrés en su ejecutor restringido, frente a 36/288 y 47/288 del modelo base. El propio autor advierte que un renderizador determinista ya resuelve la tarea completamente especificada y que estos resultados no demuestran descubrimiento de algoritmos ni reparación de programas cuánticos arbitrarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-9B; rank 16, alpha 32 en q_proj/v_proj/in_proj_qkv |
| Parametros totales | No disponible para el adaptador; modelo base de 9B parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (límite de entrenamiento; los prompts que lo superan se rechazan, no se truncan) |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | No disponible (la model card no declara idiomas; la tarea es generación de código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base Qwen/Qwen3.5-9B, revisión c202236235762e1c871ad0ccb60c8ee5ba337b9a |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B mediante LoRA con rank 16 y alpha 32 en las proyecciones q_proj, v_proj e in_proj_qkv. El entrenamiento consistió en una única época fija sobre 648 ejemplos (216 grupos de circuitos con tres vistas de framework cada uno), con AdamW a learning rate 2e-5, acumulación de gradiente 8, semilla 20261101 y secuencia máxima de 2.048 tokens. No hubo selección de checkpoint sobre el conjunto de test.

El currículo sintético (curriculum_v2) contiene 456 grupos de circuitos y 1.368 vistas de framework: 216/648 para entrenamiento, 48/144 para validación y 96/288 en cada uno de los dos splits de test. Los circuitos de entrenamiento usan 2-4 qubits, CNOTs adyacentes y 6-13 puertas; el split de estrés usa 5-6 qubits, CNOTs no locales y 16-24 puertas. Las puertas cubiertas son H, X, Z, RY, RZ y CX. Los datos son circuitos sintéticos originales con vectores de estado exactos, no mediciones experimentales. El autor documenta que los 2.000 grupos del estudio original quedaron excluidos y que una auditoría independiente no encuentra duplicados exactos de estado de entrada entre entrenamiento y holdouts con tolerancia de fidelidad 1e-8.

La innovación metodológica principal es el ejecutor aislado de evaluación: los workers limpian su entorno, deniegan aperturas de ficheros, red y ejecución de procesos, aplican límites de recursos y tiempo y filtran un subconjunto acotado de Python. Un programa se considera correcto si importa el framework solicitado, ejecuta en Python soportado, tiene norma unitaria y alcanza fidelidad de estado con entrada cero mayor que 1-1e-6, invariante a fase global. El propio autor señala que la presencia del import es un proxy de cumplimiento, no una prueba formal de flujo de datos.

## Capacidades

- Traducción de especificaciones de circuito cuántico a código Python para Qiskit, Cirq y PennyLane.
- Generación de código con ordenación correcta de cables y puertas según el framework solicitado.
- Manejo de circuitos de 2 a 6 qubits y hasta 24 puertas en el protocolo medido.
- Soporte de puertas H, X, Z, RY, RZ y CX, con ángulos de rotación en radianes y cero para puertas no rotacionales.
- Generación en modo greedy congelado con límite de 768 tokens generados y thinking desactivado.
- No ejecuta el código generado: el helper de inferencia devuelve texto fuente falible que debe inspeccionarse antes de pasarlo al evaluador aislado.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general.

## Casos de uso

- Cuaderno de enseñanza de programación cuántica: el modelo traduce un mismo circuito a tres APIs para que el alumno compare cómo cada framework expresa las puertas y el orden de cables, con la ventaja de que el resultado se puede verificar contra un statevector de referencia.
- Benchmark de traducción entre frameworks: sirve para medir la capacidad de un modelo de mapear una representación abstracta de circuito a Qiskit, Cirq y PennyLane, usando el ejecutor aislado como criterio objetivo de corrección de estado.
- Generación de código de ejemplo en documentación técnica: para tutoriales que necesitan el mismo circuito en varias APIs, el adaptador produce snippets verificables antes de publicarse.
- Pruebas de regresión de pipelines cuánticos: los programas generados pueden compararse contra implementaciones de referencia en CI, ya que el protocolo exige fidelidad mayor que 1-1e-6 con entrada cero.
- Estudio de metodología de evaluación: el repositorio incluye el estudio negativo original, el currículo, las salidas del modelo y las auditorías, lo que lo convierte en material para investigar cómo evaluar adaptadores en tareas restringidas con ejecutores aislados.
- Generación de circuitos pequeños para prototipado: circuitos de 2-4 qubits con 6-13 puertas y CNOTs adyacentes, útiles como punto de partida en notebooks de experimentación antes de escalar a hardware real.
- Reproducción de experimentos: el script reproduce_execution.py re-puntúa los 1.440 programas base/adaptados y comprueba los recuentos publicados, lo que permite auditar los resultados en un entorno Linux aislado.

## Benchmarks y rendimiento

Protocolo: una muestra greedy, límite de 768 tokens generados, thinking desactivado. Un programa pasa si importa el framework solicitado, ejecuta en Python soportado, tiene norma unitaria y fidelidad de estado con entrada cero mayor que 1-1e-6.

| Split | Grupos de circuitos | Casos de framework | Pasa base | Pasa adaptador |
|---|---:|---:|---:|---:|
| Validación | 48 | 144 | 16 (11,11 %) | 144 (100 %) |
| Circuitos/ángulos held-out | 96 | 288 | 36 (12,50 %) | 288 (100 %) |
| Estrés (mayor/no local/más profundo) | 96 | 288 | 47 (16,32 %) | 282 (97,92 %) |

Cada circuito aparece en los tres frameworks, por lo que no son 288 circuitos independientes. Los intervalos bootstrap del 95 % por grupos de circuitos para la diferencia adaptador menos base en Pass@1 son [83,33; 91,32] puntos porcentuales en held-out y [77,78; 85,42] en estrés. Se mantienen incluidos los seis fallos de estrés. El modelo base ejecutó 130/288 programas held-out y 114/288 de estrés; 36 y 47 respectivamente tenían estados correctos. El adaptador ejecutó los 288 en cada split. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que se necesita una GPU CUDA con memoria suficiente para los pesos de 9B, y la configuración comprobada usó una A100.
- GPU recomendadas: A100 (configuración verificada por el autor); para 9B en precisión completa se requiere al menos 40-80 GB según precisión y lote.
- GPU de consumo: no confirmado por el autor; un modelo de 9B en cuantización de 4 bits podría caber en GPUs de 24 GB, pero no se documenta en la model card.
- Opciones de despliegue: el repositorio incluye un helper de inferencia propio (quantum.QuantumCoder) con requirements-inference.txt; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo de generación usa lotes de ocho con 768 tokens greedy.
- Entorno de evaluación: Linux aislado con Python 3.11, libseccomp2 y requirements-evaluation.txt; el proceso padre debe ejecutarse como root para que los workers bajen a UID/GID 65534.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumCoder-9B (este) | Adaptador sobre 9B | 2.048 tokens | Traducción circuito-a-código en Qiskit/Cirq/PennyLane | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen3.5-9B (base) | 9B | No disponible en la información | Modelo generalista | No disponible en la información | Hugging Face |
| Alternativas especializadas en código cuántico | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La tarea está restringida a circuitos de 2-6 qubits y hasta 24 puertas; los prompts de más de 2.048 tokens se rechazan en lugar de truncarse.
- El ejecutor de evaluación es deliberadamente restrictivo y puede rechazar otras implementaciones válidas de Python o de las APIs; los porcentajes miden cumplimiento de programas soportados más corrección de estado, no capacidad de programación sin restricciones.
- Un renderizador determinista ya resuelve la tarea completamente especificada; los resultados no demuestran descubrimiento de algoritmos ni reparación de programas cuánticos arbitrarios.
- El adaptador no ejecuta el código generado; el helper devuelve texto fuente falible que debe inspeccionarse antes de usarlo.
- La presencia del import del framework es un proxy de cumplimiento, no una prueba formal de flujo de datos.
- La separación de equivalencia de procesos entre entrenamiento y holdouts no está completamente establecida, aunque la auditoría no encuentra duplicados exactos de estado de entrada con tolerancia 1e-8.
- El modelo base debe descargarse por separado en la revisión exacta indicada; el adaptador por sí solo no es funcional.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación en texto general, porque el alcance es generación de código en un dominio restringido.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la corrección del código generado en producción.
- El sandbox del evaluador es un arnés de evaluación para estos programas concretos, no un servicio general de ejecución arbitraria de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsalissonsilva/QuantumCoder-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de evaluación v2_execution: incluido en el repositorio del modelo
- Verificación del helper: carpeta helper_verification del repositorio
- Currículo sintético: carpeta curriculum_v2 del repositorio
- Script de reproducción: reproduce_execution.py en el repositorio del modelo
