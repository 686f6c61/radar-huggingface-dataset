# Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E4B-it-Pascal-sm61-GGUF es una cuantización GGUF del modelo google/gemma-4-E4B-it, publicada por el usuario Beer-Gut-Boomer. Se trata de un adaptador LoRA fusionado sobre el modelo base y optimizado específicamente para GPUs NVIDIA de arquitectura Pascal con compute capability 6.1 (sm61), incorporando kernels compatibles con DP4A y cuantizaciones generadas con imatrix.

El propósito principal es hacer viable la inferencia de un modelo de la familia Gemma 4 de 4B parámetros en hardware antiguo (GTX 10xx, Tesla P40/P100), donde las cuantizaciones estándar de llama.cpp suelen ser incompatibles o ineficientes. La ficha se publica bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y cuenta con más de 5400 descargas.

La relevancia actual radica en la reutilización de hardware legacy para cargas de inferencia local: permite desplegar un modelo conversacional moderno en GPUs sin tensor cores ni soporte nativo de FP16 acelerado, ampliando la vida útil de flotas existentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it) |
| Parámetros totales | no disponible (el recuento del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K, Q6_K, Q8_0 (generadas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una adaptación LoRA (sfnx/polystrata) fusionada sobre google/gemma-4-E4B-it, un modelo de la familia Gemma 4 con aproximadamente 4B parámetros efectivos. La arquitectura subyacente corresponde a la del modelo base de Google, si bien la model card no detalla si se trata de un transformer denso o de una variante MoE.

La aportación técnica principal de esta publicación no es el entrenamiento desde cero, sino la optimización de inferencia para sm61: kernels DP4A para acelerar operaciones de cuantización en GPUs Pascal, cuantizaciones calibradas mediante imatrix para reducir la pérdida de calidad en Q4_K, y compatibilidad con llama.cpp y endpoints compatibles. No se dispone de información sobre el dataset de entrenamiento del LoRA, el número de tokens utilizados ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat (tag conversational).
- Razonamiento y respuesta a instrucciones heredadas del modelo base Gemma-4-E4B-it.
- Capacidad multilingüe: no disponible en la model card (depende del modelo base).
- Soporte de tool calling / function calling: no disponible explícitamente.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente.
- Inferencia optimizada en GPUs Pascal (sm61) mediante DP4A.
- Compatible con llama.cpp y servidores con API compatible con endpoints.

## Casos de uso

- Despliegue local en estaciones con GTX 1060/1070/1080: el modelo puede ejecutarse en cuantización Q4_K aprovechando DP4A, permitiendo asistentes conversacionales en equipos sin tensor cores.
- Servidores con Tesla P40 o P100 en entornos de laboratorio: la cuantización Q8_0 permite servir un modelo de 4B con buena fidelidad en GPUs de 16-24 GB de VRAM a bajo coste.
- Prototipado de chatbots internos con llama.cpp: la compatibilidad con endpoints permite integrarlo en aplicaciones web mediante la API compatible de llama-server.
- Evaluación de calidad de cuantizaciones imatrix: útil para investigadores que comparan Q4_K, Q6_K y Q8_0 sobre el mismo modelo base en hardware homogéneo.
- Educación y experimentación: permite a estudiantes probar modelos modernos en hardware asequible de segunda mano.
- Pipelines de generación de texto en entornos air-gapped: al ser GGUF y ejecutable con llama.cpp, no requiere conexión a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; depende del tamaño real del modelo base y de la cuantización elegida (Q4_K, Q6_K o Q8_0). El repo ocupa 19.5 GB en total, lo que sugiere que contiene múltiples ficheros de cuantización.
- GPU recomendadas: NVIDIA Pascal con sm61 (GTX 1060, GTX 1070, GTX 1080, GTX 1080 Ti, Tesla P40, Tesla P100, Quadro P-series). El modelo está específicamente optimizado para esta arquitectura.
- Compatibilidad con consumer GPU: sí, en GPUs Pascal; no está indicado soporte para arquitecturas más antiguas (Maxwell, Kepler) ni más recientes (aunque llama.cpp podría ejecutarlo con los kernels estándar).
- Opciones de despliegue: llama.cpp (principal), servidores compatibles con endpoints, potencialmente Ollama si se importa el GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Optimización hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-Pascal-sm61-GGUF | no disponible (base ~4B) | no disponible | Pascal sm61 + DP4A | Apache 2.0 | Gated en HF |
| google/gemma-4-E4B-it | ~4B efectivos | no disponible | Estándar | Gemma terms | HF oficial |
| Cuantizaciones GGUF estándar de Gemma-4-E4B-it | ~4B | no disponible | Genéricas (AVX, CUDA estándar) | Según autor | Públicas |

La ventaja diferencial de esta ficha frente a las cuantizaciones estándar es la optimización específica para sm61, que puede traducirse en mayor velocidad en GPUs Pascal. Frente al modelo base original, ofrece formatos GGUF listos para llama.cpp, a costa de una posible pérdida de calidad por cuantización.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar.
- No se especifican los idiomas soportados ni el contexto máximo; conviene consultar la model card del modelo base google/gemma-4-E4B-it.
- Las cuantizaciones Q4_K pueden introducir degradación de calidad frente al modelo en precisión completa; se recomienda validar en la tarea concreta.
- La optimización DP4A está orientada a sm61; en otras arquitecturas el rendimiento puede no ser óptimo o requerir kernels alternativos.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de razonamiento complejo o matemáticas.
- No hay información sobre sesgos del adaptador LoRA ni sobre el dataset utilizado para su entrenamiento.
- La licencia Apache 2.0 aplica a esta publicación, pero el modelo base puede tener términos adicionales (Gemma terms) que deben respetarse.
- El recuento de parámetros del repo no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- llama.cpp: https://github.com/ggerganov/llama.cpp
