# Lloydwqe23/gemma-3-4b-it-ukr-math-code-synth-lora

## Resumen

El modelo `Lloydwqe23/gemma-3-4b-it-ukr-math-code-synth-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-3-4b-it` de Google. Su proposito es resolver problemas matematicos de quinto grado en ucraniano mediante la generacion de un pequeno programa en Python cuyo resultado impreso constituye la respuesta final. El adaptador forma parte de un ejercicio academico (UCU AI 2026, HW4) y emplea una estrategia de code-as-reasoning: en lugar de razonar en lenguaje natural, el modelo escribe codigo ejecutable.

El adaptador se entrena con QLoRA (base cuantizada a 4 bits) usando Unsloth sobre una unica GPU T4, con rango 16 y cobertura de todas las capas lineales del modelo de lenguaje. El conjunto de datos combina problemas reales del curso Kmit Math 5 (1220 problemas de entrenamiento, 306 de validacion fija) con 768 problemas sinteticos generados por plantillas para siete habilidades aritmeticas concretas. Las soluciones fueron destiladas de un modelo profesor abierto, `Qwen/Qwen3-4B-Instruct-2507`, y filtradas por ejecucion: solo se conservaron programas cuyo output coincidia con la respuesta de referencia.

El interes del modelo es acotado pero claro: demuestra como un adaptador pequeno (0.2 GB de repo) sobre un modelo de 4B puede alcanzar un 98.7% de exactitud en un dominio muy especifico mediante destilacion de codigo y datos sinteticos, superando ampliamente al modelo base con chain-of-thought (79.7%) y con codigo de un solo programa (87.9%). No es un modelo de proposito general: es un artefacto especializado, sin descargas ni likes publicos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (adaptador de rango 16) |
| Parametros totales | no disponible (adaptador sobre base de 4B; el repo pesa 0.2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la base Gemma 3 soporta contexto largo, pero la model card no lo especifica; entrenamiento a max length 1024) |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; el adaptador se distribuye en safetensors (pesos LoRA en precision de entrenamiento) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3. El entrenamiento emplea QLoRA con la base cuantizada a 4 bits y la libreria Unsloth sobre una unica GPU T4. Los hiperparametros son: rango 16, alpha 16, dropout 0, adaptadores en todas las capas lineales del modelo de lenguaje, perdida calculada solo en los turnos del asistente, optimizador AdamW de 8 bits, learning rate 2e-4 con schedule lineal, 2 epocas, batch efectivo 16 y longitud maxima de 1024 tokens.

Los datos de entrenamiento se componen de tres fuentes. Primero, 1220 problemas reales de matematicas de quinto grado en ucraniano del curso Kmit Math 5 (solo texto), con una particion de validacion fija de 306 problemas nunca usada en entrenamiento. Segundo, soluciones generadas por el profesor `Qwen/Qwen3-4B-Instruct-2507` (1 muestra greedy y 4 con temperatura 0.7) usando el mismo prompt que el estudiante; cada programa se ejecuto y solo se conservo si su salida coincidia con la respuesta de referencia, hasta un maximo de 2 programas correctos distintos por problema, resultando en 2113 ejemplos. Tercero, 768 problemas sinteticos nuevos para las habilidades F-REDUCE, N-ROUND, F-MIXED, N-DIVREM, P-PCT y D-MUL10, generados por plantillas con numeros aleatorios y respuestas calculadas por una funcion de etiquetado que reproduce el 100% de las respuestas de entrenamiento de esas habilidades; el mismo profesor genero las soluciones de codigo, conservandose solo las correctas, lo que anadio 1379 ejemplos. No se usaron modelos propietarios ni problemas de test.

La innovacion tecnica clave es el enfoque code-as-reasoning con verificacion por ejecucion: el modelo no razona en lenguaje natural sino que produce un bloque de codigo Python que se ejecuta y cuyo valor impreso es la respuesta. El filtrado por ejecucion actua como un mecanismo de control de calidad que elimina soluciones incorrectas antes del entrenamiento.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos de quinto grado (fracciones, redondeo, porcentajes, division con resto, multiplicacion por potencias de 10, operaciones mixtas).
- Resolucion de problemas matematicos en ucraniano mediante la estrategia de escribir un programa y ejecutarlo.
- Capacidad de tool-use implicita: el modelo esta entrenado para producir codigo ejecutable que actua como herramienta de calculo.
- Razonamiento de un solo paso de codigo (no se documenta multi-step ni agentes).
- Capacidades multilingues limitadas al ucraniano en el dominio entrenado; el modelo base Gemma 3 es multilingue pero el adaptador no se entrena para otros idiomas.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Evaluacion academica de tecnicas de destilacion: el adaptador sirve como referencia reproducible de como destilar un profesor abierto (Qwen3-4B) en un estudiante de 4B mediante filtrado por ejecucion, util para cursos e investigacion sobre data distillation.
- Generacion de soluciones verificables en tutoria matematica infantil: en un entorno controlado, el modelo produce codigo que puede ejecutarse y validarse automaticamente antes de mostrar la respuesta al alumno, reduciendo el riesgo de respuestas erroneas.
- Benchmark de code-as-reasoning en ucraniano: util para comparar estrategias de prompting (chain-of-thought frente a codigo) sobre un modelo pequeno en un idioma de bajos recursos.
- Prototipo de asistente de resolucion de problemas aritmeticos para educacion primaria en Ucrania, siempre con ejecucion y validacion del codigo generado.
- Estudio de generacion de datos sinteticos: el pipeline de plantillas y etiquetado puede reutilizarse para crear datasets en otras habilidades o idiomas.
- Investigacion sobre LoRA de bajo rango en dominios estrechos: permite medir cuanto rendimiento se obtiene con r=16 y 0.2 GB de pesos frente a ajuste completo.

## Benchmarks y rendimiento

Resultados de validacion sobre la particion fija de 306 problemas, decodificacion greedy:

| Modelo | Estrategia | Exactitud |
|---|---|---|
| Gemma-3-4B-it base | chain-of-thought | 79.7% |
| Gemma-3-4B-it base | codigo (1 programa) | 87.9% |
| Receta sin datos sinteticos (adaptador previo) | codigo (1 programa) | 99.0% |
| Este adaptador | codigo (1 programa) | 98.7% |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar la base Gemma-3-4B-it. En 4 bits, aproximadamente 3-4 GB de VRAM; en 8 bits, unos 5-6 GB; en fp16, unos 8-9 GB. El adaptador en si ocupa 0.2 GB.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3060/4060 (12 GB) o superiores para cuantizacion 4-bit; A100/H100 no necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4-bit, y en 12 GB o mas en fp16.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp/Ollama requieren fusionar el adaptador con la base y convertir a GGUF; vLLM y TGI son viables tras fusionar los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Gemma-3-4B + LoRA) | 4B base + LoRA r=16 | no disponible | 98.7% (validacion fija) | no disponible | Hugging Face (0 descargas) |
| Gemma-3-4B-it base | 4B | no disponible | 87.9% con codigo, 79.7% con CoT | Gemma license | Hugging Face |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | no evaluado en esta particion | no disponible | Hugging Face |

No se dispone de datos de otros adaptadores especializados en matematicas ucranianas para una comparacion mas amplia.

## Limitaciones y advertencias

- Dominio muy estrecho: solo resuelve problemas de matematicas de quinto grado en ucraniano; no es un modelo de proposito general.
- Dependencia de ejecucion de codigo: el flujo requiere ejecutar el programa generado, lo que introduce riesgos de seguridad si se ejecuta en produccion sin sandbox.
- Riesgo de alucinacion de codigo: aunque el filtrado por ejecucion reduce errores en entrenamiento, en inferencia el modelo puede generar programas que fallen o impriman valores incorrectos; se recomienda validacion automatica.
- Sesgos y cobertura: los datos sinteticos cubren solo siete habilidades aritmeticas; el rendimiento fuera de ellas no esta caracterizado.
- Licencia no declarada: la model card no especifica licencia, lo que impide determinar si el uso comercial esta permitido. La licencia del modelo base Gemma 3 debe revisarse por separado.
- Idioma: solo ucraniano; el adaptador no se entrena para castellano ni otros idiomas.
- Sin adopcion publica: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.
- Longitud de contexto de entrenamiento limitada a 1024 tokens, lo que restringe problemas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lloydwqe23/gemma-3-4b-it-ukr-math-code-synth-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio del curso (referenciado en la model card como prompts.SYS_CODE): no disponible como URL publica en la informacion proporcionada.
