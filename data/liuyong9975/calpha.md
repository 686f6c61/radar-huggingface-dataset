# liuyong9975/Calpha

## Resumen

Calpha es un modelo de lenguaje conversacional especializado en el plegamiento de proteinas, desarrollado por Yong Liu y publicado bajo el identificador `liuyong9975/Calpha`. Se construye sobre Qwen3.5-9B, al que se anade un adaptador que inyecta caracteristicas por residuo del codificador ESM2-3B congelado y una pequena front-end de condicionamiento (8,4 M de parametros) que conecta los estados ocultos del modelo con la cabeza de flow-matching SimpleFold-3B, tambien congelada. El resultado es un sistema que recibe una secuencia de aminoacidos dentro de un turno de chat ordinario y responde con un token `<structure>` seguido de coordenadas atomicas.

El modelo aborda la pregunta de si un LLM de proposito general puede adquirir capacidades nativas de biologia estructural sin perder sus habilidades linguisticas. La propuesta es integrar el plegamiento como una tarea mas dentro del espacio de chat, en lugar de entrenar un predictor de estructura dedicado. La relevancia actual reside en que es uno de los primeros intentos documentados de acoplar un LLM de 9B con una cabeza generativa de estructuras, con resultados y limitaciones publicados de forma transparente.

Los resultados son mixtos y el propio autor lo reconoce: Calpha obtiene TM-score de 0,807 en FoldBench-334, 0,635 en CASP16 y 0,900 en CAMEO-2025, por debajo del control sin LLM (ESM2 directamente a SimpleFold-3B) en dos de los tres conjuntos y por debajo de ESMFold en FoldBench-334 y CASP16. El modelo es, por tanto, mas interesante como plataforma de investigacion que como herramienta de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Qwen3.5-9B) + adaptador ESM2 + front-end de condicionamiento + cabeza flow-matching SimpleFold-3B |
| Parametros totales | 9B (LLM) + 27M (adaptador ESM2) + 8,4M (front-end); ESM2-3B y SimpleFold-3B congelados y descargados aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | mixta: `llm/`, adaptador, front-end y codigo bajo Apache 2.0; SimpleFold-3B bajo Apple Machine Learning Research Model License (solo investigacion); el conjunto solo puede usarse bajo estos terminos |
| Formato de pesos | safetensors (LLM en `llm/`, adaptador y front-end en safetensors independientes) |

## Arquitectura y entrenamiento

Calpha combina tres componentes: Qwen3.5-9B como modelo de lenguaje, ESM2-3B congelado como extractor de caracteristicas por residuo y SimpleFold-3B congelado como cabeza generativa de coordenadas mediante flow-matching. Un adaptador de 27 M de parametros inyecta las caracteristicas de ESM2 en los embeddings de los tokens de aminoacido, y una front-end de 8,4 M de parametros transforma los estados ocultos de nueve capas del LLM en el condicionamiento que consume la cabeza. El modelo se activa con un token especial `<structure>` que el LLM emite cuando se le pide una estructura.

El entrenamiento se realizo en dos etapas. En la primera se entrenaron conjuntamente Qwen3.5-9B, el adaptador ESM2 y una cabeza SimpleFold-100M inicializada desde sus pesos publicos, durante 2B de tokens con tres objetivos: entropia cruzada de lenguaje, entropia cruzada del trigger y la perdida de flow-matching de la cabeza. Los datos linguisticos fueron 75 % tareas de proteinas y 25 % texto general en ingles y razonamiento; los datos estructurales, 84.658 cadenas PDB recortadas a 256 residuos. En la segunda etapa se congelaron el LLM y SimpleFold-3B y solo se entreno la front-end: 20.000 pasos con recorte de 256 residuos y 10.000 pasos adicionales con recorte de 512 (batch efectivo 64, learning rate 1e-4, EMA 0,999), aproximadamente 11 horas en ocho GPU H200.

La innovacion principal es el acoplamiento de un LLM con una cabeza de difusion/flow-matching para generar estructuras 3D a partir de lenguaje natural, manteniendo el modelo conversacional intacto en su interfaz. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles heredada de Qwen3.5-9B (con degradacion medida en MMLU-Pro).
- Plegamiento de proteinas de cadena unica a partir de secuencia de aminoacidos, produciendo coordenadas atomicas completas.
- Emision del token especial `<structure>` como activador de la prediccion estructural dentro de un turno de chat.
- Procesamiento de caracteristicas por residuo mediante ESM2-3B integrado en los embeddings.
- Generacion de estructuras mediante flow-matching con la cabeza SimpleFold-3B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de plegamiento nativo en chat; sin vision, audio ni thinking mode documentados.

## Casos de uso

- Investigacion en integracion de LLM y biologia estructural: Calpha sirve como plataforma para estudiar como un LLM de proposito general puede adquirir tareas cientificas sin perder sus habilidades linguisticas, comparando el control sin LLM frente al sistema completo.
- Prototipado de asistentes cientificos conversacionales: un investigador puede pedir una estructura en lenguaje natural dentro de un chat y recibir coordenadas, lo que facilita interfaces exploratorias para hipotesis estructurales.
- Generacion de estructuras de proteinas de cadena unica de 100 a 300 residuos: en este rango el autor no detecta perdida de precision frente al control, por lo que es adecuado para tareas exploratorias en ese tamano.
- Docencia y divulgacion: el modelo permite mostrar en un unico turno de chat el flujo secuencia-estructura, util para demostraciones de plegamiento asistido por IA.
- Benchmarking de arquitecturas hibridas LLM + cabeza generativa: los pesos y las salidas de benchmark publicadas permiten reproducir y comparar variantes de condicionamiento.
- Analisis de sensibilidad al prompting: dado que la precision se midio con una unica formulacion de peticion, el modelo es util para estudiar como varia la calidad estructural segun la frase de solicitud.
- Generacion de estructuras para cribado preliminar en investigacion academica: con la advertencia de que no debe usarse en contextos clinicos ni diagnosticos y de que la licencia de SimpleFold restringe el uso a investigacion.

## Benchmarks y rendimiento

TM-score sobre carbonos alfa, una muestra por diana, fallos contados como cero, todos los sistemas evaluados por el mismo programa.

| Modelo | FoldBench-334 | CASP16 | CAMEO-2025 |
|---|---|---|---|
| Calpha | 0,807 | 0,635 | 0,900 |
| Control solo cabeza (ESM2 → SimpleFold-3B, sin LLM) | 0,822 | 0,682 | 0,917 |
| ESMFold | 0,869 | 0,762 | 0,905 |
| SimpleFold-3B | 0,842 | 0,704 | 0,938 |
| ESM3-open | 0,787 | 0,643 | 0,852 |
| DPLM-2 (650M) | 0,656 | 0,515 | 0,757 |
| Random walk (suelo) | 0,140 | 0,139 | 0,136 |

El autor informa de que, frente al control solo cabeza, no se detecta perdida de precision en cadenas de 100 a 300 residuos en ningun conjunto, y que la perdida es significativa en cadenas de 300 a 600 residuos en los tres conjuntos. Tambien se documenta una caida de MMLU-Pro de 0,774 a 0,703 durante el entrenamiento con proteinas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 48 GB en una sola GPU para el sistema completo, segun la model card.
- GPU recomendadas: una GPU con unos 48 GB (por ejemplo A6000, L40S, A100 de 40/80 GB, H100); el entrenamiento de la etapa 2 se realizo en ocho H200.
- Cabe en GPU de consumo: no para el sistema completo; el LLM `llm/` en bf16 (18 GB) podria cargarse por separado en GPUs de 24 GB, pero sin el adaptador y el codigo no produce estructuras.
- Opciones de despliegue: el LLM es un checkpoint estandar de `transformers`; el plegamiento requiere el paquete `calpha` (repositorio GitHub) y `ml-simplefold`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FoldBench-334 | CASP16 | CAMEO-2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Calpha | 9B + 27M + 8,4M (+ ESM2-3B y SimpleFold-3B) | no disponible | 0,807 | 0,635 | 0,900 | Mixta (Apache 2.0 + Apple research-only) | Hugging Face |
| SimpleFold-3B | 3B | no disponible | 0,842 | 0,704 | 0,938 | Apple research-only | GitHub apple/ml-simplefold |
| ESMFold | no disponible | no disponible | 0,869 | 0,762 | 0,905 | MIT (ESM) | Publico |
| ESM3-open | no disponible | no disponible | 0,787 | 0,643 | 0,852 | no disponible | Publico |

SimpleFold-3B y ESMFold superan a Calpha en dos de los tres conjuntos, y el control sin LLM supera a Calpha en FoldBench-334 y CASP16. La ventaja diferencial de Calpha no es la precision estructural sino la interfaz conversacional y la integracion con un LLM de proposito general.

## Limitaciones y advertencias

- El modelo de lenguaje no mejora la precision del plegamiento: Calpha esta por debajo del control solo cabeza en dos de tres conjuntos y por debajo de ESMFold en FoldBench-334 y CASP16.
- Por encima de 300 residuos el LLM cuesta precision en los tres conjuntos.
- El sistema depende de ESM2 y de los pesos de SimpleFold; sin ellos no funciona.
- La precision de MMLU-Pro cayo de 0,774 a 0,703 durante el entrenamiento con proteinas, lo que indica degradacion de habilidades linguisticas generales.
- Solo cadenas unicas y secuencia unica; no soporta ligandos ni complejos.
- La precision se midio solo sobre carbonos alfa, con una unica formulacion de peticion; no se evaluaron cadenas laterales, choques estericos ni otras formulaciones.
- No apto para uso clinico ni diagnostico.
- Licencia: el conjunto completo solo puede usarse bajo los terminos de la Apple Machine Learning Research Model License (solo investigacion), aunque el LLM y los adaptadores sean Apache 2.0. El uso comercial del sistema completo queda restringido.
- Riesgo de alucinacion estructural: al ser un modelo generativo, puede producir coordenadas plausibles pero incorrectas sin senal de incertidumbre documentada.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/liuyong9975/Calpha
- Pagina del proyecto: https://calpha-ai.com
- Codigo: https://github.com/yliust/Calpha
- Informe tecnico: https://huggingface.co/papers/2611.20986
- Licencia (NOTICE): https://github.com/yliust/Calpha/blob/main/NOTICE
- SimpleFold (Apple): https://github.com/apple/ml-simplefold
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
