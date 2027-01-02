# flintglass/PrismSymPy-4B

## Resumen

PrismSymPy-4B es un adaptador PEFT LoRA publicado por el usuario flintglass que especializa el modelo base Qwen/Qwen3.5-4B en matemáticas simbólicas exactas mediante SymPy. No es un modelo completo, sino un adaptador de 0,2 GB que debe cargarse sobre el checkpoint base de 4.000 millones de parámetros (arquitectura densa, sin datos confirmados de contexto). El objetivo es que el modelo genere módulos Python con código SymPy correcto y ejecutable, verificados mediante aserciones simbólicas exactas.

La propuesta diferencial es la verificación por ejecución: cada módulo candidato se comprueba con AST (imports reales de SymPy, ausencia de llamadas de red o prohibidas) y se ejecuta en subprocesos aislados de SymPy 1.14 contra conjuntos de aserciones visibles y ocultas adversariales. Cubre cálculo, EDO (dsolve), álgebra lineal simbólica, límites, series, residuos, bases de Gröbner, solvers, transformadas de Laplace y Fourier, teoría de números, ecuaciones diofánticas, lógica booleana, mecánica de Euler-Lagrange y probabilidad simbólica.

Es relevante ahora porque demuestra que un adaptador LoRA pequeño sobre un modelo base de 4B puede casi duplicar la tasa de éxito en tareas simbólicas exactas (de 33,20 % a 52,80 % en Pass@1 con aserciones visibles y ocultas), aunque aún queda lejos de los modelos frontera de 35B a 120B que superan el 74 %. Su licencia Apache-2.0 y su naturaleza sintética y autocontenida facilitan la evaluación y la integración en pipelines de verificación matemática.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B); adaptador PEFT LoRA |
| Parametros totales | No disponible (modelo base de 4B; adaptador de 0,2 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT LoRA, librería peft) |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | flintglass/PrismSymPy-Hard-Corpus |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B, un transformer denso de 4.000 millones de parámetros. No se dispone de datos sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

El corpus de entrenamiento es flintglass/PrismSymPy-Hard-Corpus, generado con profesores Apache-2.0 y verificado en vivo con SymPy 1.14 mediante suites de aserciones simbólicas visibles y ocultas. El procedimiento incluye comprobación AST de cada módulo candidato (imports reales de SymPy, cero llamadas de red o prohibidas) y ejecución en subprocesos aislados. La selección del checkpoint se realizó estrictamente sobre validación (best_epoch=2). La distribución sintética es declarada explícitamente por el autor.

## Capacidades

- Generación de código Python con SymPy ejecutable y verificado por aserciones exactas.
- Cálculo simbólico: derivadas, integrales, límites, series y residuos.
- Resolución de ecuaciones diferenciales ordinarias y problemas de valor inicial y contorno mediante dsolve.
- Álgebra lineal simbólica: formas de Jordan, exponenciales de matrices y operadores vectoriales.
- Polynomial y bases de Gröbner; solvers de ecuaciones e inecuaciones.
- Transformadas de Laplace y Fourier, y recurrencias.
- Teoría de números y ecuaciones diofánticas.
- Lógica booleana y SAT.
- Geometría analítica y mecánica de Euler-Lagrange.
- Probabilidad simbólica y canonización de expresiones.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Verificación de soluciones simbólicas en pipelines de docencia o investigación: el adaptador genera módulos SymPy y el sistema los ejecuta contra aserciones exactas para comprobar resultados de cálculo y álgebra, aprovechando la validación AST y el aislamiento en subprocesos.
- Generación de código de álgebra lineal simbólica en entornos de notebook: útil para calcular formas de Jordan o exponenciales de matrices con salida ejecutable y verificable.
- Resolución asistida de EDO y problemas de contorno: el modelo puede proponer soluciones con dsolve y el usuario o un runner las comprueba automáticamente.
- Automatización de transformadas y análisis de señales simbólicas: generación de scripts SymPy para Laplace y Fourier con tests de igualdad simbólica.
- Generación de ejercicios y evaluaciones matemáticas exactas: el corpus sintético y las suites de aserciones permiten crear bancos de problemas con criterios de corrección automáticos.
- Sistemas de tutoría matemática con verificación por ejecución: el modelo produce una solución y un test; el tutor solo muestra respuestas que pasan la verificación, reduciendo el riesgo de errores simbólicos.
- Integración en pipelines CI/CD de corpus matemáticos: validación AST y ejecución aislada de módulos generados para detectar dependencias prohibidas o fallos de importación.

## Benchmarks y rendimiento

Resultados declarados por el autor en `hard_test` (n=500, mismo procedimiento base frente a entrenado). Pass@1 sobre aserciones simbólicas exactas (visibles y ocultas):

| Modelo | All-SymPy Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 | 76,60 % | 99,0 % | 84,8 % | 76,6 % | 423,9 |
| Gemma-4-31B-IT | 74,80 % | 98,8 % | 82,8 % | 74,8 % | 628,3 |
| Qwen3.6-35B-A3B | 74,80 % | 96,8 % | 83,2 % | 75,0 % | 724,7 |
| GPT-OSS-120B | 74,60 % | 99,2 % | 83,4 % | 74,8 % | 675,8 |
| Qwen3.8-27B | 69,80 % | 94,8 % | 76,8 % | 69,8 % | 649,7 |
| PrismSymPy-4B (4B denso) | 52,80 % | 75,2 % | 75,4 % | 68,4 % | 554,3 |
| Base idéntico (Qwen/Qwen3.5-4B) | 33,20 % | 66,6 % | 36,6 % | 33,2 % | 478,6 |

Mejora declarada: +19,60 puntos en All-SymPy Pass@1 y reducción del -15,8 % en tokens de salida (554,3 frente a 478,6, en la tabla de resultados se indica 478,6 para base y 554,3 para el adaptador; la reducción se refiere al número de tokens por acierto frente a una línea base interna no detallada). La higiene del código (AST y llamadas permitidas) sube del 66,6 % al 75,2 %, aún por debajo del 94-99 % de los modelos frontera.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por el tamaño del modelo base (4B) y el adaptador de 0,2 GB, cabe estimar por regla general unos 8-10 GB en fp16 y 2-4 GB en cuantización de 4 bits, pero el autor no publica cifras.
- GPU recomendadas: no disponible. Un modelo base de 4B es compatible con GPU de consumo como RTX 4090 en cuantizaciones bajas según estimación estándar, pero no hay confirmación en la información.
- Cabe en GPU de consumo: no disponible de forma confirmada.
- Opciones de despliegue: PEFT (carga del adaptador sobre Qwen/Qwen3.5-4B con transformers y peft). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Sí se informa de una media de 554,3 tokens de salida por respuesta en `hard_test`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-SymPy Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSymPy-4B (adaptador) | Base 4B denso | No disponible | 52,80 % | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de publicación) |
| Qwen3.5-4B (base) | 4B denso | No disponible | 33,20 % | No disponible | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 69,80 % | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 74,80 % | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE (A3B) | No disponible | 74,80 % | No disponible | Hugging Face |

La comparativa se limita a los datos publicados por el autor en la model card; no hay información de contexto, licencias ni rendimiento en benchmarks externos (MMLU, HumanEval, GSM8K) para otros modelos.

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere descargar y cargar el modelo base Qwen/Qwen3.5-4B; no es un modelo autocontenido.
- Higiene del 75,2 %: aproximadamente 1 de cada 4 módulos generados no supera la comprobación AST o contiene llamadas no permitidas, lo que exige validación previa en producción.
- Distribución sintética: los benchmarks son tareas simbólicas autocontenidas y verificadas en SymPy; el autor recomienda interpretarlos junto con benchmarks externos de razonamiento matemático.
- Brecha frente a modelos mayores: 52,80 % frente a 69,80-76,60 % de modelos de 27B a 120B en la misma suite.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo.
- Riesgo de alucinación: no cuantificado de forma general; el autor mitiga con verificación por ejecución, pero no hay estudios de alucinación fuera de tareas simbólicas.
- Idiomas: no disponibles; la documentación no especifica qué idiomas maneja el modelo base ni el adaptador.
- Restricciones de licencia: Apache-2.0 (permite uso comercial); debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B, no publicada en la información disponible.
- Popularidad: 0 descargas y 0 likes en la fecha de creación indicada (2027-01-02), lo que aconseja cautela en la evaluación en producción.
- Tareas cubiertas: el adaptador está entrenado para matemáticas simbólicas con SymPy; su comportamiento en otras tareas no está documentado.

## Enlaces

- [Hugging Face: flintglass/PrismSymPy-4B](https://huggingface.co/flintglass/PrismSymPy-4B)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Dataset: flintglass/PrismSymPy-Hard-Corpus](https://huggingface.co/datasets/flintglass/PrismSymPy-Hard-Corpus)
