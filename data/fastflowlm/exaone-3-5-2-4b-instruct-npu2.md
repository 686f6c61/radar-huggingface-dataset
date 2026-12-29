# FastFlowLM/EXAONE-3.5-2.4B-Instruct-NPU2

## Resumen

EXAONE-3.5-2.4B-Instruct-NPU2 es una cuantización a 4 bits (Q4_K) del modelo instructivo EXAONE 3.5 de 2,4 mil millones de parámetros de LG AI Research, empaquetada por FastFlowLM en el formato propietario `q4nx` para ejecutarse en la NPU AMD Ryzen AI (XDNA 2) mediante el runtime FastFlowLM (`flm`). El modelo base es bilingüe inglés-coreano, con arquitectura transformer de 30 capas, tamaño oculto 2560, SwiGLU de 7168 y 32 cabezas de atención con 8 cabezas clave/valor (GQA) y embeddings atados.

La relevancia de esta ficha es que demuestra la viabilidad de ejecutar un modelo conversacional de 2,4B completamente en la NPU de un SoC AMD Ryzen AI, sin GPU dedicada, con una ventana de contexto de 32 768 tokens y un rendimiento medido de ~30-33 tokens/s en decodificación sobre un Ryzen AI MAX+ PRO 395. No obstante, los ficheros solo son cargables por FastFlowLM y la licencia restringe el uso a investigación y fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE 3.5), 30 capas, hidden 2560, SwiGLU 7168, 32 cabezas Q y 8 KV (GQA), embeddings atados |
| Parametros totales | 2,4 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens |
| Tipos de cuantizacion | Q4_K (matrices de proyección y MLP), Q8_0 (cabeza de salida), BF16 (embeddings y normas) |
| Idiomas soportados | inglés y coreano |
| Licencia | EXAONE AI Model License Agreement 1.1 - NC (solo investigación y uso no comercial) |
| Formato de pesos | `q4nx` (formato propietario de FastFlowLM; no cargable por otros runtimes) |
| Modelo base | LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (revisión `ccce25bd`) |
| Libreria / runtime | FastFlowLM (`flm`) >= v1.0.18 |
| Tamano del repositorio | 2,0 GB |
| Hardware objetivo | NPU AMD Ryzen AI (XDNA 2) |

## Arquitectura y entrenamiento

El modelo es una cuantización del EXAONE-3.5-2.4B-Instruct de LG AI Research. La arquitectura es un transformer decoder-only con 30 capas, dimensión oculta 2560, feed-forward SwiGLU de 7168 y atención con 32 cabezas de consulta y 8 de clave/valor (GQA), con embeddings atados entre entrada y salida. El proceso de cuantización parte de los pesos BF16 y aplica Q4_K a las matrices de proyección y MLP, Q8_0 a la cabeza de salida y mantiene embeddings y normas en BF16. La matriz de importancia empleada para el Q4_K proviene de la cuantización GGUF de bartowski.

No se dispone de información en la model card sobre el dataset de entrenamiento, el número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones de decodificación del modelo base. Los cambios respecto al modelo base son únicamente la cuantización y el formato de fichero `q4nx`. La precisión frente al BF16 se ha medido en modo teacher-forced sobre 3 569 posiciones de 7 familias de tareas: coincidencia del token top-1 del 94,51 % y divergencia KL media de 0,029 (logprobs top-20).

## Capacidades

- Generación de texto conversacional en inglés y coreano.
- Razonamiento y respuesta a instrucciones (modelo instruct).
- Generación de código (familia de tareas `code` evaluada con 96,4 % de coincidencia top-1 frente a BF16).
- Capacidad de seguimiento de instrucciones multi-turno y conversaciones con contexto largo (hasta 32 768 tokens).
- No dispone de modo de pensamiento (thinking) ni de tool calling / function calling, según la model card.
- No soporta visión ni audio: entrada y salida únicamente de texto.
- No soporta etiquetas think ni razonamiento extendido explícito.

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: el modelo corre íntegramente en la NPU (XDNA 2) mediante `flm serve`, gestionando conversaciones multi-turno con hasta 32 768 tokens de contexto sin consumir GPU dedicada.
- Chat de atención al cliente en inglés o coreano para despliegues on-device: al ejecutarse en NPU con ~30 tokens/s de decodificación, permite respuestas interactivas en tiempo real en dispositivos sin GPU.
- Generación y asistencia de código en entornos de desarrollo locales: la familia de tareas `code` muestra un 96,4 % de coincidencia top-1 con el modelo BF16, lo que lo hace adecuado para autocompletado y explicación de fragmentos en un IDE sin conexión.
- Resumen y análisis de documentos de hasta ~32k tokens en dispositivos de borde: útil para procesar informes o correos largos localmente, sin enviar datos a la nube.
- Prototipado de investigación en IA sobre NPU: al ser un modelo pequeño (2,4B) cuantizado a 4 bits, permite experimentar con inferencia en hardware AMD Ryzen AI en entornos de laboratorio con fines no comerciales.
- Evaluación de pipelines de cuantización NPU: el modelo sirve como referencia para comparar la fidelidad de Q4_K frente a BF16 (KL 0,029) y para validar el runtime FastFlowLM en tareas de chat, razonamiento y código.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). En su lugar, reporta métricas de fidelidad frente al modelo BF16 en modo teacher-forced (3 569 posiciones, 7 familias de tareas):

| Familia de tarea | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 493 | 0,065 | 85,2 % |
| chat | 219 | 0,052 | 90,9 % |
| reason | 1 819 | 0,017 | 97,4 % |
| code | 384 | 0,023 | 96,4 % |
| tools | 275 | 0,016 | 97,8 % |
| long | 192 | 0,053 | 89,6 % |
| multi | 187 | 0,042 | 92,0 % |
| **total** | **3 569** | **0,029** | **94,5 %** |

Rendimiento medido en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB DRAM), Ubuntu 24.04, build de desarrollo de FastFlowLM 1.0.18, modo de energía NPU por defecto, `flm serve` (XRT), mediana de 5 peticiones:

| Prompt | 128 tokens | 1k tokens | 2k tokens |
|---|---:|---:|---:|
| Decodificación (tokens/s) | 33,4 | 31,7 | 29,9 |

Un prompt de 2k tokens se procesa a 4 280 tokens/s, con el primer token tras 0,55 s.

## Requisitos de hardware

- VRAM/RAM: no se indica un requisito mínimo explícito; el repositorio ocupa 2,0 GB y la inferencia se ejecuta en la NPU XDNA 2 con memoria del sistema (se probó en un equipo con 128 GB de DRAM).
- GPU recomendadas: no aplica GPU dedicada; el modelo está diseñado para la NPU AMD Ryzen AI (XDNA 2).
- Hardware probado: AMD Ryzen AI MAX+ PRO 395 (Strix Halo) bajo Ubuntu 24.04.
- No cabe en GPU consumer convencionales por diseño: el formato `q4nx` solo lo carga FastFlowLM sobre NPU.
- Opciones de despliegue: únicamente FastFlowLM (`flm`) >= v1.0.18, con `flm run exaone3.5:2.4b` o `flm serve exaone3.5:2.4b`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 29,9 a 33,4 tokens/s según longitud de prompt; prefill de 4 280 tokens/s; primer token a 0,55 s con prompt de 2k tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-3.5-2.4B-Instruct-NPU2 (esta ficha) | 2,4B | 32 768 | `q4nx` / FastFlowLM (NPU XDNA 2) | EXAONE 1.1 - NC (no comercial) | Hugging Face, runtime FLM |
| EXAONE-3.5-2.4B-Instruct-Q80-NPU2 | 2,4B | 32 768 | `q4nx` 8 bits / FastFlowLM | EXAONE 1.1 - NC | Hugging Face, runtime FLM; mayor precisión, mayor tamaño |
| LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct (base BF16) | 2,4B | 32 768 | Safetensors / transformers | EXAONE 1.1 - NC | Hugging Face |
| bartowski/EXAONE-3.5-2.4B-Instruct-GGUF | 2,4B | 32 768 | GGUF / llama.cpp | EXAONE 1.1 - NC | Hugging Face |

No se dispone de comparativas de rendimiento con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Licencia EXAONE AI Model License Agreement 1.1 - NC: uso restringido a investigación y fines no comerciales; es obligatorio leerla antes de usar o redistribuir los pesos.
- El formato `q4nx` es propietario de FastFlowLM: los ficheros no son cargables por otros runtimes (llama.cpp, vLLM, Ollama, TGI).
- Dependencia de hardware: requiere una NPU AMD Ryzen AI (XDNA 2) y FastFlowLM >= v1.0.18.
- Idiomas limitados a inglés y coreano; no hay soporte declarado de castellano.
- Sin modo de pensamiento ni tool calling / function calling, lo que limita su uso en pipelines de agentes.
- Sin capacidades multimodales (ni visión ni audio).
- Riesgo de alucinación inherente a un modelo de 2,4B cuantizado a 4 bits; la cuantización introduce divergencia frente al BF16 (KL medio 0,029, coincidencia top-1 del 94,5 % en teacher-forced).
- Las métricas de precisión son teacher-forced y no comparables con mediciones sobre texto de corpus.
- El modelo es una derivación de EXAONE 3.5; los sesgos del modelo base no se han caracterizado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/EXAONE-3.5-2.4B-Instruct-NPU2
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-2.4B-Instruct
- Versión 8 bits: https://huggingface.co/FastFlowLM/EXAONE-3.5-2.4B-Instruct-Q80-NPU2
- Cuantización GGUF de bartowski (matriz de importancia): https://huggingface.co/bartowski/EXAONE-3.5-2.4B-Instruct-GGUF
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Guía del modelo: https://fastflowlm.com/docs/models/exaone/
- Benchmarks: https://fastflowlm.com/docs/benchmarks/exaone3.5_results/
