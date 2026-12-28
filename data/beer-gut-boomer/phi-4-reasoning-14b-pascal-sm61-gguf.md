# Beer-Gut-Boomer/Phi-4-Reasoning-14B-Pascal-sm61-GGUF

## Resumen

Phi-4-Reasoning-14B-Pascal-sm61-GGUF es una cuantizacion comunitaria en formato GGUF v3 del modelo microsoft/Phi-4-reasoning, publicada por el usuario Beer-Gut-Boomer dentro de su coleccion "Pascal Factory". El objetivo no es crear un modelo nuevo, sino adaptar los pesos de un modelo de razonamiento de aproximadamente 14.659.507.200 parametros para que funcionen de forma nativa en GPU NVIDIA de arquitectura Pascal (sm_61), como la GTX 1080 Ti o la Tesla P40, evitando formatos (BF16, F16, IQ*, Q5_K, Q3_K) que ese hardware no puede ejecutar de forma eficiente.

El repositorio incluye dos variantes: una Q4_K_M de 11,60 GiB y una Q8_0 de 17,32 GiB, ambas derivadas de microsoft/Phi-4-reasoning y auditadas con el pipeline propietario "Pascal Factory", que aplica calibracion I-Matrix en FP64, ajuste QDoRA con merge en FP64 y una re-cuantizacion en una sola pasada sobre formatos puros de sm_61 (Q4_K, Q4_1, Q6_K, Q8_0 y F32 para normas y routers).

Su relevancia es acotada pero practica: permite ejecutar un modelo de razonamiento de 14B en GPUs antiguas con soporte DP4A y sm_61, un nicho muy activo en despliegues locales. El autor indica que no se han ejecutado todavia los benchmarks completos (N=200) sobre estos pesos, por lo que se trata de una version de prueba comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo phi3 (identificador de arquitectura GGUF: `phi3`), segun la auditoria del repo |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (11,60 GiB) y Q8_0 (17,32 GiB) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (archivos: `phi-4-reasoning-14b-PF-Q4_K_M.gguf`, `phi-4-reasoning-14b-PF-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un modelo denso de aproximadamente 14B parametros; la cuantizacion conserva la arquitectura `phi3` detectada por la herramienta de auditoria con n=243 tensores. No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion, ni uso de RLHF, DPO o tecnicas de refuerzo del modelo base en la documentacion proporcionada.

Lo relevante de esta version es el proceso de optimizacion aplicado, denominado "Tier-3 · FP64 I-Matrix + QDoRA -> Pascal Requant". Segun la model card, el pipeline consiste en: calibracion I-Matrix acumulada en FP64 sobre los pesos de alta precision; ajuste con QDoRA de 250 pasos; merge del adaptador en FP64 mediante CUDA; y una re-cuantizacion en una sola pasada a formatos puros de Pascal (Q4_K, Q4_1, Q6_K, Q8_0 y F32 para normas, routers y SSM). El objetivo es tener cero tensores en BF16, F16, IQ*, Q3_K, Q5_K o F64 en disco, de modo que el modelo se ejecute integramente en el conjunto de instrucciones y formatos nativos de sm_61 con DP4A. La auditoria reportada indica `issues=0` para ambos archivos.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, heredados de Phi-4-reasoning (etiquetas think para el modo de razonamiento, segun el modelo base).
- Razonamiento matematico y resolucion de problemas (el autor menciona pruebas previstas con GSM8K).
- Razonamiento logico y comprension de lectura implicita (pruebas previstas con ARC-C y MMLU-Pro).
- Generacion de codigo (pruebas previstas con HumanEval).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no detalladas; el modelo base las soporta de forma generica, pero no hay datos especificos en esta ficha.
- Capacidades multilingues: no disponibles (no se indican idiomas en los metadatos).
- Capacidad especial de hardware: ejecucion nativa en GPU Pascal sm_61 con DP4A.

## Casos de uso

- Ejecucion local de un modelo de razonamiento de 14B en GPUs Pascal: es el caso de uso principal; la cuantizacion Q4_K_M permite cargar el modelo en tarjetas de 12 GB o mas (por ejemplo, GTX 1080 Ti) sin aritmetica BF16/F16 no soportada.
- Servidores de inferencia economicos con Tesla P40: la variante Q4_K_M cabe en los 24 GB de una P40 y permite reutilizar infraestructura de datacenter antigua para tareas de razonamiento.
- Evaluacion comunitaria y contribucion a benchmarks: el autor invita explicitamente a ejecutar GSM8K, ARC-C, MMLU-Pro y HumanEval sobre estos pesos, por lo que es adecuado como sujeto de estudio para equipos que quieran validar el efecto de la requantizacion Pascal.
- Prototipado de asistentes conversacionales con razonamiento: el formato GGUF y la compatibilidad con Ollama y llama.cpp facilitan integraciones rapidas en aplicaciones locales e intranets.
- Generacion de codigo en entornos sin acceso a la nube: un modelo de 14B con razonamiento puede asistir en tareas de programacion en equipos de desarrollo con GPU modestas.
- Educacion e investigacion: estudio comparativo entre el modelo original y la version requantizada para evaluar el impacto de la cuantizacion y del ajuste QDoRA/I-Matrix en tareas de razonamiento.
- Automatizacion de pipelines offline: uso en entornos air-gapped donde no se permite enviar datos a APIs externas, ejecutando el modelo con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que todavia no se ha ejecutado la suite completa N=200 sobre estos pesos y solicita a la comunidad que comparta resultados de GSM8K, ARC-C, MMLU-Pro y HumanEval.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 11,60 GiB en disco; Q8_0 ocupa 17,32 GiB. La memoria de inferencia real depende del contexto y del backend, pero se situa en torno a esas cifras mas overhead.
- GPU objetivo: NVIDIA Pascal sm_61 con DP4A, como GTX 1080 Ti (11 GB), GTX 1070/1080, Tesla P40 (24 GB) y Quadro P-series. La Q4_K_M encaja en 11-12 GB con margen ajustado; la Q8_0 requiere una P40 o similar.
- GPUs recomendadas (fuera del objetivo Pascal): no se indican; cualquier GPU moderna con llama.cpp puede ejecutar estos archivos, pero la optimizacion esta pensada para sm_61.
- Cabe en consumer GPU: si, en GTX 1080 Ti con Q4_K_M (al limite) y en Tesla P40 con ambas variantes.
- Opciones de despliegue: llama.cpp, Ollama (deteccion automatica de Q4_K_M) y cualquier runtime compatible con GGUF v3; el autor menciona auto-deteccion por parte de Hugging Face Hub, Ollama y llama.cpp.
- Latencia y throughput: no disponibles.
- Verificacion de integridad: `sha256sum -c SHA256SUMS.txt` con los prefijos `507d15c4b311f1ac` (Q4_K_M) y `d8a64ce391b9a983` (Q8_0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Objetivo de hardware |
|---|---|---|---|---|---|
| Phi-4-Reasoning-14B-Pascal-sm61-GGUF (esta ficha) | 14.659.507.200 | no disponible | GGUF Q4_K_M (11,60 GiB) y Q8_0 (17,32 GiB) | MIT | NVIDIA Pascal sm_61 con DP4A |
| microsoft/Phi-4-reasoning | 14B (aproximado) | no disponible en la informacion proporcionada | safetensors (pesos originales) | MIT | GPUs modernas (BF16/F16) |
| Otras cuantizaciones comunitarias de Phi-4-reasoning en GGUF | 14B (aproximado) | no disponible | GGUF generico (Q4_K_M, Q5_K, Q6_K, etc.) | MIT | GPUs modernas; no necesariamente enfocadas en sm_61 |
| Modelos de razonamiento de 14B en GGUF (varios autores) | ~14B | no disponible | GGUF | variable | no disponible |

La diferencia clave frente al modelo base y a las cuantizaciones genericas es la eliminacion de tensores BF16/F16/IQ*/Q5_K y la aplicacion de I-Matrix en FP64 mas QDoRA antes de la re-cuantizacion, buscando mantener precision en hardware Pascal. No hay datos de benchmarks comparativos que permitan cuantificar la perdida o ganancia de calidad.

## Limitaciones y advertencias

- Version de prueba comunitaria: no se han ejecutado los benchmarks N=200, por lo que no hay evidencia cuantitativa de calidad sobre estos pesos concretos.
- Riesgo de alucinacion: no cuantificado; es inherente a los modelos de razonamiento de ~14B y puede verse afectado por la cuantizacion a 4 bits.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: los metadatos del Hub no declaran idiomas soportados; no se puede asumir multilingue sin verificar el modelo base.
- Restricciones de licencia: MIT, por lo que el uso comercial esta permitido siempre que se mantenga el aviso de copyright; conviene revisar las condiciones del modelo base y del pipeline de cuantizacion.
- Dependencia de hardware: las variantes estan optimizadas para sm_61; en otras arquitecturas funcionaran, pero sin la ventaja de rendimiento prevista y con posibles diferencias en la calidad numerica.
- Integridad: existen riesgos tipicos de cuantizaciones comunitarias; se recomienda verificar los SHA-256.
- Autor unico y proyecto personal: soporte limitado; la coleccion "Pascal Factory" se actualiza de forma irregular.
- Sin datos de contexto maximo: no se puede planificar usos con contextos largos sin consultar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Phi-4-Reasoning-14B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Coleccion Pascal Factory: https://huggingface.co/Beer-Gut-Boomer/pascal-sm-61-tuned-llm-and-engine-suite-6b201cb3437f5c528d392120
- Guia visual de la arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
