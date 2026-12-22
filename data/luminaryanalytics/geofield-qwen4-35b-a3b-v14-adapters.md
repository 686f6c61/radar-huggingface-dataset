# LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v14-Adapters

## Resumen

GeoField-Qwen4-35B-A3B-v14-Adapters es un conjunto de adaptadores LoRA de rango 32 publicado por LuminaryAnalytics sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador. El objetivo declarado del proyecto GeoField es mejorar el razonamiento matematico y la resolucion de problemas de competicion del modelo base mediante ajuste fino con RLVR (Reinforcement Learning with Verifiable Rewards).

El paquete contiene 380 tensores adaptadores con 22.609.920 parametros entrenables (aproximadamente 44 MB), configurados con rango 32, alpha 64 y escala 2.0, sobre un backbone denso de 190 objetivos. La relevancia actual radica en que los adaptadores permiten obtener mejoras sustanciales en benchmarks de matematicas (AIME, GSM8K) sin necesidad de reentrenar el modelo completo ni de redistribuir pesos de 35B, reduciendo el coste de almacenamiento y despliegue.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face; no hay datos disponibles sobre composicion del dataset de entrenamiento, procesos de RLHF/DPO ni evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores sobre un modelo base MoE Qwen4-35B-A3B) |
| Parametros totales | 22.609.920 parametros en los adaptadores (380 tensores) |
| Parametros activos | 3.000 millones en el modelo base (35B-A3B); no disponible para los adaptadores |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (adaptadores LoRA; tamano del repo 0.2 GB) |

Parametros adicionales del adaptador: rango 32, alpha 64, escala 2.0, 190 objetivos en backbone denso, 22.609.920 parametros, 44 MB.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA de rango 32 (alpha 64, escala 2.0) aplicados sobre el modelo base Qwen/Qwen4-35B-A3B, que emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos. Los adaptadores cubren 380 tensores sobre 190 objetivos del backbone denso, con un total de 22.609.920 parametros entrenables.

El entrenamiento se ha realizado mediante RLVR (Reinforcement Learning with Verifiable Rewards), una tecnica que utiliza senales de recompensa verificables automaticamente para optimizar el razonamiento del modelo en tareas con respuesta comprobable, como problemas matematicos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento ni si se aplicaron tecnicas adicionales como DPO o RLHF. La version del adaptador es v14 (etiquetada como v1.8.0 en la model card).

## Capacidades

- Razonamiento matematico avanzado: los resultados declarados (90,00% en AIME 24+25, 99,0% en GSM8K) indican capacidad para resolver problemas de competicion y aritmetica de varios pasos.
- Razonamiento general: 81,68% de media macro en Tier-1, segun la model card.
- Capacidad multilingue: 93,75% (15/16) en el conjunto Held-Out Polyglot-16, lo que sugiere competencia en tareas multilingues, aunque no se detallan los idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el RLVR sugiere razonamiento encadenado, pero no se documenta.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el adaptador esta optimizado para AIME y GSM8K, por lo que resulta adecuado para tutoria automatica, generacion de problemas resueltos y evaluacion de razonamiento matematico en entornos educativos.
- Generacion de soluciones paso a paso en plataformas educativas: el RLVR con recompensas verificables tiende a producir cadenas de razonamiento mas fiables en problemas con respuesta comprobable, lo que reduce la tasa de alucinacion en aritmetica.
- Evaluacion comparativa de tecnicas de RLVR: al ser un adaptador pequeno (44 MB) sobre un modelo base conocido, sirve como referencia reproducible para investigadores que estudian el impacto de RLVR en modelos MoE.
- Despliegue con coste reducido: al ser un adaptador LoRA, puede cargarse sobre el modelo base Qwen4-35B-A3B sin duplicar pesos, lo que facilita servir multiples variantes especializadas en el mismo cluster.
- Filtrado y verificacion de respuestas matematicas en pipelines de datos: el modelo puede usarse como verificador de soluciones generadas por otros modelos en tareas con respuesta numerica.
- Investigacion en adaptacion eficiente de parametros: el repositorio documenta configuracion (rango 32, alpha 64, escala 2.0, 190 objetivos) que puede replicarse para estudiar el efecto del rango y la seleccion de objetivos en modelos MoE.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados en la model card del autor; no se han publicado resultados independientes.

| Benchmark | Resultado declarado |
|---|---|
| AIME 24+25 | 90,00% |
| Tier-1 Macro Avg | 81,68% |
| Held-Out Polyglot-16 | 93,75% (15/16) |
| GSM8K | 99,0% |

No se dispone de comparaciones con el modelo base sin adaptador ni con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Depende del modelo base Qwen4-35B-A3B (35B totales, 3B activos) y de la cuantizacion elegida; el adaptador anade solo 44 MB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; un MoE de 35B totales requiere cuantizacion agresiva o descarga a CPU para caber en GPUs de consumo, pero no se documenta.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa con alternativas concretas. El unico punto de referencia es el modelo base Qwen/Qwen4-35B-A3B, sobre el que se aplican los adaptadores; no se han publicado resultados del modelo base en la informacion disponible para comparar directamente.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GeoField-Qwen4-35B-A3B-v14-Adapters | 22,6M en adaptadores (base 35B-A3B) | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no se evalua de forma independiente; los benchmarks declarados son del autor y no han sido verificados por terceros.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica; el soporte multilingue solo se evidencia por el resultado en Polyglot-16 (15/16), sin detalle de idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B, no incluida en la informacion disponible.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria; los resultados son autoinformados; no se documenta el proceso de entrenamiento (datos, hiperparametros, duracion), lo que dificulta la reproducibilidad.
- El adaptador debe combinarse con el modelo base exacto Qwen/Qwen4-35B-A3B; no se garantiza compatibilidad con otras versiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuminaryAnalytics/GeoField-Qwen4-35B-A3B-v14-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
