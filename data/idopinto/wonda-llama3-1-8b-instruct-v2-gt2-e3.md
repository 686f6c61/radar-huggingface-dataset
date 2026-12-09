# idopinto/Wonda-Llama3.1-8B-Instruct-V2-gt2-e3

## Resumen

Wonda-Llama3.1-8B-Instruct-V2-gt2-e3 es un ajuste fino completo de meta-llama/Llama-3.1-8B-Instruct desarrollado por Ido Pinto (con la colaboración de investigadores de IBM Research y del Technion, según la autoría del paper asociado) para una tarea muy concreta: generar invariantes de bucle en programas C que permitan a un verificador simbólico (UAutomizer, del framework Ultimate) demostrar propiedades de forma más rápida. No es un modelo de propósito general, sino un modelo especializado (SLM, small language model) entrenado para producir una única expresión booleana en C por cada marcador de bucle que se le indica.

El modelo forma parte del proyecto WONDA, presentado en el paper "Not All Invariants Are Equal: Curating Training Data to Accelerate Program Verification with SLMs" (ICML 2026, arXiv:2603.15510). La innovación principal del trabajo no está en la arquitectura (que es la de Llama 3.1 sin cambios) sino en la curación del dataset de entrenamiento: se filtran los invariantes por una nota de calidad (grade ≥ 2) antes del SFT, lo que según los autores mejora sustancialmente la tasa de invariantes correctos frente al modelo base.

La relevancia práctica es acotada pero clara: en el split "hard" de InvBench, el modelo pasa de un 14,9 % de invariantes correctos (base) a un 45,5 %, y reduce el tiempo de verificación de extremo a extremo de 186,4 s a 169,2 s (frente a los 193 s del verificador sin ayuda). Es, por tanto, una pieza de infraestructura para pipelines de verificación formal, no un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo |
| Parametros totales | 8.030.261.248 (~8,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama 3.1: 128 000 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | No disponible (repo solo con safetensors en precision original; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento es en C/JSON, predominantemente en ingles tecnico) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.1-8B-Instruct sin modificaciones estructurales: transformer decoder-only denso con 8.030 millones de parametros, atención con RoPE y GQA (herencia del modelo base). El ajuste es un full fine-tune (no LoRA) durante 3 épocas sobre el dataset WONDA V2, restringido a invariantes con nota de calidad ≥ 2. El dataset de entrenamiento es idopinto/Wonda-Training-Dataset-Full y se construye a partir de programas C instrumentados con marcadores de bucle de la forma `INVARIANT_MARKER_k()` y una aserción objetivo.

La contribución técnica del trabajo es la curación de datos: los autores argumentan que no todos los invariantes del corpus original son igual de útiles para el verificador, y filtran por calidad antes del SFT. El entrenamiento usa TRL y produce un modelo que emite estrictamente un objeto JSON de una línea con las claves `marker` y `content`, donde `content` es una expresión booleana válida en C. No se menciona RLHF ni DPO; es SFT supervisado puro. No hay innovaciones de decodificación (sin decodificación especulativa ni atención lineal) más allá del formato de salida forzado por prompt.

## Capacidades

- Generación de invariantes de bucle en C para un marcador concreto, en formato JSON de una línea con las claves `marker` y `content`.
- Razonamiento sobre programas C instrumentados: interpreta el código, los marcadores `INVARIANT_MARKER_k()` y la aserción objetivo para proponer una propiedad inductiva.
- Salida estructurada fiable: el prompt del sistema fuerza un único objeto JSON con etiquetas de bloque `json`, lo que facilita el parseo en pipelines automáticos.
- Integración con verificadores simbólicos: el invariante generado se pasa a UAutomizer (Ultimate) para intentar cerrar la prueba de la aserción.
- Capacidad conversacional heredada de Llama-3.1-Instruct, aunque el ajuste la especializa fuertemente hacia la tarea de verificación; no debe asumirse un rendimiento generalista intacto.
- Tool calling y function calling: no documentado en la model card; no disponible como capacidad garantizada.
- Multilingüismo: no declarado; el entrenamiento es en inglés técnico y C.

## Casos de uso

- Aceleración de pipelines de verificación formal: dado un programa C anotado con marcadores, el modelo propone un invariante por bucle que se inyecta en UAutomizer; en el split hard de InvBench esto reduce el tiempo medio de verificación de extremo a extremo de 186,4 s a 169,2 s frente al modelo base y de 193 s frente al verificador solo.
- Generación de candidatos de invariantes en herramientas de análisis estático: el modelo puede producir N invariantes por marcador (con temperatura > 0) y dejar que el verificador seleccione el primero que cierra la prueba, aprovechando la tasa de acierto del 45,5 %.
- Docencia y formación en verificación formal: sirve para ilustrar qué forma tiene un invariante inductivo útil para un verificador concreto, comparando la salida del modelo con la del oráculo.
- Investigación en curación de datos: el modelo es un artefacto reproducible del paper WONDA; sirve para experimentar con el filtrado por grade y medir su efecto en la tasa de verificación.
- Evaluación comparativa de SLMs para verificación: al estar basado en Llama-3.1-8B, es un punto de referencia directo frente a otros ajustes sobre el mismo base o frente a modelos mayores en la misma tarea.
- Integración en CI/CD de proyectos con anotaciones ACSL/asserts: se puede invocar vía transformers o TGI para generar invariantes candidatos en cada commit y validarlos con el verificador antes de fusionar.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (split hard de InvBench, media de 3 ejecuciones, base → este modelo):

| Metrica | Llama-3.1-8B-Instruct (base) | Wonda-V2-gt2-e3 | Verificador solo |
|---|---|---|---|
| Invariantes correctos (%) | 14,9 | 45,5 | — |
| Speedup rate (%) | 5,4 | 18,4 | — |
| VBP extremo a extremo (s) ↓ | 186,4 | 169,2 | 193,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~16 GB de pesos, más overhead de activaciones y KV cache; en la práctica unos 18-20 GB para secuencias cortas (la tarea genera como máximo 256 tokens nuevos según el ejemplo del autor).
- En cuantización de 8 bits (bitsandbytes) cabe en ~9-10 GB; en 4 bits, en ~5-6 GB. El autor no publica pesos cuantizados, pero al ser un Llama-3.1-8B estándar se pueden generar con llama.cpp o GPTQ/AWQ.
- GPU recomendadas: A100 40/80 GB o H100 para throughput alto en fp16; L40S o RTX 6000 Ada (48 GB) para servir varias instancias; RTX 4090 (24 GB) suficiente para una instancia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en fp16 y en RTX 3090/4080 (16-24 GB) con cuantización 8 bits o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, `device_map="auto"`), text-generation-inference (el repo declara `text-generation-inference` y `endpoints_compatible`), vLLM (compatible al ser arquitectura Llama), llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card usa `max_new_tokens=256`, lo que da una cota superior de longitud de salida por invocación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wonda-Llama3.1-8B-Instruct-V2-gt2-e3 | 8,03 B | no disponible (heredado 128k) | Invariantes de bucle C | llama3.1 | Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct (base) | 8,03 B | 128k | Propósito general | llama3.1 | Hugging Face |
| Modelos de propósito general tipo Qwen2.5-Coder-7B o DeepSeek-Coder-V2-Lite | 7-16 B | 32k-128k | Código general, no verificación formal | Apache 2.0 / otras | Hugging Face |

La comparación directa con alternativas de la misma categoría (SLMs ajustados específicamente para generación de invariantes) no está disponible en la informacion proporcionada; el paper WONDA es la referencia para comparativas completas.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de generar invariantes de bucle en C su rendimiento no está evaluado y probablemente degradado respecto al base.
- Riesgo de alucinación relevante: el 45,5 % de invariantes correctos implica que más de la mitad de las salidas no cierran la prueba; en producción es obligatorio validar cada invariante con el verificador antes de usarlo.
- El formato de salida es rígido (JSON de una línea con `marker` y `content`); desviaciones del prompt del sistema pueden romper el parseo.
- Idiomas no declarados; el entrenamiento es en inglés técnico y C, por lo que no se garantiza un buen comportamiento en castellano.
- Licencia llama3.1: uso comercial permitido bajo la Llama 3.1 Community License, con obligaciones de atribución y restricciones de la licencia de Meta (incluida la cláusula de 700 millones de usuarios mensuales). Verificar los términos antes de desplegar.
- Sin datos publicados sobre sesgos; al entrenarse sobre programas C sintéticos y benchmarks de verificación, los sesgos relevantes serían de tipo técnico (estilos de código, patrones de bucle sobrerrepresentados) más que sociales.
- El modelo se evaluó solo en el split hard de InvBench; la generalización a otros verificadores distintos de UAutomizer o a otros lenguajes no está demostrada.
- Repo de 16,1 GB: requiere espacio en disco y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/idopinto/Wonda-Llama3.1-8B-Instruct-V2-gt2-e3
- Paper (ICML 2026, PMLR): https://proceedings.mlr.press/v306/pinto26a.html
- arXiv: https://arxiv.org/abs/2603.15510
- Código: https://github.com/idopinto/wonda
- Project page: https://idopinto.github.io/wonda-project-page/
- Dataset de entrenamiento: https://huggingface.co/datasets/idopinto/Wonda-Training-Dataset-Full
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
