# merileijona/quantumgpt-124m-v3

## Resumen

QuantumGPT-124M-v3 es un modelo de generación de texto especializado en la síntesis de circuitos cuánticos en OpenQASM 2.0 a partir de descripciones en lenguaje natural. Lo desarrolla el usuario merileijona y se construye sobre GPT-2 small (124 millones de parámetros, 12 capas, 12 cabezas de atención, dimensión de embedding 768 con embeddings atados), afinado sobre un corpus propio de pares descripción-circuito validados con qiskit. Es la tercera iteración de la familia y su cambio principal respecto a v2 es la extensión de la ventana de contexto de 256 a 512 tokens mediante extensión de las embeddings posicionales.

El modelo aborda un nicho concreto: traducir instrucciones como la preparación de un estado de Bell o la estructura de un algoritmo de Deutsch-Jozsa a código QASM ejecutable. Su relevancia es la de un experimento de escalado a pequeña escala: demuestra que un transformer de 124M puede alcanzar una fidelidad de estado proyectado alta en circuitos pequeños cuando se le entrena con datos sintéticos validados, aunque con limitaciones severas de generalización fuera de la distribución de entrenamiento.

La model card incluye una actualización de evidencia que matiza los resultados originales: el checkpoint publicado obtiene 255/384 respuestas sintácticamente válidas y 0/384 respuestas con la estructura solicitada en una suite compacta de desarrollo, lo que contrasta con las cifras de QSS-Core reportadas (97,70 y 97,28 en dos semillas). El autor reconoce explícitamente que la evaluación original no es reproducible con los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 small (transformer decoder-only, 12 capas, 12 cabezas, 768 embd, embeddings atados) |
| Parametros totales | 124.082.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (extendida desde 256) |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only estándar de GPT-2 small, sin modificaciones estructurales más allá de la extensión del contexto: las posiciones 0-255 conservan las embeddings aprendidas originales y las posiciones 256-511 se inicializan como continuación de la tabla de embeddings aprendida, seguidas de entrenamiento a contexto completo. El tokenizador es BPE de GPT-2 y el formato de prompt es `<|user|>{descripcion}<|end|>\n<|assistant|>{qasm}<|end|>`.

El entrenamiento parte de la estirpe quantumgpt-124m-v2, con mutaciones de dataset y formato (experimento QEXP-100006) y después la extensión de contexto (QEXP-200042/200043). Los datos provienen del dataset merileijona/quantum-circuits-21k, pares descripción-circuito OpenQASM 2.0 validados, generados sintéticamente con Grok y filtrados por comprobaciones de parseo con qiskit. Se aplica sobremuestreo ×2 de anclas de formato y de circuitos largos, además de aumento determinista por paráfrasis. No se documenta RLHF ni DPO; el ajuste es supervisado sobre el corpus.

## Capacidades

- Generación de código OpenQASM 2.0 a partir de descripciones en inglés.
- Estructuras de entrelazamiento: estados de Bell y GHZ.
- Estructura de teleportación cuántica y arquitectura de Deutsch-Jozsa.
- Codificación de corrección de errores de tres qubits.
- Medición a mitad de circuito con control clásico (`if(c==1)`).
- Rotaciones parametrizadas y preparaciones de estado novedosas cercanas a la distribución de entrenamiento (por ejemplo, síntesis de estados W con ángulos arccos(1/√3) correctos).
- No soporta tool calling ni function calling.
- No soporta razonamiento agéntico multi-paso ni modo de razonamiento explícito.
- Sin capacidades de visión ni audio.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Educación en computación cuántica: generar circuitos de ejemplo a partir de descripciones textuales para ilustrar conceptos como entrelazamiento o interferencia, con verificación humana del resultado antes de su uso en clase.
- Prototipado rápido de circuitos pequeños: producir un borrador de QASM para un estado de Bell o GHZ que el investigador revisa y ejecuta en qiskit Aer, ahorrando la escritura manual de la sintaxis.
- Generación de datos sintéticos de entrenamiento: usar el modelo como generador de pares descripción-circuito que, tras validación con parseo y simulación, alimenten corpus de modelos mayores.
- Base para experimentos de escalado: punto de partida para estudiar cómo escala la capacidad de síntesis de código cuántico con el tamaño del modelo y la longitud de contexto.
- Pruebas de robustez de pipelines de validación: sus fallos de estructura y sintaxis sirven para ejercitar evaluadores automáticos de QASM y detectar casos límite en herramientas de parseo.
- Investigación sobre alineación y rechazo: al no tener comportamiento de rechazo, permite estudiar cómo un modelo pequeño responde a peticiones físicamente imposibles (por ejemplo, clonación) generando circuitos en lugar de negarse.
- Integración en cuadernos docentes interactivos: generar snippets QASM dentro de notebooks Jupyter para demostraciones guiadas, siempre con revisión del instructor.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre QSemBench-dev-v0.1 (n=120 estratificado, decodificación greedy, puntuación con parseo y compilación qiskit qasm2, fidelidad de estado vectorial de Aer ≥ 0,99 frente al circuito de referencia, comprobación de entrelazamiento y sondas de robustez ante perturbación del prompt):

| Metrica | v1 baseline | v3 (semilla 42) | v3 (semilla 43) |
|---|---|---|---|
| qsyntax | 95,00 | 99,17 | 99,17 |
| qcompile | 95,00 | 99,17 | 99,17 |
| qsemantic | 76,67 | 97,50 | 96,67 |
| qexecute | 76,67 | 97,50 | 96,67 |
| qgeneralize | 75,26 | 96,91 | 96,91 |
| qrobust | 90,22 | 97,44 | 98,28 |
| qefficiency | 100,00 | 100,00 | 100,00 |
| QSS-Core v0.1 | 77,91 | 97,70 | 97,28 |

Advertencia del propio autor: la suite comparte generador con el corpus de entrenamiento y los identificadores de caso originales, el evaluador ejecutable, los pesos del compuesto y el entorno numérico exacto no se recuperaron. En la suite compacta de desarrollo, el checkpoint publicado devuelve 255/384 respuestas sintácticamente válidas, 0/384 con la estructura solicitada y 0/384 totalmente correctas; supera 0/257 en el panel fijo con respuestas de referencia cortas verificadas. El diagnóstico reconstruido sobre 120 casos del corpus de release arroja 115/120 en la comprobación de estado proyectado y 96/101 entre referencias elegibles para el contrato estático, usando un sustituto declarado del evaluador histórico.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,5 GB de pesos; en fp16 alrededor de 0,25 GB; en cuantización de 8 bits unos 0,13 GB; en 4 bits unos 0,07 GB.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1650 de 4 GB, una RTX 3060 de 12 GB o una RTX 4090; también en CPU.
- GPU recomendadas para producción de bajo volumen: cualquier GPU con al menos 2 GB de VRAM; para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Opciones de despliegue: transformers con text-generation-inference (el repo es endpoints_compatible), llama.cpp tras conversión a GGUF, Ollama y vLLM.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera decodificación de milisegundos por token en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantumGPT-124M-v3 | 124M | 512 | Generación OpenQASM 2.0 | MIT | Hugging Face |
| GPT-2 small base | 124M | 1024 | Generación de texto general | MIT | Hugging Face |
| QuantumGPT-124M-v2 | 124M | 256 | Generación OpenQASM 2.0 (iteración previa) | MIT | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparables con modelos de otros autores especializados en síntesis de circuitos cuánticos en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de desarrollo comparte generador con el corpus de entrenamiento; una evaluación realmente fuera de muestra requiere circuitos generados de nuevo.
- Entrenado exclusivamente con circuitos sintéticos generados por Grok y validados por parseo con qiskit, lo que limita la diversidad y puede introducir sesgos del generador.
- Sin comportamiento de alineación ni rechazo: cualquier prompt devuelve algún programa QASM, tenga sentido o no.
- El contexto de 512 tokens sigue siendo limitante para algoritmos grandes; la codificación de Shor-9 queda al límite.
- Solo acepta prompts en inglés; el rendimiento cae con lenguaje informal o con erratas.
- Ignora restricciones de negación (por ejemplo, "sin puertas de entrelazamiento") y completa solo parcialmente instrucciones compuestas de varias partes.
- No realiza autocomprobación a nivel físico: ante una petición de clonación genera un circuito en lugar de negarse.
- Los resultados de QSS-Core no son reproducibles con los artefactos publicados según el propio autor; tratar las cifras de 97,70 y 97,28 con cautela.
- No apto para síntesis de circuitos en producción sin verificación humana de cada circuito generado.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y la baja fiabilidad estructural desaconsejan su uso sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merileijona/quantumgpt-124m-v3
- Model card original fijada: https://huggingface.co/merileijona/quantumgpt-124m-v3/blob/bd1ce722b2dc9e7f41209b264774cfb3d3d72d7c/README.md
- Configuración de evaluación y recuentos del panel: https://huggingface.co/merileijona/quantumgpt-124m-v3/blob/main/quantumgpt-124m-v3.json
- Dataset de entrenamiento: https://huggingface.co/datasets/merileijona/quantum-circuits-21k
