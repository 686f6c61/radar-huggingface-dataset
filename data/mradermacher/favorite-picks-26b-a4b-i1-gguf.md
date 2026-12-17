# mradermacher/Favorite-Picks-26B-A4B-i1-GGUF

## Resumen

Favorite-Picks-26B-A4B-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Sorihon/Favorite-Picks-26B-A4B, un modelo de lenguaje de aproximadamente 26.000 millones de parametros totales. El sufijo A4B indica una arquitectura de mezcla de expertos (MoE) con unos 4.000 millones de parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El autor emplea cuantizacion con imatrix (matriz de importancia) para preservar la calidad en niveles bajos de precision.

El repositorio tiene un tamano de 82,0 GB y contiene 25 variantes de cuantizacion, desde Q2_K hasta Q6_K, pasando por familias IQ (IQ1_M, IQ2_XXS, IQ3_XXS, IQ4_XS) y cuantizaciones legacy Q4_0/Q4_1. Los pesos originales en el Hub suman 25.971.339.550 parametros. La model card no documenta datos de entrenamiento, idiomas ni licencia del modelo base.

Su relevancia practica radica en que permite ejecutar un MoE de 26B en hardware consumer mediante llama.cpp y derivados, eligiendo el compromiso entre tamano en disco, VRAM y calidad segun los recursos disponibles. Al no disponer de ficha tecnica del modelo base en la informacion proporcionada, varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo A4B; detalles no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones con imatrix, convert_type: hf) |

## Arquitectura y entrenamiento

La model card es una plantilla generada automaticamente por la herramienta de cuantizacion de mradermacher y no describe la arquitectura interna del modelo base. Los metadatos de la conversion indican `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y `skip_mmproj: 1`, lo que sugiere que los pesos originales estaban en formato Hugging Face y que se omitio la proyeccion multimodal (mmproj) durante la conversion, si esta existia.

Las cuantizaciones se han generado con imatrix (matriz de importancia ponderada), una tecnica que estima la sensibilidad de cada tensor a la cuantizacion usando estadisticas de activaciones y calibracion, lo que mejora la fidelidad de los niveles IQ y Q bajos. No hay informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que permite servir el modelo mediante APIs compatibles con el formato habitual de Hugging Face.
- Ejecucion en llama.cpp y derivados gracias al formato GGUF.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M o IQ4_XS, un MoE de ~26B con ~4B activos puede ejecutarse en GPU consumer de 24 GB (RTX 4090) o en configuraciones CPU+GPU, manteniendo un throughput superior al de un modelo denso de 26B.
- Despliegue en servidores con vLLM o llama.cpp server: la disponibilidad de multiples niveles de cuantizacion permite ajustar el modelo al presupuesto de VRAM del entorno de produccion sin reentrenar.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y la compatibilidad con endpoints facilitan integrar el modelo en aplicaciones de chat mediante API.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 25 variantes, lo que permite medir el impacto de Q2 frente a Q4 o Q6 en una misma tarea y elegir el punto de equilibrio calidad/recursos.
- Uso en entornos con GPU de gama media: las variantes IQ2/IQ3 reducen el tamano en disco hasta niveles que pueden caber en GPUs de 12-16 GB, a costa de perdida de calidad.
- Investigacion sobre arquitecturas MoE: al ser un MoE con ~4B activos, sirve para estudiar el comportamiento de la activacion dispersa y el rendimiento efectivo en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Como referencia orientativa para un modelo de ~26B, las variantes Q2/IQ2 ocupan aproximadamente 8-10 GB, las Q3/IQ3 en torno a 11-13 GB, las Q4/IQ4 alrededor de 14-16 GB, las Q5 en torno a 17-19 GB y las Q6 alrededor de 20-22 GB. Estas cifras son estimaciones basadas en el tamano de los pesos y no estan confirmadas en la model card.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5; A100 40/80 GB o H100 para Q6 y contextos largos; GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti) para Q2/Q3.
- Cabe en GPU consumer: si, en RTX 4090 con Q4/Q5 y en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF), TGI (segun soporte de GGUF), servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes del modelo base (licencia, contexto, benchmarks) para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, los MoE de ~26B con ~4B activos son comparables en filosofia a otros MoE de rango 20-30B, pero no se han encontrado datos verificables en la informacion proporcionada para una tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Favorite-Picks-26B-A4B-i1-GGUF | ~26B totales, ~4B activos | No disponible | No disponible | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad; no es posible valorar sesgos conocidos.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados, no se puede estimar su fiabilidad en tareas factuales.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta disponible en el repositorio, por lo que no se puede confirmar el uso comercial. Es imprescindible consultar la licencia del modelo base Sorihon/Favorite-Picks-26B-A4B antes de cualquier despliegue en produccion.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2) degradan la calidad de forma significativa; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion comunitaria del modelo.
- La fecha de creacion del repositorio (2026-12-17) y la ausencia de documentacion tecnica sugieren que el modelo base es reciente y poco evaluado.
- `skip_mmproj: 1` indica que, si el modelo base tenia capacidad multimodal, esta no esta incluida en estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Favorite-Picks-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Favorite-Picks-26B-A4B
