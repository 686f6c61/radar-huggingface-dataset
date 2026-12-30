# interwebguy/smoltrino

## Resumen

smoltrino es una compresión por poda (pruning) del modelo base Neutrino-2, desarrollado por Fermion Research, publicada por el usuario independiente interwebguy. Se trata de un modelo de lenguaje de arquitectura mixture-of-experts (MoE) que reduce el tamaño del archivo original de 4,80 GB a 3,77 GB (18,65B pesos totales, 17,67B activos), eliminando el 34,4% de los expertos y el 15,5% de las unidades internas de los expertos supervivientes, sin reentrenamiento.

El interés principal de smoltrino es su eficiencia de despliegue: según el autor, mantiene puntuaciones de benchmark prácticamente idénticas a Neutrino-2 (81,6 frente a 82,8 de media) con una "densidad de inteligencia" de 21,6 puntos por GB frente a 17,3 del original, y usa el formato de pesos propietario `.ncut3` que solo funciona con su motor de inferencia smolcore. No obstante, el modelo requiere Linux, una GPU NVIDIA con ~6 GB de memoria libre y Python 3.11+, y ha sido probado únicamente en una RTX 5070.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Neutrino-2 |
| Parametros totales | 18,65B |
| Parametros activos | 17,67B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato propietario `.ncut3`; el tamaño del archivo es 3,77 GB) |
| Idiomas soportados | no disponible |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | `.ncut3` (propietario de smolcore) más `smolcore_side.pt` auxiliar |

## Arquitectura y entrenamiento

smoltrino no se entrena desde cero: es un proceso de poda estructural aplicado sobre Neutrino-2 (base_model de FermionResearch). Concretamente, el autor elimina el 34,4% de las unidades de experto (685 de 3.072 expertos se eliminan por completo) y recorta el 15,5% de las unidades dentro de los expertos restantes. Los pesos que se conservan son idénticos a nivel de bit a los del modelo original, sin reentrenamiento ni ajuste posterior. Como resultado, los parámetros activos son 17,67B de un total de 18,65B.

El autor indica que el proceso de poda se apoya en rotaciones y niveles de números extraídos de Neutrino-2 mediante software de Fermion y almacenados en `smolcore_side.pt`, necesarios para que smolcore decodifique los pesos. No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens o si hubo RLHF/DPO, más allá de que Neutrino-2 deriva de Inkling-2-Mini de Thinking Machines Lab (licencia Apache 2.0).

## Capacidades

- Generación de texto y razonamiento general (evaluado en MMLU-Pro y Global-MMLU).
- Matemáticas (MATH-500) y generación de código (HumanEval+).
- Cumplimiento de instrucciones (IFEval) y uso de herramientas / function calling (BFCL, 93,5 sobre 200 preguntas).
- Razonamiento multi-paso sobre documentos largos y tarea de lectura multi-párrafo con capacidad de rechazo cuando la respuesta no está presente (MuSiQue).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ventana de contexto: no disponible.

## Casos de uso

- Inferencia de bajo consumo en GPUs de consumo: el modelo cabe en aproximadamente 4,72 GB pico de memoria en smolcore, lo que permite desplegarlo en tarjetas NVIDIA con ~6 GB de memoria libre (probado en RTX 5070) y correr localmente a 139,4 tokens/s sostenidos.
- Prototipado de asistentes con tool calling: el alto resultado en BFCL (93,5%) lo hace adecuado para agentes que invocan funciones en entornos controlados.
- Generación de código asistida: con HumanEval+ de 89,0%, puede integrarse en editores o pipelines de revisión en un portátil con GPU NVIDIA.
- Evaluación de compresión de MoE: como referencia para investigadores que estudian técnicas de poda y su impacto en benchmarks fijos.
- Tareas de comprensión lectora multi-párrafo: el resultado en MuSiQue (68,45%) muestra retención razonable al aplicar el modelo a resúmenes y QA sobre documentos.
- Laboratorio educativo de motores de inferencia: sirve para experimentar con el motor smolcore y su servidor compatible con clientes OpenAI en `http://127.0.0.1:8000`.

## Benchmarks y rendimiento

| Benchmark | smoltrino (3,77 GB) | Neutrino-2 (4,80 GB) |
|---|---|---|
| MMLU-Pro (300 preguntas) | 79,3 | 78,7 |
| Global-MMLU (240 preguntas) | 75,8 | 75,4 |
| IFEval (150 preguntas) | 93,3 | 92,7 |
| TriviaQA (150 preguntas) | 45,3 | 46,0 |
| MATH-500 (100 preguntas) | 95,0 | 98,0 |
| HumanEval+ (100 preguntas) | 89,0 | 92,0 |
| BFCL (200 preguntas) | 93,5 | 96,5 |
| Media | 81,6 | 82,8 |
| Puntos por GB | 21,6 | 17,3 |
| MuSiQue (2.000 preguntas) | 68,45% (1.369 aciertos) | 68,40% (1.368 aciertos) |

El autor advierte de que estas cifras provienen de subconjuntos fijos evaluados en su propio motor (Fermion 0.3.24 para Neutrino-2 con las partes eliminadas desactivadas; smolcore para la prueba de lectura) y no deben compararse directamente con puntuaciones publicadas.

## Requisitos de hardware

- VRAM estimada: ~4,72 GB pico en smolcore (frente a 5,77 GB de Neutrino-2 en el mismo motor).
- GPU recomendadas: GPU NVIDIA con ~6 GB de memoria libre; probado por el autor en una RTX 5070. No hay datos de A100, H100 ni otras tarjetas.
- Consumer GPU: sí cabe en GPUs NVIDIA de gama media con ≥6 GB (p. ej. RTX 5070); no hay confirmación para otras.
- Despliegue: exclusivamente mediante el motor smolcore (Python ≥3.11, Linux, CUDA). llama.cpp, transformers y el motor de Fermion no pueden abrir el archivo `.ncut3`.
- Latencia y throughput: 139,4 tokens/s sostenidos y 145,1 en pasos individuales en RTX 5070; smolcore 0.5.0 reduce el tiempo de lectura de prompts un 36% (2.019 tokens en 0,63 s frente a 0,98 s) y acelera la escritura un 25% a temperatura 0,6.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Licencia | Formato | Motor |
|---|---|---|---|---|---|
| smoltrino | 18,65B (17,67B activos) | 3,77 GB | Fermion Community License 1.1 | `.ncut3` propietario | smolcore |
| Neutrino-2 | no disponible | 4,80 GB | Fermion Community License 1.1 | original de Fermion | Fermion 0.3.24 |
| Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks, contexto ni licencia de terceros comparables fuera de la familia Neutrino. smoltrino y Neutrino-2 comparten arquitectura y licencia; la diferencia está en el tamaño y en el motor de ejecución.

## Limitaciones y advertencias

- Dependencia total: el modelo solo funciona con smolcore; no se puede cargar en llama.cpp, transformers, vLLM, Ollama ni en el motor de Fermion.
- Cifras de benchmarks no comparables con resultados publicados: son subconjuntos fijos evaluados en el motor del autor y con el modelo original parcialmente desactivado.
- Licencia restrictiva: Fermion Community License 1.1 permite uso personal, de investigación y educativo, y comercial solo para organizaciones con menos de 1 millón de USD en ingresos y financiación; el uso comercial debe registrarse previamente con Fermion. Además hereda obligaciones de la licencia Apache 2.0 de Inkling-2-Mini (ver NOTICE).
- Sin reentrenamiento tras la poda: los pesos supervivientes son idénticos a nivel de bit, por lo que los sesgos y capacidades del modelo base persisten; no se han publicado análisis de sesgos.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; el rendimiento en TriviaQA (45,3%) sugiere limitaciones en recuperación de conocimiento factual.
- Idiomas soportados y longitud de contexto no disponibles.
- Solo probado por el autor en una RTX 5070 con Linux; otros entornos son no verificados.
- No está respaldado ni fabricado por Fermion Research.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/interwebguy/smoltrino
- Repositorio del motor smolcore: https://github.com/justanotherinternetguy/smolcore
- Writeup del autor: https://internetguy.dev/smoltrino.html
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
