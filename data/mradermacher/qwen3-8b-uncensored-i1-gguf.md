# mradermacher/Qwen3-8B-Uncensored-i1-GGUF

## Resumen
Qwen3-8B-Uncensored-i1-GGUF es una coleccion de cuantizaciones GGUF generadas con imatrix (metodo i1) por mradermacher a partir del modelo base hletrd/Qwen3-8B-Uncensored, una variante "abliterated" y sin censura del Qwen3-8B de Alibaba. El modelo cuenta con 8.190.735.360 parametros totales y esta orientado a generacion de texto conversacional en ingles, con soporte para despliegue en vLLM y endpoints compatibles. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que ofrece un abanico amplio de niveles de cuantizacion (desde IQ1_S de 2,2 GB hasta Q6_K de 6,8 GB) que permiten ejecutar un modelo de 8B en hardware de consumo, desde GPUs con poca VRAM hasta equipos de gama alta. El proceso de "abliteration" elimina los mecanismos de rechazo del modelo original, lo que lo hace interesante para investigacion sobre alineamiento, evaluacion de sesgos y casos donde las politicas de seguridad del modelo base resultan demasiado restrictivas.

No se dispone de informacion detallada sobre la longitud de contexto, la composicion del dataset de entrenamiento ni resultados de benchmarks en la documentacion proporcionada; estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B; detalles especificos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix i1) |

## Arquitectura y entrenamiento
El modelo deriva de Qwen3-8B, un transformer denso de 8.190.735.360 parametros. La variante "Uncensored" de hletrd ha sido sometida a un proceso de abliteration, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, de modo que el modelo deja de negarse a responder ante ciertas peticiones. Sobre esa variante, mradermacher ha generado cuantizaciones GGUF con el metodo i1 (imatrix), que utiliza una matriz de importancia calculada sobre un corpus de calibracion para asignar mas bits a los tensores mas sensibles y menos a los menos relevantes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original o en la variante abliterated. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles, segun la model card.
- Razonamiento y respuesta a instrucciones generales heredadas de Qwen3-8B (no verificadas en la documentacion proporcionada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otros idiomas.
- Modo "thinking": no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- Comportamiento sin censura (abliterated): el modelo no aplica los filtros de rechazo del Qwen3-8B original.

## Casos de uso
- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de un LLM al eliminar la direccion de rechazo, comparando respuestas frente al Qwen3-8B original en tareas de evaluacion de sesgos y toxicidad.
- Evaluacion de tecnicas de cuantizacion: la coleccion incluye 24 niveles de cuantizacion desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), lo que permite medir la degradacion de calidad frente al tamano en un mismo modelo base.
- Despliegue en equipos de consumo: las variantes Q4_K_M (5,1 GB) o Q4_K_S (4,9 GB) caben en GPUs de 8 GB de VRAM y permiten ejecutar un modelo de 8B en portatiles o estaciones con RTX 3060/4060.
- Generacion de texto en ingles sin restricciones tematicas: util para proyectos de ficcion, guiones o contenido creativo donde las politicas de seguridad del modelo base bloquean respuestas legitimas.
- Experimentacion con vLLM y endpoints compatibles: el modelo esta etiquetado como compatible con vLLM, lo que facilita su integracion en pipelines de inferencia con API compatible con OpenAI.
- Analisis de robustez frente a jailbreaks: al carecer de filtros de rechazo, sirve como linea base para comparar la eficacia de mecanismos de seguridad en otros modelos.
- Prototipado rapido en local con llama.cpp u Ollama: los ficheros GGUF permiten cargar el modelo en herramientas de inferencia local sin necesidad de infraestructura en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 2,5 GB (IQ1_S, 2,2 GB de pesos) y 7,5 GB (Q6_K, 6,8 GB de pesos), mas overhead de contexto y KV cache.
- GPU recomendadas: para las cuantizaciones Q4_K_M y superiores, GPUs con 8-10 GB de VRAM (RTX 3060, RTX 4060, RTX 4070). Para IQ3 o inferiores, GPUs con 4-6 GB (GTX 1660, RTX 3050). En servidor, A100 o H100 no son necesarias para un modelo de 8B, pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060/4060 con cuantizaciones Q4 y en GPUs de 4 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiquetado como compatible), endpoints compatibles con OpenAI, transformers con soporte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Uncensored-i1-GGUF (este) | 8,19B | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated, 24 cuantizaciones |
| Qwen3-8B (original) | 8,19B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base con alineamiento estandar |
| hletrd/Qwen3-8B-Uncensored | 8,19B | no disponible | Apache 2.0 | safetensors | Modelo base antes de cuantizar |
| mradermacher/Qwen3-8B-Uncensored-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones sin imatrix |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de contexto para comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias
- El proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido que el Qwen3-8B original bloquearia; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser una variante abliterated, la degradacion de capacidades de razonamiento no esta cuantificada.
- Limitacion de idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada: no se puede garantizar el soporte de contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K) degradan notablemente la coherencia; la propia model card advierte que IQ1_S es "for the desperate" y Q2_K_S es "very low quality".
- El modelo no incluye datos de benchmarks, por lo que no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3-8B-Uncensored-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Qwen3-8B-Uncensored-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor: https://www.nethype.de/
