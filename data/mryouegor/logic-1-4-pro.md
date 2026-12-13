# mryouegor/Logic-1.4-Pro

## Resumen

Logic 1.4 Pro es un modelo de lenguaje compacto de 29,94 millones de parámetros desarrollado por el usuario mryouegor (JaverHEyGG), entrenado desde cero y especializado en razonamiento matemático, algebraico y lógico en ucraniano (idioma principal) y ruso (idioma secundario). Se trata de un modelo de tipo small language model con una arquitectura de transformer de 20 capas efectivas y un enfoque declarado de cero por ciento de código, orientado exclusivamente a tareas de cálculo, deducción y resolución de problemas paso a paso.

El modelo se distribuye bajo licencia MIT, con pesos en formato safetensors y un tamaño de repositorio de 0,1 GB, lo que permite su ejecución en CPU con cuantización INT8 (aproximadamente 30 MB) o en BF16 (aproximadamente 60 MB). Su relevancia radica en que demuestra que modelos de menos de 30 millones de parámetros pueden superar a alternativas considerablemente mayores, como ruGPT2-125M, en pruebas de aritmética y lógica, con un promedio de 28,9 por ciento frente al 13,9 por ciento de este último en cuatro pruebas de matemáticas, lógica y ciencia.

El modelo incorpora un pipeline de entrenamiento en seis etapas que combina preentrenamiento continuado, ajuste supervisado bilingüe, destilación de razonamiento con SymPy, optimización por preferencias (DPO y RPO) y GSPO, además de una identidad incrustada en los pesos que le permite identificarse como "Logic-30M 1.4 Pro" sin necesidad de system prompt. Está pensado para despliegues ligeros en entornos con recursos limitados y para tareas acotadas de razonamiento en lenguas eslavas orientales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (20 capas efectivas, entrenado desde cero) |
| Parametros totales | 29.937.697 (29,94 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (~59,9 MB), Q8 INT8 (~30 MB) |
| Idiomas soportados | Ucraniano (principal), ruso (secundario) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 29,94 millones de parámetros físicos con 20 capas efectivas, entrenado íntegramente desde cero (from-scratch) y sin aprovechamiento de un modelo base preexistente. El preentrenamiento continuado (CPT) se realizó sobre 1.940 millones de tokens con una composición del 65 por ciento de ucraniano y 35 por ciento de ruso, aplicando una fase final de "Gold Annealing" con un 72 por ciento de Wiki y matemáticas en el decaimiento, lo que llevó la perplejidad de validación a 5,20 (frente a 6,15 de Logic 1.4 y 7,53 de Logic 1.3).

El pipeline de entrenamiento consta de seis etapas: (1) CPT con Gold Annealing; (2) ajuste supervisado bilingüe de doble modo sobre 100.000 diálogos en ucraniano y ruso usando optimizador Muon y multi-token prediction (MTP), con una pérdida de validación de 0,8584; (3) destilación de razonamiento tipo OPD/STaR con 720 × 6 soluciones autogeneradas filtradas mediante SymPy, alcanzando un 67,5 por ciento de problemas resueltos; (4) DPO y RPO bilingüe sobre 17.900 pares, con precisión de preferencia en validación del 100 por cien y margen de +14,97; (5) GSPO balanceado (260 pasos) con Auto-Soup, logrando 94,9 por ciento en SimpleAr y 90,5 por ciento en ucraniano sin coste de RL (0 por ciento de RL-tax); y (6) un pulido final de identidad incrustada en los pesos.

## Capacidades

- Generación de texto y razonamiento deductivo en ucraniano y ruso.
- Resolución de ecuaciones algebraicas de dos lados y problemas aritméticos multi-paso (3 a 4 pasos).
- Razonamiento matemático con problemas de tipo texto, incluyendo una modesta capacidad en GSM8K en ucraniano (2,0 por ciento) y en ruso (3,8 por ciento).
- Lógica deductiva con trampas y problemas de selección múltiple (MERA MathLogicQA, RuWorldTree).
- Identidad incrustada en los pesos: responde "Я модель Logic-30M 1.4 Pro" ante preguntas de identidad sin system prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad de agente; el razonamiento multi-paso se limita a la resolución interna de problemas.
- Capacidades multilingües: limitadas a ucraniano y ruso; no se declara soporte de otros idiomas.
- Capacidades especiales: no dispone de visión, audio ni modo thinking explícito.

## Casos de uso

- Tutor de matemáticas y álgebra en ucraniano y ruso: el modelo puede resolver ecuaciones de dos lados (97,5 por ciento en LogicBench-UA+RU) y explicar los pasos, adecuado para aplicaciones educativas de refuerzo en entornos escolares de habla eslava oriental.
- Asistente de lógica y acertijos: con un 70,0 por ciento en deducción lógica y trampas, puede emplearse en juegos de razonamiento, generación de problemas y validación de respuestas en plataformas de entrenamiento cognitivo.
- Verificación aritmética en pipelines de datos: su 94,9 por ciento en SimpleAr y su reducido tamaño (30 MB en INT8) permiten integrarlo como comprobador ligero de cálculos en procesos ETL o de limpieza de datasets en ruso y ucraniano.
- Despliegue en dispositivos de borde y CPU: con cuantización Q8 INT8 (~30 MB) y soporte AVX2 (según la demo pública en CPU), puede ejecutarse en servidores modestos, Raspberry Pi o navegadores para tareas de cálculo sin GPU.
- Generación de problemas matemáticos sintéticos: útil para aumentar datasets de entrenamiento en ucraniano y ruso con enunciados multi-paso verificables mediante SymPy, dado su pipeline de filtrado ya validado.
- Chatbot educativo de bajo coste: su identidad incrustada y su naturaleza bilingüe permiten desplegar un asistente conversacional acotado a matemáticas y lógica sin necesidad de system prompt ni infraestructura GPU.
- Prototipado e investigación en modelos pequeños: sirve como banco de pruebas para técnicas de RL (GSPO, DPO, RPO) y destilación de razonamiento en modelos de menos de 30 M de parámetros.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Benchmark | ruGPT2-125M (125,2 M) | Logic 1.2 (30,3 M) | Logic 1.3 (30,3 M) | Logic 1.4 (29,94 M) | Logic 1.4 Pro (29,94 M) |
|---|---:|---:|---:|---:|---:|
| MERA / SimpleAr (aritmética) | 0,0 % | 1,7 % | 40,8 % | 30,0 % | 52,5 % |
| MERA / RuWorldTree (ciencia) | 27,8 % | 26,1 % | 26,1 % | 27,8 % | 33,9 % |
| MERA / MathLogicQA (mat./lógica) | 24,0 % | 29,0 % | 27,0 % | 28,0 % | 25,5 % |
| GSM8K-RU (test) | 3,8 % | 3,8 % | 2,5 % | 11,2 % | 3,8 % |
| Promedio (4 tests) | 13,9 % | 15,2 % | 24,1 % | 24,3 % | 28,9 % |

| Categoría LogicBench-UA+RU (N=240) | ruGPT2-125M | Logic 1.3 | Logic 1.4 | Logic 1.4 Pro |
|---|---:|---:|---:|---:|
| Álgebra (ecuaciones de dos lados UA+RU) | 0,0 % | 82,5 % | 100,0 % | 97,5 % |
| Problemas multi-paso (3-4 pasos UA+RU) | 0,0 % | 10,0 % | 7,5 % | 87,5 % |
| Lógica deductiva y trampas (UA+RU) | 20,0 % | 30,0 % | 25,0 % | 70,0 % |
| Aritmética ucraniana (SimpleAr-UA) | 0,0 % | 57,5 % | 85,0 % | 67,5 % |
| GSM8K-UK (test oficial) | 0,0 % | 0,0 % | 0,0 % | 2,0 % |
| Promedio LogicBench-UA+RU | 4,0 % | 36,0 % | 43,5 % | 64,9 % |

Otros datos de entrenamiento reportados: perplejidad de validación de 5,20, pérdida de validación SFT de 0,8584, precisión de preferencia en validación del 100 por cien con margen +14,97, y 67,5 por ciento de problemas resueltos en la etapa OPD/STaR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 MB en BF16 y aproximadamente 30 MB en Q8 INT8; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria (GTX 1050, RTX 3050, RTX 4090, A100, H100); el modelo no requiere GPU dedicada.
- Compatibilidad con GPU consumer: sí, en todas las GPU modernas e integradas; también en CPU con AVX2 (la demo pública funciona en CPU con Q8).
- Opciones de despliegue: llama.cpp, Ollama, transformers (PyTorch), y servidores ligeros en CPU; vLLM y TGI no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles de forma numérica; la demo pública en CPU AVX2 con Q8 sugiere latencias de milisegundos por token en hardware modesto, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento destacado |
|---|---|---|---|---|---|
| Logic 1.4 Pro | 29,94 M | No disponible | MIT | uk, ru | 28,9 % promedio MERA; 64,9 % LogicBench-UA+RU |
| Logic 1.4 | 29,94 M | No disponible | MIT (presumible) | uk, ru | 24,3 % promedio MERA; 43,5 % LogicBench-UA+RU |
| ruGPT2-125M | 125,2 M | No disponible | No disponible | ru | 13,9 % promedio MERA; 4,0 % LogicBench-UA+RU |
| Logic 1.3 | 30,3 M | No disponible | MIT (presumible) | uk, ru | 24,1 % promedio MERA; 36,0 % LogicBench-UA+RU |

Logic 1.4 Pro supera a ruGPT2-125M con 4,2 veces menos parámetros en el promedio de pruebas de matemáticas, lógica y ciencia, y multiplica por más de 16 el resultado de este último en el benchmark bilingüe LogicBench-UA+RU. Frente a sus predecesores de la misma familia, mejora el promedio MERA en 4,6 puntos y LogicBench en 21,4 puntos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre Wiki y matemáticas en ucraniano y ruso puede heredar sesgos culturales y geográficos de esas fuentes.
- Riesgo de alucinación: elevado en tareas fuera de su dominio; el modelo está especializado en matemáticas y lógica y su rendimiento en GSM8K (2,0 por ciento en ucraniano, 3,8 por ciento en ruso) indica que los problemas de texto complejos siguen siendo un punto débil.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el soporte se limita a ucraniano y ruso, sin capacidades multilingües generales.
- Rendimiento desigual entre benchmarks: Logic 1.4 Pro baja respecto a Logic 1.4 en MathLogicQA (25,5 por ciento frente a 28,0 por ciento), en GSM8K-RU (3,8 por ciento frente a 11,2 por ciento) y en SimpleAr-UA (67,5 por ciento frente a 85,0 por ciento), lo que sugiere un intercambio entre tareas tras el ajuste con GSPO.
- Sin soporte de tool calling ni de agentes: no apto para pipelines que requieran function calling o razonamiento agéntico multi-turno.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, el modelo no incluye garantías y su uso en producción requiere validación propia.
- Madurez: con 0 descargas y 0 likes en el momento de la ficha, no hay evidencia de uso en producción ni validación independiente de los resultados reportados por el autor.
- Tamaño del repositorio: 0,1 GB, suficiente para los pesos, pero sin garantía de que se incluyan tokenizador, configuración o scripts de inferencia completos.

## Enlaces

- Hugging Face: https://huggingface.co/mryouegor/Logic-1.4-Pro
- GitHub: https://github.com/JaverHEyGG/RuLogic-30M
- Demo de chat web (CPU AVX2 Q8): https://92-5-76-71.sslip.io
