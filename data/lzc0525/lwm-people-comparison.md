# lzc0525/LWM-People-comparison

## Resumen

LWM-People-comparison es un repositorio experimental de investigación publicado por el usuario lzc0525 en Hugging Face el 27 de diciembre de 2026. No se trata de un modelo base independiente, sino de un archivo de pesos y resultados que documenta una comparativa de métodos sobre el benchmark PeopleWorld, construida alrededor del modelo congelado Qwen3-1.7B como backbone. El repositorio incluye checkpoints parciales (configuración K13 y pesos de módulos auxiliares), predicciones, registros de evaluación y código de ejecución.

El problema que aborda es la evaluación de "language world models" (LWM), una propuesta técnica que añade mecanismos de memoria de grafo (denominados Graph), selección (Selector) y lectura (Read) sobre un transformer congelado para responder preguntas basadas en entidades. La comparativa contrasta ajuste supervisado (SFT), atención lineal y distintas variantes de LWM (entrenado desde cero, con inicialización del profesor y con esquemas x/y) sobre un conjunto de validación de 1.608 filas del benchmark PeopleWorld.

Es relevante ahora porque documenta con trazabilidad inusual (hashes SHA256, verificación independiente, procedencia por celda) un resultado destacado: la variante "LWM + teacher initialization" alcanza un 94,4 % de F1 de entidades y un 69,3 % de exact match en la época 64, frente al 1,3 % de F1 y 0,1 % de EM del modelo base. El tamaño del repositorio es de 13,1 GB, mayoritariamente ocupado por checkpoints y artefactos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone Qwen3-1.7B congelado más módulos K13 (Graph, Selector, Read) de memoria de grafo |
| Parametros totales | 1.700 millones en el backbone (Qwen3-1.7B); número de parámetros de los módulos auxiliares no disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible explícitamente; configuraciones W2048, S96, C16, R128 en el archivo de comparativa |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (.pt); el repositorio tiene 13,1 GB en total |

## Arquitectura y entrenamiento

La arquitectura combina un backbone Qwen3-1.7B congelado con una capa de módulos denominada K13. La consulta completa es x y la respuesta completa más EOS es y. El módulo Ground agrupa la consulta; Graph calcula z una sola vez al final de la consulta y Read reutiliza z durante la generación de la respuesta. Las posiciones del prefijo de la consulta reciben escrituras causales token a token K13. El entrenamiento usa next-token prediction (NTP) sobre todos los tokens, con 0,001 de entropía en las filas fuente de Graph y 0,001 de penalización L1 en el Selector.

El módulo E_G se inicializa a partir de la media de embeddings de entrada de nombres de entidades, y el resto de parámetros de los módulos usa inicialización aleatoria con semilla. La ejecución seleccionada emplea las capas L8/L16/L24, W2048, S96, C16, R128, dos saltos de Graph, semilla 7310 y batch global de 64. La búsqueda de configuración recorrió cuatro variantes durante ocho épocas, dos continuaron hasta dieciséis y una hasta sesenta y cuatro, sumando 96 épocas de datos en la búsqueda. El conjunto de validación tiene 1.608 filas y se usó tanto para selección de configuración como para evaluación final, lo que constituye un caveat metodológico relevante.

## Capacidades

- Responder preguntas basadas en entidades sobre el benchmark PeopleWorld mediante micro-F1 de entidades y exact match.
- Diseño con modo de memoria de grafo (Graph, Selector, Read) sobre un modelo base congelado, sin reentrenar el backbone.
- Capacidad multilingüe: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento (etiquetas think): no disponible para los módulos añadidos; el backbone Qwen3-1.7B dispone de dicho modo según su propia documentación, no verificada aquí.
- Generación de código, matemáticas o visión: no disponible como capacidades evaluadas en este repositorio.

## Casos de uso

- Investigación en métodos de memoria externa sobre LLM congelados: el repositorio permite reproducir la comparativa entre SFT, atención lineal y LWM sobre el conjunto de validación de PeopleWorld con los checkpoints y el código de ejecución incorporados.
- Evaluación reproducible con trazabilidad: el manifiesto SHA256, la procedencia por celda y los informes de verificación independiente sirven como plantilla para auditorías de resultados de investigación.
- Experimentación con inicialización de profesor: la variante "LWM + teacher initialization" ilustra cómo la inicialización desde un modelo profesor mejora drásticamente el F1 de entidades (de 55,8 % a 94,4 % en época 64) y puede inspirar experimentos similares con otros backbones congelados.
- Benchmark de extracción de entidades: los resultados por época y las predicciones archivadas permiten analizar el comportamiento del modelo en reconocimiento y generación de nombres de entidades sobre un conjunto de 1.608 preguntas.
- Estudio de configuraciones de memoria de grafo: los parámetros W2048, S96, C16, R128, número de saltos y capas L8/L16/L24 documentan cómo configurar estos módulos para experimentar con otros corpus.
- Docencia y formación en evaluación de modelos: el repositorio expone de forma explícita las diferencias entre 96 épocas de búsqueda, selección sobre el mismo split de validación y métricas NTP de respuesta, útil para enseñar buenas prácticas de evaluación.

## Benchmarks y rendimiento

Micro-F1 de entidades (%) / exact match (%) sobre el conjunto de validación PeopleWorld de 1.608 filas.

| Método | Época 16 F1 / EM | Época 32 F1 / EM | Época 64 F1 / EM | NTP mínimo de respuesta |
|---|---|---|---|---|
| Base model | — | — | 1,3 / 0,1 | 4,94 |
| Supervised Fine-Tuning | 37,1 / 12,8 | 50,6 / 33,8 | 53,1 / 32,6 | 0,407 |
| Linear Attention | 28,8 / 3,4 | 40,3 / 19,9 | 51,3 / 29,7 | 0,438 |
| LWM from scratch ntp | 40,3 / 15,4 | 53,2 / 24,3 | 55,8 / 31,9 | 0,372 |
| LWM + teacher initialization | 91,5 / 63,06 | 93,3 / 67,9 | 94,4 / 69,3 | 0,091 |
| LWM from scratch x/y | 49,8 / 25,9 | 55,0 / 27,3 | 58,3 / 31,5 | 0,380 |

La ejecución x/y seleccionada del 26 de diciembre alcanza 58,26943 % de F1 y 31,46766 % de EM en la época 64; respecto al resultado K13 ntp del 21 de diciembre, las diferencias son +2,46840 y −0,43532 puntos porcentuales. Su NTP mínimo de validación es 0,38010616 en la época 8 y 0,67131070 en la época 64. La campaña K11 scratch_96x2048 alcanza 59,31906 / 33,14677 en época 64 con NTP mínimo de 0,36037517.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB de pesos más activaciones; el repositorio pesa 13,1 GB, por lo que el almacenamiento completo de checkpoints supera ampliamente la VRAM necesaria para inferencia. Cifras exactas de VRAM para los módulos K13 no disponibles.
- GPU recomendadas: no disponible. Por tamaño del backbone, una GPU de 8-16 GB sería suficiente para inferencia en precisión reducida, pero no hay datos confirmados en la documentación.
- Cabe en GPU de consumo: probablemente sí para el backbone solo, sin dato confirmado para la configuración completa.
- Opciones de despliegue: inferencia según la model card combinando los pesos K13 con el backbone Qwen3-1.7B y el código de ejecución archivado; soporte para vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | F1 / EM PeopleWorld (época 64) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LWM (teacher init) | Qwen3-1.7B congelado | 1,7B (backbone) + módulos no disponibles | No disponible | 94,4 / 69,3 | No disponible | Público en HF |
| LWM from scratch x/y | Qwen3-1.7B congelado | 1,7B (backbone) + módulos no disponibles | No disponible | 58,3 / 31,5 | No disponible | Público en HF |
| Supervised Fine-Tuning | Qwen3-1.7B | 1,7B | No disponible | 53,1 / 32,6 | No disponible | Artefactos en históricos |
| Linear Attention | Qwen3-1.7B | 1,7B | No disponible | 51,3 / 29,7 | No disponible | Artefacto en históricos |
| Qwen3-1.7B base | Qwen3-1.7B | 1,7B | Según Qwen3-1.7B | 1,3 / 0,1 | Licencia Qwen (no verificada aquí) | Público en HF |

## Limitaciones y advertencias

- Selección de configuración y evaluación final usan el mismo split de validación (1.608 filas), por lo que los resultados pueden estar optimistas.
- Los módulos K13 requieren código de ejecución específico; no es un modelo desplegable con las herramientas estándar (auto-gptq, Ollama, etc.) sin trabajo adicional.
- No existe información sobre la licencia; el uso comercial no está autorizado de forma explícita.
- Las filas históricas del SFT y de la inicialización del profesor conservan los números reportados por el usuario con artefactos exactos pendientes de localizar; la verificación independiente cubre los ocho puntos de evaluación de la búsqueda pero no confirma esos dos artefactos.
- La comparativa histórica proviene de una tabla del usuario del 25 de diciembre de 2026 y de una presentación archivada, con códigos de procedencia por celda, pero la reproducibilidad completa depende de archivos distribuidos entre secciones.
- Riesgo de alucinación: no evaluado específicamente; el backbone Qwen3-1.7B conserva sus sesgos propios y el mecanismo de memoria de grafo no los mitiga.
- Idiomas soportados no documentados; no hay garantía de comportamiento fuera del inglés del benchmark.
- El repositorio incluye 96 épocas de búsqueda en el mismo conjunto de datos, sin datos de generalización a otros benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzc0525/LWM-People-comparison
- Informe de la ejecución seleccionada: runs/people-xy-explore-babel-20261226/README.md
- Checkpoint época 64: runs/people-xy-explore-babel-20261226/train/prefix_all/epoch_064.pt
- Predicciones época 64: runs/people-xy-explore-babel-20261226/evaluation/prefix_all/epoch_064/predictions.json
- Código de ejecución: https://huggingface.co/lzc0525/LWM-People-comparison/tree/main/runs/people-xy-explore-babel-20261226/code/source
- Resultados estructurados: results.json
- Artefactos históricos: https://huggingface.co/lzc0525/LWM-People-comparison/tree/main/historical
- Procedencia por celda: provenance.json
- Manifiesto de archivos y SHA256: manifest.json
- Verificación independiente: runs/people-xy-explore-babel-20261226/independent-verification/independent-verification.json
- Verificación de checkpoints: runs/people-xy-explore-babel-20261226/independent-verification/checkpoint-verification.json
- Experimento inicial x/y: runs/people-xy-babel-20261225/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
